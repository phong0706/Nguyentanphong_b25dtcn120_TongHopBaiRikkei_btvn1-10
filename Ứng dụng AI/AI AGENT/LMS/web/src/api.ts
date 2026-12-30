import type {
  AiConfig,
  ApiEnvStatus,
  ApiTraceEntry,
  ConnectionConfig,
  CourseHomeworkSessionSummary,
  CourseMeta,
  CourseSyncConfig,
  DecodedJwtInfo,
  EndpointDescriptor,
  GithubFileInput,
  GithubRepoSummary,
  GithubUserInfo,
  HomeworkItem,
  HomeworkOrderOption,
  HomeworkSubmission,
  NormalizedCourse,
  NormalizedLesson,
  NormalizedPractice,
  NormalizedSession,
  QuizAnswerPayload,
  StudentProfile,
  UnlockStepConfig,
} from "./types";

function buildAuthHeaders(config: ConnectionConfig): Record<string, string> {
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
  };
  if (config.accessToken.trim()) {
    headers["X-LMS-Access-Token"] = config.accessToken.trim();
  }
  if (config.refreshToken.trim()) {
    headers["X-LMS-Refresh-Token"] = config.refreshToken.trim();
  }
  if (config.baseUrl.trim()) {
    headers["X-LMS-Base-Url"] = config.baseUrl.trim();
  }
  headers["X-LMS-Delay-Ms"] = String(config.delayMs);
  return headers;
}

async function fetchJson<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, init);
  const text = await res.text();
  let parsed: unknown;
  try {
    parsed = text ? JSON.parse(text) : {};
  } catch {
    parsed = { ok: false, error: text || `HTTP ${res.status}` };
  }
  return parsed as T;
}

export async function getHealth() {
  return fetchJson<{
    ok: boolean;
    apiClientPath: string;
    endpointCatalogCount: number;
    envStatus: ApiEnvStatus;
  }>("/api/health");
}

export async function getCatalog() {
  return fetchJson<{
    ok: boolean;
    count: number;
    endpoints: EndpointDescriptor[];
  }>("/api/lms/catalog");
}

export async function loadEnvTokens() {
  return fetchJson<{
    ok: boolean;
    accessToken: string;
    refreshToken: string;
    baseUrl: string;
    delayMs: number;
    exists: boolean;
    accessJwt: DecodedJwtInfo | null;
    envStatus: ApiEnvStatus;
  }>("/api/env/load", { method: "POST" });
}

export async function saveEnvTokens(config: ConnectionConfig) {
  return fetchJson<{
    ok: boolean;
    envStatus?: ApiEnvStatus;
    error?: string;
  }>("/api/env/save", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(config),
  });
}

export async function checkPublicConnectivity(config: ConnectionConfig) {
  return fetchJson<{
    ok: boolean;
    baseUrl: string;
    courses: unknown[];
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/lms/public-check", {
    headers: buildAuthHeaders(config),
  });
}

export async function verifyToken(config: ConnectionConfig) {
  return fetchJson<{
    ok: boolean;
    jwtInfo?: DecodedJwtInfo;
    profile?: StudentProfile | null;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/auth/verify", {
    method: "POST",
    headers: buildAuthHeaders(config),
    body: JSON.stringify(config),
  });
}

export async function refreshAuthToken(config: ConnectionConfig) {
  return fetchJson<{
    ok: boolean;
    accessToken?: string;
    refreshToken?: string;
    jwtInfo?: DecodedJwtInfo | null;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/auth/refresh", {
    method: "POST",
    headers: buildAuthHeaders(config),
    body: JSON.stringify({
      refreshToken: config.refreshToken,
      baseUrl: config.baseUrl,
    }),
  });
}

export async function fetchCourses(config: ConnectionConfig) {
  return fetchJson<{
    ok: boolean;
    courses?: NormalizedCourse[];
    raw?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/lms/courses", {
    headers: buildAuthHeaders(config),
  });
}

export async function fetchCourseDetail(config: ConnectionConfig, courseId: string) {
  return fetchJson<{
    ok: boolean;
    courseId?: string;
    courseMeta?: CourseMeta | null;
    sessions?: NormalizedSession[];
    progressSummary?: unknown;
    raw?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>(`/api/lms/courses/${encodeURIComponent(courseId)}`, {
    headers: buildAuthHeaders(config),
  });
}

export async function fetchSessionDetail(config: ConnectionConfig, sessionId: string) {
  return fetchJson<{
    ok: boolean;
    sessionId?: string;
    lessons?: NormalizedLesson[];
    practices?: NormalizedPractice[];
    raw?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>(`/api/lms/sessions/${encodeURIComponent(sessionId)}`, {
    headers: buildAuthHeaders(config),
  });
}

export async function fetchLessonDetail(config: ConnectionConfig, lessonId: string) {
  return fetchJson<{
    ok: boolean;
    lessonId?: string;
    lesson?: NormalizedLesson | null;
    raw?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>(`/api/lms/lessons/${encodeURIComponent(lessonId)}`, {
    headers: buildAuthHeaders(config),
  });
}

export async function fetchQuizDetail(config: ConnectionConfig, quizId: string) {
  return fetchJson<{
    ok: boolean;
    quiz?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>(`/api/lms/quizzes/${encodeURIComponent(quizId)}`, {
    headers: buildAuthHeaders(config),
  });
}

export async function fetchAiModelsApi(aiConfig: AiConfig) {
  return fetchJson<{
    ok: boolean;
    provider?: string;
    models?: string[];
    error?: string;
  }>("/api/ai/models", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ aiConfig }),
  });
}

export async function testAiConfigApi(aiConfig: AiConfig) {
  return fetchJson<{
    ok: boolean;
    provider?: string;
    model?: string;
    usedModel?: string;
    attemptedModels?: Array<{ model: string; ok: boolean; status?: number; durationMs: number; error?: string }>;
    durationMs?: number;
    sample?: string;
    error?: string;
  }>("/api/ai/test", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ aiConfig }),
  });
}

export async function solveQuizWithAiApi(params: {
  aiConfig: AiConfig;
  quiz: unknown;
  courseName?: string;
  lessonName?: string;
}) {
  return fetchJson<{
    ok: boolean;
    answers?: QuizAnswerPayload[];
    reasons?: Record<string, string>;
    solvedCount?: number;
    totalQuestions?: number;
    missingQuestionIds?: string[];
    questionTypeSummary?: Record<string, number>;
    provider?: string;
    model?: string;
    usedModel?: string;
    attemptedModels?: Array<{ model: string; ok: boolean; status?: number; durationMs: number; error?: string }>;
    durationMs?: number;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/ai/solve-quiz", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(params),
  });
}

export async function runSingleAction(
  config: ConnectionConfig,
  action: "open" | "video" | "reading" | "quiz" | "practice",
  body: Record<string, unknown>
) {
  return fetchJson<{
    ok: boolean;
    videoDone?: boolean;
    warning?: string;
    data?: unknown;
    resolvedPayload?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>(`/api/lms/actions/${action}`, {
    method: "POST",
    headers: buildAuthHeaders(config),
    body: JSON.stringify(body),
  });
}

export async function runSilentAiQuizAction(
  config: ConnectionConfig,
  params: {
    lessonId: string;
    sessionId?: string;
    courseId?: string;
    courseName?: string;
    lessonName?: string;
    quizId?: string;
    aiConfig: AiConfig;
  }
) {
  return fetchJson<{
    ok: boolean;
    usedModel?: string;
    score?: number;
    correctCount?: number;
    totalCount?: number;
    passed?: boolean;
    data?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/lms/actions/ai-quiz-silent", {
    method: "POST",
    headers: buildAuthHeaders(config),
    body: JSON.stringify(params),
  });
}

export async function runFlashcardAction(
  config: ConnectionConfig,
  params: { deckId: string; sessionName?: string }
) {
  return fetchJson<{
    ok: boolean;
    deckId?: string;
    deckName?: string;
    totalCount?: number;
    knownBefore?: number;
    knownAfter?: number;
    markedNow?: number;
    failedCount?: number;
    alreadyCompleted?: boolean;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/lms/actions/flashcard", {
    method: "POST",
    headers: buildAuthHeaders(config),
    body: JSON.stringify(params),
  });
}

export async function streamCourseFlashcardsSync(
  config: ConnectionConfig,
  courseId: string,
  onEvent: (event: {
    type: "start" | "status" | "deck-done" | "done";
    totalDecks?: number;
    index?: number;
    total?: number;
    sessionId?: string;
    deckId?: string;
    knownAfter?: number;
    totalCount?: number;
    markedNow?: number;
    alreadyCompleted?: boolean;
    ok?: boolean;
    message?: string;
    completedDecks?: number;
    failedDecks?: number;
    totalCardsMarked?: number;
    durationMs?: number;
    trace?: ApiTraceEntry;
  }) => void,
  signal: AbortSignal
): Promise<void> {
  const res = await fetch(
    `/api/lms/courses/${encodeURIComponent(courseId)}/flashcards-sync`,
    {
      method: "POST",
      headers: buildAuthHeaders(config),
      body: JSON.stringify({ includeLocked: false, delayMs: Math.min(config.delayMs, 200) }),
      signal,
    }
  );
  if (!res.ok) {
    const errBody = await res.json().catch(() => ({ error: `HTTP ${res.status}` }));
    throw new Error(errBody.error || `HTTP ${res.status}`);
  }
  if (!res.body) return;

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    let nl = buffer.indexOf("\n");
    while (nl >= 0) {
      const line = buffer.slice(0, nl).trim();
      buffer = buffer.slice(nl + 1);
      if (line) {
        try {
          onEvent(JSON.parse(line));
        } catch {
          // ignore
        }
      }
      nl = buffer.indexOf("\n");
    }
  }
  if (buffer.trim()) {
    try {
      onEvent(JSON.parse(buffer.trim()));
    } catch {
      // ignore
    }
  }
}

export async function runRawEndpoint(
  config: ConnectionConfig,
  params: {
    method: string;
    endpointPath: string;
    body?: unknown;
    requireAuth: boolean;
  }
) {
  return fetchJson<{
    ok: boolean;
    data?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/lms/actions/raw", {
    method: "POST",
    headers: buildAuthHeaders(config),
    body: JSON.stringify(params),
  });
}

export interface StreamUnlockEvent {
  type: "start" | "step" | "skip" | "wait" | "status" | "done";
  sessionId?: string;
  totalLessons?: number;
  totalPractices?: number;
  lessonId?: string;
  practiceId?: string;
  lessonName?: string;
  action?: string;
  reason?: string;
  message?: string;
  index?: number;
  total?: number;
  videoDone?: boolean;
  warning?: string;
  trace?: ApiTraceEntry;
  executed?: number;
  succeeded?: number;
  failed?: number;
  skipped?: number;
  quizFailed?: boolean;
  aborted?: boolean;
  stoppedOnError?: boolean;
  durationMs?: number;
}

export async function streamUnlockSession(
  config: ConnectionConfig,
  params: {
    sessionId: string;
    courseId?: string;
    courseName?: string;
    flashcardDeckId?: string;
    lessons: NormalizedLesson[];
    practices: NormalizedPractice[];
    steps: UnlockStepConfig;
    payloadTemplates: {
      video: Record<string, unknown>;
      reading: Record<string, unknown>;
      quiz: Record<string, unknown>;
      practice: Record<string, unknown>;
    };
    aiConfig?: AiConfig | null;
    useAiForQuiz?: boolean;
  },
  onEvent: (event: StreamUnlockEvent) => void,
  signal: AbortSignal
): Promise<void> {
  const res = await fetch(
    `/api/lms/sessions/${encodeURIComponent(params.sessionId)}/unlock-run`,
    {
      method: "POST",
      headers: buildAuthHeaders(config),
      body: JSON.stringify({
        courseId: params.courseId,
        courseName: params.courseName,
        flashcardDeckId: params.flashcardDeckId,
        lessons: params.lessons.map((l) => ({
          id: l.id,
          name: l.name,
          durationTime: l.durationTime,
          hasVideo: l.hasVideo,
          hasReading: l.hasReading,
          hasQuiz: l.hasQuiz,
          quizId: l.quizId,
          locked: l.locked,
          completed: l.completed,
          videoCompleted: l.videoCompleted,
          readingCompleted: l.readingCompleted,
          quizCompleted: l.quizCompleted,
        })),
        practices: params.practices.map((p) => ({
          id: p.id,
          name: p.name,
          completed: p.completed,
        })),
        steps: {
          fetchStudyDetail: params.steps.fetchStudyDetail,
          openLesson: params.steps.openLesson,
          submitVideo: params.steps.submitVideo,
          submitReading: params.steps.submitReading,
          submitQuiz: params.steps.submitQuiz,
          submitPractice: params.steps.submitPractice,
          submitFlashcard: params.steps.submitFlashcard,
        },
        skipCompleted: params.steps.skipCompleted,
        forceAllLessonSteps: params.steps.forceAllLessonSteps,
        stopOnError: params.steps.stopOnError,
        delayMs: config.delayMs,
        payloadTemplates: params.payloadTemplates,
        aiConfig: params.aiConfig ?? null,
        useAiForQuiz: Boolean(params.useAiForQuiz),
      }),
      signal,
    }
  );

  if (!res.ok) {
    const errBody = await res.json().catch(() => ({ error: `HTTP ${res.status}` }));
    throw new Error(errBody.error || `HTTP ${res.status}`);
  }

  if (!res.body) {
    throw new Error("Trình duyệt không hỗ trợ đọc stream phản hồi.");
  }

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    let newlineIndex = buffer.indexOf("\n");
    while (newlineIndex >= 0) {
      const line = buffer.slice(0, newlineIndex).trim();
      buffer = buffer.slice(newlineIndex + 1);
      if (line) {
        try {
          onEvent(JSON.parse(line) as StreamUnlockEvent);
        } catch {
          // Ignore malformed chunk
        }
      }
      newlineIndex = buffer.indexOf("\n");
    }
  }

  if (buffer.trim()) {
    try {
      onEvent(JSON.parse(buffer.trim()) as StreamUnlockEvent);
    } catch {
      // Ignore trailing partial line
    }
  }
}

export interface StreamCourseSyncEvent {
  type:
    | "start"
    | "sync"
    | "session-start"
    | "session-done"
    | "step"
    | "skip"
    | "wait"
    | "status"
    | "done";
  courseId?: string;
  courseMeta?: CourseMeta | null;
  sessions?: NormalizedSession[];
  completedSessions?: number;
  totalSessions?: number;
  lockedSessions?: number;
  sessionId?: string;
  sessionName?: string;
  position?: number;
  sessionIndex?: number;
  totalLessons?: number;
  lessonId?: string;
  lessonName?: string;
  action?: string;
  reason?: string;
  completed?: boolean;
  videoDone?: boolean;
  quizPassed?: boolean;
  quizScore?: number;
  warning?: string;
  message?: string;
  waitedSec?: number;
  maxWaitSec?: number;
  nextRetryInSec?: number;
  attempt?: number;
  trace?: ApiTraceEntry;
  sessionsProcessed?: number;
  sessionsCompletedNow?: number;
  executed?: number;
  succeeded?: number;
  failed?: number;
  skipped?: number;
  quizFailed?: boolean;
  aborted?: boolean;
  stoppedOnError?: boolean;
  durationMs?: number;
}

export async function streamCourseAutoSync(
  config: ConnectionConfig,
  params: {
    courseId: string;
    courseName?: string;
    syncConfig: CourseSyncConfig;
    steps: UnlockStepConfig;
    payloadTemplates: {
      video: Record<string, unknown>;
      reading: Record<string, unknown>;
      quiz: Record<string, unknown>;
      practice: Record<string, unknown>;
    };
    aiConfig?: AiConfig | null;
    useAiForQuiz: boolean;
  },
  onEvent: (event: StreamCourseSyncEvent) => void,
  signal: AbortSignal
): Promise<void> {
  const res = await fetch(
    `/api/lms/courses/${encodeURIComponent(params.courseId)}/sync-run`,
    {
      method: "POST",
      headers: buildAuthHeaders(config),
      body: JSON.stringify({
        courseName: params.courseName,
        maxSessions: params.syncConfig.maxSessions,
        steps: {
          openLesson: params.steps.openLesson,
          submitVideo: params.steps.submitVideo,
          submitReading: params.steps.submitReading,
          submitQuiz: params.steps.submitQuiz,
          submitPractice: params.steps.submitPractice,
          submitFlashcard: params.steps.submitFlashcard,
        },
        waitForVideoDone: params.syncConfig.waitForVideoDone,
        videoRetryIntervalSec: params.syncConfig.videoRetryIntervalSec,
        maxVideoWaitSec: params.syncConfig.maxVideoWaitSec,
        stopOnError: params.steps.stopOnError,
        delayMs: config.delayMs,
        payloadTemplates: params.payloadTemplates,
        aiConfig: params.aiConfig ?? null,
        useAiForQuiz: params.useAiForQuiz,
      }),
      signal,
    }
  );

  if (!res.ok) {
    const errBody = await res.json().catch(() => ({ error: `HTTP ${res.status}` }));
    throw new Error(errBody.error || `HTTP ${res.status}`);
  }

  if (!res.body) {
    throw new Error("Trình duyệt không hỗ trợ đọc stream phản hồi.");
  }

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    let newlineIndex = buffer.indexOf("\n");
    while (newlineIndex >= 0) {
      const line = buffer.slice(0, newlineIndex).trim();
      buffer = buffer.slice(newlineIndex + 1);
      if (line) {
        try {
          onEvent(JSON.parse(line) as StreamCourseSyncEvent);
        } catch {
          // Ignore malformed chunk
        }
      }
      newlineIndex = buffer.indexOf("\n");
    }
  }

  if (buffer.trim()) {
    try {
      onEvent(JSON.parse(buffer.trim()) as StreamCourseSyncEvent);
    } catch {
      // Ignore trailing partial line
    }
  }
}

export interface StreamMultiSyncEvent extends StreamCourseSyncEvent {
  courseName?: string;
  totalCourses?: number;
}

export async function streamMultiCourseSync(
  config: ConnectionConfig,
  params: {
    courses: Array<{ courseId: string; courseName: string }>;
    syncConfig: CourseSyncConfig;
    steps: UnlockStepConfig;
    payloadTemplates: {
      video: Record<string, unknown>;
      reading: Record<string, unknown>;
      quiz: Record<string, unknown>;
      practice: Record<string, unknown>;
    };
    aiConfig?: AiConfig | null;
    useAiForQuiz?: boolean;
  },
  onEvent: (event: StreamMultiSyncEvent) => void,
  signal: AbortSignal
): Promise<void> {
  const res = await fetch(`/api/lms/courses/multi-sync-run`, {
    method: "POST",
    headers: buildAuthHeaders(config),
    body: JSON.stringify({
      courses: params.courses,
      maxSessions: params.syncConfig.maxSessions || 1,
      steps: {
        openLesson: params.steps.openLesson,
        submitVideo: params.steps.submitVideo,
        submitReading: params.steps.submitReading,
        submitQuiz: params.steps.submitQuiz,
        submitPractice: params.steps.submitPractice,
        submitFlashcard: params.steps.submitFlashcard,
      },
      waitForVideoDone: params.syncConfig.waitForVideoDone,
      videoRetryIntervalSec: params.syncConfig.videoRetryIntervalSec,
      maxVideoWaitSec: params.syncConfig.maxVideoWaitSec,
      stopOnError: params.steps.stopOnError,
      delayMs: config.delayMs,
      payloadTemplates: params.payloadTemplates,
      aiConfig: params.aiConfig ?? null,
      useAiForQuiz: Boolean(params.useAiForQuiz),
    }),
    signal,
  });

  if (!res.ok) {
    const errBody = await res.json().catch(() => ({ error: `HTTP ${res.status}` }));
    throw new Error(errBody.error || `HTTP ${res.status}`);
  }
  if (!res.body) throw new Error("Trình duyệt không hỗ trợ đọc stream.");

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    let nl = buffer.indexOf("\n");
    while (nl >= 0) {
      const line = buffer.slice(0, nl).trim();
      buffer = buffer.slice(nl + 1);
      if (line) {
        try {
          onEvent(JSON.parse(line) as StreamMultiSyncEvent);
        } catch {
          // ignore
        }
      }
      nl = buffer.indexOf("\n");
    }
  }
  if (buffer.trim()) {
    try {
      onEvent(JSON.parse(buffer.trim()) as StreamMultiSyncEvent);
    } catch {
      // ignore
    }
  }
}

// ----------------------------------------------------------------------------
// Homework & GitHub PAT API Helpers
// ----------------------------------------------------------------------------

export async function scanCourseHomeworks(config: ConnectionConfig, courseId: string) {
  return fetchJson<{
    ok: boolean;
    courseId?: string;
    sessionsWithHomework?: CourseHomeworkSessionSummary[];
    error?: string;
    traces?: ApiTraceEntry[];
  }>(`/api/lms/courses/${encodeURIComponent(courseId)}/homeworks-scan`, {
    headers: buildAuthHeaders(config),
  });
}

export async function fetchSessionHomeworks(config: ConnectionConfig, sessionId: string) {
  return fetchJson<{
    ok: boolean;
    sessionId?: string;
    items?: HomeworkItem[];
    progress?: { submittedCount: number; totalCount: number; progressPct: number } | null;
    canOrder?: boolean;
    sessionResult?: {
      status?: string;
      teacherNote?: string | null;
      closedAt?: string | null;
    } | null;
    defaultDueAt?: string | null;
    submissions?: HomeworkSubmission[];
    orderOptions?: HomeworkOrderOption[];
    error?: string;
    traces?: ApiTraceEntry[];
  }>(`/api/lms/sessions/${encodeURIComponent(sessionId)}/homeworks`, {
    headers: buildAuthHeaders(config),
  });
}

export async function submitLmsHomework(
  config: ConnectionConfig,
  params: { sessionId: string; homeworkId: string; githubUrl: string; branch?: string }
) {
  return fetchJson<{
    ok: boolean;
    data?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/lms/homework/submit", {
    method: "POST",
    headers: buildAuthHeaders(config),
    body: JSON.stringify(params),
  });
}

export async function orderLmsHomework(
  config: ConnectionConfig,
  params: { sessionId: string; homeworkId: string }
) {
  return fetchJson<{
    ok: boolean;
    data?: unknown;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/lms/homework/order", {
    method: "POST",
    headers: buildAuthHeaders(config),
    body: JSON.stringify(params),
  });
}

export async function solveHomeworkWithAiApi(params: {
  aiConfig: AiConfig;
  title: string;
  description: string;
  courseName?: string;
  sessionName?: string;
  sessionPosition?: number;
  starterFiles?: GithubFileInput[];
  existingRepoFiles?: GithubFileInput[];
  extraInstruction?: string;
  customStripLines?: string[];
}) {
  return fetchJson<{
    ok: boolean;
    suggestedRepoName?: string;
    commitMessage?: string;
    summary?: string;
    files?: GithubFileInput[];
    removedPolicyLines?: string[];
    usedModel?: string;
    durationMs?: number;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/ai/solve-homework", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(params),
  });
}

export async function testPythonHomeworkApi(params: {
  files: GithubFileInput[];
  testFile?: string;
}) {
  return fetchJson<{
    ok: boolean;
    syntaxOk?: boolean;
    ranTestFile?: string | null;
    exitCode?: number;
    stdout?: string;
    stderr?: string;
    durationMs?: number;
    error?: string;
  }>("/api/homework/test-python", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(params),
  });
}

export async function verifyGithubTokenApi(token: string) {
  return fetchJson<{
    ok: boolean;
    user?: GithubUserInfo;
    error?: string;
  }>("/api/github/verify", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ token }),
  });
}

export async function listGithubReposApi(token: string) {
  return fetchJson<{
    ok: boolean;
    repos?: GithubRepoSummary[];
    error?: string;
  }>("/api/github/repos", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ token }),
  });
}

export async function createGithubRepoApi(
  token: string,
  params: { name: string; description?: string; isPrivate?: boolean }
) {
  return fetchJson<{
    ok: boolean;
    repo?: GithubRepoSummary;
    error?: string;
  }>("/api/github/create-repo", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ token, ...params }),
  });
}

export async function fetchGithubStarterApi(url: string, token?: string) {
  return fetchJson<{
    ok: boolean;
    url?: string;
    files?: GithubFileInput[];
    error?: string;
  }>("/api/github/fetch-starter", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url, token }),
  });
}

export async function pushGithubFilesApi(
  token: string,
  params: {
    owner?: string;
    repo: string;
    branch?: string;
    folderPath?: string;
    commitMessage?: string;
    files: GithubFileInput[];
    createIfMissing?: boolean;
  }
) {
  return fetchJson<{
    ok: boolean;
    owner?: string;
    repo?: string;
    branch?: string;
    folderPath?: string;
    repoUrl?: string;
    submitUrl?: string;
    pushedFiles?: Array<{ path: string; sha: string; htmlUrl: string }>;
    error?: string;
    traces?: ApiTraceEntry[];
  }>("/api/github/push", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ token, ...params }),
  });
}

export async function listGithubFoldersApi(
  token: string,
  params: { owner: string; repo: string; branch?: string }
) {
  return fetchJson<{
    ok: boolean;
    branch?: string;
    folders?: string[];
    truncated?: boolean;
    error?: string;
  }>("/api/github/folders", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ token, ...params }),
  });
}

export async function fetchGithubFolderFilesApi(
  token: string,
  params: { owner: string; repo: string; branch?: string; folderPath?: string }
) {
  return fetchJson<{
    ok: boolean;
    branch?: string;
    folderPath?: string;
    files?: GithubFileInput[];
    skippedCount?: number;
    error?: string;
  }>("/api/github/folder-files", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ token, ...params }),
  });
}
