export type AiProvider = "gemini" | "openai" | "ollama";

export interface AiConfig {
  provider: AiProvider;
  apiKey?: string;
  baseUrl?: string;
  model: string;
  fastMode?: boolean;
  autoFallback?: boolean;
}

export interface QuizOptionInput {
  _id?: string;
  id?: string;
  content?: string;
  text?: string;
}

export interface QuizBlockInput {
  _id?: string;
  id?: string;
  content?: string;
  text?: string;
}

export interface QuizBlankInput {
  _id?: string;
  id?: string;
  index?: number;
  label?: string;
  placeholder?: string;
}

export interface QuizPairItemInput {
  _id?: string;
  id?: string;
  content?: string;
  text?: string;
}

export interface QuizQuestionInput {
  _id?: string;
  id?: string;
  content?: string;
  question?: string;
  type?: string;
  points?: number;
  options?: QuizOptionInput[];
  blocks?: QuizBlockInput[];
  blanks?: QuizBlankInput[];
  leftItems?: QuizPairItemInput[];
  rightItems?: QuizPairItemInput[];
  pairs?: Array<{
    _id?: string;
    id?: string;
    leftId?: string;
    rightId?: string;
    left?: string | QuizPairItemInput;
    right?: string | QuizPairItemInput;
  }>;
}

export interface QuizInput {
  id?: string;
  _id?: string;
  title?: string;
  passThreshold?: number;
  maxAttempts?: number;
  questions?: QuizQuestionInput[];
}

export interface QuizAnswerPayload {
  questionId: string;
  selectedOptionIds?: string[];
  orderedBlockIds?: string[];
  blankAnswers?: Array<{ blankId?: string; index?: number; value: string } | string>;
  matchedPairs?: Array<{ leftId: string; rightId: string }>;
  textAnswer?: string;
}

export interface ModelAttemptLog {
  model: string;
  ok: boolean;
  status?: number;
  durationMs: number;
  error?: string;
}

export interface MissingQuestionDetail {
  shortKey: string;
  questionId: string;
  type: string;
  kind: string;
  keys: string[];
}

export interface SolveQuizResult {
  answers: QuizAnswerPayload[];
  reasons: Record<string, string>;
  solvedCount: number;
  totalQuestions: number;
  missingQuestionIds: string[];
  missingDetails?: MissingQuestionDetail[];
  questionTypeSummary: Record<string, number>;
  provider: AiProvider;
  model: string;
  usedModel: string;
  attemptedModels: ModelAttemptLog[];
  fastMode: boolean;
  durationMs: number;
  rawText: string;
}

export const GEMINI_FASTEST_FALLBACK_ORDER: readonly string[] = [
  "gemini-3.5-flash-lite",
  "gemini-3.1-flash-lite",
  "gemini-flash-lite-latest",
  "gemini-2.5-flash-lite",
  "gemini-3.8-flash",
  "gemini-3.7-flash",
  "gemini-3-flash-preview",
  "gemini-3-flash",
  "gemini-flash-latest",
  "gemini-2.5-flash",
  "gemini-3.6-flash",
  "gemini-3.5-flash",
  "gemini-3.1-pro",
  "gemini-3-pro",
  "gemini-pro-latest",
];

// Models observed hanging >20s in production on AI Studio free/shared tier: keep as last-resort fallback
const SLOW_GEMINI_MODELS = new Set(["gemini-3.6-flash", "gemini-3.5-flash"]);

const EXCLUDED_GEMINI_KEYWORDS = [
  "embedding",
  "imagen",
  "veo",
  "tts",
  "audio",
  "live",
  "robotics",
  "computer-use",
  "deep-research",
  "aqa",
  "image",
  "vision",
  "nano-banana",
  "omni",
  "customtools",
  "2.5-pro",
];

const geminiModelCache = new Map<string, { expiresAt: number; models: string[] }>();
const geminiHealthyModelCache = new Map<string, { model: string; expiresAt: number }>();
const geminiModelCooldown = new Map<string, number>();
const geminiKeyModelCooldown = new Map<string, number>();

export function parseApiKeys(raw?: string): string[] {
  if (!raw || typeof raw !== "string") return [];
  const parts = raw
    .split(/[\r\n,;]+/)
    .map((s) => s.trim())
    .filter(Boolean);
  return [...new Set(parts)];
}

interface InlineImageAttachment {
  label: string;
  url: string;
  mimeType: string;
  base64: string;
}

function extractImageUrlsFromText(text: string): string[] {
  if (!text) return [];
  const urls: string[] = [];
  const seen = new Set<string>();
  const push = (u: string) => {
    const clean = u.trim().replace(/[)>.,;]+$/, "");
    if (/^https?:\/\//i.test(clean) && !seen.has(clean)) {
      seen.add(clean);
      urls.push(clean);
    }
  };
  const mdRegex = /!\[[^\]]*\]\((https?:\/\/[^)\s]+)\)/gi;
  let m: RegExpExecArray | null;
  while ((m = mdRegex.exec(text)) !== null) {
    if (m[1]) push(m[1]);
  }
  const imgRegex = /<img[^>]+src=["'](https?:\/\/[^"']+)["']/gi;
  while ((m = imgRegex.exec(text)) !== null) {
    if (m[1]) push(m[1]);
  }
  return urls;
}

async function fetchInlineImages(
  items: Array<{ label: string; url: string }>
): Promise<InlineImageAttachment[]> {
  if (items.length === 0) return [];
  const limited = items.slice(0, 6);
  const results = await Promise.all(
    limited.map(async (item): Promise<InlineImageAttachment | null> => {
      try {
        const res = await fetch(item.url, { signal: AbortSignal.timeout(8_000) });
        if (!res.ok) return null;
        const rawMime = (res.headers.get("content-type") || "").split(";")[0].trim().toLowerCase();
        const mimeType = rawMime.startsWith("image/")
          ? rawMime
          : item.url.toLowerCase().endsWith(".png")
            ? "image/png"
            : item.url.toLowerCase().endsWith(".webp")
              ? "image/webp"
              : "image/jpeg";
        const buf = Buffer.from(await res.arrayBuffer());
        if (buf.length === 0 || buf.length > 4 * 1024 * 1024) return null;
        return {
          label: item.label,
          url: item.url,
          mimeType,
          base64: buf.toString("base64"),
        };
      } catch {
        return null;
      }
    })
  );
  return results.filter((x): x is InlineImageAttachment => x !== null);
}

function getDefaultBaseUrl(provider: AiProvider): string {
  if (provider === "openai") return "https://api.openai.com/v1";
  if (provider === "ollama") return "http://127.0.0.1:11434";
  return "https://generativelanguage.googleapis.com/v1beta";
}

function getDefaultModel(provider: AiProvider): string {
  if (provider === "openai") return "gpt-4o-mini";
  if (provider === "ollama") return "qwen2.5:7b";
  return "auto-fastest";
}

function normalizeGeminiModelName(model: string): string {
  return model.trim().replace(/^models\//i, "");
}

function extractVersionNumber(modelName: string): number {
  const m = modelName.match(/gemini-(\d+(?:\.\d+)?)/i);
  return m ? Number(m[1]) : 0;
}

function scoreGeminiModelForSpeed(modelName: string): number {
  const lower = modelName.toLowerCase();
  const ver = extractVersionNumber(lower);
  const isLite = lower.includes("flash-lite") || lower.includes("lite");
  const isFlash = lower.includes("flash") && !isLite;
  const isPro = lower.includes("pro");
  const isPreviewOrExp = lower.includes("preview") || lower.includes("exp");

  const tierScore = isLite ? 0 : isFlash ? 100 : isPro ? 200 : 300;
  const versionPenalty = Math.max(0, 50 - ver * 10);
  const previewPenalty = isPreviewOrExp ? 2 : 0;
  const slowPenalty = SLOW_GEMINI_MODELS.has(lower) ? 45 : 0;
  return tierScore + versionPenalty + previewPenalty + slowPenalty;
}

export function sortGeminiModelsFastestFirst(models: string[]): string[] {
  return [...new Set(models.map(normalizeGeminiModelName))]
    .filter((m) => {
      const lower = m.toLowerCase();
      if (!lower.includes("gemini")) return false;
      return !EXCLUDED_GEMINI_KEYWORDS.some((kw) => lower.includes(kw));
    })
    .sort((a, b) => scoreGeminiModelForSpeed(a) - scoreGeminiModelForSpeed(b));
}

function isRetryableProviderError(status: number, message: string): boolean {
  if (
    status === 429 ||
    status === 500 ||
    status === 502 ||
    status === 503 ||
    status === 504 ||
    status === 404
  ) {
    return true;
  }
  const lower = message.toLowerCase();
  return (
    lower.includes("high demand") ||
    lower.includes("overloaded") ||
    lower.includes("unavailable") ||
    lower.includes("no longer available") ||
    lower.includes("not found") ||
    lower.includes("resource exhausted") ||
    lower.includes("rate limit") ||
    lower.includes("quota") ||
    lower.includes("try again later") ||
    lower.includes("timed out") ||
    lower.includes("aborted")
  );
}

function buildGeminiGenerationConfig(
  modelName: string,
  fastMode: boolean,
  includeThinking: boolean,
  plainTextMode = false
): Record<string, unknown> {
  const cfg: Record<string, unknown> = {
    temperature: 0.1,
    ...(plainTextMode ? {} : { responseMimeType: "application/json" }),
  };

  if (fastMode && includeThinking) {
    const lower = modelName.toLowerCase();
    const ver = extractVersionNumber(lower);
    if (ver >= 3 || lower.includes("flash-latest") || lower.includes("pro-latest")) {
      cfg.thinkingConfig = {
        thinkingLevel: "LOW",
        includeThoughts: false,
      };
    } else if (lower.includes("2.5") && !lower.includes("2.5-pro")) {
      cfg.thinkingConfig = {
        thinkingBudget: 0,
      };
    }
  }

  return cfg;
}

function extractJsonText(raw: string): string {
  const trimmed = raw.trim();
  const fenced = trimmed.match(/```(?:json)?\s*([\s\S]*?)```/i);
  if (fenced?.[1]) return fenced[1].trim();
  const firstBrace = trimmed.indexOf("{");
  const firstBracket = trimmed.indexOf("[");
  if (firstBracket >= 0 && (firstBrace < 0 || firstBracket < firstBrace)) {
    const lastBracket = trimmed.lastIndexOf("]");
    if (lastBracket > firstBracket) {
      return trimmed.slice(firstBracket, lastBracket + 1);
    }
  }
  const lastBrace = trimmed.lastIndexOf("}");
  if (firstBrace >= 0 && lastBrace > firstBrace) {
    return trimmed.slice(firstBrace, lastBrace + 1);
  }
  return trimmed;
}

async function fetchGeminiLiveModelsCached(baseUrl: string, apiKey: string): Promise<string[]> {
  const cacheKey = `${baseUrl}|${apiKey.slice(-10)}`;
  const cached = geminiModelCache.get(cacheKey);
  if (cached && cached.expiresAt > Date.now()) {
    return cached.models;
  }

  try {
    const res = await listAiModels({
      provider: "gemini",
      apiKey,
      baseUrl,
      model: "",
    });
    const sorted = sortGeminiModelsFastestFirst(res.models);
    if (sorted.length > 0) {
      geminiModelCache.set(cacheKey, {
        expiresAt: Date.now() + 5 * 60_000,
        models: sorted,
      });
    }
    return sorted;
  } catch {
    return [];
  }
}

async function callSingleGeminiModel(params: {
  baseUrl: string;
  apiKey: string;
  model: string;
  systemPrompt: string;
  userPrompt: string;
  fastMode: boolean;
  timeoutMs: number;
  images?: InlineImageAttachment[];
  plainTextMode?: boolean;
}): Promise<string> {
  const cleanModel = normalizeGeminiModelName(params.model);
  const url = `${params.baseUrl}/models/${encodeURIComponent(cleanModel)}:generateContent?key=${encodeURIComponent(params.apiKey)}`;

  const userParts: Array<Record<string, unknown>> = [{ text: params.userPrompt }];
  if (params.images && params.images.length > 0) {
    for (const img of params.images) {
      userParts.push({ text: `[Image for ${img.label}]` });
      userParts.push({
        inlineData: {
          mimeType: img.mimeType,
          data: img.base64,
        },
      });
    }
  }

  const sendAttempt = async (includeThinking: boolean) => {
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        systemInstruction: { parts: [{ text: params.systemPrompt }] },
        contents: [{ role: "user", parts: userParts }],
        generationConfig: buildGeminiGenerationConfig(
          cleanModel,
          params.fastMode,
          includeThinking,
          Boolean(params.plainTextMode)
        ),
      }),
      signal: AbortSignal.timeout(params.timeoutMs),
    });

    const data = (await res.json().catch(() => null)) as Record<string, unknown> | null;
    return { res, data };
  };

  let { res, data } = await sendAttempt(true);

  if (!res.ok && res.status === 400) {
    const errObj = data?.error as Record<string, unknown> | undefined;
    const msg = typeof errObj?.message === "string" ? errObj.message : "";
    if (
      msg.toLowerCase().includes("thinking") ||
      msg.toLowerCase().includes("unknown name") ||
      msg.toLowerCase().includes("invalid json payload")
    ) {
      ({ res, data } = await sendAttempt(false));
    }
  }

  if (!res.ok) {
    const errObj = data?.error as Record<string, unknown> | undefined;
    const msg =
      (typeof errObj?.message === "string" && errObj.message) ||
      `Gemini API HTTP ${res.status}`;
    const err = new Error(msg) as Error & { status?: number };
    err.status = res.status;
    throw err;
  }

  const candidates = Array.isArray(data?.candidates) ? data.candidates : [];
  const first = candidates[0] as Record<string, unknown> | undefined;
  const content = first?.content as Record<string, unknown> | undefined;
  const parts = Array.isArray(content?.parts) ? content.parts : [];
  const text = parts
    .filter((p) => !(p && typeof p === "object" && (p as Record<string, unknown>).thought === true))
    .map((p) =>
      p && typeof p === "object" && typeof (p as Record<string, unknown>).text === "string"
        ? (p as Record<string, unknown>).text
        : ""
    )
    .join("")
    .trim();

  if (!text) {
    throw new Error(`Model ${cleanModel} trả về nội dung rỗng.`);
  }
  return text;
}

async function callProviderJson(
  config: AiConfig,
  systemPrompt: string,
  userPrompt: string,
  timeoutMs = 35_000,
  options?: {
    preferStrongerModel?: boolean;
    images?: InlineImageAttachment[];
    plainTextMode?: boolean;
  }
): Promise<{ text: string; usedModel: string; attemptedModels: ModelAttemptLog[] }> {
  const provider: AiProvider = config.provider || "gemini";
  const fastMode = config.fastMode !== false;
  const autoFallback = config.autoFallback !== false;
  const preferStrongerModel = options?.preferStrongerModel === true;
  const plainTextMode = options?.plainTextMode === true;
  const images = options?.images ?? [];
  const requestedModel = (config.model || getDefaultModel(provider)).trim();
  const baseUrl = (config.baseUrl || getDefaultBaseUrl(provider))
    .trim()
    .replace(/\/+$/, "");
  const apiKeys = parseApiKeys(config.apiKey);
  const apiKey = apiKeys[0] || "";

  if ((provider === "gemini" || provider === "openai") && !apiKey) {
    throw new Error(
      `Chưa nhập API Key cho ${provider === "gemini" ? "Gemini API" : "OpenAI / Compatible"}.`
    );
  }

  if (provider === "gemini") {
    const isAutoFastest =
      !requestedModel ||
      requestedModel.toLowerCase() === "auto-fastest" ||
      requestedModel.toLowerCase() === "auto";

    const healthCacheKey = `${baseUrl}|${apiKey.slice(-10)}|${preferStrongerModel ? "strong" : "fast"}`;
    const candidateQueue: string[] = [];
    const pushUnique = (m: string) => {
      const clean = normalizeGeminiModelName(m);
      if (clean && !candidateQueue.includes(clean)) {
        candidateQueue.push(clean);
      }
    };

    if (!isAutoFastest) {
      pushUnique(requestedModel);
    }

    // Prioritize last recently-healthy model first to avoid repeating slow 503/404 fallbacks
    const cachedHealthy = geminiHealthyModelCache.get(healthCacheKey);
    if (
      cachedHealthy &&
      cachedHealthy.expiresAt > Date.now() &&
      (isAutoFastest || (preferStrongerModel && autoFallback))
    ) {
      pushUnique(cachedHealthy.model);
    }

    if (isAutoFastest || autoFallback) {
      const liveModels = await fetchGeminiLiveModelsCached(baseUrl, apiKey);
      for (const m of liveModels) pushUnique(m);
      for (const m of GEMINI_FASTEST_FALLBACK_ORDER) pushUnique(m);
    }

    if (preferStrongerModel && (isAutoFastest || autoFallback) && candidateQueue.length > 1) {
      // Prioritize top non-lite healthy Flash models, then fast Flash-Lite models, then slow Flash/Pro
      const flashNonLite = candidateQueue.filter(
        (m) => m.toLowerCase().includes("flash") && !m.toLowerCase().includes("lite")
      );
      const flashNonLiteFast = flashNonLite.filter((m) => !SLOW_GEMINI_MODELS.has(m.toLowerCase()));
      const flashNonLiteSlow = flashNonLite.filter((m) => SLOW_GEMINI_MODELS.has(m.toLowerCase()));
      const flashLite = candidateQueue.filter((m) => m.toLowerCase().includes("lite"));
      const others = candidateQueue.filter(
        (m) => !flashNonLite.includes(m) && !flashLite.includes(m)
      );
      const ordered = [
        ...flashNonLiteFast.slice(0, 4),
        ...flashLite,
        ...flashNonLiteFast.slice(4),
        ...flashNonLiteSlow,
        ...others,
      ];
      candidateQueue.splice(0, candidateQueue.length, ...ordered);
    }

    // Deprioritize models currently in temporary timeout/503/404 cooldown
    if (candidateQueue.length > 1) {
      const now = Date.now();
      const ready = candidateQueue.filter((m) => (geminiModelCooldown.get(m) ?? 0) <= now);
      const cooling = candidateQueue.filter((m) => (geminiModelCooldown.get(m) ?? 0) > now);
      if (ready.length > 0) {
        candidateQueue.splice(0, candidateQueue.length, ...ready, ...cooling);
      }
    }

    const maxTries = isAutoFastest || autoFallback ? Math.min(candidateQueue.length, 12) : 1;
    // Fast fail-over on hung Gemini models (10s fastMode, caller-specified timeout for quiz/reading/codegen)
    const perAttemptTimeout =
      fastMode && !preferStrongerModel
        ? Math.min(timeoutMs, 10_000)
        : timeoutMs;
    const attemptedModels: ModelAttemptLog[] = [];
    let lastError = "Không có model Gemini nào phản hồi thành công.";

    for (let i = 0; i < maxTries; i += 1) {
      const candidate = candidateQueue[i];
      // Multi-Key rotation: try non-cooling keys on this model first; on 429 rotate immediately to next key!
      const nowTs = Date.now();
      const readyKeys = apiKeys.filter(
        (k) => (geminiKeyModelCooldown.get(`${k.slice(-8)}|${candidate}`) ?? 0) <= nowTs
      );
      const keysToTry = readyKeys.length > 0 ? readyKeys : [apiKeys[0]];
      let moveToNextModel = false;

      for (let kIdx = 0; kIdx < keysToTry.length && !moveToNextModel; kIdx += 1) {
        const activeKey = keysToTry[kIdx];
        const keyTag = apiKeys.length > 1 ? `#K${apiKeys.indexOf(activeKey) + 1}` : "";
        const startedAt = Date.now();
        try {
          const text = await callSingleGeminiModel({
            baseUrl,
            apiKey: activeKey,
            model: candidate,
            systemPrompt,
            userPrompt,
            fastMode: preferStrongerModel ? false : fastMode,
            timeoutMs: perAttemptTimeout,
            images,
            plainTextMode,
          });
          attemptedModels.push({
            model: `${candidate}${keyTag}`,
            ok: true,
            status: 200,
            durationMs: Date.now() - startedAt,
          });
          geminiHealthyModelCache.set(healthCacheKey, {
            model: candidate,
            expiresAt: Date.now() + 15 * 60_000,
          });
          geminiModelCooldown.delete(candidate);
          geminiKeyModelCooldown.delete(`${activeKey.slice(-8)}|${candidate}`);
          return { text, usedModel: candidate, attemptedModels };
        } catch (err: unknown) {
          const status =
            err && typeof err === "object" && "status" in err && typeof (err as { status?: unknown }).status === "number"
              ? (err as { status: number }).status
              : 0;
          const msg = err instanceof Error ? err.message : String(err);
          const lowerMsg = msg.toLowerCase();
          const isQuota429 =
            status === 429 ||
            lowerMsg.includes("quota") ||
            lowerMsg.includes("rate limit") ||
            lowerMsg.includes("resource exhausted");
          const isTimeout =
            status === 0 ||
            lowerMsg.includes("timed out") ||
            lowerMsg.includes("aborted") ||
            lowerMsg.includes("timeout");

          lastError = `${candidate}${keyTag}: ${msg}`;
          attemptedModels.push({
            model: `${candidate}${keyTag}`,
            ok: false,
            status,
            durationMs: Date.now() - startedAt,
            error: msg,
          });

          if (isQuota429) {
            geminiKeyModelCooldown.set(`${activeKey.slice(-8)}|${candidate}`, Date.now() + 5 * 60_000);
            if (kIdx < keysToTry.length - 1) {
              continue;
            }
            if (apiKeys.length === 1) {
              geminiModelCooldown.set(candidate, Date.now() + 5 * 60_000);
            }
            moveToNextModel = true;
          } else if (isRetryableProviderError(status, msg) || isTimeout) {
            const cooldownMs =
              status === 404 ? 20 * 60_000 : isTimeout ? 10 * 60_000 : 5 * 60_000;
            geminiModelCooldown.set(candidate, Date.now() + cooldownMs);
            moveToNextModel = true;
          }

          if (status === 401 || status === 403) {
            if (kIdx < keysToTry.length - 1) continue;
            throw new Error(msg);
          }
          if (!autoFallback && !isAutoFastest && kIdx >= keysToTry.length - 1) {
            throw new Error(msg);
          }
          if (
            !isRetryableProviderError(status, msg) &&
            !isTimeout &&
            status === 400 &&
            !lowerMsg.includes("model")
          ) {
            throw new Error(msg);
          }
        }
      }
    }

    const summary = attemptedModels
      .map((a) => `${a.model} (${a.status || "ERR"})`)
      .join(" → ");
    throw new Error(
      `Tất cả ${attemptedModels.length} model đều thất bại [${summary}]. Lỗi cuối: ${lastError}`
    );
  }

  const startedAt = Date.now();
  if (provider === "openai") {
    const model = requestedModel === "auto-fastest" ? "gpt-4o-mini" : requestedModel;
    const url = `${baseUrl}/chat/completions`;
    const userContent: unknown =
      images.length > 0
        ? [
            { type: "text", text: userPrompt },
            ...images.flatMap((img) => [
              { type: "text", text: `[Image for ${img.label}]` },
              {
                type: "image_url",
                image_url: { url: `data:${img.mimeType};base64,${img.base64}` },
              },
            ]),
          ]
        : userPrompt;
    const bodyBase = {
      model,
      temperature: 0.1,
      messages: [
        { role: "system", content: systemPrompt },
        { role: "user", content: userContent },
      ],
    };

    let res = await fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${apiKey}`,
      },
      body: JSON.stringify(
        plainTextMode
          ? bodyBase
          : { ...bodyBase, response_format: { type: "json_object" } }
      ),
      signal: AbortSignal.timeout(timeoutMs),
    });

    if (res.status === 400) {
      res = await fetch(url, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${apiKey}`,
        },
        body: JSON.stringify(bodyBase),
        signal: AbortSignal.timeout(timeoutMs),
      });
    }

    const data = (await res.json().catch(() => null)) as Record<string, unknown> | null;
    if (!res.ok) {
      const errObj = data?.error as Record<string, unknown> | undefined;
      const msg =
        (typeof errObj?.message === "string" && errObj.message) ||
        `OpenAI API HTTP ${res.status}`;
      throw new Error(msg);
    }

    const choices = Array.isArray(data?.choices) ? data.choices : [];
    const first = choices[0] as Record<string, unknown> | undefined;
    const message = first?.message as Record<string, unknown> | undefined;
    const text = typeof message?.content === "string" ? message.content.trim() : "";
    if (!text) {
      throw new Error("OpenAI API trả về nội dung rỗng.");
    }
    return {
      text,
      usedModel: model,
      attemptedModels: [{ model, ok: true, status: 200, durationMs: Date.now() - startedAt }],
    };
  }

  const model = requestedModel === "auto-fastest" ? "qwen2.5:7b" : requestedModel;
  const url = `${baseUrl}/api/chat`;
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      model,
      stream: false,
      format: "json",
      options: { temperature: 0.1 },
      messages: [
        { role: "system", content: systemPrompt },
        { role: "user", content: userPrompt },
      ],
    }),
    signal: AbortSignal.timeout(timeoutMs),
  });

  const data = (await res.json().catch(() => null)) as Record<string, unknown> | null;
  if (!res.ok) {
    const msg =
      (typeof data?.error === "string" && data.error) ||
      `Ollama HTTP ${res.status}`;
    throw new Error(msg);
  }

  const message = data?.message as Record<string, unknown> | undefined;
  const text = typeof message?.content === "string" ? message.content.trim() : "";
  if (!text) {
    throw new Error("Ollama trả về nội dung rỗng.");
  }
  return {
    text,
    usedModel: model,
    attemptedModels: [{ model, ok: true, status: 200, durationMs: Date.now() - startedAt }],
  };
}

export async function listAiModels(config: AiConfig): Promise<{
  ok: true;
  provider: AiProvider;
  models: string[];
}> {
  const provider: AiProvider = config.provider || "gemini";
  const baseUrl = (config.baseUrl || getDefaultBaseUrl(provider))
    .trim()
    .replace(/\/+$/, "");
  const apiKey = parseApiKeys(config.apiKey)[0] || "";

  if ((provider === "gemini" || provider === "openai") && !apiKey) {
    throw new Error(
      `Chưa nhập API Key cho ${provider === "gemini" ? "Gemini API" : "OpenAI / Compatible"}.`
    );
  }

  if (provider === "gemini") {
    const url = `${baseUrl}/models?key=${encodeURIComponent(apiKey)}&pageSize=100`;
    const res = await fetch(url, { signal: AbortSignal.timeout(20_000) });
    const data = (await res.json().catch(() => null)) as Record<string, unknown> | null;
    if (!res.ok) {
      const errObj = data?.error as Record<string, unknown> | undefined;
      throw new Error(
        (typeof errObj?.message === "string" && errObj.message) ||
          `Gemini Models HTTP ${res.status}`
      );
    }
    const items = Array.isArray(data?.models) ? data.models : [];
    const rawNames = items
      .filter((m): m is Record<string, unknown> => Boolean(m && typeof m === "object"))
      .filter((m) => {
        const methods = Array.isArray(m.supportedGenerationMethods)
          ? m.supportedGenerationMethods
          : [];
        return methods.length === 0 || methods.includes("generateContent");
      })
      .map((m) => (typeof m.name === "string" ? normalizeGeminiModelName(m.name) : ""));
    return { ok: true, provider, models: sortGeminiModelsFastestFirst(rawNames) };
  }

  if (provider === "openai") {
    const url = `${baseUrl}/models`;
    const res = await fetch(url, {
      headers: { Authorization: `Bearer ${apiKey}` },
      signal: AbortSignal.timeout(20_000),
    });
    const data = (await res.json().catch(() => null)) as Record<string, unknown> | null;
    if (!res.ok) {
      const errObj = data?.error as Record<string, unknown> | undefined;
      throw new Error(
        (typeof errObj?.message === "string" && errObj.message) ||
          `OpenAI Models HTTP ${res.status}`
      );
    }
    const items = Array.isArray(data?.data) ? data.data : [];
    const models = items
      .map((m) =>
        m && typeof m === "object" && typeof (m as Record<string, unknown>).id === "string"
          ? String((m as Record<string, unknown>).id)
          : ""
      )
      .filter(Boolean)
      .sort();
    return { ok: true, provider, models };
  }

  const url = `${baseUrl}/api/tags`;
  const res = await fetch(url, { signal: AbortSignal.timeout(15_000) });
  const data = (await res.json().catch(() => null)) as Record<string, unknown> | null;
  if (!res.ok) {
    throw new Error(`Ollama /api/tags HTTP ${res.status}`);
  }
  const items = Array.isArray(data?.models) ? data.models : [];
  const models = items
    .map((m) =>
      m && typeof m === "object" && typeof (m as Record<string, unknown>).name === "string"
        ? String((m as Record<string, unknown>).name)
        : ""
    )
    .filter(Boolean);
  return { ok: true, provider, models };
}

export async function testAiConnection(config: AiConfig): Promise<{
  ok: true;
  provider: AiProvider;
  model: string;
  usedModel: string;
  attemptedModels: ModelAttemptLog[];
  durationMs: number;
  sample: string;
}> {
  const startedAt = Date.now();
  const provider: AiProvider = config.provider || "gemini";
  const model = (config.model || getDefaultModel(provider)).trim();
  const res = await callProviderJson(
    config,
    'Reply ONLY with JSON: {"ok":true}',
    "Ping",
    20_000
  );
  return {
    ok: true,
    provider,
    model,
    usedModel: res.usedModel,
    attemptedModels: res.attemptedModels,
    durationMs: Date.now() - startedAt,
    sample: res.text.slice(0, 160),
  };
}

type QuestionKind = "choice" | "reorder" | "blank" | "matching" | "text";

function detectQuestionKind(q: QuizQuestionInput): QuestionKind {
  const typeUpper = (q.type || "").toUpperCase();
  if (
    typeUpper.includes("REORDER") ||
    typeUpper.includes("ORDER") ||
    (Array.isArray(q.blocks) && q.blocks.length > 0)
  ) {
    return "reorder";
  }
  if (
    typeUpper.includes("MATCH") ||
    (Array.isArray(q.leftItems) && q.leftItems.length > 0) ||
    (Array.isArray(q.pairs) && q.pairs.length > 0)
  ) {
    return "matching";
  }
  if (
    typeUpper.includes("BLANK") ||
    typeUpper.includes("FILL") ||
    (Array.isArray(q.blanks) && q.blanks.length > 0)
  ) {
    return "blank";
  }
  const hasOptions = Array.isArray(q.options) && q.options.length > 0;
  if (
    !hasOptions ||
    typeUpper.includes("ESSAY") ||
    typeUpper.includes("TEXT") ||
    typeUpper.includes("SHORT_ANSWER") ||
    typeUpper.includes("OPEN") ||
    typeUpper.includes("CODE")
  ) {
    return "text";
  }
  return "choice";
}

function extractMatchingSides(q: QuizQuestionInput): {
  leftItems: Array<{ id: string; text: string }>;
  rightItems: Array<{ id: string; text: string }>;
} {
  const leftItems: Array<{ id: string; text: string }> = [];
  const rightItems: Array<{ id: string; text: string }> = [];

  if (Array.isArray(q.leftItems) && q.leftItems.length > 0) {
    q.leftItems.forEach((it, i) => {
      leftItems.push({
        id: it._id || it.id || `L_${i}`,
        text: (it.content ?? it.text ?? "").trim(),
      });
    });
  }
  if (Array.isArray(q.rightItems) && q.rightItems.length > 0) {
    q.rightItems.forEach((it, i) => {
      rightItems.push({
        id: it._id || it.id || `R_${i}`,
        text: (it.content ?? it.text ?? "").trim(),
      });
    });
  }

  // Fallback: extract from `q.pairs` if leftItems/rightItems are not separately populated
  if (leftItems.length === 0 && Array.isArray(q.pairs) && q.pairs.length > 0) {
    q.pairs.forEach((p, i) => {
      const leftObj = p.left && typeof p.left === "object" ? p.left : null;
      const rightObj = p.right && typeof p.right === "object" ? p.right : null;
      const lId = p.leftId || leftObj?._id || leftObj?.id || p._id || p.id || `L_${i}`;
      const rId = p.rightId || rightObj?._id || rightObj?.id || `R_${i}`;
      const lText =
        typeof p.left === "string"
          ? p.left.trim()
          : (leftObj?.content ?? leftObj?.text ?? "").trim();
      const rText =
        typeof p.right === "string"
          ? p.right.trim()
          : (rightObj?.content ?? rightObj?.text ?? "").trim();
      if (lText || lId) leftItems.push({ id: lId, text: lText });
      if (rText || rId) rightItems.push({ id: rId, text: rText });
    });
  }

  return { leftItems, rightItems };
}

function normalizeTextForMatch(input: string): string {
  return input
    .replace(/<\/?(p|div|span|br|strong|em|b|i|u|ul|ol|li|h[1-6]|sup|sub|small|mark|font)\b[^>]*>/gi, " ")
    .replace(/&nbsp;/gi, " ")
    .replace(/&amp;/gi, "&")
    .replace(/&lt;/gi, "<")
    .replace(/&gt;/gi, ">")
    .replace(/&quot;/gi, '"')
    .replace(/&#39;/gi, "'")
    .replace(/\s+/g, " ")
    .trim()
    .toLowerCase();
}

function extractShortToken(raw: unknown): string {
  if (typeof raw === "number" && Number.isFinite(raw)) return String(raw);
  if (typeof raw === "string") return raw.trim();
  if (raw && typeof raw === "object") {
    const o = raw as Record<string, unknown>;
    for (const k of ["id", "_id", "optionId", "blockId", "value", "text", "content", "label"]) {
      const v = o[k];
      if (typeof v === "string" && v.trim()) return v.trim();
      if (typeof v === "number" && Number.isFinite(v)) return String(v);
    }
  }
  return "";
}

function stripTokenDecor(token: string): string {
  return token
    .trim()
    .replace(/^(option|opt|choice|block|blk|item|left|right|answer|ans|#|b)\s*[:._-]?\s*/i, "")
    .replace(/^[([]\s*([a-z0-9]+)\s*[)\]]\.?$/i, "$1")
    .replace(/^([a-z0-9]+)\s*[.):-]$/i, "$1")
    .trim();
}

function registerQuestionMapKeys(
  map: Map<string, Record<string, unknown>>,
  rawKey: string,
  obj: Record<string, unknown>
): void {
  const clean = rawKey.trim();
  if (!clean) return;
  map.set(clean, obj);
  map.set(clean.toUpperCase(), obj);
  const numMatch = clean.match(/^(?:q|question|cau|câu|#)?\s*[_:-]?\s*(\d+)$/i);
  if (numMatch?.[1]) {
    map.set(`Q${numMatch[1]}`, obj);
  }
}

function parseAnswerEntriesToMap(
  parsed: unknown,
  subset: Array<{ shortKey: string; questionId: string }>
): Map<string, Record<string, unknown>> {
  const aiMap = new Map<string, Record<string, unknown>>();

  const addEntry = (entry: unknown, arrIdx: number, totalLen: number) => {
    if (!entry || typeof entry !== "object" || Array.isArray(entry)) return;
    const obj = entry as Record<string, unknown>;
    const rawKey =
      typeof obj.q === "string"
        ? obj.q
        : typeof obj.q === "number"
          ? `Q${obj.q}`
          : typeof obj.questionId === "string"
            ? obj.questionId
            : typeof obj.id === "string"
              ? obj.id
              : typeof obj.question === "string" && /^q?\d+$/i.test(obj.question.trim())
                ? obj.question
                : typeof obj.index === "number"
                  ? `Q${obj.index}`
                  : "";
    if (rawKey.trim()) {
      registerQuestionMapKeys(aiMap, rawKey, obj);
    } else if (totalLen === subset.length && subset[arrIdx]) {
      aiMap.set(subset[arrIdx].shortKey, obj);
    }
  };

  if (Array.isArray(parsed)) {
    parsed.forEach((entry, idx) => addEntry(entry, idx, parsed.length));
    return aiMap;
  }

  if (parsed && typeof parsed === "object") {
    const root = parsed as Record<string, unknown>;
    if (Array.isArray(root.answers)) {
      const answersArr = root.answers;
      answersArr.forEach((entry, idx) => addEntry(entry, idx, answersArr.length));
      return aiMap;
    }
    // Support keyed-object format: {"answers": {"Q1": ...}} or {"Q1": ..., "Q2": ...}
    const mapSource =
      root.answers && typeof root.answers === "object" && !Array.isArray(root.answers)
        ? (root.answers as Record<string, unknown>)
        : root;

    // Single-question direct object fallback (e.g. {"choice": ["2"]})
    if (
      subset.length === 1 &&
      (mapSource.choice !== undefined ||
        mapSource.order !== undefined ||
        mapSource.blanks !== undefined ||
        mapSource.pairs !== undefined ||
        mapSource.text !== undefined ||
        mapSource.textAnswer !== undefined ||
        mapSource.selectedOptionIds !== undefined ||
        mapSource.orderedBlockIds !== undefined ||
        mapSource.blankAnswers !== undefined ||
        mapSource.matchedPairs !== undefined ||
        mapSource.answer !== undefined)
    ) {
      aiMap.set(subset[0].shortKey, mapSource);
      return aiMap;
    }

    for (const [k, v] of Object.entries(mapSource)) {
      if (v && typeof v === "object" && !Array.isArray(v)) {
        registerQuestionMapKeys(aiMap, k, v as Record<string, unknown>);
      } else if (
        typeof v === "string" ||
        typeof v === "number" ||
        Array.isArray(v)
      ) {
        registerQuestionMapKeys(aiMap, k, { answer: v, choice: Array.isArray(v) ? v : [v] });
      }
    }
  }

  return aiMap;
}

export async function solveQuizWithAi(
  config: AiConfig,
  quiz: QuizInput,
  context?: {
    courseName?: string;
    lessonName?: string;
    highAccuracy?: boolean;
    readingContext?: string;
  }
): Promise<SolveQuizResult> {
  const startedAt = Date.now();
  const provider: AiProvider = config.provider || "gemini";
  const fastMode = config.fastMode !== false;
  const requestedModel = (config.model || getDefaultModel(provider)).trim();
  const questions = Array.isArray(quiz.questions) ? quiz.questions : [];

  if (questions.length === 0) {
    throw new Error("Quiz không có câu hỏi nào để giải.");
  }

  const questionTypeSummary: Record<string, number> = {};

  interface NormalizedQuizItem {
    shortKey: string;
    questionId: string;
    type: string;
    kind: QuestionKind;
    rawKeys: string[];
    content: string;
    imageUrls: string[];
    options: Array<{ shortId: string; id: string; text: string }>;
    blocks: Array<{ shortId: string; id: string; text: string }>;
    blanks: Array<{ id: string; index: number; label: string }>;
    leftItems: Array<{ shortId: string; id: string; text: string }>;
    rightItems: Array<{ shortId: string; id: string; text: string }>;
  }

  const normalizedQuestions: NormalizedQuizItem[] = questions.map((q, idx) => {
    const questionId = q._id || q.id || `q_${idx}`;
    const shortKey = `Q${idx + 1}`;
    const rawType = (q.type || "SINGLE_CHOICE").toUpperCase();
    questionTypeSummary[rawType] = (questionTypeSummary[rawType] || 0) + 1;
    const kind = detectQuestionKind(q);

    const options = (q.options || []).map((opt, oIdx) => ({
      shortId: String(oIdx + 1),
      id: opt._id || opt.id || `opt_${oIdx}`,
      text: (opt.content ?? opt.text ?? "").trim(),
    }));
    const blocks = (q.blocks || []).map((blk, bIdx) => ({
      shortId: String(bIdx + 1),
      id: blk._id || blk.id || `blk_${bIdx}`,
      text: (blk.content ?? blk.text ?? "").trim(),
    }));
    const blanks = (q.blanks || []).map((bl, blIdx) => ({
      id: bl._id || bl.id || `blank_${blIdx}`,
      index: bl.index ?? blIdx,
      label: bl.label || bl.placeholder || `Blank ${blIdx + 1}`,
    }));
    const extractedSides = extractMatchingSides(q);
    const leftItems = extractedSides.leftItems.map((it, i) => ({
      shortId: `L${i + 1}`,
      ...it,
    }));
    const rightItems = extractedSides.rightItems.map((it, i) => ({
      shortId: `R${i + 1}`,
      ...it,
    }));

    const content = (q.content ?? q.question ?? "").trim();
    const imageUrls = [
      ...extractImageUrlsFromText(content),
      ...options.flatMap((o) => extractImageUrlsFromText(o.text)),
    ];

    return {
      shortKey,
      questionId,
      type: rawType,
      kind,
      rawKeys: Object.keys(q as Record<string, unknown>),
      content,
      imageUrls: [...new Set(imageUrls)],
      options,
      blocks,
      blanks,
      leftItems,
      rightItems,
    };
  });

  // Automatically enable high-accuracy non-lite Flash mode for high-stakes graded quizzes
  // (e.g., passThreshold >= 90%, maxAttempts <= 3, or questions with images) to avoid 1-hour lockouts!
  const hasAnyImages = normalizedQuestions.some((q) => q.imageUrls.length > 0);
  const isHighStakesQuiz =
    context?.highAccuracy === true ||
    hasAnyImages ||
    (typeof quiz.passThreshold === "number" && quiz.passThreshold >= 90) ||
    (typeof quiz.maxAttempts === "number" && quiz.maxAttempts > 0 && quiz.maxAttempts <= 3);

  const imageMap = new Map<string, InlineImageAttachment[]>();
  if (hasAnyImages) {
    const reqs = normalizedQuestions.flatMap((q) =>
      q.imageUrls.map((url, idx) => ({
        qKey: q.shortKey,
        label: q.imageUrls.length > 1 ? `${q.shortKey} (img ${idx + 1})` : q.shortKey,
        url,
      }))
    );
    const fetched = await fetchInlineImages(reqs.map((r) => ({ label: r.label, url: r.url })));
    for (const img of fetched) {
      const qKey = img.label.split(" ")[0];
      const list = imageMap.get(qKey) ?? [];
      list.push(img);
      imageMap.set(qKey, list);
    }
  }

  const runBatchSolve = async (
    subset: NormalizedQuizItem[],
    overrideConfig: AiConfig,
    opts?: { preferStrongerModel?: boolean }
  ): Promise<{
    aiMap: Map<string, Record<string, unknown>>;
    usedModel: string;
    attemptedModels: ModelAttemptLog[];
    rawText: string;
  }> => {
    const useFast = overrideConfig.fastMode !== false && !opts?.preferStrongerModel;
    const subsetImages = subset.flatMap((q) => imageMap.get(q.shortKey) ?? []);

    const promptQuestions = subset.map((q) => {
      const out: Record<string, unknown> = {
        q: q.shortKey,
        type: q.kind === "text" ? "TEXT" : q.type,
        content: q.content,
      };
      if (q.options.length > 0) {
        out.options = q.options.map((o) => ({ id: o.shortId, text: o.text }));
      }
      if (q.blocks.length > 0) {
        out.blocks = q.blocks.map((b) => ({ id: b.shortId, text: b.text }));
      }
      if (q.blanks.length > 0) {
        out.blanks = q.blanks.map((b) => ({ index: b.index, label: b.label }));
      }
      if (q.leftItems.length > 0) {
        out.leftItems = q.leftItems.map((l) => ({ id: l.shortId, text: l.text }));
      }
      if (q.rightItems.length > 0) {
        out.rightItems = q.rightItems.map((r) => ({ id: r.shortId, text: r.text }));
      }
      return out;
    });

    const trimmedReading = context?.readingContext?.trim()
      ? context.readingContext.trim().slice(0, 6_000)
      : undefined;

    const systemPrompt = useFast
      ? [
          "Solve EVERY quiz question accurately (Japanese/English/IT/algorithms/general). Verify numerical/step-counting carefully. Return ONLY compact JSON:",
          '{"answers":[{"q":"Q1","choice":["2"]},{"q":"Q2","order":["3","1","2"]},{"q":"Q3","blanks":["ans"]},{"q":"Q4","pairs":[["L1","R2"]]},{"q":"Q5","text":"short answer"}]}',
          "Rules:",
          "- Use the EXACT short keys (`q`: Q1, Q2...; option/block `id`: \"1\", \"2\"...; matching `L1`/`R1`...).",
          "- choice questions (SINGLE_CHOICE/TRUE_FALSE): `choice` has EXACTLY 1 option id; MULTIPLE_CHOICE: 1+ ids.",
          "- REORDER (has `blocks`): `order` MUST contain ALL block ids in exact grammatical order completing `content`.",
          "- BLANK/FILL: `blanks` array of answer strings in blank order.",
          "- MATCHING: `pairs` array of [leftId, rightId] for every leftItem.",
          "- TEXT/ESSAY (no options/blocks): `text` with concise accurate answer.",
          "- If `readingContext` is provided, ALWAYS reference it for exact arrays, code variables, formulas, and definitions mentioned in the questions.",
          "- If images are attached for a question (`[Image for Q3]`), inspect the image carefully before answering.",
          `You MUST include ALL ${subset.length} questions in answers (${subset.map((x) => x.shortKey).join(", ")}). Do not skip any question.`,
        ].join("\n")
      : [
          "You are a 100%-accuracy academic quiz solver specializing in Computer Science (Data Structures & Algorithms: carefully trace loop indices, prefix sums, two pointers, sliding window, binary search mid = floor((left+right)/2), recursion trees, and exact array indices step by step!), Japanese (JLPT/Marugoto, including attached images), English, and general subjects.",
          "Return ONLY a single valid JSON object:",
          '{"answers":[{"q":"Q1","choice":["2"],"reason":"1-sentence Vietnamese explanation"},{"q":"Q2","order":["3","1","2"],"reason":"..."},{"q":"Q3","blanks":["ans"],"reason":"..."},{"q":"Q4","pairs":[["L1","R2"]],"reason":"..."},{"q":"Q5","text":"answer","reason":"..."}]}',
          "Use EXACT short keys (`q`: Q1, Q2...; option/block `id`: \"1\", \"2\"...; matching `L1`/`R1`...).",
          "CRITICAL: If `readingContext` is provided, inspect it closely for exact array definitions (e.g., 0-indexed vs 1-indexed prefix arrays), code snippets, and formulas referenced by the questions.",
          "Double-check every algorithm trace and attached image (`[Image for Q#]`) before selecting the option.",
          `CRITICAL: You MUST answer ALL ${subset.length} questions (${subset.map((x) => x.shortKey).join(", ")}). Never leave any question unanswered.`,
        ].join("\n");

    const userPrompt = useFast
      ? JSON.stringify({
          title: quiz.title,
          ...(trimmedReading ? { readingContext: trimmedReading } : {}),
          questions: promptQuestions,
        })
      : JSON.stringify(
          {
            courseName: context?.courseName,
            lessonName: context?.lessonName,
            quizTitle: quiz.title,
            ...(trimmedReading ? { readingContext: trimmedReading } : {}),
            questions: promptQuestions,
          },
          null,
          2
        );

    const callRes = await callProviderJson(
      overrideConfig,
      systemPrompt,
      userPrompt,
      useFast ? 10_000 : 14_000,
      { preferStrongerModel: opts?.preferStrongerModel, images: subsetImages }
    );
    const jsonCandidate = extractJsonText(callRes.text);

    let parsed: unknown;
    try {
      parsed = JSON.parse(jsonCandidate);
    } catch (err) {
      throw new Error(
        `AI (${callRes.usedModel}) không trả về JSON hợp lệ: ${err instanceof Error ? err.message : String(err)}`
      );
    }

    const aiMap = parseAnswerEntriesToMap(parsed, subset);

    return {
      aiMap,
      usedModel: callRes.usedModel,
      attemptedModels: callRes.attemptedModels,
      rawText: callRes.text,
    };
  };

  const resolveItemAnswer = (
    q: NormalizedQuizItem,
    entry: Record<string, unknown> | undefined
  ): { payload: QuizAnswerPayload; missing: boolean; reason?: string } => {
    const reason =
      entry && typeof entry.reason === "string" && entry.reason.trim()
        ? entry.reason.trim()
        : undefined;

    if (q.kind === "reorder") {
      const blocks = q.blocks;
      const byShort = new Map(blocks.map((b) => [b.shortId.toUpperCase(), b.id]));
      const byLetter = new Map(
        blocks.map((b, idx) => [String.fromCharCode(65 + idx), b.id])
      );
      const byReal = new Map(blocks.map((b) => [b.id, b.id]));

      let rawList: unknown[] =
        (Array.isArray(entry?.order) ? entry.order : null) ??
        (Array.isArray(entry?.orderedBlockIds) ? entry.orderedBlockIds : null) ??
        (Array.isArray(entry?.orderedBlocks) ? entry.orderedBlocks : null) ??
        (Array.isArray(entry?.blocks) ? entry.blocks : null) ??
        (Array.isArray(entry?.sequence) ? entry.sequence : null) ??
        (Array.isArray(entry?.choice) ? entry.choice : null) ??
        (Array.isArray(entry?.selectedOptionIds) ? entry.selectedOptionIds : null) ??
        (Array.isArray(entry?.answer) ? entry.answer : null) ??
        (Array.isArray(entry?.answers) ? entry.answers : null) ??
        [];

      if (rawList.length === 0) {
        const strCandidate =
          typeof entry?.order === "string"
            ? entry.order
            : typeof entry?.answer === "string"
              ? entry.answer
              : typeof entry?.text === "string"
                ? entry.text
                : "";
        if (strCandidate.trim()) {
          rawList = strCandidate
            .split(/[,;>\-|/→]+/)
            .map((s) => s.trim())
            .filter(Boolean);
        }
      }

      const ordered: string[] = [];
      const used = new Set<string>();

      for (const rawItem of rawList) {
        const clean = extractShortToken(rawItem);
        if (!clean) continue;
        const stripped = stripTokenDecor(clean);
        const normClean = normalizeTextForMatch(clean);
        const resolvedId =
          byShort.get(clean.toUpperCase()) ??
          byShort.get(stripped.toUpperCase()) ??
          byLetter.get(stripped.toUpperCase()) ??
          byReal.get(clean) ??
          blocks.find(
            (b) => !used.has(b.id) && normalizeTextForMatch(b.text) === normClean
          )?.id;
        if (resolvedId && !used.has(resolvedId)) {
          ordered.push(resolvedId);
          used.add(resolvedId);
        }
      }

      // If AI placed N-1 blocks validly, deterministically append the single remaining unused block
      if (blocks.length > 1 && ordered.length === blocks.length - 1) {
        const lastRemaining = blocks.find((b) => !used.has(b.id));
        if (lastRemaining) {
          ordered.push(lastRemaining.id);
          used.add(lastRemaining.id);
        }
      }

      const missing = blocks.length === 0 || ordered.length !== blocks.length;
      return {
        payload: {
          questionId: q.questionId,
          selectedOptionIds: [],
          orderedBlockIds: ordered,
          blankAnswers: [],
          matchedPairs: [],
        },
        missing,
        reason,
      };
    }

    if (q.kind === "blank") {
      const rawBlanks =
        (Array.isArray(entry?.blanks) ? entry.blanks : null) ??
        (Array.isArray(entry?.blankAnswers) ? entry.blankAnswers : null) ??
        (Array.isArray(entry?.values) ? entry.values : null) ??
        (Array.isArray(entry?.answers) ? entry.answers : null) ??
        (Array.isArray(entry?.answer) ? entry.answer : null) ??
        (typeof entry?.answer === "string" && entry.answer.trim()
          ? [entry.answer.trim()]
          : typeof entry?.textAnswer === "string" && entry.textAnswer.trim()
            ? [entry.textAnswer.trim()]
            : typeof entry?.text === "string" && entry.text.trim()
              ? [entry.text.trim()]
              : []);
      const blanks = rawBlanks
        .map((val, idx) => {
          if (typeof val === "string") return val.trim();
          if (typeof val === "number") return String(val);
          if (val && typeof val === "object") {
            const o = val as Record<string, unknown>;
            const txt =
              typeof o.value === "string"
                ? o.value
                : typeof o.answer === "string"
                  ? o.answer
                  : typeof o.text === "string"
                    ? o.text
                    : "";
            return {
              blankId: typeof o.blankId === "string" ? o.blankId : q.blanks[idx]?.id,
              index: typeof o.index === "number" ? o.index : idx,
              value: txt.trim(),
            };
          }
          return "";
        })
        .filter((x) => (typeof x === "string" ? x.length > 0 : x.value.length > 0));

      return {
        payload: {
          questionId: q.questionId,
          selectedOptionIds: [],
          orderedBlockIds: [],
          blankAnswers: blanks,
          matchedPairs: [],
        },
        missing: blanks.length === 0,
        reason,
      };
    }

    if (q.kind === "matching") {
      const leftByShort = new Map(q.leftItems.map((l) => [l.shortId.toUpperCase(), l.id]));
      const leftByNum = new Map(q.leftItems.map((l, i) => [String(i + 1), l.id]));
      const leftByReal = new Map(q.leftItems.map((l) => [l.id, l.id]));
      const rightByShort = new Map(q.rightItems.map((r) => [r.shortId.toUpperCase(), r.id]));
      const rightByNum = new Map(q.rightItems.map((r, i) => [String(i + 1), r.id]));
      const rightByReal = new Map(q.rightItems.map((r) => [r.id, r.id]));

      let rawPairs: unknown[] =
        (Array.isArray(entry?.pairs) ? entry.pairs : null) ??
        (Array.isArray(entry?.matchedPairs) ? entry.matchedPairs : null) ??
        (Array.isArray(entry?.matches) ? entry.matches : null) ??
        (Array.isArray(entry?.answers) ? entry.answers : null) ??
        [];

      // Support object map format: {"pairs": {"L1": "R2", "L2": "R1"}}
      if (rawPairs.length === 0) {
        const pairObj =
          (entry?.pairs && typeof entry.pairs === "object" && !Array.isArray(entry.pairs)
            ? (entry.pairs as Record<string, unknown>)
            : null) ??
          (entry?.matches && typeof entry.matches === "object" && !Array.isArray(entry.matches)
            ? (entry.matches as Record<string, unknown>)
            : null);
        if (pairObj) {
          rawPairs = Object.entries(pairObj).map(([k, v]) => [k, v]);
        }
      }

      const pairs: Array<{ leftId: string; rightId: string }> = [];
      const usedLeft = new Set<string>();
      const usedRight = new Set<string>();

      for (const p of rawPairs) {
        let rawL = "";
        let rawR = "";
        if (Array.isArray(p) && p.length >= 2) {
          rawL = extractShortToken(p[0]);
          rawR = extractShortToken(p[1]);
        } else if (p && typeof p === "object") {
          const po = p as Record<string, unknown>;
          rawL = extractShortToken(po.leftId ?? po.left ?? po.from);
          rawR = extractShortToken(po.rightId ?? po.right ?? po.to);
        }
        const stripL = stripTokenDecor(rawL);
        const stripR = stripTokenDecor(rawR);
        const leftId =
          leftByShort.get(rawL.toUpperCase()) ??
          leftByNum.get(stripL) ??
          leftByReal.get(rawL) ??
          q.leftItems.find(
            (l) => normalizeTextForMatch(l.text) === normalizeTextForMatch(rawL)
          )?.id ??
          "";
        const rightId =
          rightByShort.get(rawR.toUpperCase()) ??
          rightByNum.get(stripR) ??
          rightByReal.get(rawR) ??
          q.rightItems.find(
            (r) => normalizeTextForMatch(r.text) === normalizeTextForMatch(rawR)
          )?.id ??
          "";
        if (leftId && rightId && !usedLeft.has(leftId)) {
          pairs.push({ leftId, rightId });
          usedLeft.add(leftId);
          usedRight.add(rightId);
        }
      }

      // Deterministic last-pair completion if N-1 of N pairs are validly matched
      if (
        q.leftItems.length > 1 &&
        q.leftItems.length === q.rightItems.length &&
        pairs.length === q.leftItems.length - 1
      ) {
        const remLeft = q.leftItems.find((l) => !usedLeft.has(l.id));
        const remRight = q.rightItems.find((r) => !usedRight.has(r.id));
        if (remLeft && remRight) {
          pairs.push({ leftId: remLeft.id, rightId: remRight.id });
        }
      }

      const missing =
        pairs.length === 0 || (q.leftItems.length > 0 && pairs.length < q.leftItems.length);
      return {
        payload: {
          questionId: q.questionId,
          selectedOptionIds: [],
          orderedBlockIds: [],
          blankAnswers: [],
          matchedPairs: pairs,
        },
        missing,
        reason,
      };
    }

    if (q.kind === "text") {
      const txtCandidate =
        entry?.text ??
        entry?.textAnswer ??
        entry?.answer ??
        entry?.value ??
        entry?.content ??
        entry?.response;
      const txt =
        typeof txtCandidate === "string"
          ? txtCandidate.trim()
          : typeof txtCandidate === "number"
            ? String(txtCandidate)
            : "";
      return {
        payload: {
          questionId: q.questionId,
          selectedOptionIds: [],
          textAnswer: txt,
          orderedBlockIds: [],
          blankAnswers: [],
          matchedPairs: [],
        },
        missing: txt.length === 0,
        reason,
      };
    }

    // Default: SINGLE_CHOICE / MULTIPLE_CHOICE / TRUE_FALSE
    const options = q.options;
    const byShort = new Map(options.map((o) => [o.shortId.toUpperCase(), o.id]));
    const byLetter = new Map(
      options.map((o, idx) => [String.fromCharCode(65 + idx), o.id])
    );
    const byReal = new Map(options.map((o) => [o.id, o.id]));

    const rawCandidates: string[] = [];
    const pushRaw = (v: unknown) => {
      const tok = extractShortToken(v);
      if (tok) rawCandidates.push(tok);
    };
    const arrSource =
      (Array.isArray(entry?.choice) ? entry.choice : null) ??
      (Array.isArray(entry?.choices) ? entry.choices : null) ??
      (Array.isArray(entry?.selectedOptionIds) ? entry.selectedOptionIds : null) ??
      (Array.isArray(entry?.optionIds) ? entry.optionIds : null) ??
      (Array.isArray(entry?.options) ? entry.options : null) ??
      (Array.isArray(entry?.selected) ? entry.selected : null) ??
      (Array.isArray(entry?.answers) ? entry.answers : null) ??
      (Array.isArray(entry?.answer) ? entry.answer : null);
    if (arrSource) {
      arrSource.forEach(pushRaw);
    } else {
      pushRaw(entry?.choice);
      pushRaw(entry?.selectedOptionId);
      pushRaw(entry?.optionId);
      pushRaw(entry?.selected);
      pushRaw(entry?.answer);
    }

    let chosen: string[] = [];
    const seen = new Set<string>();
    for (const candidate of rawCandidates) {
      const upper = candidate.toUpperCase();
      const stripped = stripTokenDecor(candidate).toUpperCase();
      const normCand = normalizeTextForMatch(candidate);
      const resolved =
        byShort.get(upper) ??
        byShort.get(stripped) ??
        byLetter.get(upper) ??
        byLetter.get(stripped) ??
        byReal.get(candidate) ??
        options.find((o) => normalizeTextForMatch(o.text) === normCand)?.id;
      if (resolved && !seen.has(resolved)) {
        chosen.push(resolved);
        seen.add(resolved);
      }
    }

    if (!q.type.includes("MULTI") && chosen.length > 1) {
      chosen = [chosen[0]];
    }

    return {
      payload: {
        questionId: q.questionId,
        selectedOptionIds: chosen,
        orderedBlockIds: [],
        blankAnswers: [],
        matchedPairs: [],
      },
      missing: chosen.length === 0,
      reason,
    };
  };

  // Pass 1: Solve all questions with compact typo-proof short IDs (Q1..Qn, 1..4)
  // Automatically escalate to accurate non-lite Flash on high-stakes graded quizzes (100% threshold / <=3 attempts / images)
  const pass1 = await runBatchSolve(
    normalizedQuestions,
    isHighStakesQuiz ? { ...config, fastMode: false } : config,
    { preferStrongerModel: isHighStakesQuiz }
  );
  const allAttempts: ModelAttemptLog[] = [...pass1.attemptedModels];
  let finalUsedModel = pass1.usedModel;
  let finalRawText = pass1.rawText;

  const resolvedMap = new Map<
    string,
    { payload: QuizAnswerPayload; missing: boolean; reason?: string }
  >();
  for (const q of normalizedQuestions) {
    const entry =
      pass1.aiMap.get(q.shortKey) ??
      pass1.aiMap.get(q.questionId) ??
      pass1.aiMap.get(q.questionId.toUpperCase());
    resolvedMap.set(q.questionId, resolveItemAnswer(q, entry));
  }

  // Pass 2 (Auto-Recovery with Stronger Model Escalation):
  // If AI missed any question(s), immediately retry ONLY those missing questions with full thinking + stronger non-lite model!
  let missingItems = normalizedQuestions.filter(
    (q) => resolvedMap.get(q.questionId)?.missing
  );
  if (missingItems.length > 0 && missingItems.length <= normalizedQuestions.length) {
    try {
      const pass2 = await runBatchSolve(
        missingItems,
        {
          ...config,
          fastMode: false,
        },
        { preferStrongerModel: pass1.usedModel.toLowerCase().includes("lite") }
      );
      allAttempts.push(...pass2.attemptedModels);
      finalUsedModel = pass2.usedModel;
      finalRawText = `${finalRawText}\n---RETRY-PASS2---\n${pass2.rawText}`;

      for (const q of missingItems) {
        const entry =
          pass2.aiMap.get(q.shortKey) ??
          pass2.aiMap.get(q.questionId) ??
          pass2.aiMap.get(q.questionId.toUpperCase());
        const retried = resolveItemAnswer(q, entry);
        if (!retried.missing) {
          resolvedMap.set(q.questionId, retried);
        }
      }
    } catch {
      // Keep pass1 results if pass2 fails
    }
  }

  // Pass 3 (Single-Question Laser Recovery):
  // If 1-2 questions are STILL missing after Pass 2, solve each one individually in isolation
  missingItems = normalizedQuestions.filter(
    (q) => resolvedMap.get(q.questionId)?.missing
  );
  if (missingItems.length > 0 && missingItems.length <= 2) {
    for (const singleQ of missingItems) {
      try {
        const pass3 = await runBatchSolve(
          [singleQ],
          {
            ...config,
            fastMode: false,
          },
          { preferStrongerModel: true }
        );
        allAttempts.push(...pass3.attemptedModels);
        finalUsedModel = pass3.usedModel;
        finalRawText = `${finalRawText}\n---RETRY-PASS3-${singleQ.shortKey}---\n${pass3.rawText}`;

        const entry =
          pass3.aiMap.get(singleQ.shortKey) ??
          pass3.aiMap.get(singleQ.questionId) ??
          pass3.aiMap.get(singleQ.questionId.toUpperCase());
        const retried = resolveItemAnswer(singleQ, entry);
        if (!retried.missing) {
          resolvedMap.set(singleQ.questionId, retried);
        }
      } catch {
        // Leave as missing
      }
    }
  }

  const finalAnswers: QuizAnswerPayload[] = [];
  const reasons: Record<string, string> = {};
  const missingQuestionIds: string[] = [];
  const missingDetails: MissingQuestionDetail[] = [];

  for (const q of normalizedQuestions) {
    const resItem = resolvedMap.get(q.questionId)!;
    finalAnswers.push(resItem.payload);
    if (resItem.reason) reasons[q.questionId] = resItem.reason;
    if (resItem.missing) {
      missingQuestionIds.push(q.questionId);
      missingDetails.push({
        shortKey: q.shortKey,
        questionId: q.questionId,
        type: q.type,
        kind: q.kind,
        keys: q.rawKeys,
      });
    }
  }

  return {
    answers: finalAnswers,
    reasons,
    solvedCount: normalizedQuestions.length - missingQuestionIds.length,
    totalQuestions: normalizedQuestions.length,
    missingQuestionIds,
    ...(missingDetails.length > 0 ? { missingDetails } : {}),
    questionTypeSummary,
    provider,
    model: requestedModel,
    usedModel: finalUsedModel,
    attemptedModels: allAttempts,
    fastMode,
    durationMs: Date.now() - startedAt,
    rawText: finalRawText,
  };
}

function stripHtmlToPlainText(html: string): string {
  return html
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<br\s*\/?>/gi, "\n")
    .replace(/<\/(p|div|h1|h2|h3|h4|h5|h6|li|tr)>/gi, "\n")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/gi, " ")
    .replace(/&amp;/gi, "&")
    .replace(/&lt;/gi, "<")
    .replace(/&gt;/gi, ">")
    .replace(/&quot;/gi, '"')
    .replace(/&#39;/gi, "'")
    .replace(/[ \t]+/g, " ")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

export async function extractReadingPlainText(reading: unknown): Promise<string> {
  if (!reading || typeof reading !== "object") return "";
  const r = reading as Record<string, unknown>;
  const htmlUrl = typeof r.htmlUrl === "string" ? r.htmlUrl.trim() : "";
  const inlineContent = typeof r.content === "string" ? r.content : "";

  let rawHtml = inlineContent;
  if (htmlUrl && /^https?:\/\//i.test(htmlUrl)) {
    try {
      const res = await fetch(htmlUrl, { signal: AbortSignal.timeout(12_000) });
      if (res.ok) {
        const fetched = await res.text();
        if (fetched && fetched.trim().length > rawHtml.trim().length) {
          rawHtml = fetched;
        }
      }
    } catch {
      // Fallback to inline content
    }
  }

  const plain = stripHtmlToPlainText(rawHtml);
  return plain.length > 14_000 ? `${plain.slice(0, 14_000)}\n...(truncated)` : plain;
}

export async function solveReadingQuestionsWithAi(
  config: AiConfig,
  params: {
    courseName?: string;
    lessonName?: string;
    reading: unknown;
    questions: QuizQuestionInput[];
    aiGrading?: boolean;
  }
): Promise<SolveQuizResult> {
  const startedAt = Date.now();
  const provider: AiProvider = config.provider || "gemini";
  const fastMode = config.fastMode !== false;
  const requestedModel = (config.model || getDefaultModel(provider)).trim();
  const questions = Array.isArray(params.questions) ? params.questions : [];

  if (questions.length === 0) {
    return {
      answers: [],
      reasons: {},
      solvedCount: 0,
      totalQuestions: 0,
      missingQuestionIds: [],
      questionTypeSummary: {},
      provider,
      model: requestedModel,
      usedModel: requestedModel,
      attemptedModels: [],
      fastMode,
      durationMs: 0,
      rawText: "",
    };
  }

  // Detect whether these reading questions are open-ended text answers (no options, or 1 reference answer with aiGrading=true)
  const hasAnyMultiOptions = questions.some(
    (q) => Array.isArray(q.options) && q.options.length >= 2
  );
  const hasAnyBlocks = questions.some(
    (q) => Array.isArray(q.blocks) && q.blocks.length > 0
  );

  // If all questions are genuine multiple-choice / reorder, delegate to solveQuizWithAi
  if ((hasAnyMultiOptions || hasAnyBlocks) && !params.aiGrading) {
    return solveQuizWithAi(
      config,
      { title: `Reading · ${params.lessonName ?? ""}`, questions },
      { courseName: params.courseName, lessonName: params.lessonName }
    );
  }

  const readingText = await extractReadingPlainText(params.reading);
  const questionTypeSummary: Record<string, number> = { READING_TEXT: questions.length };

  const normalized = questions.map((q, idx) => {
    const questionId = q._id || q.id || `rq_${idx}`;
    const shortKey = `Q${idx + 1}`;
    const options = Array.isArray(q.options)
      ? q.options.map((o, oIdx) => ({
          shortId: String(oIdx + 1),
          id: o._id || o.id || `ropt_${oIdx}`,
          text: (o.content ?? o.text ?? "").trim(),
        }))
      : [];
    const isChoice = options.length >= 2;
    return {
      shortKey,
      questionId,
      content: (q.content ?? q.question ?? "").trim(),
      isChoice,
      options: isChoice ? options : undefined,
      // Note: Rikkei LMS sometimes attaches a 1-item sample option on completed questions; ignore for open-ended
    };
  });

  const runReadingBatch = async (
    subset: typeof normalized,
    overrideConfig: AiConfig,
    preferStrongerModel = false
  ) => {
    const systemPrompt = [
      "You are an expert student answering reading comprehension questions graded strictly by an AI grader.",
      "Read the provided reading passage carefully and answer EVERY question thoroughly, accurately, and concisely in Vietnamese (using exact numbers, examples, formulas, code, or section references from the passage).",
      "Return ONLY a single valid JSON object matching this exact schema:",
      '{"answers":[{"q":"Q1","textAnswer":"<clear, complete answer directly addressing every sub-question>","choice":[]}]}',
      "Rules:",
      "1. Use EXACT short keys (`q`: Q1, Q2...; option `id`: \"1\", \"2\"...).",
      "2. For open-ended questions (no options array), write a comprehensive, well-structured textAnswer (3-6 sentences or bullet points) that directly answers every part of the prompt using facts from the reading passage.",
      "3. If a question has options (>=2 items), set `choice` to the exact correct option short id(s) AND leave textAnswer empty.",
      `4. CRITICAL: Include ALL ${subset.length} questions (${subset.map((x) => x.shortKey).join(", ")}).`,
    ].join("\n");

    const userPrompt = JSON.stringify({
      courseName: params.courseName,
      lessonName: params.lessonName,
      readingPassage:
        readingText ||
        "(No passage text available; answer accurately from Computer Science / subject knowledge)",
      questions: subset.map((q) => ({
        q: q.shortKey,
        question: q.content,
        ...(q.options
          ? { options: q.options.map((o) => ({ id: o.shortId, text: o.text })) }
          : {}),
      })),
    });

    const callRes = await callProviderJson(
      overrideConfig,
      systemPrompt,
      userPrompt,
      45_000,
      { preferStrongerModel }
    );
    const jsonCandidate = extractJsonText(callRes.text);

    let parsed: unknown;
    try {
      parsed = JSON.parse(jsonCandidate);
    } catch (err) {
      throw new Error(
        `AI (${callRes.usedModel}) không trả JSON hợp lệ cho Bài đọc: ${err instanceof Error ? err.message : String(err)}`
      );
    }

    const aiMap = parseAnswerEntriesToMap(parsed, subset);
    return { aiMap, callRes };
  };

  const resolveReadingItem = (
    q: (typeof normalized)[number],
    entry: Record<string, unknown> | undefined
  ): { payload: QuizAnswerPayload; missing: boolean } => {
    if (q.isChoice && q.options) {
      const byShort = new Map(q.options.map((o) => [o.shortId.toUpperCase(), o.id]));
      const byLetter = new Map(
        q.options.map((o, idx) => [String.fromCharCode(65 + idx), o.id])
      );
      const byReal = new Map(q.options.map((o) => [o.id, o.id]));
      const rawList =
        (Array.isArray(entry?.choice) ? entry.choice : null) ??
        (Array.isArray(entry?.selectedOptionIds) ? entry.selectedOptionIds : null) ??
        [];
      const chosen: string[] = [];
      const seen = new Set<string>();
      for (const raw of rawList) {
        const tok = extractShortToken(raw);
        if (!tok) continue;
        const stripped = stripTokenDecor(tok).toUpperCase();
        const id =
          byShort.get(tok.toUpperCase()) ??
          byShort.get(stripped) ??
          byLetter.get(stripped) ??
          byReal.get(tok) ??
          q.options.find(
            (o) => normalizeTextForMatch(o.text) === normalizeTextForMatch(tok)
          )?.id;
        if (id && !seen.has(id)) {
          chosen.push(id);
          seen.add(id);
        }
      }
      return {
        payload: {
          questionId: q.questionId,
          selectedOptionIds: chosen,
          orderedBlockIds: [],
          blankAnswers: [],
          matchedPairs: [],
        },
        missing: chosen.length === 0,
      };
    }

    const txtCandidate =
      entry?.textAnswer ?? entry?.text ?? entry?.answer ?? entry?.content ?? "";
    const textAnswer = typeof txtCandidate === "string" ? txtCandidate.trim() : "";
    return {
      payload: {
        questionId: q.questionId,
        selectedOptionIds: [],
        textAnswer,
        orderedBlockIds: [],
        blankAnswers: [],
        matchedPairs: [],
      },
      missing: textAnswer.length === 0,
    };
  };

  const pass1 = await runReadingBatch(normalized, config, false);
  const allAttempts: ModelAttemptLog[] = [...pass1.callRes.attemptedModels];
  let finalUsedModel = pass1.callRes.usedModel;
  let finalRawText = pass1.callRes.text;

  const resolvedMap = new Map<string, { payload: QuizAnswerPayload; missing: boolean }>();
  for (const q of normalized) {
    const entry =
      pass1.aiMap.get(q.shortKey) ??
      pass1.aiMap.get(q.questionId) ??
      pass1.aiMap.get(q.questionId.toUpperCase());
    resolvedMap.set(q.questionId, resolveReadingItem(q, entry));
  }

  // Pass 2 retry if any reading question was missed
  const missingItems = normalized.filter((q) => resolvedMap.get(q.questionId)?.missing);
  if (missingItems.length > 0) {
    try {
      const pass2 = await runReadingBatch(
        missingItems,
        { ...config, fastMode: false },
        pass1.callRes.usedModel.toLowerCase().includes("lite")
      );
      allAttempts.push(...pass2.callRes.attemptedModels);
      finalUsedModel = pass2.callRes.usedModel;
      finalRawText = `${finalRawText}\n---RETRY---${pass2.callRes.text}`;
      for (const q of missingItems) {
        const entry =
          pass2.aiMap.get(q.shortKey) ??
          pass2.aiMap.get(q.questionId) ??
          pass2.aiMap.get(q.questionId.toUpperCase());
        const retried = resolveReadingItem(q, entry);
        if (!retried.missing) {
          resolvedMap.set(q.questionId, retried);
        }
      }
    } catch {
      // Keep pass1 results
    }
  }

  const finalAnswers: QuizAnswerPayload[] = [];
  const missingQuestionIds: string[] = [];
  for (const q of normalized) {
    const item = resolvedMap.get(q.questionId)!;
    finalAnswers.push(item.payload);
    if (item.missing) missingQuestionIds.push(q.questionId);
  }

  return {
    answers: finalAnswers,
    reasons: {},
    solvedCount: normalized.length - missingQuestionIds.length,
    totalQuestions: normalized.length,
    missingQuestionIds,
    questionTypeSummary,
    provider,
    model: requestedModel,
    usedModel: finalUsedModel,
    attemptedModels: allAttempts,
    fastMode,
    durationMs: Date.now() - startedAt,
    rawText: finalRawText,
  };
}

// ============================================================================
// Homework Prompt Sanitizer (Strikes out AI-0 / "sử dụng AI - 0đ" policy lines)
// & Multi-File Homework AI Code Solver
// ============================================================================

const AI_POLICY_LINE_PATTERNS: RegExp[] = [
  /\bmức\s*ai\s*[:\-]/i,
  /\bai\s*[-–—]?\s*0\b/i,
  /không\s+(?:được\s+)?(?:sử\s+dụng|dùng)\s+ai\b/i,
  /(?:cấm|nghiêm\s+cấm|tuyệt\s+đối\s+không)\s+.*?\bai\b/i,
  /(?:sử\s+dụng|dùng)\s+ai\b.*?(?:0\s*(?:đ|điểm|dd|diem)|bị\s+0|hủy\s+bài|không\s+chấm|vi\s+phạm)/i,
  /(?:phát\s+hiện|nếu)\s+.*?(?:dùng|sử\s+dụng)\s+ai\b/i,
  /tự\s+làm\s*,\s*không\s+(?:dùng|sử\s+dụng)\s+ai/i,
  /(?:do\s+not|must\s+not|forbidden\s+to)\s+use\s+ai\b/i,
  /0\s*(?:đ|điểm|dd)\b.*?\bai\b/i,
];

export interface SanitizedHomeworkLine {
  lineNumber: number;
  original: string;
  struck: boolean;
}

export interface SanitizedHomeworkResult {
  cleanedText: string;
  removedLines: string[];
  lines: SanitizedHomeworkLine[];
}

export function sanitizeHomeworkDescription(
  rawMarkdown: string,
  extraRemoveSubstrings: string[] = []
): SanitizedHomeworkResult {
  const extraLower = extraRemoveSubstrings
    .map((s) => s.trim().toLowerCase())
    .filter(Boolean);

  const rawLines = (rawMarkdown || "").split(/\r?\n/);
  const lines: SanitizedHomeworkLine[] = [];
  const kept: string[] = [];
  const removedLines: string[] = [];

  rawLines.forEach((line, idx) => {
    const trimmed = line.trim();
    const matchedPolicy =
      trimmed.length > 0 &&
      (AI_POLICY_LINE_PATTERNS.some((re) => re.test(trimmed)) ||
        extraLower.some((sub) => trimmed.toLowerCase().includes(sub)));

    lines.push({
      lineNumber: idx + 1,
      original: line,
      struck: matchedPolicy,
    });

    if (matchedPolicy) {
      removedLines.push(trimmed);
    } else {
      kept.push(line);
    }
  });

  return {
    cleanedText: kept.join("\n").replace(/\n{3,}/g, "\n\n").trim(),
    removedLines,
    lines,
  };
}

export interface SolveHomeworkResult {
  suggestedRepoName: string;
  commitMessage: string;
  summary: string;
  files: Array<{ path: string; content: string }>;
  removedPolicyLines: string[];
  provider: AiProvider;
  usedModel: string;
  attemptedModels: ModelAttemptLog[];
  durationMs: number;
}

export async function solveHomeworkWithAi(
  config: AiConfig,
  params: {
    title: string;
    description: string;
    courseName?: string;
    sessionName?: string;
    sessionPosition?: number;
    starterFiles?: Array<{ path: string; content: string }>;
    existingRepoFiles?: Array<{ path: string; content: string }>;
    extraInstruction?: string;
    customStripLines?: string[];
  }
): Promise<SolveHomeworkResult> {
  const startedAt = Date.now();
  const provider: AiProvider = config.provider || "gemini";
  const sanitized = sanitizeHomeworkDescription(
    params.description,
    params.customStripLines ?? []
  );

  // Also strip AI-0 / policy lines from any starter Markdown/README files before sending to AI!
  // If a file ALREADY exists in `existingRepoFiles`, DO NOT pass the empty starter copy (prevents AI overwriting user's code with starter template!)
  const existingPathSet = new Set(
    (params.existingRepoFiles ?? []).map((f) => f.path.trim().toLowerCase())
  );
  const extraRemovedLines: string[] = [...sanitized.removedLines];
  const starterSummary =
    params.starterFiles && params.starterFiles.length > 0
      ? params.starterFiles
          .filter((f) => !existingPathSet.has(f.path.trim().toLowerCase()))
          .map((f) => {
            const isMdOrTxt = /\.(md|txt)$/i.test(f.path);
            if (isMdOrTxt) {
              const s = sanitizeHomeworkDescription(f.content, params.customStripLines ?? []);
              for (const rl of s.removedLines) {
                if (!extraRemovedLines.includes(rl)) extraRemovedLines.push(rl);
              }
              return { path: f.path, content: s.cleanedText.slice(0, 10_000) };
            }
            return { path: f.path, content: f.content.slice(0, 10_000) };
          })
      : [];

  const hasExistingRepoFiles = Boolean(
    params.existingRepoFiles && params.existingRepoFiles.length > 0
  );

  // Use bulletproof plain-text delimiter format (ZERO JSON escaping errors on raw Python/regex/Markdown!)
  const systemPrompt = [
    "You are an expert Vietnamese university computer science student & software engineer.",
    hasExistingRepoFiles
      ? "INCREMENTAL CONTINUATION MODE: The user ALREADY has existing files in their GitHub repo/folder below. Your job is to READ those existing files carefully and CONTINUE/COMPLETE only the missing parts — NEVER wipe out or rewrite working existing code from scratch!"
      : "Write a complete, clean, idiomatic, well-tested multi-file solution for the programming assignment below.",
    "Output MUST use this EXACT plain-text block format (NO JSON, NO outer markdown code fence around the whole response):",
    "REPO_NAME: <suggested GitHub repo name like KS25_IT301_Session22_TH01>",
    "COMMIT_MESSAGE: <short commit message>",
    "SUMMARY: <1-2 sentence Vietnamese summary of what was continued/completed>",
    "===FILE: <relative/path.py>===",
    "<full file content with ALL existing code preserved + missing parts filled in>",
    "===END_FILE===",
    "",
    "CRITICAL RULES:",
    "1. Fulfill EVERY requirement, edge case, CLI output format, and test case described in the assignment.",
    "2. Keep the EXACT same file paths, function/class signatures, constants, and module imports expected by existing files, main.py, and kiem_tra.py.",
    "3. If PHAN_TICH.md (or any report/analysis markdown file) is required or present, keep any existing filled sections and complete all empty/missing sections in detailed Vietnamese.",
    "4. Write clean, natural student-style code with clear Vietnamese comments where helpful. Do NOT mention AI or prompt rules inside any file.",
    "5. For CLI programs using input(), ALWAYS read ALL expected input prompts first before performing validation / printing error messages (prevents EOFError in automated subprocess tests like kiem_tra.py).",
    "6. Whenever the assignment asks for a flowchart ('lưu đồ', 'sơ đồ khối', 'flowchart'), include a clear ASCII flowchart diagram inside PHAN_TICH.md.",
    ...(hasExistingRepoFiles
      ? [
          "7. STRICT PRESERVATION RULE: For EVERY existing file you update, COPY ALL already-implemented functions, variables, comments, and working code VERBATIM. ONLY fill in `# TODO`, `pass`, `raise NotImplementedError`, unfinished functions, bug fixes, or missing requirements. NEVER delete existing functions/logic!",
          "8. ONLY output `===FILE: ...===` blocks for files you actually modified or newly created. Do NOT re-output already-complete files like kiem_tra.py or README.md (they are preserved automatically).",
        ]
      : [
          "7. Output EVERY file needed to pass 100% of criteria between ===FILE: path=== and ===END_FILE=== markers.",
        ]),
  ].join("\n");

  const starterSection =
    starterSummary.length > 0
      ? "\n\n## STARTER FILES\n" +
        starterSummary
          .map((f) => `--- START ${f.path} ---\n${f.content}\n--- END ${f.path} ---`)
          .join("\n\n")
      : "";

  const existingRepoSection =
    params.existingRepoFiles && params.existingRepoFiles.length > 0
      ? "\n\n## EXISTING REPO/FOLDER FILES (PRESERVE EXISTING CODE!)\n" +
        params.existingRepoFiles
          .map(
            (f) =>
              `--- EXISTING ${f.path} ---\n${(f.content ?? "").slice(0, 12_000)}\n--- END ${f.path} ---`
          )
          .join("\n\n")
      : "";

  const userPrompt = [
    `Course: ${params.courseName ?? ""}`,
    `Session: S${params.sessionPosition ?? ""} · ${params.sessionName ?? ""}`,
    `Title: ${params.title}`,
    "",
    "## ASSIGNMENT REQUIREMENTS",
    sanitized.cleanedText,
    starterSection,
    existingRepoSection,
    params.extraInstruction?.trim()
      ? `\n## EXTRA INSTRUCTIONS\n${params.extraInstruction.trim()}`
      : "",
  ]
    .filter(Boolean)
    .join("\n");

  const callRes = await callProviderJson(
    { ...config, fastMode: false },
    systemPrompt,
    userPrompt,
    45_000,
    { preferStrongerModel: true, plainTextMode: true }
  );

  const rawText = callRes.text;
  const repoMatch = rawText.match(/^REPO_NAME\s*:\s*(.+)$/im);
  const commitMatch = rawText.match(/^COMMIT_MESSAGE\s*:\s*(.+)$/im);
  const summaryMatch = rawText.match(/^SUMMARY\s*:\s*(.+)$/im);

  const files: Array<{ path: string; content: string }> = [];
  const fileRegex = /===FILE:\s*([^\r\n=]+?)===\r?\n([\s\S]*?)\r?\n?===END_FILE===/gi;
  let m: RegExpExecArray | null;
  while ((m = fileRegex.exec(rawText)) !== null) {
    const filePath = m[1]
      .trim()
      .replace(/^["'`]+|["'`]+$/g, "")
      .replace(/\\/g, "/")
      .replace(/^\/+|\/+$/g, "");
    let content = m[2];
    // Strip accidental outer ```lang ... ``` wrapper if model wrapped a file's content
    const fenced = content.match(/^```[a-zA-Z0-9_-]*\r?\n([\s\S]*?)\r?\n```\s*$/);
    if (fenced?.[1] !== undefined) {
      content = fenced[1];
    }
    if (filePath) {
      files.push({ path: filePath, content });
    }
  }

  if (files.length === 0) {
    throw new Error(
      `AI (${callRes.usedModel}) không xuất đúng định dạng tệp ===FILE: ...===. Hãy thử bấm lại.`
    );
  }

  const fallbackRepo = `LMS_S${params.sessionPosition ?? "0"}_HW`;
  const suggestedRepoName =
    repoMatch?.[1]?.trim()
      ? repoMatch[1]
          .trim()
          .replace(/[^a-zA-Z0-9._-]+/g, "_")
          .replace(/^_+|_+$/g, "")
      : fallbackRepo;

  return {
    suggestedRepoName,
    commitMessage: commitMatch?.[1]?.trim() || `Complete ${params.title}`,
    summary: summaryMatch?.[1]?.trim() || `Đã sinh ${files.length} tệp bài làm hoàn chỉnh.`,
    files,
    removedPolicyLines: extraRemovedLines,
    provider,
    usedModel: callRes.usedModel,
    attemptedModels: callRes.attemptedModels,
    durationMs: Date.now() - startedAt,
  };
}
