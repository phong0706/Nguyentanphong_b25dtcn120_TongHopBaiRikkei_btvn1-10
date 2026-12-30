import crypto from "node:crypto";
import type { Request, Response } from "express";
import {
  API_ENDPOINTS,
  RikkeiApiError,
  RikkeiLmsClient,
  type HttpMethod,
} from "../../api/api_client.ts";
import {
  interpolatePayload,
  normalizeCourseSessions,
  normalizeLesson,
  normalizeSessionDetail,
  type NormalizedSession,
} from "./normalizer.ts";
import {
  extractReadingPlainText,
  solveQuizWithAi,
  solveReadingQuestionsWithAi,
  type AiConfig,
  type QuizAnswerPayload,
  type QuizInput,
  type QuizQuestionInput,
} from "./aiSolver.ts";
import {
  completeFlashcardDeck,
  extractFlashcardDeckId,
} from "./flashcardHelper.ts";

export interface SyncTraceEntry {
  id: string;
  timestamp: string;
  label: string;
  method: HttpMethod | string;
  endpoint: string;
  requestBody?: unknown;
  status: number;
  ok: boolean;
  durationMs: number;
  response?: unknown;
  error?: string;
  messageCode?: string;
}

export interface CourseSyncOptions {
  courseId: string;
  courseName?: string;
  maxSessions?: number;
  includeCompletedFlashcards?: boolean;
  steps: {
    openLesson: boolean;
    submitVideo: boolean;
    submitReading: boolean;
    submitQuiz: boolean;
    submitPractice: boolean;
    submitFlashcard: boolean;
  };
  waitForVideoDone: boolean;
  videoRetryIntervalSec: number;
  maxVideoWaitSec: number;
  stopOnError: boolean;
  payloadTemplates: {
    video?: Record<string, unknown>;
    reading?: Record<string, unknown>;
    quiz?: Record<string, unknown>;
    practice?: Record<string, unknown>;
  };
  aiConfig: AiConfig | null;
  useAiForQuiz: boolean;
}

type TraceResult<T> =
  | { ok: true; data: T; trace: SyncTraceEntry }
  | { ok: false; error: string; status: number; payload?: unknown; trace: SyncTraceEntry };

async function traceCall<T>(
  meta: {
    label: string;
    method: HttpMethod | string;
    endpoint: string;
    requestBody?: unknown;
  },
  fn: () => Promise<T>
): Promise<TraceResult<T>> {
  const startedAt = Date.now();
  const id = crypto.randomUUID();
  const timestamp = new Date().toISOString();

  try {
    const data = await fn();
    return {
      ok: true,
      data,
      trace: {
        id,
        timestamp,
        label: meta.label,
        method: meta.method,
        endpoint: meta.endpoint,
        requestBody: meta.requestBody,
        status: 200,
        ok: true,
        durationMs: Date.now() - startedAt,
        response: data,
      },
    };
  } catch (err: unknown) {
    const durationMs = Date.now() - startedAt;
    if (err instanceof RikkeiApiError) {
      return {
        ok: false,
        error: err.message,
        status: err.status,
        payload: err.payload,
        trace: {
          id,
          timestamp,
          label: meta.label,
          method: meta.method,
          endpoint: meta.endpoint,
          requestBody: meta.requestBody,
          status: err.status,
          ok: false,
          durationMs,
          response: err.payload,
          error: err.message,
          messageCode: err.messageCode,
        },
      };
    }

    const message = err instanceof Error ? err.message : String(err);
    return {
      ok: false,
      error: message,
      status: 0,
      trace: {
        id,
        timestamp,
        label: meta.label,
        method: meta.method,
        endpoint: meta.endpoint,
        requestBody: meta.requestBody,
        status: 0,
        ok: false,
        durationMs,
        error: message,
      },
    };
  }
}

function isRecord(v: unknown): v is Record<string, unknown> {
  return Boolean(v) && typeof v === "object" && !Array.isArray(v);
}

function extractVideoDone(data: unknown): boolean {
  if (!isRecord(data)) return false;
  const prog = isRecord(data.progress) ? data.progress : undefined;
  const comps = prog && isRecord(prog.components) ? prog.components : undefined;
  const vid = comps && isRecord(comps.video) ? comps.video : undefined;
  return vid?.done === true;
}

function extractVideoQuestionResults(
  data: unknown
): Array<{ questionId: string; isCorrect: boolean; selectedOptionIds?: string[] }> {
  if (!isRecord(data)) return [];
  const out: Array<{ questionId: string; isCorrect: boolean; selectedOptionIds?: string[] }> = [];
  const seen = new Set<string>();

  const pushList = (arr: unknown) => {
    if (!Array.isArray(arr)) return;
    for (const item of arr) {
      if (!isRecord(item)) continue;
      const qId = typeof item.questionId === "string" ? item.questionId : "";
      if (!qId || seen.has(qId)) continue;
      if (typeof item.isCorrect === "boolean") {
        seen.add(qId);
        out.push({
          questionId: qId,
          isCorrect: item.isCorrect,
          selectedOptionIds: Array.isArray(item.selectedOptionIds)
            ? item.selectedOptionIds.filter((x): x is string => typeof x === "string")
            : undefined,
        });
      }
    }
  };

  pushList(data.results);
  const prog = isRecord(data.progress) ? data.progress : undefined;
  const comps = prog && isRecord(prog.components) ? prog.components : undefined;
  const vid = comps && isRecord(comps.video) ? comps.video : undefined;
  if (vid) {
    pushList(vid.answers);
  }
  return out;
}

export function isQuizLockedNow(lockedUntil?: string): {
  locked: boolean;
  untilText?: string;
} {
  if (!lockedUntil) return { locked: false };
  const ts = Date.parse(lockedUntil);
  if (!Number.isFinite(ts) || ts <= Date.now()) return { locked: false };
  return {
    locked: true,
    untilText: new Date(ts).toLocaleTimeString("vi-VN", { hour12: false }),
  };
}

function parseReadingTooFastDelaySec(error?: string, messageCode?: string): number | null {
  const combined = `${messageCode ?? ""} ${error ?? ""}`;
  const lower = combined.toLowerCase();
  if (
    !lower.includes("hơi nhanh") &&
    !lower.includes("nộp lại sau") &&
    !lower.includes("too fast") &&
    !lower.includes("rate limit")
  ) {
    return null;
  }
  const m = combined.match(/sau\s+(\d+)\s*giây/i) ?? combined.match(/(\d+)\s*(?:s|sec|seconds?)/i);
  const parsed = m?.[1] ? Number(m[1]) : 4;
  return Number.isFinite(parsed) ? Math.min(30, Math.max(2, parsed + 1)) : 4;
}

function extractReadingState(data: unknown): {
  done: boolean;
  aiStatus?: string;
  aiAverageScore?: number;
} {
  if (!isRecord(data)) return { done: false };
  const prog = isRecord(data.progress) ? data.progress : data;
  const comps = isRecord(prog.components) ? prog.components : undefined;
  const read = comps && isRecord(comps.reading) ? comps.reading : undefined;
  return {
    done: read?.done === true,
    aiStatus: typeof read?.aiStatus === "string" ? read.aiStatus : undefined,
    aiAverageScore:
      typeof read?.aiAverageScore === "number" ? read.aiAverageScore : undefined,
  };
}

async function abortableSleep(ms: number, isAborted: () => boolean): Promise<void> {
  const step = 350;
  let elapsed = 0;
  while (elapsed < ms && !isAborted()) {
    const chunk = Math.min(step, ms - elapsed);
    await new Promise((resolve) => setTimeout(resolve, chunk));
    elapsed += chunk;
  }
}

function isAiConfigReady(aiConfig: AiConfig | null): aiConfig is AiConfig {
  if (!aiConfig) return false;
  if (aiConfig.provider === "ollama") {
    return Boolean(aiConfig.baseUrl?.trim() && aiConfig.model?.trim());
  }
  return Boolean(aiConfig.apiKey?.trim());
}

export type TranslateLessonAction = "needs_open" | "needs_reading" | "skip_cleanly" | "fatal";

export function classifyTranslateError(
  status: number,
  error?: string,
  messageCode?: string
): TranslateLessonAction {
  const combined = `${messageCode ?? ""} ${error ?? ""}`.trim();
  const lower = combined.toLowerCase();

  if (status === 401) return "fatal";

  // Reading prerequisite error -> auto-complete reading then retry
  if (
    lower.includes("bài đọc chưa đạt") ||
    lower.includes("chưa thể làm trắc nghiệm") ||
    lower.includes("reading_not_completed")
  ) {
    return "needs_reading";
  }

  // Lesson not opened yet -> auto-call POST /open then retry
  if (
    lower.includes("translate.lesson") &&
    (lower.includes("chưa mở") ||
      lower.includes("chưa bắt đầu") ||
      lower.includes("not open") ||
      lower.includes("not started"))
  ) {
    return "needs_open";
  }

  // Any other translate.Lesson / translate.Session / translate.<lesson locked or missing> -> skip cleanly so system never errors out
  if (
    lower.includes("translate.lesson") ||
    lower.includes("translate.session") ||
    (lower.includes("translate.") &&
      (lower.includes("lesson") ||
        lower.includes("session") ||
        lower.includes("buổi") ||
        lower.includes("bài học") ||
        lower.includes("bài đọc") ||
        lower.includes("trắc nghiệm") ||
        lower.includes("video") ||
        lower.includes("hoàn thành") ||
        lower.includes("không có") ||
        lower.includes("chưa có") ||
        lower.includes("bị khóa") ||
        lower.includes("không tồn tại") ||
        lower.includes("không khả dụng") ||
        status === 403 ||
        status === 404)) ||
    lower.includes("lesson_locked") ||
    lower.includes("lesson_not_found") ||
    lower.includes("session_locked") ||
    lower.includes("video_unavailable") ||
    lower.includes("no_reading") ||
    lower.includes("no_quiz") ||
    lower.includes("unapproved")
  ) {
    return "skip_cleanly";
  }

  return "fatal";
}

/**
 * Shared smart Reading handler:
 * - Handles 0-question readings (`{ answers: [] }`) AND AI-graded open-ended `reading.questions` (extracting full text from `reading.htmlUrl` / `reading.content`)
 * - Polls `GET /v1/student/progress/lessons/:id` if backend AI grading is async (`PENDING`/`GRADING`) until `reading.done === true` so subsequent Quiz never fails with "Bài đọc chưa đạt"!
 */
export async function completeLessonReading(params: {
  client: RikkeiLmsClient;
  lessonId: string;
  lessonName: string;
  sessionId: string;
  courseId?: string;
  courseName?: string;
  labelPrefix: string;
  rawReading: Record<string, unknown> | null;
  readingAiGrading: boolean;
  durationTime: number;
  progressCreatedAtMs?: number;
  readingTemplate?: Record<string, unknown>;
  aiConfig: AiConfig | null;
  aiReady: boolean;
  isAborted: () => boolean;
  onEvent: (event: Record<string, unknown>) => void;
}): Promise<{ done: boolean; executed: number; succeeded: number; failed: number }> {
  const { client, lessonId, lessonName, sessionId, courseId, courseName, labelPrefix, rawReading, aiConfig, aiReady, isAborted, onEvent } = params;
  let executed = 0;
  let succeeded = 0;
  let failed = 0;

  const readingQuestions = Array.isArray(rawReading?.questions)
    ? (rawReading.questions as QuizQuestionInput[])
    : [];

  let readingBody: Record<string, unknown> = interpolatePayload(
    params.readingTemplate ?? { answers: [] },
    { lessonId, sessionId, courseId, duration: params.durationTime }
  );

  // Solve reading questions with AI (supports open-ended textAnswer from htmlUrl + multiple choice)
  if (readingQuestions.length > 0) {
    if (aiReady && aiConfig) {
      executed += 1;
      const aiStart = Date.now();
      try {
        const solvedReading = await solveReadingQuestionsWithAi(aiConfig, {
          courseName,
          lessonName,
          reading: rawReading,
          questions: readingQuestions,
          aiGrading: params.readingAiGrading,
        });
        succeeded += 1;
        readingBody = { answers: solvedReading.answers };
        onEvent({
          type: "step",
          action: "reading-ai",
          sessionId,
          lessonId,
          lessonName,
          trace: {
            id: crypto.randomUUID(),
            timestamp: new Date().toISOString(),
            label: `${labelPrefix} · AI Giải Bài đọc (${solvedReading.usedModel}) · ${solvedReading.solvedCount}/${solvedReading.totalQuestions}`,
            method: "POST",
            endpoint: `/api/ai/solve-reading [${solvedReading.usedModel}]`,
            status: 200,
            ok: solvedReading.missingQuestionIds.length === 0,
            durationMs: Date.now() - aiStart,
            response: {
              usedModel: solvedReading.usedModel,
              solvedCount: solvedReading.solvedCount,
              totalQuestions: solvedReading.totalQuestions,
              answers: solvedReading.answers,
            },
          },
        });
      } catch (err) {
        failed += 1;
        onEvent({
          type: "step",
          action: "reading-ai",
          sessionId,
          lessonId,
          lessonName,
          trace: {
            id: crypto.randomUUID(),
            timestamp: new Date().toISOString(),
            label: `${labelPrefix} · AI Giải Bài đọc · ${lessonName}`,
            method: "POST",
            endpoint: `/api/ai/solve-reading`,
            status: 502,
            ok: false,
            durationMs: Date.now() - aiStart,
            error: err instanceof Error ? err.message : String(err),
          },
        });
        return { done: false, executed, succeeded, failed };
      }
    } else {
      onEvent({
        type: "status",
        sessionId,
        lessonId,
        message: `${labelPrefix} · Bài đọc có ${readingQuestions.length} câu hỏi tự luận (AI Grading) nhưng chưa nhập AI API Key!`,
      });
    }
  }

  // Avoid predictable HTTP 429 "đọc bài hơi nhanh" (~15s server window after /open) on fresh essay readings
  if (
    readingQuestions.length > 0 &&
    typeof params.progressCreatedAtMs === "number" &&
    Number.isFinite(params.progressCreatedAtMs) &&
    !isAborted()
  ) {
    const minReadWindowMs = 15_500;
    const remReadMs = params.progressCreatedAtMs + minReadWindowMs - Date.now();
    if (remReadMs > 400 && remReadMs <= minReadWindowMs) {
      onEvent({
        type: "wait",
        sessionId,
        lessonId,
        lessonName,
        message: `${labelPrefix} · Chờ đủ mốc đọc tối thiểu (${(remReadMs / 1000).toFixed(1)}s) để nộp 1 lần không dính 429...`,
      });
      await abortableSleep(remReadMs, isAborted);
    }
  }

  // Submit POST /v1/student/progress/lessons/:id/reading (with automatic HTTP 429 "đọc bài hơi nhanh" retry!)
  let readRes: TraceResult<unknown> | null = null;
  for (let submitAttempt = 1; submitAttempt <= 4 && !isAborted(); submitAttempt += 1) {
    executed += 1;
    const attemptRes = await traceCall(
      {
        label:
          submitAttempt === 1
            ? `${labelPrefix} · Submit Reading · ${lessonName}`
            : `${labelPrefix} · Submit Reading Retry #${submitAttempt} · ${lessonName}`,
        method: "POST",
        endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_READING(lessonId),
        requestBody: readingBody,
      },
      () => client.submitReadingProgress(lessonId, readingBody)
    );
    readRes = attemptRes;

    if (attemptRes.ok) {
      break;
    }

    const tooFastSec =
      attemptRes.status === 429
        ? parseReadingTooFastDelaySec(attemptRes.error, attemptRes.trace.messageCode) ?? 4
        : parseReadingTooFastDelaySec(attemptRes.error, attemptRes.trace.messageCode);

    if (tooFastSec !== null && submitAttempt < 4) {
      onEvent({
        type: "wait",
        sessionId,
        lessonId,
        lessonName,
        message: `${labelPrefix} · Server báo đọc hơi nhanh (HTTP ${attemptRes.status}) — tự chờ ${tooFastSec}s rồi nộp lại Bài đọc...`,
      });
      await abortableSleep((tooFastSec + 0.5) * 1000, isAborted);
      continue;
    }

    break;
  }

  if (!readRes || !readRes.ok) {
    const errText = readRes && !readRes.ok ? readRes.error : "Đã hủy";
    const errStatus = readRes && !readRes.ok ? readRes.status : 0;
    const errCode = readRes && !readRes.ok ? readRes.trace.messageCode : undefined;
    const kind = classifyTranslateError(errStatus, errText, errCode);
    if (kind === "skip_cleanly") {
      onEvent({
        type: "skip",
        sessionId,
        lessonId,
        lessonName,
        reason: `Bỏ qua Bài đọc (${errText})`,
      });
      return { done: true, executed, succeeded, failed };
    }
    failed += 1;
    if (readRes) {
      onEvent({
        type: "step",
        action: "reading",
        sessionId,
        lessonId,
        lessonName,
        trace: readRes.trace,
      });
    }
    return { done: false, executed, succeeded, failed };
  }

  succeeded += 1;
  let state = extractReadingState(readRes.data);
  onEvent({
    type: "step",
    action: "reading",
    sessionId,
    lessonId,
    lessonName,
    readingDone: state.done,
    warning:
      !state.done && state.aiStatus
        ? `Bài đọc đang chờ AI LMS chấm (${state.aiStatus})...`
        : undefined,
    trace: readRes.trace,
  });

  if (state.done || readingQuestions.length === 0) {
    return { done: state.done || readingQuestions.length === 0, executed, succeeded, failed };
  }

  // If Rikkei LMS grades reading asynchronously (aiStatus: PENDING / GRADING), poll until GRADED/done!
  const pollDeadline = Date.now() + 45_000;
  let pollAttempt = 0;
  while (!isAborted() && !state.done && Date.now() < pollDeadline) {
    const upperStatus = (state.aiStatus ?? "").toUpperCase();
    if (upperStatus === "FAILED" || (upperStatus === "GRADED" && !state.done)) {
      break;
    }
    pollAttempt += 1;
    onEvent({
      type: "wait",
      sessionId,
      lessonId,
      lessonName,
      message: `${labelPrefix} · Đang chờ AI của Rikkei LMS chấm Bài đọc (lần ${pollAttempt})...`,
    });
    const pollDelayMs = pollAttempt === 1 ? 1200 : pollAttempt === 2 ? 1500 : 2000;
    await abortableSleep(pollDelayMs, isAborted);
    if (isAborted()) break;

    const checkRes = await traceCall(
      {
        label: `${labelPrefix} · Check Reading Grade #${pollAttempt}`,
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.PROGRESS_LESSON_FOR_STUDY(lessonId),
      },
      () => client.getLessonForStudy(lessonId)
    );
    if (checkRes.ok) {
      state = extractReadingState(checkRes.data);
      if (state.done || (state.aiStatus ?? "").toUpperCase() === "GRADED") {
        onEvent({
          type: "step",
          action: "reading-grade",
          sessionId,
          lessonId,
          lessonName,
          readingDone: state.done,
          warning: !state.done
            ? `AI LMS chấm bài đọc ${state.aiAverageScore ?? 0} điểm — chưa đạt`
            : undefined,
          trace: checkRes.trace,
        });
        break;
      }
    }
  }

  return { done: state.done, executed, succeeded, failed };
}

/**
 * Shared smart Video completion engine:
 * 1. Reuses already-correct in-video answers from student progress.
 * 2. Immediately detects `results[].isCorrect === false` and auto-rotates untried options in ~150ms
 *    (eliminates the old 360-second infinite wrong-answer loop!).
 * 3. Calculates the exact server 3x watch-time threshold from `progress.createdAt` + `video.durationTime` + `minWatchPercent`
 *    so it waits cleanly with live countdown and submits RIGHT at target time (zero polling spam, zero 10s overshoot!).
 */
export async function completeLessonVideo(params: {
  client: RikkeiLmsClient;
  lessonId: string;
  lessonName: string;
  sessionId: string;
  courseId?: string;
  courseName?: string;
  labelPrefix: string;
  durationTime: number;
  minWatchPercent?: number;
  progressCreatedAtMs?: number;
  videoQuestions: QuizQuestionInput[];
  existingVideoProgress?: Record<string, unknown> | null;
  preSolvedVideoAnswers?: QuizAnswerPayload[] | null;
  videoTemplate?: Record<string, unknown>;
  aiConfig: AiConfig | null;
  aiReady: boolean;
  waitForVideoDone: boolean;
  retryIntervalSec: number;
  maxVideoWaitSec: number;
  stopOnError: boolean;
  isAborted: () => boolean;
  onEvent: (event: Record<string, unknown>) => void;
}): Promise<{
  done: boolean;
  executed: number;
  succeeded: number;
  failed: number;
  skipped: number;
  shouldStop: boolean;
}> {
  const {
    client,
    lessonId,
    lessonName,
    sessionId,
    courseId,
    courseName,
    labelPrefix,
    durationTime,
    videoQuestions,
    existingVideoProgress,
    preSolvedVideoAnswers,
    aiConfig,
    aiReady,
    waitForVideoDone,
    maxVideoWaitSec,
    stopOnError,
    isAborted,
    onEvent,
  } = params;

  const minWatchPercent =
    typeof params.minWatchPercent === "number" && params.minWatchPercent > 0
      ? params.minWatchPercent
      : 80;
  const retryIntervalSec = Math.max(4, Math.min(60, Math.round(params.retryIntervalSec || 5)));
  const createdAtMs =
    typeof params.progressCreatedAtMs === "number" && Number.isFinite(params.progressCreatedAtMs)
      ? params.progressCreatedAtMs
      : Date.now();

  let executed = 0;
  let succeeded = 0;
  let failed = 0;
  let skipped = 0;
  let shouldStop = false;
  let videoDone = false;

  const baseVideoBody = interpolatePayload(
    params.videoTemplate ?? {
      watchPercent: 100,
      watchedSeconds: "{{duration}}",
      watchedDuration: "{{duration}}",
      duration: "{{duration}}",
      currentTime: "{{duration}}",
      answers: [],
    },
    { lessonId, sessionId, courseId, duration: durationTime }
  );

  // Build map of questionId -> question definition & already-known correct answers
  const questionById = new Map<string, QuizQuestionInput>();
  for (const q of videoQuestions) {
    const qId = q._id || q.id;
    if (qId) questionById.set(qId, q);
  }

  const alreadyCorrectMap = new Map<string, string[]>();
  if (existingVideoProgress && Array.isArray(existingVideoProgress.answers)) {
    for (const ans of existingVideoProgress.answers) {
      if (!isRecord(ans)) continue;
      const qId = typeof ans.questionId === "string" ? ans.questionId : "";
      if (qId && ans.isCorrect === true && Array.isArray(ans.selectedOptionIds)) {
        const opts = ans.selectedOptionIds.filter((x): x is string => typeof x === "string");
        if (opts.length > 0) alreadyCorrectMap.set(qId, opts);
      }
    }
  }

  const answerByQ = new Map<string, QuizAnswerPayload>();
  if (preSolvedVideoAnswers) {
    for (const a of preSolvedVideoAnswers) {
      if (a.questionId) answerByQ.set(a.questionId, a);
    }
  }

  // Fill already-correct answers first (highest priority!)
  for (const [qId, optIds] of alreadyCorrectMap.entries()) {
    answerByQ.set(qId, {
      questionId: qId,
      selectedOptionIds: optIds,
      orderedBlockIds: [],
      blankAnswers: [],
      matchedPairs: [],
    });
  }

  // Solve any still-unanswered video questions via AI (or seed first option for instant auto-fix)
  const unansweredVideoQs = videoQuestions.filter((q) => {
    const qId = q._id || q.id || "";
    if (!qId) return false;
    const existing = answerByQ.get(qId);
    return !existing || !(existing.selectedOptionIds?.length || existing.orderedBlockIds?.length);
  });

  if (unansweredVideoQs.length > 0 && aiReady && aiConfig && !isAborted()) {
    executed += 1;
    const aiStart = Date.now();
    try {
      const solvedVid = await solveQuizWithAi(
        aiConfig,
        { title: `Video Questions · ${lessonName}`, questions: unansweredVideoQs },
        { courseName, lessonName, highAccuracy: false }
      );
      succeeded += 1;
      for (const a of solvedVid.answers) {
        if (a.questionId) answerByQ.set(a.questionId, a);
      }
      onEvent({
        type: "step",
        action: "video-ai",
        sessionId,
        lessonId,
        lessonName,
        trace: {
          id: crypto.randomUUID(),
          timestamp: new Date().toISOString(),
          label: `${labelPrefix} · AI Video Qs (${solvedVid.usedModel}) · ${solvedVid.solvedCount}/${solvedVid.totalQuestions}`,
          method: "POST",
          endpoint: `/api/ai/solve-quiz [${solvedVid.usedModel}]`,
          status: 200,
          ok: true,
          durationMs: Date.now() - aiStart,
          response: solvedVid.answers,
        },
      });
    } catch (err) {
      failed += 1;
      onEvent({
        type: "step",
        action: "video-ai",
        sessionId,
        lessonId,
        lessonName,
        trace: {
          id: crypto.randomUUID(),
          timestamp: new Date().toISOString(),
          label: `${labelPrefix} · AI Video Qs · ${lessonName}`,
          method: "POST",
          endpoint: `/api/ai/solve-quiz`,
          status: 502,
          ok: false,
          durationMs: Date.now() - aiStart,
          error: err instanceof Error ? err.message : String(err),
        },
      });
    }
  }

  // Fallback seed option[0] for any remaining single-choice video Q so instant auto-fix can resolve it
  for (const q of videoQuestions) {
    const qId = q._id || q.id;
    if (!qId) continue;
    const cur = answerByQ.get(qId);
    if (!cur || !(cur.selectedOptionIds?.length || cur.orderedBlockIds?.length)) {
      const firstOptId = q.options?.[0]?._id || q.options?.[0]?.id;
      if (firstOptId) {
        answerByQ.set(qId, {
          questionId: qId,
          selectedOptionIds: [firstOptId],
          orderedBlockIds: [],
          blankAnswers: [],
          matchedPairs: [],
        });
      }
    }
  }

  const buildVideoBody = (): Record<string, unknown> => {
    if (videoQuestions.length === 0) return baseVideoBody;
    const orderedAnswers = videoQuestions
      .map((q) => {
        const qId = q._id || q.id || "";
        return answerByQ.get(qId);
      })
      .filter((a): a is QuizAnswerPayload => Boolean(a));
    return { ...baseVideoBody, answers: orderedAnswers };
  };

  const rejectedByQ = new Map<string, Set<string>>();
  const videoLoopStart = Date.now();
  let attemptNum = 0;
  let answerFixRounds = 0;
  let usedSmartTargetWait = false;
  let postTargetChecks = 0;
  let allVideoQsVerifiedCorrect = videoQuestions.length === 0;

  // Empirical Rikkei LMS server formula: elapsed >= (durationTime * minWatchPercent/100) / 3 (3x speed tolerance)
  // Use exact millisecond target (+250ms clock-skew margin) instead of +2s integer rounding waste!
  const targetWatchMs =
    durationTime > 0
      ? Math.ceil(((durationTime * (minWatchPercent / 100)) / 3) * 1000) + 250
      : 0;
  const targetWatchSec = Math.ceil(targetWatchMs / 1000);
  const targetReadyAtMs = createdAtMs + targetWatchMs;

  while (!isAborted() && !shouldStop && !videoDone) {
    attemptNum += 1;
    executed += 1;
    const videoBody = buildVideoBody();
    const vidRes = await traceCall(
      {
        label:
          answerFixRounds > 0 && !allVideoQsVerifiedCorrect
            ? `${labelPrefix} · Video Auto-Fix Qs #${answerFixRounds} · ${lessonName}`
            : attemptNum === 1
              ? `${labelPrefix} · Video · ${lessonName}`
              : `${labelPrefix} · Video Check #${attemptNum} · ${lessonName}`,
        method: "POST",
        endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_VIDEO(lessonId),
        requestBody: videoBody,
      },
      () => client.submitVideoProgress(lessonId, videoBody)
    );

    if (vidRes.ok) {
      succeeded += 1;
      videoDone = extractVideoDone(vidRes.data);
      const qResults = extractVideoQuestionResults(vidRes.data);
      const wrongResults = qResults.filter((r) => r.isCorrect === false);
      const correctCount = qResults.filter((r) => r.isCorrect === true).length;

      if (videoQuestions.length > 0 && qResults.length > 0) {
        allVideoQsVerifiedCorrect = wrongResults.length === 0;
      }

      // CRITICAL FIX: Immediately detect & auto-correct wrong in-video question answers in ~150ms!
      let rotatedAnyAnswer = false;
      if (!videoDone && wrongResults.length > 0 && answerFixRounds < 4) {
        for (const wr of wrongResults) {
          const qDef = questionById.get(wr.questionId);
          const curAns = answerByQ.get(wr.questionId);
          const submittedIds = wr.selectedOptionIds ?? curAns?.selectedOptionIds ?? [];
          let rejSet = rejectedByQ.get(wr.questionId);
          if (!rejSet) {
            rejSet = new Set<string>();
            rejectedByQ.set(wr.questionId, rejSet);
          }
          for (const sid of submittedIds) rejSet.add(sid);

          const nextOpt = (qDef?.options ?? []).find((opt) => {
            const optId = opt._id || opt.id;
            return optId && !rejSet!.has(optId);
          });
          const nextOptId = nextOpt?._id || nextOpt?.id;
          if (nextOptId) {
            answerByQ.set(wr.questionId, {
              questionId: wr.questionId,
              selectedOptionIds: [nextOptId],
              orderedBlockIds: [],
              blankAnswers: [],
              matchedPairs: [],
            });
            rotatedAnyAnswer = true;
          }
        }
      }

      onEvent({
        type: "step",
        action: "video",
        sessionId,
        lessonId,
        lessonName,
        videoDone,
        attempt: attemptNum,
        warning: !videoDone
          ? rotatedAnyAnswer
            ? `Phát hiện ${wrongResults.length}/${qResults.length} câu trong video sai — tự đổi đáp án ngay!`
            : videoQuestions.length > 0 && qResults.length > 0
              ? `Câu hỏi video ${correctCount}/${qResults.length} ✓ — đang chờ đủ ngưỡng thời gian xem (${targetWatchSec}s)`
              : `Server giữ video.done=false (đang chờ đủ ngưỡng thời gian xem ~${targetWatchSec}s)`
          : undefined,
        trace: vidRes.trace,
      });

      if (videoDone) {
        break;
      }

      // Immediately re-submit corrected in-video answers with ZERO wait!
      if (rotatedAnyAnswer) {
        answerFixRounds += 1;
        continue;
      }
    } else {
      const kind = classifyTranslateError(
        vidRes.status,
        vidRes.error,
        vidRes.trace.messageCode
      );
      if (kind === "needs_open" && attemptNum === 1) {
        await client.openLesson(lessonId).catch(() => {});
        continue;
      }
      if (kind === "skip_cleanly") {
        skipped += 1;
        onEvent({
          type: "skip",
          sessionId,
          lessonId,
          lessonName,
          reason: `Bỏ qua Video (${vidRes.error})`,
        });
        break;
      }
      failed += 1;
      if (stopOnError) shouldStop = true;
      onEvent({
        type: "step",
        action: "video",
        sessionId,
        lessonId,
        lessonName,
        videoDone: false,
        attempt: attemptNum,
        trace: vidRes.trace,
      });
      break;
    }

    if (!waitForVideoDone) {
      break;
    }

    const waitedSec = Math.round((Date.now() - videoLoopStart) / 1000);
    if (waitedSec >= maxVideoWaitSec) {
      onEvent({
        type: "status",
        sessionId,
        lessonId,
        message: `${labelPrefix} · Đã chờ ${waitedSec}s nhưng server vẫn chưa bật video.done=true.`,
      });
      break;
    }

    // SMART EXACT-MILLISECOND TARGET WAIT:
    // Sleep directly to `createdAtMs + ceil((duration * minWatchPercent/100)/3 * 1000) + 250ms`
    // with 5s UI countdown ticks and exact sub-second final tick -> zero 2-3s overshoot waste!
    const remainingToTargetMs = targetReadyAtMs - Date.now();
    const maxRemainingMs = Math.max(0, maxVideoWaitSec * 1000 - (Date.now() - videoLoopStart));
    if (!usedSmartTargetWait && remainingToTargetMs > 250 && maxRemainingMs > 0) {
      usedSmartTargetWait = true;
      let remMs = Math.min(remainingToTargetMs, maxRemainingMs);
      while (remMs > 0 && !isAborted()) {
        const curElapsedSec = Math.max(0, Math.floor((Date.now() - createdAtMs) / 1000));
        const remSecDisplay = Math.max(1, Math.ceil(remMs / 1000));
        onEvent({
          type: "wait",
          sessionId,
          lessonId,
          lessonName,
          waitedSec: curElapsedSec,
          maxWaitSec: targetWatchSec,
          nextRetryInSec: remSecDisplay,
          attempt: attemptNum,
          message: `${labelPrefix} · Video ${durationTime}s${
            videoQuestions.length > 0 && allVideoQsVerifiedCorrect ? " (câu hỏi ✓)" : ""
          } · Chờ đúng ngưỡng 3×: ${curElapsedSec}s/${targetWatchSec}s (còn ${remSecDisplay}s)...`,
        });
        const tickMs = Math.min(5000, remMs);
        await abortableSleep(tickMs, isAborted);
        remMs = Math.min(
          Math.max(0, targetReadyAtMs - Date.now()),
          Math.max(0, maxVideoWaitSec * 1000 - (Date.now() - videoLoopStart))
        );
      }
      continue;
    }

    // Fast clock-skew recovery (1.5s -> 2s -> 3s -> retryIntervalSec) if 1st check at target missed by ms
    postTargetChecks += 1;
    const backoffMs =
      postTargetChecks === 1
        ? 1500
        : postTargetChecks === 2
          ? 2000
          : postTargetChecks === 3
            ? 3000
            : retryIntervalSec * 1000;
    const sleepMs = Math.min(backoffMs, Math.max(1000, maxRemainingMs));
    const sleepSecDisplay = (sleepMs / 1000).toFixed(1);
    onEvent({
      type: "wait",
      sessionId,
      lessonId,
      lessonName,
      waitedSec,
      maxWaitSec: maxVideoWaitSec,
      nextRetryInSec: Math.ceil(sleepMs / 1000),
      attempt: attemptNum,
      message: `${labelPrefix} · Đang chốt video.done (${waitedSec}s/${maxVideoWaitSec}s, kiểm tra lại sau ${sleepSecDisplay}s)...`,
    });
    await abortableSleep(sleepMs, isAborted);
  }

  return { done: videoDone, executed, succeeded, failed, skipped, shouldStop };
}

export async function runCourseAutoSync(
  _req: Request,
  res: Response,
  client: RikkeiLmsClient,
  opts: CourseSyncOptions,
  externalStream?: {
    sendEvent: (event: Record<string, unknown>) => void;
    isAborted: () => boolean;
  }
): Promise<void> {
  let localAborted = false;
  if (!externalStream) {
    res.setHeader("Content-Type", "application/x-ndjson; charset=utf-8");
    res.setHeader("Cache-Control", "no-cache, no-transform");
    res.setHeader("Connection", "keep-alive");
    res.flushHeaders?.();

    res.on("close", () => {
      if (!res.writableEnded) {
        localAborted = true;
      }
    });
  }

  const isAborted = () => (externalStream ? externalStream.isAborted() : localAborted);
  const sendEvent = (event: Record<string, unknown>) => {
    if (externalStream) {
      externalStream.sendEvent({ courseId: opts.courseId, ...event });
      return;
    }
    if (res.writableEnded) return;
    res.write(`${JSON.stringify(event)}\n`);
  };

  // Alias kept so inner closures check live abort state cleanly
  const checkAborted = isAborted;
  const startedAt = Date.now();
  let executed = 0;
  let succeeded = 0;
  let failed = 0;
  let skipped = 0;
  let quizFailedCount = 0;
  let sessionsProcessed = 0;
  let sessionsCompletedNow = 0;
  let shouldStop = false;

  const maxSessions =
    typeof opts.maxSessions === "number" && opts.maxSessions > 0
      ? Math.round(opts.maxSessions)
      : 999;
  const retryIntervalSec = Math.max(4, Math.min(60, Math.round(opts.videoRetryIntervalSec || 5)));
  const maxVideoWaitSec = Math.max(0, Math.min(900, Math.round(opts.maxVideoWaitSec ?? 360)));
  const aiReady = opts.useAiForQuiz && isAiConfigReady(opts.aiConfig);

  sendEvent({
    type: "start",
    courseId: opts.courseId,
    maxSessions,
    waitForVideoDone: opts.waitForVideoDone,
    aiEnabled: aiReady,
    timestamp: new Date().toISOString(),
  });

  const fetchLatestCourseState = async (
    cachedSessionsList?: unknown
  ): Promise<{
    sessions: NormalizedSession[];
    sessionsListRaw: unknown;
    courseMeta: {
      id: string;
      name?: string;
      accessMode?: string;
      openLearning?: boolean;
    } | null;
  } | null> => {
    executed += 1;
    const needSessionsList = cachedSessionsList === undefined;
    if (needSessionsList) executed += 1;

    const [pdCall, slCall] = await Promise.all([
      traceCall(
        {
          label: `Sync Course Progress (${opts.courseId})`,
          method: "GET",
          endpoint: API_ENDPOINTS.STUDENT.PROGRESS_COURSE_DETAIL(opts.courseId),
        },
        () => client.getCourseProgressDetail(opts.courseId)
      ),
      needSessionsList
        ? traceCall(
            {
              label: `Sync Sessions & Flashcards (${opts.courseId})`,
              method: "GET",
              endpoint: API_ENDPOINTS.STUDENT.SESSIONS_BY_COURSE(opts.courseId),
            },
            () => client.getSessionsByCourse(opts.courseId)
          )
        : Promise.resolve(null),
    ]);

    if (pdCall.ok) succeeded += 1;
    else {
      failed += 1;
      sendEvent({ type: "step", action: "sync", trace: pdCall.trace });
      return null;
    }

    let sessionsListRaw = cachedSessionsList;
    if (slCall) {
      if (slCall.ok) {
        succeeded += 1;
        sessionsListRaw = slCall.data;
      } else {
        failed += 1;
        sessionsListRaw = [];
      }
      sendEvent({ type: "step", action: "sync-sessions-meta", trace: slCall.trace });
    }

    const sessions = normalizeCourseSessions(opts.courseId, {
      sessionsList: sessionsListRaw,
      progressDetail: pdCall.data,
    });

    const pdCourse =
      isRecord(pdCall.data) && isRecord(pdCall.data.course)
        ? pdCall.data.course
        : null;

    const courseMeta = pdCourse
      ? {
          id: typeof pdCourse.id === "string" ? pdCourse.id : opts.courseId,
          name: typeof pdCourse.name === "string" ? pdCourse.name : opts.courseName,
          accessMode:
            typeof pdCourse.accessMode === "string" ? pdCourse.accessMode : undefined,
          openLearning:
            typeof pdCourse.openLearning === "boolean"
              ? pdCourse.openLearning
              : undefined,
        }
      : null;

    sendEvent({
      type: "sync",
      courseId: opts.courseId,
      courseMeta,
      sessions,
      completedSessions: sessions.filter((s) => s.completed).length,
      totalSessions: sessions.length,
      lockedSessions: sessions.filter((s) => s.locked).length,
      trace: pdCall.trace,
    });

    return { sessions, sessionsListRaw, courseMeta };
  };

  const attemptedSessionIds = new Set<string>();
  const completedFlashcardDecks = new Set<string>();
  let resolvedCourseName = opts.courseName;
  let cachedSessionsList: unknown = undefined;
  let sweptPriorFlashcards = false;
  let priorFlashcardsPromise: Promise<void> | null = null;

  while (!checkAborted() && !shouldStop && sessionsProcessed < maxSessions) {
    const state = await fetchLatestCourseState(cachedSessionsList);
    if (!state) break;
    cachedSessionsList = state.sessionsListRaw;

    if (state.courseMeta?.name) {
      resolvedCourseName = state.courseMeta.name;
    }

    // SPEED BOOST: Sweep prior completed sessions' Flashcards IN THE BACKGROUND (non-blocking!)
    // Skip sweeping unrelated old sessions when running a targeted 1-session unlock
    if (
      !sweptPriorFlashcards &&
      maxSessions > 1 &&
      opts.steps.submitFlashcard &&
      opts.includeCompletedFlashcards !== false
    ) {
      sweptPriorFlashcards = true;
      const priorDecks = state.sessions.filter(
        (s) =>
          !s.locked &&
          s.completed &&
          s.flashcardDeckId &&
          !completedFlashcardDecks.has(s.flashcardDeckId)
      );
      if (priorDecks.length > 0) {
        for (const ps of priorDecks) {
          completedFlashcardDecks.add(ps.flashcardDeckId!);
        }
        priorFlashcardsPromise = (async () => {
          for (const ps of priorDecks) {
            if (checkAborted() || shouldStop) break;
            const deckId = ps.flashcardDeckId!;
            const fcRes = await completeFlashcardDeck(client, deckId, {
              labelPrefix: `S${ps.position} · Flashcard`,
              isAborted: checkAborted,
            });
            if (!fcRes.alreadyCompleted) {
              executed += 1;
              if (fcRes.ok) succeeded += 1;
              else failed += 1;
              const summaryTrace = fcRes.traces[fcRes.traces.length - 1];
              if (summaryTrace) {
                sendEvent({
                  type: "step",
                  action: "flashcard",
                  sessionId: ps.id,
                  flashcardDeckId: deckId,
                  knownCount: fcRes.knownAfter,
                  totalCount: fcRes.totalCount,
                  trace: summaryTrace,
                });
              }
            }
          }
        })();
      }
    }

    const nextSession = state.sessions.find(
      (s) => !s.locked && !s.completed && !attemptedSessionIds.has(s.id)
    );

    if (!nextSession) {
      const remainingLocked = state.sessions.filter((s) => s.locked).length;
      const remainingIncomplete = state.sessions.filter((s) => !s.completed).length;
      sendEvent({
        type: "status",
        message:
          remainingIncomplete === 0
            ? "Toàn bộ các buổi trong khóa học đã hoàn thành!"
            : remainingLocked > 0
              ? `Hoàn tất vòng đồng bộ: còn ${remainingIncomplete} buổi chưa xong (${remainingLocked} buổi đang khóa).`
              : "Không còn buổi mở nào cần xử lý thêm.",
      });
      break;
    }

    attemptedSessionIds.add(nextSession.id);
    sessionsProcessed += 1;

    sendEvent({
      type: "session-start",
      sessionId: nextSession.id,
      sessionName: nextSession.name,
      position: nextSession.position,
      sessionIndex: sessionsProcessed,
      totalLessons: nextSession.lessons.length,
    });

    let lessons = nextSession.lessons;
    let practices = nextSession.practices;
    if (lessons.length === 0 || opts.steps.submitPractice) {
      executed += 1;
      const detailCall = await traceCall(
        {
          label: `S${nextSession.position} · Load Content`,
          method: "GET",
          endpoint: API_ENDPOINTS.STUDENT.SESSION_CONTENT(nextSession.id),
        },
        async () => {
          const [lRes, cRes] = await Promise.allSettled([
            client.getLessonsBySession(nextSession.id),
            client.getSessionContent(nextSession.id),
          ]);
          return {
            lessons: lRes.status === "fulfilled" ? lRes.value : [],
            content: cRes.status === "fulfilled" ? cRes.value : null,
          };
        }
      );
      if (detailCall.ok) {
        succeeded += 1;
        const norm = normalizeSessionDetail(nextSession.id, {
          lessons: detailCall.data.lessons,
          content: detailCall.data.content,
        });
        if (lessons.length === 0) lessons = norm.lessons;
        if (practices.length === 0) practices = norm.practices;
      } else {
        failed += 1;
      }
      sendEvent({
        type: "step",
        action: "session-detail",
        sessionId: nextSession.id,
        trace: detailCall.trace,
      });
    }

    // SPEED BOOST 1: Pre-open ONLY currently UNLOCKED incomplete lessons in parallel at t=0
    // (Never fire POST /open on LOCKED lessons upfront -> prevents translate.Lesson locked errors!)
    const preOpenedLessonIds = new Set<string>();
    const openedAtByLessonId = new Map<string, number>();
    const unlockedPendingLessons = lessons.filter(
      (l) => l?.id && !l.completed && !l.locked && (l.status ?? "").toUpperCase() !== "LOCKED"
    );
    if (opts.steps.openLesson && unlockedPendingLessons.length > 0 && !checkAborted() && !shouldStop) {
      await Promise.all(
        unlockedPendingLessons.map(async (l) => {
          executed += 1;
          const openRes = await traceCall(
            {
              label: `S${nextSession.position} · Open · ${l.name}`,
              method: "POST",
              endpoint: API_ENDPOINTS.STUDENT.PROGRESS_OPEN_LESSON(l.id),
            },
            () => client.openLesson(l.id)
          );
          if (openRes.ok) {
            succeeded += 1;
            preOpenedLessonIds.add(l.id);
            const openCreatedAt =
              isRecord(openRes.data) && typeof openRes.data.createdAt === "string"
                ? Date.parse(openRes.data.createdAt)
                : NaN;
            openedAtByLessonId.set(
              l.id,
              Number.isFinite(openCreatedAt) ? openCreatedAt : Date.now()
            );
            sendEvent({
              type: "step",
              action: "open",
              sessionId: nextSession.id,
              lessonId: l.id,
              lessonName: l.name,
              trace: openRes.trace,
            });
          } else {
            const kind = classifyTranslateError(
              openRes.status,
              openRes.error,
              openRes.trace.messageCode
            );
            if (kind === "skip_cleanly") {
              skipped += 1;
              sendEvent({
                type: "skip",
                sessionId: nextSession.id,
                lessonId: l.id,
                lessonName: l.name,
                reason: `Bỏ qua Open (${openRes.error})`,
              });
            } else {
              failed += 1;
              sendEvent({
                type: "step",
                action: "open",
                sessionId: nextSession.id,
                lessonId: l.id,
                lessonName: l.name,
                trace: openRes.trace,
              });
            }
          }
        })
      );
    }

    // SPEED BOOST 2: Kick off session-level Flashcard Deck in parallel right away!
    let sessionFlashcardPromise: Promise<void> | null = null;
    if (
      opts.steps.submitFlashcard &&
      nextSession.flashcardDeckId &&
      !completedFlashcardDecks.has(nextSession.flashcardDeckId) &&
      !checkAborted() &&
      !shouldStop
    ) {
      const deckId = nextSession.flashcardDeckId;
      completedFlashcardDecks.add(deckId);
      sessionFlashcardPromise = (async () => {
        executed += 1;
        const fcRes = await completeFlashcardDeck(client, deckId, {
          labelPrefix: `S${nextSession.position} · Flashcard`,
          isAborted: checkAborted,
        });
        if (fcRes.ok) succeeded += 1;
        else failed += 1;
        const summaryTrace = fcRes.traces[fcRes.traces.length - 1];
        if (summaryTrace) {
          sendEvent({
            type: "step",
            action: "flashcard",
            sessionId: nextSession.id,
            flashcardDeckId: deckId,
            knownCount: fcRes.knownAfter,
            totalCount: fcRes.totalCount,
            trace: summaryTrace,
          });
        }
      })();
    }

    // Process a single lesson with PARALLEL Reading + Quiz Pre-Solve (with Reading Context!) + Video!
    const processSingleLesson = async (
      lesson: NormalizedSession["lessons"][number],
      lIdx: number
    ): Promise<void> => {
      if (!lesson?.id || checkAborted() || shouldStop) return;

      if (lesson.completed) {
        skipped += 1;
        sendEvent({
          type: "skip",
          sessionId: nextSession.id,
          lessonId: lesson.id,
          lessonName: lesson.name,
          reason: "Bài học đã hoàn thành",
        });
        return;
      }

      // If this lesson was LOCKED when session started (e.g. Lesson 02 waiting for Lesson 01),
      // probe POST /open now to see if previous lesson unlocked it — if still translate.Lesson locked, skip cleanly!
      if (opts.steps.openLesson && !preOpenedLessonIds.has(lesson.id) && !checkAborted() && !shouldStop) {
        executed += 1;
        const lateOpenRes = await traceCall(
          {
            label: `S${nextSession.position} · Open · ${lesson.name}`,
            method: "POST",
            endpoint: API_ENDPOINTS.STUDENT.PROGRESS_OPEN_LESSON(lesson.id),
          },
          () => client.openLesson(lesson.id)
        );
        if (lateOpenRes.ok) {
          succeeded += 1;
          preOpenedLessonIds.add(lesson.id);
          const openCreatedAt =
            isRecord(lateOpenRes.data) && typeof lateOpenRes.data.createdAt === "string"
              ? Date.parse(lateOpenRes.data.createdAt)
              : NaN;
          openedAtByLessonId.set(
            lesson.id,
            Number.isFinite(openCreatedAt) ? openCreatedAt : Date.now()
          );
          sendEvent({
            type: "step",
            action: "open",
            sessionId: nextSession.id,
            lessonId: lesson.id,
            lessonName: lesson.name,
            trace: lateOpenRes.trace,
          });
        } else {
          const kind = classifyTranslateError(
            lateOpenRes.status,
            lateOpenRes.error,
            lateOpenRes.trace.messageCode
          );
          if (kind === "skip_cleanly") {
            skipped += 1;
            sendEvent({
              type: "skip",
              sessionId: nextSession.id,
              lessonId: lesson.id,
              lessonName: lesson.name,
              reason: `Bỏ qua tự động (${lateOpenRes.error})`,
            });
            return;
          }
          failed += 1;
          sendEvent({
            type: "step",
            action: "open",
            sessionId: nextSession.id,
            lessonId: lesson.id,
            lessonName: lesson.name,
            trace: lateOpenRes.trace,
          });
          if (opts.stopOnError) shouldStop = true;
          return;
        }
      }

      executed += 1;
      const studyRes = await traceCall(
        {
          label: `S${nextSession.position} · Study Detail · ${lesson.name}`,
          method: "GET",
          endpoint: API_ENDPOINTS.STUDENT.PROGRESS_LESSON_FOR_STUDY(lesson.id),
        },
        () => client.getLessonForStudy(lesson.id)
      );
      if (studyRes.ok) {
        succeeded += 1;
        sendEvent({
          type: "step",
          action: "study",
          sessionId: nextSession.id,
          lessonId: lesson.id,
          lessonName: lesson.name,
          trace: studyRes.trace,
        });
      } else {
        const kind = classifyTranslateError(
          studyRes.status,
          studyRes.error,
          studyRes.trace.messageCode
        );
        if (kind === "skip_cleanly") {
          skipped += 1;
          sendEvent({
            type: "skip",
            sessionId: nextSession.id,
            lessonId: lesson.id,
            lessonName: lesson.name,
            reason: `Bỏ qua bài học (${studyRes.error})`,
          });
          return;
        }
        failed += 1;
        sendEvent({
          type: "step",
          action: "study",
          sessionId: nextSession.id,
          lessonId: lesson.id,
          lessonName: lesson.name,
          trace: studyRes.trace,
        });
        if (opts.stopOnError) shouldStop = true;
        return;
      }

      const normLesson = normalizeLesson(studyRes.data, lIdx, nextSession.id);
      if (normLesson?.completed) {
        skipped += 1;
        return;
      }

      const studyObj = isRecord(studyRes.data) ? studyRes.data : {};
      const rawLesson = isRecord(studyObj.lesson) ? studyObj.lesson : {};
      const rawProgress = isRecord(studyObj.progress) ? studyObj.progress : {};
      const rawProgComps = isRecord(rawProgress.components) ? rawProgress.components : {};
      const existingVideoProgress = isRecord(rawProgComps.video) ? rawProgComps.video : null;
      const rawVideo = isRecord(rawLesson.video) ? rawLesson.video : null;
      const rawReading = isRecord(rawLesson.reading) ? rawLesson.reading : null;
      const completionSettings = isRecord(rawLesson.completionSettings)
        ? rawLesson.completionSettings
        : {};
      const videoSettings = isRecord(completionSettings.video)
        ? completionSettings.video
        : {};
      const videoRequired =
        videoSettings.required !== false && normLesson?.videoRequired !== false;
      const videoMinWatchPercent =
        typeof videoSettings.minWatchPercent === "number" && videoSettings.minWatchPercent > 0
          ? videoSettings.minWatchPercent
          : 80;
      const readingSettings = isRecord(completionSettings.reading)
        ? completionSettings.reading
        : {};
      const readingRequired =
        readingSettings.required !== false && normLesson?.readingRequired !== false;
      const readingAiGrading = readingSettings.aiGrading !== false;
      const quizSettings = isRecord(completionSettings.quiz)
        ? completionSettings.quiz
        : {};
      const quizRequired =
        quizSettings.required !== false && normLesson?.quizRequired !== false;
      const videoQuestions = Array.isArray(rawVideo?.questions)
        ? (rawVideo.questions as QuizQuestionInput[])
        : [];

      const studyCreatedAtMs =
        typeof rawProgress.createdAt === "string" ? Date.parse(rawProgress.createdAt) : NaN;
      const progressCreatedAtMs = Number.isFinite(studyCreatedAtMs)
        ? studyCreatedAtMs
        : openedAtByLessonId.get(lesson.id) ?? Date.now();

      const durationTime = normLesson?.durationTime ?? lesson.durationTime ?? 600;
      const videoUnavailable = rawLesson.videoUnavailable === true;
      const hasUsableVideo =
        !videoUnavailable &&
        Boolean(
          (rawVideo && (typeof rawVideo.url === "string" && rawVideo.url.trim())) ||
            videoQuestions.length > 0 ||
            (typeof rawLesson.videoUrl === "string" && rawLesson.videoUrl.trim())
        );
      const rawHasVideo = (normLesson?.hasVideo ?? lesson.hasVideo) && hasUsableVideo;
      if (rawHasVideo && !videoRequired) {
        skipped += 1;
        sendEvent({
          type: "skip",
          sessionId: nextSession.id,
          lessonId: lesson.id,
          lessonName: lesson.name,
          reason: "Video không bắt buộc (required=false) — tự bỏ qua, vẫn tính 100%",
        });
      }
      const hasVideo = rawHasVideo && videoRequired;
      const hasReading =
        (normLesson?.hasReading ?? lesson.hasReading) && Boolean(rawReading) && readingRequired;
      const hasQuiz =
        (normLesson?.hasQuiz ?? lesson.hasQuiz) &&
        Boolean(normLesson?.quizId ?? lesson.quizId) &&
        quizRequired;
      let videoDone = normLesson?.videoCompleted ?? lesson.videoCompleted ?? false;
      let readingDone = normLesson?.readingCompleted ?? lesson.readingCompleted ?? false;
      let quizDone = normLesson?.quizCompleted ?? lesson.quizCompleted ?? false;
      const quizId = normLesson?.quizId ?? lesson.quizId;
      const quizAttemptsUsed = normLesson?.quizAttempts ?? 0;
      const quizLockState = isQuizLockedNow(normLesson?.quizLockedUntil ?? lesson.quizLockedUntil);

      if (hasQuiz && !quizDone && quizLockState.locked) {
        skipped += 1;
        quizFailedCount += 1;
        sendEvent({
          type: "skip",
          sessionId: nextSession.id,
          lessonId: lesson.id,
          lessonName: lesson.name,
          reason: `Quiz đang bị server khóa đến ${quizLockState.untilText} — bỏ qua để không tốn AI/lỗi`,
        });
      }

      // Lesson-level Flashcard if present
      const lessonDeckId =
        normLesson?.flashcardDeckId ??
        lesson.flashcardDeckId ??
        extractFlashcardDeckId(rawLesson);
      const lessonFlashcardPromise =
        opts.steps.submitFlashcard &&
        lessonDeckId &&
        !completedFlashcardDecks.has(lessonDeckId) &&
        !checkAborted()
          ? (async () => {
              completedFlashcardDecks.add(lessonDeckId);
              executed += 1;
              const fcRes = await completeFlashcardDeck(client, lessonDeckId, {
                labelPrefix: `S${nextSession.position} · ${lesson.name}`,
                isAborted: checkAborted,
              });
              if (fcRes.ok) succeeded += 1;
              else failed += 1;
              const st = fcRes.traces[fcRes.traces.length - 1];
              if (st) {
                sendEvent({
                  type: "step",
                  action: "flashcard",
                  sessionId: nextSession.id,
                  lessonId: lesson.id,
                  flashcardDeckId: lessonDeckId,
                  trace: st,
                });
              }
            })()
          : Promise.resolve();

      // Pre-extract lesson reading plain text so Quiz AI can see exact arrays/code/formulas!
      const readingContextPromise =
        rawReading && hasQuiz && !quizDone && !quizLockState.locked
          ? extractReadingPlainText(rawReading).catch(() => "")
          : Promise.resolve("");

      // SPEED BOOST 3: Run Reading + Quiz Pre-Solve + Video (full pipeline!) + Lesson Flashcard ALL IN PARALLEL!
      const readingPromise =
        opts.steps.submitReading && hasReading && !readingDone && !checkAborted() && !shouldStop
          ? completeLessonReading({
              client,
              lessonId: lesson.id,
              lessonName: lesson.name,
              sessionId: nextSession.id,
              courseId: opts.courseId,
              courseName: resolvedCourseName,
              labelPrefix: `S${nextSession.position}`,
              rawReading,
              readingAiGrading,
              durationTime,
              progressCreatedAtMs,
              readingTemplate: opts.payloadTemplates.reading,
              aiConfig: opts.aiConfig,
              aiReady,
              isAborted: checkAborted,
              onEvent: sendEvent,
            }).then((r) => {
              executed += r.executed;
              succeeded += r.succeeded;
              failed += r.failed;
              readingDone = r.done;
            })
          : Promise.resolve();

      // Run ENTIRE Video pipeline (AI Qs + instant Auto-Fix + exact 3x wait) IN PARALLEL with Reading & Quiz!
      const videoFullPromise =
        opts.steps.submitVideo && hasVideo && !videoDone && !checkAborted() && !shouldStop
          ? completeLessonVideo({
              client,
              lessonId: lesson.id,
              lessonName: lesson.name,
              sessionId: nextSession.id,
              courseId: opts.courseId,
              courseName: resolvedCourseName,
              labelPrefix: `S${nextSession.position}`,
              durationTime,
              minWatchPercent: videoMinWatchPercent,
              progressCreatedAtMs,
              videoQuestions,
              existingVideoProgress,
              preSolvedVideoAnswers: null,
              videoTemplate: opts.payloadTemplates.video,
              aiConfig: opts.aiConfig,
              aiReady,
              waitForVideoDone: opts.waitForVideoDone,
              retryIntervalSec,
              maxVideoWaitSec,
              stopOnError: opts.stopOnError,
              isAborted: checkAborted,
              onEvent: sendEvent,
            }).then((vRes) => {
              executed += vRes.executed;
              succeeded += vRes.succeeded;
              failed += vRes.failed;
              skipped += vRes.skipped;
              videoDone = vRes.done;
              if (vRes.shouldStop) shouldStop = true;
            })
          : Promise.resolve();

      // Pre-fetch & AI-solve Quiz in parallel with Reading & Video AI (does NOT submit yet until Reading passes!)
      let preSolvedQuiz: Awaited<ReturnType<typeof solveQuizWithAi>> | null = null;
      const quizPreSolvePromise =
        opts.steps.submitQuiz &&
        hasQuiz &&
        !quizDone &&
        !quizLockState.locked &&
        aiReady &&
        opts.aiConfig &&
        quizId &&
        !checkAborted() &&
        !shouldStop
          ? (async () => {
              executed += 1;
              const [qFetch, readingContext] = await Promise.all([
                traceCall(
                  {
                    label: `S${nextSession.position} · Get Quiz · ${lesson.name}`,
                    method: "GET",
                    endpoint: API_ENDPOINTS.STUDENT.QUIZ_BY_ID(quizId),
                  },
                  () => client.getQuizById(quizId)
                ),
                readingContextPromise,
              ]);
              if (qFetch.ok) succeeded += 1;
              else {
                failed += 1;
                quizFailedCount += 1;
                sendEvent({
                  type: "step",
                  action: "quiz-fetch",
                  sessionId: nextSession.id,
                  lessonId: lesson.id,
                  lessonName: lesson.name,
                  trace: qFetch.trace,
                });
                return;
              }
              sendEvent({
                type: "step",
                action: "quiz-fetch",
                sessionId: nextSession.id,
                lessonId: lesson.id,
                lessonName: lesson.name,
                trace: qFetch.trace,
              });

              const quizObj = isRecord(qFetch.data) ? qFetch.data : {};
              const maxAttempts =
                typeof quizObj.maxAttempts === "number" ? quizObj.maxAttempts : 99;
              if (quizAttemptsUsed >= maxAttempts) {
                quizFailedCount += 1;
                sendEvent({
                  type: "status",
                  sessionId: nextSession.id,
                  lessonId: lesson.id,
                  message: `S${nextSession.position} · Quiz đã hết lượt (${quizAttemptsUsed}/${maxAttempts}).`,
                });
                return;
              }

              executed += 1;
              const aiStart = Date.now();
              let solved: Awaited<ReturnType<typeof solveQuizWithAi>> | null = null;
              let aiErr: string | undefined;
              try {
                solved = await solveQuizWithAi(opts.aiConfig!, qFetch.data as QuizInput, {
                  courseName: resolvedCourseName,
                  lessonName: lesson.name,
                  highAccuracy: true,
                  readingContext: readingContext || undefined,
                });
              } catch (err) {
                aiErr = err instanceof Error ? err.message : String(err);
              }

              const aiOk = Boolean(solved && solved.missingQuestionIds.length === 0);
              if (aiOk) {
                succeeded += 1;
                preSolvedQuiz = solved;
              } else {
                failed += 1;
                quizFailedCount += 1;
              }

              sendEvent({
                type: "step",
                action: "quiz-ai",
                sessionId: nextSession.id,
                lessonId: lesson.id,
                lessonName: lesson.name,
                trace: {
                  id: crypto.randomUUID(),
                  timestamp: new Date().toISOString(),
                  label: `S${nextSession.position} · AI Quiz (${solved?.usedModel ?? opts.aiConfig!.model}) · ${solved?.solvedCount ?? 0}/${solved?.totalQuestions ?? "?"}`,
                  method: "POST",
                  endpoint: `/api/ai/solve-quiz [${solved?.usedModel ?? opts.aiConfig!.provider}]`,
                  status: aiOk ? 200 : 502,
                  ok: aiOk,
                  durationMs: Date.now() - aiStart,
                  response: solved
                    ? {
                        usedModel: solved.usedModel,
                        attemptedModels: solved.attemptedModels,
                        solvedCount: solved.solvedCount,
                        totalQuestions: solved.totalQuestions,
                        questionTypeSummary: solved.questionTypeSummary,
                        missingQuestionIds: solved.missingQuestionIds,
                        missingDetails: solved.missingDetails,
                        usedReadingContext: Boolean(readingContext),
                      }
                    : undefined,
                  error:
                    aiErr ||
                    (solved && solved.missingQuestionIds.length > 0
                      ? `AI thiếu ${solved.missingQuestionIds.length}/${solved.totalQuestions} câu${
                          solved.missingDetails?.length
                            ? ` [${solved.missingDetails.map((d) => `${d.shortKey}:${d.type}/${d.kind}`).join(", ")}]`
                            : ""
                        } — hủy nộp để bảo vệ maxAttempts.`
                      : undefined),
                },
              });
            })()
          : Promise.resolve();

      // Reading + Quiz chain runs concurrently with Video pipeline & Lesson Flashcard!
      const readingAndQuizChain = (async () => {
        await Promise.all([readingPromise, quizPreSolvePromise]);

        // Submit Pre-Solved Quiz ONLY AFTER Reading has passed (fixes "Bài đọc chưa đạt, chưa thể làm trắc nghiệm"!)
        if (
          opts.steps.submitQuiz &&
          hasQuiz &&
          !quizDone &&
          preSolvedQuiz &&
          !checkAborted() &&
          !shouldStop
        ) {
          if (hasReading && !readingDone) {
            quizFailedCount += 1;
            sendEvent({
              type: "status",
              sessionId: nextSession.id,
              lessonId: lesson.id,
              message: `S${nextSession.position} · Bài đọc chưa đạt (done=false) nên tạm hoãn nộp Quiz để tránh lỗi server.`,
            });
          } else {
            executed += 1;
            const body = { answers: (preSolvedQuiz as Awaited<ReturnType<typeof solveQuizWithAi>>).answers };
            const qSubmit = await traceCall(
              {
                label: `S${nextSession.position} · Submit AI Quiz · ${lesson.name}`,
                method: "POST",
                endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_QUIZ(lesson.id),
                requestBody: body,
              },
              () => client.submitQuizProgress(lesson.id, body)
            );

            let quizPassed = false;
            let quizScore: number | undefined;
            if (qSubmit.ok) {
              succeeded += 1;
              const rObj =
                isRecord(qSubmit.data) && isRecord(qSubmit.data.result)
                  ? qSubmit.data.result
                  : null;
              quizPassed = rObj?.passed === true;
              quizScore = typeof rObj?.score === "number" ? rObj.score : undefined;
              quizDone = quizPassed;
              if (!quizPassed) quizFailedCount += 1;
              sendEvent({
                type: "step",
                action: "quiz",
                sessionId: nextSession.id,
                lessonId: lesson.id,
                lessonName: lesson.name,
                quizPassed,
                quizScore,
                warning:
                  !quizPassed
                    ? `Quiz đạt ${quizScore ?? 0}% (chưa qua ngưỡng)`
                    : undefined,
                trace: qSubmit.trace,
              });
            } else {
              const kind = classifyTranslateError(
                qSubmit.status,
                qSubmit.error,
                qSubmit.trace.messageCode
              );
              if (kind === "skip_cleanly") {
                skipped += 1;
                sendEvent({
                  type: "skip",
                  sessionId: nextSession.id,
                  lessonId: lesson.id,
                  lessonName: lesson.name,
                  reason: `Bỏ qua Quiz (${qSubmit.error})`,
                });
              } else {
                failed += 1;
                quizFailedCount += 1;
                if (opts.stopOnError) shouldStop = true;
                sendEvent({
                  type: "step",
                  action: "quiz",
                  sessionId: nextSession.id,
                  lessonId: lesson.id,
                  lessonName: lesson.name,
                  trace: qSubmit.trace,
                });
              }
            }
          }
        }
      })();

      // Wait for ALL lesson components concurrently (total time = exact max(videoServerThreshold, reading+quiz)!)
      await Promise.all([readingAndQuizChain, videoFullPromise, lessonFlashcardPromise]);
    };

    // SPEED BOOST 4: Run ALL already-unlocked incomplete lessons IN PARALLEL (overlaps multiple video timers in non-sequential courses!)
    // Then sequentially process any remaining locked lessons that unlock after prior lessons finish (for SEQUENTIAL courses like IT301A).
    const processedLessonIds = new Set<string>();
    const initialParallelBatch = lessons
      .map((lesson, lIdx) => ({ lesson, lIdx }))
      .filter(
        ({ lesson }) =>
          lesson?.id &&
          !lesson.completed &&
          (preOpenedLessonIds.has(lesson.id) ||
            (!opts.steps.openLesson &&
              !lesson.locked &&
              (lesson.status ?? "").toUpperCase() !== "LOCKED"))
      );

    if (initialParallelBatch.length > 1 && !checkAborted() && !shouldStop) {
      sendEvent({
        type: "status",
        sessionId: nextSession.id,
        message: `S${nextSession.position} · Phát hiện ${initialParallelBatch.length} bài đã mở — đang chạy song song ${initialParallelBatch.length} video cùng lúc!`,
      });
    }

    if (initialParallelBatch.length > 0 && !checkAborted() && !shouldStop) {
      for (const item of initialParallelBatch) {
        processedLessonIds.add(item.lesson.id);
      }
      await Promise.all(
        initialParallelBatch.map(({ lesson, lIdx }) => processSingleLesson(lesson, lIdx))
      );
    }

    for (let lIdx = 0; lIdx < lessons.length && !checkAborted() && !shouldStop; lIdx += 1) {
      const lesson = lessons[lIdx];
      if (!lesson?.id || processedLessonIds.has(lesson.id)) continue;
      processedLessonIds.add(lesson.id);
      await processSingleLesson(lesson, lIdx);
    }

    if (sessionFlashcardPromise) {
      await sessionFlashcardPromise;
    }

    if (opts.steps.submitPractice && practices.length > 0 && !checkAborted() && !shouldStop) {
      for (const practice of practices) {
        if (!practice?.id || practice.completed) continue;
        executed += 1;
        const pBody = interpolatePayload(
          opts.payloadTemplates.practice ?? { answers: [], isCompleted: true },
          {
            sessionId: nextSession.id,
            practiceId: practice.id,
            courseId: opts.courseId,
          }
        );
        const pRes = await traceCall(
          {
            label: `S${nextSession.position} · Practice · ${practice.name}`,
            method: "POST",
            endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_PRACTICE(
              nextSession.id,
              practice.id
            ),
            requestBody: pBody,
          },
          () => client.submitPracticeProgress(nextSession.id, practice.id, pBody)
        );
        if (pRes.ok) succeeded += 1;
        else failed += 1;
        sendEvent({
          type: "step",
          action: "practice",
          sessionId: nextSession.id,
          practiceId: practice.id,
          trace: pRes.trace,
        });
      }
    }

    const verifyAfter = await fetchLatestCourseState(cachedSessionsList);
    const updatedThis = verifyAfter?.sessions.find((s) => s.id === nextSession.id);
    if (updatedThis?.completed) {
      sessionsCompletedNow += 1;
      sendEvent({
        type: "session-done",
        sessionId: nextSession.id,
        sessionName: nextSession.name,
        position: nextSession.position,
        completed: true,
      });
    } else {
      sendEvent({
        type: "session-done",
        sessionId: nextSession.id,
        sessionName: nextSession.name,
        position: nextSession.position,
        completed: false,
      });
    }
  }

  if (priorFlashcardsPromise) {
    await priorFlashcardsPromise;
  }

  sendEvent({
    type: "done",
    courseId: opts.courseId,
    sessionsProcessed,
    sessionsCompletedNow,
    executed,
    succeeded,
    failed,
    skipped,
    quizFailed: quizFailedCount > 0,
    aborted: checkAborted(),
    stoppedOnError: shouldStop,
    durationMs: Date.now() - startedAt,
  });

  if (!externalStream) {
    res.end();
  }
}
