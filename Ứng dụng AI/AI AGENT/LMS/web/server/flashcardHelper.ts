import crypto from "node:crypto";
import {
  API_ENDPOINTS,
  RikkeiApiError,
  RikkeiLmsClient,
} from "../../api/api_client.ts";

export interface FlashcardTrace {
  id: string;
  timestamp: string;
  label: string;
  method: string;
  endpoint: string;
  requestBody?: unknown;
  status: number;
  ok: boolean;
  durationMs: number;
  response?: unknown;
  error?: string;
  messageCode?: string;
}

export interface FlashcardCompleteResult {
  ok: boolean;
  deckId: string;
  deckName?: string;
  totalCount: number;
  knownBefore: number;
  knownAfter: number;
  markedNow: number;
  failedCount: number;
  alreadyCompleted: boolean;
  aborted: boolean;
  error?: string;
  traces: FlashcardTrace[];
}

function isRecord(v: unknown): v is Record<string, unknown> {
  return Boolean(v) && typeof v === "object" && !Array.isArray(v);
}

function pickId(obj: Record<string, unknown>): string | undefined {
  const raw = obj.id ?? obj._id;
  if (typeof raw === "string" && raw.trim()) return raw.trim();
  if (typeof raw === "number") return String(raw);
  return undefined;
}

export function extractFlashcardDeckId(source: unknown): string | undefined {
  if (!isRecord(source)) return undefined;
  if (typeof source.flashcardDeckId === "string" && source.flashcardDeckId.trim()) {
    return source.flashcardDeckId.trim();
  }
  if (isRecord(source.flashcardDeck)) {
    const id = pickId(source.flashcardDeck);
    if (id) return id;
  }
  return undefined;
}

export async function completeFlashcardDeck(
  client: RikkeiLmsClient,
  deckId: string,
  options?: {
    labelPrefix?: string;
    isAborted?: () => boolean;
    onCardProgress?: (info: {
      done: number;
      total: number;
      cardId: string;
      ok: boolean;
    }) => void;
  }
): Promise<FlashcardCompleteResult> {
  const traces: FlashcardTrace[] = [];
  const prefix = options?.labelPrefix ? `${options.labelPrefix} · ` : "";
  const isAborted = options?.isAborted ?? (() => false);

  const runTraced = async <T>(
    label: string,
    method: string,
    endpoint: string,
    fn: () => Promise<T>,
    requestBody?: unknown
  ): Promise<{ ok: true; data: T } | { ok: false; error: string }> => {
    const startedAt = Date.now();
    try {
      const data = await fn();
      traces.push({
        id: crypto.randomUUID(),
        timestamp: new Date().toISOString(),
        label,
        method,
        endpoint,
        requestBody,
        status: 200,
        ok: true,
        durationMs: Date.now() - startedAt,
        response: data,
      });
      return { ok: true, data };
    } catch (err: unknown) {
      const status = err instanceof RikkeiApiError ? err.status : 0;
      const msg = err instanceof Error ? err.message : String(err);
      traces.push({
        id: crypto.randomUUID(),
        timestamp: new Date().toISOString(),
        label,
        method,
        endpoint,
        requestBody,
        status,
        ok: false,
        durationMs: Date.now() - startedAt,
        response: err instanceof RikkeiApiError ? err.payload : undefined,
        error: msg,
        messageCode: err instanceof RikkeiApiError ? err.messageCode : undefined,
      });
      return { ok: false, error: msg };
    }
  };

  // 1. Fetch deck cards
  const deckRes = await runTraced(
    `${prefix}Get Flashcard Deck`,
    "GET",
    API_ENDPOINTS.STUDENT.FLASHCARD_DECK_BY_ID(deckId),
    () => client.getFlashcardDeck(deckId)
  );

  if (!deckRes.ok) {
    const errLower = deckRes.error.toLowerCase();
    const lastTrace = traces[traces.length - 1];
    const isUnpublishedOrMissing =
      lastTrace?.status === 404 ||
      errLower.includes("chưa được công bố") ||
      errLower.includes("not published") ||
      errLower.includes("not found") ||
      errLower.includes("không tồn tại");

    if (isUnpublishedOrMissing) {
      if (lastTrace) {
        lastTrace.ok = true;
        lastTrace.label = `${prefix}Flashcard chưa công bố (tự bỏ qua)`;
      }
      return {
        ok: true,
        deckId,
        totalCount: 0,
        knownBefore: 0,
        knownAfter: 0,
        markedNow: 0,
        failedCount: 0,
        alreadyCompleted: true,
        aborted: false,
        traces,
      };
    }

    return {
      ok: false,
      deckId,
      totalCount: 0,
      knownBefore: 0,
      knownAfter: 0,
      markedNow: 0,
      failedCount: 1,
      alreadyCompleted: false,
      aborted: false,
      error: deckRes.error,
      traces,
    };
  }

  const deckObj = isRecord(deckRes.data) ? deckRes.data : {};
  const deckName = typeof deckObj.name === "string" ? deckObj.name : undefined;
  const rawCards = Array.isArray(deckObj.cards)
    ? deckObj.cards
    : Array.isArray(deckObj.items)
      ? deckObj.items
      : [];
  const allCardIds = rawCards
    .map((c) => (isRecord(c) ? pickId(c) : undefined))
    .filter((id): id is string => Boolean(id));

  // 2. Fetch existing progress so we skip already-known cards
  const progRes = await runTraced(
    `${prefix}Get Flashcard Progress`,
    "GET",
    API_ENDPOINTS.STUDENT.FLASHCARD_DECK_PROGRESS(deckId),
    () => client.getFlashcardDeckProgress(deckId)
  );

  const progObj = progRes.ok && isRecord(progRes.data) ? progRes.data : {};
  const knownBeforeIds = Array.isArray(progObj.knownCardIds)
    ? progObj.knownCardIds.filter((x): x is string => typeof x === "string")
    : [];
  const knownSet = new Set(knownBeforeIds);
  const remainingCardIds = allCardIds.filter((id) => !knownSet.has(id));

  if (allCardIds.length === 0 || remainingCardIds.length === 0) {
    return {
      ok: true,
      deckId,
      deckName,
      totalCount: allCardIds.length,
      knownBefore: knownSet.size,
      knownAfter: knownSet.size,
      markedNow: 0,
      failedCount: 0,
      alreadyCompleted: true,
      aborted: false,
      traces,
    };
  }

  // 3. Mark every remaining card as known: true in fast concurrent batches of 6
  const batchStartedAt = Date.now();
  let markedNow = 0;
  let failedCount = 0;
  let lastProgress: unknown = null;
  let lastError: string | undefined;
  let fatalAuthError = false;
  const BATCH_SIZE = 6;

  for (let i = 0; i < remainingCardIds.length; i += BATCH_SIZE) {
    if (isAborted() || fatalAuthError) {
      break;
    }
    const batch = remainingCardIds.slice(i, i + BATCH_SIZE);
    await Promise.all(
      batch.map(async (cardId) => {
        try {
          const res = await client.updateFlashcardDeckProgress(deckId, {
            cardId,
            known: true,
          });
          lastProgress = res;
          markedNow += 1;
          knownSet.add(cardId);
          options?.onCardProgress?.({
            done: knownSet.size,
            total: allCardIds.length,
            cardId,
            ok: true,
          });
        } catch (err: unknown) {
          failedCount += 1;
          lastError = err instanceof Error ? err.message : String(err);
          options?.onCardProgress?.({
            done: knownSet.size,
            total: allCardIds.length,
            cardId,
            ok: false,
          });
          if (err instanceof RikkeiApiError && (err.status === 401 || err.status === 403)) {
            fatalAuthError = true;
          }
        }
      })
    );
  }

  const finalKnownCount =
    isRecord(lastProgress) && typeof lastProgress.knownCount === "number"
      ? lastProgress.knownCount
      : knownSet.size;
  const finalTotalCount =
    isRecord(lastProgress) && typeof lastProgress.totalCount === "number"
      ? lastProgress.totalCount
      : allCardIds.length;

  // Summarize card updates into one clean trace entry (avoids flooding 40 log rows per deck)
  traces.push({
    id: crypto.randomUUID(),
    timestamp: new Date().toISOString(),
    label: `${prefix}Complete Flashcards (${finalKnownCount}/${finalTotalCount}, +${markedNow} thẻ)`,
    method: "PUT",
    endpoint: API_ENDPOINTS.STUDENT.FLASHCARD_DECK_PROGRESS(deckId),
    requestBody: {
      cardCountSent: markedNow + failedCount,
      samplePayload: { cardId: remainingCardIds[0], known: true },
    },
    status: failedCount === 0 ? 200 : markedNow > 0 ? 207 : 500,
    ok: failedCount === 0 && !isAborted(),
    durationMs: Date.now() - batchStartedAt,
    response: lastProgress ?? {
      deckId,
      knownCount: finalKnownCount,
      totalCount: finalTotalCount,
      markedNow,
      failedCount,
    },
    error: lastError,
  });

  return {
    ok: failedCount === 0 && !isAborted(),
    deckId,
    deckName,
    totalCount: finalTotalCount,
    knownBefore: knownBeforeIds.length,
    knownAfter: finalKnownCount,
    markedNow,
    failedCount,
    alreadyCompleted: false,
    aborted: isAborted(),
    error: lastError,
    traces,
  };
}
