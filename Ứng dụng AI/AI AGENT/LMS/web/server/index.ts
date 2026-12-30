import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import { execFile } from "node:child_process";
import { promisify } from "node:util";
import { fileURLToPath } from "node:url";
import express, { type Request, type Response } from "express";
import {
  API_ENDPOINTS,
  API_ENDPOINT_CATALOG,
  RikkeiApiError,
  RikkeiLmsClient,
  type AuthTokenPair,
  type HttpMethod,
} from "../../api/api_client.ts";
import {
  API_CLIENT_PATH,
  API_ENV_PATH,
  decodeJwtPayload,
  getApiEnvStatus,
  loadApiEnvCredentials,
  saveApiEnvCredentials,
  stripBearerPrefix,
} from "./envManager.ts";
import {
  interpolatePayload,
  normalizeCourseSessions,
  normalizeCourses,
  normalizeLesson,
  normalizeSessionDetail,
} from "./normalizer.ts";
import {
  extractReadingPlainText,
  listAiModels,
  sanitizeHomeworkDescription,
  solveHomeworkWithAi,
  solveQuizWithAi,
  testAiConnection,
  type AiConfig,
  type QuizAnswerPayload,
  type QuizInput,
  type QuizQuestionInput,
} from "./aiSolver.ts";
import {
  createGithubRepo,
  extractGithubStarterUrls,
  fetchGithubRepoFolderFiles,
  fetchGithubStarterFiles,
  listGithubFolders,
  listGithubRepos,
  pushFilesToGithub,
  verifyGithubToken,
  type GithubFileInput,
} from "./githubHelper.ts";
import {
  classifyTranslateError,
  completeLessonReading,
  completeLessonVideo,
  isQuizLockedNow,
  runCourseAutoSync,
} from "./courseSync.ts";
import {
  completeFlashcardDeck,
  extractFlashcardDeckId,
} from "./flashcardHelper.ts";

const execFileAsync = promisify(execFile);
const SERVER_DIR = path.dirname(fileURLToPath(import.meta.url));
const DIST_DIR = path.resolve(SERVER_DIR, "../dist");
const HOST = "127.0.0.1";
const PORT = Number(process.env.PORT) || 3456;

const app = express();
app.use(express.json({ limit: "2mb" }));

export interface ApiTraceEntry {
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

function getHeaderString(req: Request, name: string): string {
  const val = req.headers[name.toLowerCase()];
  if (Array.isArray(val)) return val[0] ?? "";
  return typeof val === "string" ? val : "";
}

function createLmsClient(
  req: Request,
  overrides?: {
    accessToken?: string;
    refreshToken?: string;
    baseUrl?: string;
    delayMs?: number;
    maxRequests?: number;
  }
): RikkeiLmsClient {
  const accessToken = stripBearerPrefix(
    overrides?.accessToken ?? getHeaderString(req, "x-lms-access-token")
  );
  const refreshToken = stripBearerPrefix(
    overrides?.refreshToken ?? getHeaderString(req, "x-lms-refresh-token")
  );
  const baseUrlRaw =
    overrides?.baseUrl ?? getHeaderString(req, "x-lms-base-url");
  const delayHeader = Number(getHeaderString(req, "x-lms-delay-ms"));
  const delayMs =
    overrides?.delayMs ??
    (Number.isFinite(delayHeader) && delayHeader >= 0 ? delayHeader : 250);

  return new RikkeiLmsClient({
    baseUrl: baseUrlRaw.trim() || undefined,
    accessToken,
    refreshToken,
    delayMs,
    maxRequests: overrides?.maxRequests ?? 500,
    envPath: API_ENV_PATH,
    persistRefreshedTokens: false,
  });
}

async function traceCall<T>(
  meta: {
    label: string;
    method: HttpMethod | string;
    endpoint: string;
    requestBody?: unknown;
  },
  fn: () => Promise<T>
): Promise<{ ok: true; data: T; trace: ApiTraceEntry } | { ok: false; error: string; status: number; payload?: unknown; trace: ApiTraceEntry }> {
  const startedAt = Date.now();
  const id = crypto.randomUUID();
  const timestamp = new Date().toISOString();

  try {
    const data = await fn();
    const durationMs = Date.now() - startedAt;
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
        durationMs,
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

// ----------------------------------------------------------------------------
// Health, Catalog & Local api/.env Management
// ----------------------------------------------------------------------------

app.get("/api/health", (_req: Request, res: Response) => {
  res.json({
    ok: true,
    apiClientPath: API_CLIENT_PATH,
    endpointCatalogCount: API_ENDPOINT_CATALOG.length,
    envStatus: getApiEnvStatus(),
  });
});

app.get("/api/lms/catalog", (_req: Request, res: Response) => {
  res.json({
    ok: true,
    count: API_ENDPOINT_CATALOG.length,
    endpoints: API_ENDPOINT_CATALOG,
  });
});

app.get("/api/env/status", (_req: Request, res: Response) => {
  res.json({ ok: true, envStatus: getApiEnvStatus() });
});

app.post("/api/env/load", (_req: Request, res: Response) => {
  const creds = loadApiEnvCredentials();
  res.json({
    ok: true,
    ...creds,
    accessJwt: creds.accessToken ? decodeJwtPayload(creds.accessToken) : null,
    envStatus: getApiEnvStatus(),
  });
});

app.post("/api/env/save", (req: Request, res: Response) => {
  const { accessToken, refreshToken, baseUrl, delayMs } = req.body ?? {};
  try {
    const envStatus = saveApiEnvCredentials({
      accessToken: typeof accessToken === "string" ? accessToken : undefined,
      refreshToken: typeof refreshToken === "string" ? refreshToken : undefined,
      baseUrl: typeof baseUrl === "string" ? baseUrl : undefined,
      delayMs: typeof delayMs === "number" ? delayMs : undefined,
    });
    res.json({ ok: true, envStatus });
  } catch (err: unknown) {
    res.status(500).json({
      ok: false,
      error: err instanceof Error ? err.message : String(err),
    });
  }
});

// ----------------------------------------------------------------------------
// Connectivity Test & Auth Verification / Refresh
// ----------------------------------------------------------------------------

app.get("/api/lms/public-check", async (req: Request, res: Response) => {
  const client = createLmsClient(req);
  const result = await traceCall(
    {
      label: "Public Funnel Check",
      method: "GET",
      endpoint: API_ENDPOINTS.PUBLIC_FUNNEL.COURSES,
    },
    () => client.getPublicFunnelCourses()
  );

  res.status(result.ok ? 200 : 502).json({
    ok: result.ok,
    baseUrl: client.baseUrl,
    courses: result.ok ? result.data : [],
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

app.post("/api/auth/verify", async (req: Request, res: Response) => {
  const { accessToken, refreshToken, baseUrl } = req.body ?? {};
  const cleanAccess = stripBearerPrefix(
    typeof accessToken === "string" ? accessToken : getHeaderString(req, "x-lms-access-token")
  );
  const cleanRefresh = stripBearerPrefix(
    typeof refreshToken === "string" ? refreshToken : getHeaderString(req, "x-lms-refresh-token")
  );

  if (!cleanAccess) {
    res.status(400).json({ ok: false, error: "Vui lòng nhập Access Token trước khi xác thực." });
    return;
  }

  const client = createLmsClient(req, {
    accessToken: cleanAccess,
    refreshToken: cleanRefresh,
    baseUrl: typeof baseUrl === "string" ? baseUrl : undefined,
  });

  const jwtInfo = decodeJwtPayload(cleanAccess);
  const result = await traceCall(
    {
      label: "Verify Token (Profile Me)",
      method: "GET",
      endpoint: API_ENDPOINTS.STUDENT.PROFILE_ME,
    },
    () => client.getStudentProfile()
  );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    jwtInfo,
    profile: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

app.post("/api/auth/refresh", async (req: Request, res: Response) => {
  const { refreshToken, baseUrl } = req.body ?? {};
  const cleanRefresh = stripBearerPrefix(
    typeof refreshToken === "string" ? refreshToken : getHeaderString(req, "x-lms-refresh-token")
  );

  if (!cleanRefresh) {
    res.status(400).json({ ok: false, error: "Chưa có Refresh Token để làm mới." });
    return;
  }

  const client = createLmsClient(req, {
    accessToken: "",
    refreshToken: cleanRefresh,
    baseUrl: typeof baseUrl === "string" ? baseUrl : undefined,
  });

  const result = await traceCall(
    {
      label: "Refresh Access Token",
      method: "POST",
      endpoint: API_ENDPOINTS.AUTH.REFRESH_TOKEN,
      requestBody: { refreshToken: "***" },
    },
    () =>
      client.requestData<AuthTokenPair>(API_ENDPOINTS.AUTH.REFRESH_TOKEN, {
        method: "POST",
        requireAuth: false,
        body: { refreshToken: cleanRefresh },
      })
  );

  if (!result.ok) {
    res.status(result.status || 502).json({
      ok: false,
      error: result.error,
      traces: [result.trace],
    });
    return;
  }

  res.json({
    ok: true,
    accessToken: result.data?.accessToken ?? "",
    refreshToken: result.data?.refreshToken ?? cleanRefresh,
    jwtInfo: result.data?.accessToken ? decodeJwtPayload(result.data.accessToken) : null,
    traces: [result.trace],
  });
});

// ----------------------------------------------------------------------------
// Courses, Sessions, Lessons & Quizzes Inspection
// ----------------------------------------------------------------------------

app.get("/api/lms/courses", async (req: Request, res: Response) => {
  const client = createLmsClient(req);
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  const coursesCall = await traceCall(
    {
      label: "List Enrolled Courses",
      method: "GET",
      endpoint: API_ENDPOINTS.STUDENT.COURSES,
    },
    () => client.getStudentCourses()
  );

  const roadmapCall = await traceCall(
    {
      label: "Learning Path Roadmap",
      method: "GET",
      endpoint: API_ENDPOINTS.STUDENT.LEARNING_PATH_ROADMAP(),
    },
    () => client.getLearningPathRoadmap()
  );

  const traces = [coursesCall.trace, roadmapCall.trace];
  if (!coursesCall.ok && !roadmapCall.ok) {
    res.status(coursesCall.status || 502).json({
      ok: false,
      error: coursesCall.error || roadmapCall.error,
      traces,
    });
    return;
  }

  const courses = normalizeCourses(
    coursesCall.ok ? coursesCall.data : [],
    roadmapCall.ok ? roadmapCall.data : undefined
  );

  res.json({
    ok: true,
    courses,
    raw: {
      studentCourses: coursesCall.ok ? coursesCall.data : null,
      roadmap: roadmapCall.ok ? roadmapCall.data : null,
    },
    traces,
  });
});

app.get("/api/lms/courses/:courseId", async (req: Request, res: Response) => {
  const courseId = String(req.params.courseId);
  const client = createLmsClient(req);
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  // Parallel 2-endpoint fetch (progressDetail + sessionsList) -> ~4x faster than old 4 sequential calls!
  const [progressDetailCall, sessionsListCall] = await Promise.all([
    traceCall(
      {
        label: "Course Progress Detail",
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.PROGRESS_COURSE_DETAIL(courseId),
      },
      () => client.getCourseProgressDetail(courseId)
    ),
    traceCall(
      {
        label: "Sessions by Course",
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.SESSIONS_BY_COURSE(courseId),
      },
      () => client.getSessionsByCourse(courseId)
    ),
  ]);

  const traces = [progressDetailCall.trace, sessionsListCall.trace];
  const anyOk = progressDetailCall.ok || sessionsListCall.ok;

  if (!anyOk) {
    res.status(progressDetailCall.status || 502).json({
      ok: false,
      error: progressDetailCall.error,
      traces,
    });
    return;
  }

  const sessions = normalizeCourseSessions(courseId, {
    progressDetail: progressDetailCall.ok ? progressDetailCall.data : undefined,
    sessionsList: sessionsListCall.ok ? sessionsListCall.data : undefined,
  });

  const pdCourse =
    progressDetailCall.ok &&
    progressDetailCall.data &&
    typeof progressDetailCall.data === "object" &&
    "course" in (progressDetailCall.data as Record<string, unknown>)
      ? ((progressDetailCall.data as Record<string, unknown>).course as Record<string, unknown>)
      : null;

  res.json({
    ok: true,
    courseId,
    courseMeta: pdCourse
      ? {
          id: typeof pdCourse.id === "string" ? pdCourse.id : courseId,
          name: typeof pdCourse.name === "string" ? pdCourse.name : undefined,
          accessMode: typeof pdCourse.accessMode === "string" ? pdCourse.accessMode : undefined,
          openLearning:
            typeof pdCourse.openLearning === "boolean" ? pdCourse.openLearning : undefined,
        }
      : null,
    sessions,
    progressSummary: null,
    raw: {
      progressDetail: progressDetailCall.ok ? progressDetailCall.data : null,
      sessionsList: sessionsListCall.ok ? sessionsListCall.data : null,
    },
    traces,
  });
});

app.get("/api/lms/sessions/:sessionId", async (req: Request, res: Response) => {
  const sessionId = String(req.params.sessionId);
  const client = createLmsClient(req);
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  const [lessonsCall, sessionCall, contentCall] = await Promise.all([
    traceCall(
      {
        label: "Lessons by Session",
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.LESSONS_BY_SESSION(sessionId),
      },
      () => client.getLessonsBySession(sessionId)
    ),
    traceCall(
      {
        label: "Session By ID",
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.SESSION_BY_ID(sessionId),
      },
      () => client.getSessionById(sessionId)
    ),
    traceCall(
      {
        label: "Session Content",
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.SESSION_CONTENT(sessionId),
      },
      () => client.getSessionContent(sessionId)
    ),
  ]);

  const traces = [lessonsCall.trace, sessionCall.trace, contentCall.trace];
  const anyOk = lessonsCall.ok || sessionCall.ok || contentCall.ok;

  if (!anyOk) {
    res.status(lessonsCall.status || 502).json({
      ok: false,
      error: lessonsCall.error,
      traces,
    });
    return;
  }

  const normalized = normalizeSessionDetail(sessionId, {
    session: sessionCall.ok ? sessionCall.data : undefined,
    lessons: lessonsCall.ok ? lessonsCall.data : undefined,
    content: contentCall.ok ? contentCall.data : undefined,
  });

  res.json({
    ok: true,
    sessionId,
    lessons: normalized.lessons,
    practices: normalized.practices,
    raw: {
      session: sessionCall.ok ? sessionCall.data : null,
      lessons: lessonsCall.ok ? lessonsCall.data : null,
      content: contentCall.ok ? contentCall.data : null,
    },
    traces,
  });
});

app.get("/api/lms/lessons/:lessonId", async (req: Request, res: Response) => {
  const lessonId = String(req.params.lessonId);
  const client = createLmsClient(req);
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  const studyCall = await traceCall(
    {
      label: "Lesson For Study",
      method: "GET",
      endpoint: API_ENDPOINTS.STUDENT.PROGRESS_LESSON_FOR_STUDY(lessonId),
    },
    () => client.getLessonForStudy(lessonId)
  );

  const detailCall = await traceCall(
    {
      label: "Lesson Detail",
      method: "GET",
      endpoint: API_ENDPOINTS.STUDENT.LESSON_BY_ID(lessonId),
    },
    () => client.getLessonById(lessonId)
  );

  const traces = [studyCall.trace, detailCall.trace];
  if (!studyCall.ok && !detailCall.ok) {
    res.status(studyCall.status || 502).json({
      ok: false,
      error: studyCall.error || detailCall.error,
      traces,
    });
    return;
  }

  const mergedRaw =
    studyCall.ok &&
    detailCall.ok &&
    studyCall.data &&
    detailCall.data &&
    typeof studyCall.data === "object" &&
    typeof detailCall.data === "object"
      ? {
          ...(detailCall.data as Record<string, unknown>),
          ...(studyCall.data as Record<string, unknown>),
        }
      : studyCall.ok
        ? studyCall.data
        : detailCall.ok
          ? detailCall.data
          : null;

  res.json({
    ok: true,
    lessonId,
    lesson: normalizeLesson(mergedRaw),
    raw: {
      study: studyCall.ok ? studyCall.data : null,
      detail: detailCall.ok ? detailCall.data : null,
    },
    traces,
  });
});

app.get("/api/lms/quizzes/:quizId", async (req: Request, res: Response) => {
  const quizId = String(req.params.quizId);
  const client = createLmsClient(req);
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  const result = await traceCall(
    {
      label: "Quiz Detail",
      method: "GET",
      endpoint: API_ENDPOINTS.STUDENT.QUIZ_BY_ID(quizId),
    },
    () => client.getQuizById(quizId)
  );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    quiz: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

// ----------------------------------------------------------------------------
// AI Quiz Solver Endpoints (Gemini / OpenAI-Compatible / Ollama Local)
// ----------------------------------------------------------------------------

app.post("/api/ai/models", async (req: Request, res: Response) => {
  const aiConfig = req.body?.aiConfig as AiConfig | undefined;
  if (!aiConfig || !aiConfig.provider) {
    res.status(400).json({ ok: false, error: "Thiếu cấu hình AI (aiConfig)." });
    return;
  }
  try {
    const result = await listAiModels(aiConfig);
    res.json(result);
  } catch (err: unknown) {
    res.status(502).json({
      ok: false,
      error: err instanceof Error ? err.message : String(err),
    });
  }
});

app.post("/api/ai/test", async (req: Request, res: Response) => {
  const aiConfig = req.body?.aiConfig as AiConfig | undefined;
  if (!aiConfig || !aiConfig.provider) {
    res.status(400).json({ ok: false, error: "Thiếu cấu hình AI (aiConfig)." });
    return;
  }

  try {
    const result = await testAiConnection(aiConfig);
    res.json(result);
  } catch (err: unknown) {
    res.status(502).json({
      ok: false,
      error: err instanceof Error ? err.message : String(err),
    });
  }
});

app.post("/api/ai/solve-quiz", async (req: Request, res: Response) => {
  const { aiConfig, quiz, courseName, lessonName } = req.body ?? {};
  if (!aiConfig || !aiConfig.provider) {
    res.status(400).json({ ok: false, error: "Thiếu cấu hình AI (aiConfig)." });
    return;
  }
  if (!quiz || typeof quiz !== "object") {
    res.status(400).json({ ok: false, error: "Thiếu dữ liệu đề Quiz." });
    return;
  }

  const startedAt = Date.now();
  const id = crypto.randomUUID();
  const timestamp = new Date().toISOString();

  try {
    const solved = await solveQuizWithAi(aiConfig as AiConfig, quiz as QuizInput, {
      courseName: typeof courseName === "string" ? courseName : undefined,
      lessonName: typeof lessonName === "string" ? lessonName : undefined,
    });

    const trace: ApiTraceEntry = {
      id,
      timestamp,
      label: `AI Solve Quiz (${solved.provider}/${solved.usedModel}${solved.fastMode ? " ⚡" : ""}) · ${solved.solvedCount}/${solved.totalQuestions}`,
      method: "POST",
      endpoint: `/api/ai/solve-quiz [${solved.usedModel}]`,
      status: 200,
      ok: solved.missingQuestionIds.length === 0,
      durationMs: solved.durationMs,
      response: {
        usedModel: solved.usedModel,
        attemptedModels: solved.attemptedModels,
        solvedCount: solved.solvedCount,
        totalQuestions: solved.totalQuestions,
        missingQuestionIds: solved.missingQuestionIds,
        missingDetails: solved.missingDetails,
        answers: solved.answers,
        reasons: solved.reasons,
      },
      error:
        solved.missingQuestionIds.length > 0
          ? `AI bỏ sót ${solved.missingQuestionIds.length} câu hỏi.`
          : undefined,
    };

    res.json({
      ok: true,
      ...solved,
      traces: [trace],
    });
  } catch (err: unknown) {
    const message = err instanceof Error ? err.message : String(err);
    const trace: ApiTraceEntry = {
      id,
      timestamp,
      label: `AI Solve Quiz (${aiConfig.provider}/${aiConfig.model || "default"})`,
      method: "POST",
      endpoint: `/api/ai/solve-quiz [${aiConfig.provider}]`,
      status: 502,
      ok: false,
      durationMs: Date.now() - startedAt,
      error: message,
    };
    res.status(502).json({
      ok: false,
      error: message,
      traces: [trace],
    });
  }
});

// ----------------------------------------------------------------------------
// Single-Step Progress Actions & Raw Endpoint Caller
// ----------------------------------------------------------------------------

app.post("/api/lms/actions/open", async (req: Request, res: Response) => {
  const { lessonId } = req.body ?? {};
  if (!lessonId || typeof lessonId !== "string") {
    res.status(400).json({ ok: false, error: "Thiếu lessonId." });
    return;
  }

  const client = createLmsClient(req);
  const result = await traceCall(
    {
      label: `Open Lesson ${lessonId}`,
      method: "POST",
      endpoint: API_ENDPOINTS.STUDENT.PROGRESS_OPEN_LESSON(lessonId),
    },
    () => client.openLesson(lessonId)
  );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    data: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

app.post("/api/lms/actions/video", async (req: Request, res: Response) => {
  const { lessonId, sessionId, courseId, duration, payload } = req.body ?? {};
  if (!lessonId || typeof lessonId !== "string") {
    res.status(400).json({ ok: false, error: "Thiếu lessonId." });
    return;
  }

  const resolvedPayload = interpolatePayload(payload ?? {}, {
    lessonId,
    sessionId,
    courseId,
    duration: typeof duration === "number" ? duration : undefined,
  });

  const client = createLmsClient(req);
  const result = await traceCall(
    {
      label: `Submit Video Progress ${lessonId}`,
      method: "POST",
      endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_VIDEO(lessonId),
      requestBody: resolvedPayload,
    },
    () => client.submitVideoProgress(lessonId, resolvedPayload)
  );

  const videoDone =
    result.ok &&
    result.data &&
    typeof result.data === "object" &&
    Boolean(
      (
        (
          (result.data as Record<string, unknown>).progress as Record<string, unknown> | undefined
        )?.components as Record<string, unknown> | undefined
      )?.video &&
        (
          (
            (
              (result.data as Record<string, unknown>).progress as Record<string, unknown>
            ).components as Record<string, unknown>
          ).video as Record<string, unknown>
        ).done === true
    );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    videoDone,
    warning:
      result.ok && !videoDone
        ? "Server trả HTTP 200 nhưng video.done vẫn là false (bài vừa mới mở cần chờ thêm hoặc có câu hỏi trong video)."
        : undefined,
    resolvedPayload,
    data: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

app.post("/api/lms/actions/reading", async (req: Request, res: Response) => {
  const { lessonId, sessionId, courseId, payload } = req.body ?? {};
  if (!lessonId || typeof lessonId !== "string") {
    res.status(400).json({ ok: false, error: "Thiếu lessonId." });
    return;
  }

  const resolvedPayload = interpolatePayload(payload ?? {}, {
    lessonId,
    sessionId,
    courseId,
  });

  const client = createLmsClient(req);
  const result = await traceCall(
    {
      label: `Submit Reading Progress ${lessonId}`,
      method: "POST",
      endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_READING(lessonId),
      requestBody: resolvedPayload,
    },
    () => client.submitReadingProgress(lessonId, resolvedPayload)
  );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    resolvedPayload,
    data: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

app.post("/api/lms/actions/quiz", async (req: Request, res: Response) => {
  const { lessonId, sessionId, courseId, quizId, payload } = req.body ?? {};
  if (!lessonId || typeof lessonId !== "string") {
    res.status(400).json({ ok: false, error: "Thiếu lessonId." });
    return;
  }

  const resolvedPayload = interpolatePayload(payload ?? {}, {
    lessonId,
    sessionId,
    courseId,
    quizId,
  });

  const client = createLmsClient(req);
  const result = await traceCall(
    {
      label: `Submit Quiz Progress ${lessonId}`,
      method: "POST",
      endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_QUIZ(lessonId),
      requestBody: resolvedPayload,
    },
    () => client.submitQuizProgress(lessonId, resolvedPayload)
  );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    resolvedPayload,
    data: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

app.post("/api/lms/actions/practice", async (req: Request, res: Response) => {
  const { sessionId, practiceId, courseId, payload } = req.body ?? {};
  if (!sessionId || !practiceId) {
    res.status(400).json({ ok: false, error: "Thiếu sessionId hoặc practiceId." });
    return;
  }

  const resolvedPayload = interpolatePayload(payload ?? {}, {
    sessionId: String(sessionId),
    practiceId: String(practiceId),
    courseId,
  });

  const client = createLmsClient(req);
  const result = await traceCall(
    {
      label: `Submit Practice ${practiceId}`,
      method: "POST",
      endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_PRACTICE(
        String(sessionId),
        String(practiceId)
      ),
      requestBody: resolvedPayload,
    },
    () =>
      client.submitPracticeProgress(
        String(sessionId),
        String(practiceId),
        resolvedPayload
      )
  );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    resolvedPayload,
    data: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

app.post("/api/lms/actions/ai-quiz-silent", async (req: Request, res: Response) => {
  const { lessonId, sessionId, courseId, courseName, lessonName, quizId: rawQuizId, aiConfig } =
    req.body ?? {};
  if (!lessonId || typeof lessonId !== "string") {
    res.status(400).json({ ok: false, error: "Thiếu lessonId." });
    return;
  }
  if (!aiConfig || !aiConfig.provider) {
    res.status(400).json({ ok: false, error: "Chưa cấu hình AI ở tab AI Quiz." });
    return;
  }

  const client = createLmsClient(req, { delayMs: 80, maxRequests: 100 });
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  const traces: ApiTraceEntry[] = [];
  let quizId = typeof rawQuizId === "string" && rawQuizId.trim() ? rawQuizId.trim() : undefined;
  let silentRawReading: Record<string, unknown> | null = null;

  // 1. Fetch study detail if quizId missing or to check if reading is still incomplete
  const studyCall = await traceCall(
    {
      label: `Silent AI Quiz · Study Detail`,
      method: "GET",
      endpoint: API_ENDPOINTS.STUDENT.PROGRESS_LESSON_FOR_STUDY(lessonId),
    },
    () => client.getLessonForStudy(lessonId)
  );
  traces.push(studyCall.trace);
  if (studyCall.ok) {
    const norm = normalizeLesson(studyCall.data, 0, sessionId);
    quizId = norm?.quizId ?? quizId;
    const quizLock = isQuizLockedNow(norm?.quizLockedUntil);
    if (quizLock.locked) {
      res.status(429).json({
        ok: false,
        error: `Quiz đang bị server khóa đến ${quizLock.untilText} (hết lượt làm lại) — chờ hết giờ khóa rồi thử lại.`,
        traces,
      });
      return;
    }
    const studyObj =
      studyCall.data && typeof studyCall.data === "object"
        ? (studyCall.data as Record<string, unknown>)
        : {};
    const rawLesson =
      studyObj.lesson && typeof studyObj.lesson === "object"
        ? (studyObj.lesson as Record<string, unknown>)
        : {};
    silentRawReading =
      rawLesson.reading && typeof rawLesson.reading === "object"
        ? (rawLesson.reading as Record<string, unknown>)
        : null;

    // Auto-pass reading first if reading is required and not done yet!
    if (norm?.hasReading && !norm.readingCompleted) {
      const rawReading = silentRawReading;
      const cs =
        rawLesson.completionSettings && typeof rawLesson.completionSettings === "object"
          ? (rawLesson.completionSettings as Record<string, unknown>)
          : {};
      const readingAiGrading =
        cs.reading && typeof cs.reading === "object"
          ? (cs.reading as Record<string, unknown>).aiGrading !== false
          : true;

      const rRes = await completeLessonReading({
        client,
        lessonId,
        lessonName: lessonName || norm.name,
        sessionId: sessionId || norm.sessionId || "",
        courseId,
        courseName,
        labelPrefix: "Auto-Reading",
        rawReading,
        readingAiGrading,
        durationTime: norm.durationTime ?? 600,
        aiConfig: aiConfig as AiConfig,
        aiReady: true,
        isAborted: () => false,
        onEvent: (ev) => {
          if (ev.trace) traces.push(ev.trace as ApiTraceEntry);
        },
      });
      if (!rRes.done) {
        res.status(400).json({
          ok: false,
          error: "Bài đọc vẫn chưa đạt sau khi AI gửi bài đọc — chưa thể nộp Quiz.",
          traces,
        });
        return;
      }
    }
  }

  if (!quizId) {
    res.status(400).json({ ok: false, error: "Không tìm thấy quizId cho bài học này.", traces });
    return;
  }

  // 2. Fetch quiz questions + reading context in parallel
  const [quizCall, silentReadingContext] = await Promise.all([
    traceCall(
      {
        label: `Silent AI Quiz · Get Quiz`,
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.QUIZ_BY_ID(quizId),
      },
      () => client.getQuizById(quizId!)
    ),
    silentRawReading ? extractReadingPlainText(silentRawReading).catch(() => "") : Promise.resolve(""),
  ]);
  traces.push(quizCall.trace);
  if (!quizCall.ok) {
    res.status(quizCall.status || 502).json({ ok: false, error: quizCall.error, traces });
    return;
  }

  // 3. Solve with AI silently (including reading context!)
  const aiStart = Date.now();
  let solved: Awaited<ReturnType<typeof solveQuizWithAi>>;
  try {
    solved = await solveQuizWithAi(aiConfig as AiConfig, quizCall.data as QuizInput, {
      courseName: typeof courseName === "string" ? courseName : undefined,
      lessonName: typeof lessonName === "string" ? lessonName : undefined,
      highAccuracy: true,
      readingContext: silentReadingContext || undefined,
    });
  } catch (err: unknown) {
    const msg = err instanceof Error ? err.message : String(err);
    traces.push({
      id: crypto.randomUUID(),
      timestamp: new Date().toISOString(),
      label: `Silent AI Solve Quiz`,
      method: "POST",
      endpoint: `/api/ai/solve-quiz`,
      status: 502,
      ok: false,
      durationMs: Date.now() - aiStart,
      error: msg,
    });
    res.status(502).json({ ok: false, error: msg, traces });
    return;
  }

  traces.push({
    id: crypto.randomUUID(),
    timestamp: new Date().toISOString(),
    label: `Silent AI Solve (${solved.usedModel}) · ${solved.solvedCount}/${solved.totalQuestions}`,
    method: "POST",
    endpoint: `/api/ai/solve-quiz [${solved.usedModel}]`,
    status: 200,
    ok: solved.missingQuestionIds.length === 0,
    durationMs: solved.durationMs,
    response: {
      usedModel: solved.usedModel,
      solvedCount: solved.solvedCount,
      totalQuestions: solved.totalQuestions,
      missingQuestionIds: solved.missingQuestionIds,
      missingDetails: solved.missingDetails,
    },
  });

  if (solved.missingQuestionIds.length > 0) {
    const detailText = solved.missingDetails?.length
      ? ` [${solved.missingDetails.map((d) => `${d.shortKey}:${d.type}/${d.kind}`).join(", ")}]`
      : "";
    res.status(400).json({
      ok: false,
      error: `AI bỏ sót ${solved.missingQuestionIds.length}/${solved.totalQuestions} câu${detailText} — đã hủy nộp để bảo vệ lượt maxAttempts.`,
      traces,
    });
    return;
  }

  // 4. Submit Quiz immediately
  const submitCall = await traceCall(
    {
      label: `Silent AI Quiz · Submit`,
      method: "POST",
      endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_QUIZ(lessonId),
      requestBody: { answers: solved.answers },
    },
    () => client.submitQuizProgress(lessonId, { answers: solved.answers })
  );
  traces.push(submitCall.trace);

  if (!submitCall.ok) {
    res.status(submitCall.status || 502).json({ ok: false, error: submitCall.error, traces });
    return;
  }

  const dataObj =
    submitCall.data && typeof submitCall.data === "object"
      ? (submitCall.data as Record<string, unknown>)
      : {};
  const resultObj =
    dataObj.result && typeof dataObj.result === "object"
      ? (dataObj.result as Record<string, unknown>)
      : {};

  res.json({
    ok: true,
    usedModel: solved.usedModel,
    score: resultObj.score,
    correctCount: resultObj.correctCount,
    totalCount: resultObj.totalCount,
    passed: resultObj.passed,
    data: submitCall.data,
    traces,
  });
});

app.post("/api/lms/actions/flashcard", async (req: Request, res: Response) => {
  const { deckId, sessionName } = req.body ?? {};
  if (!deckId || typeof deckId !== "string") {
    res.status(400).json({ ok: false, error: "Thiếu flashcardDeckId (deckId)." });
    return;
  }

  const client = createLmsClient(req, { maxRequests: 1000 });
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  const result = await completeFlashcardDeck(client, deckId, {
    labelPrefix: typeof sessionName === "string" && sessionName ? sessionName : `Deck ${deckId.slice(-6)}`,
  });

  res.status(result.ok ? 200 : 502).json(result);
});

app.post("/api/lms/courses/:courseId/flashcards-sync", async (req: Request, res: Response) => {
  const courseId = String(req.params.courseId);
  const { includeLocked = false, delayMs = 150 } = req.body ?? {};

  const client = createLmsClient(req, {
    delayMs: typeof delayMs === "number" && delayMs >= 0 ? delayMs : 150,
    maxRequests: 5000,
  });

  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  res.setHeader("Content-Type", "application/x-ndjson; charset=utf-8");
  res.setHeader("Cache-Control", "no-cache, no-transform");
  res.setHeader("Connection", "keep-alive");
  res.flushHeaders?.();

  let aborted = false;
  res.on("close", () => {
    if (!res.writableEnded) aborted = true;
  });

  const sendEvent = (event: Record<string, unknown>) => {
    if (!res.writableEnded) res.write(`${JSON.stringify(event)}\n`);
  };

  const startedAt = Date.now();
  const [pdRes, slRes] = await Promise.allSettled([
    client.getCourseProgressDetail(courseId),
    client.getSessionsByCourse(courseId),
  ]);

  const sessions = normalizeCourseSessions(courseId, {
    sessionsList: slRes.status === "fulfilled" ? slRes.value : [],
    progressDetail: pdRes.status === "fulfilled" ? pdRes.value : undefined,
  });

  const targetSessions = sessions.filter(
    (s) => Boolean(s.flashcardDeckId) && (includeLocked || !s.locked)
  );

  sendEvent({
    type: "start",
    courseId,
    totalDecks: targetSessions.length,
  });

  let completedDecks = 0;
  let totalCardsMarked = 0;
  let failedDecks = 0;

  for (let i = 0; i < targetSessions.length && !aborted; i += 1) {
    const s = targetSessions[i];
    const deckId = s.flashcardDeckId!;
    sendEvent({
      type: "status",
      index: i,
      total: targetSessions.length,
      sessionId: s.id,
      message: `[${i + 1}/${targetSessions.length}] Đang unlock Flashcard S${s.position} · ${s.name} (${s.flashcardCardCount ?? "?"} thẻ)...`,
    });

    const fcRes = await completeFlashcardDeck(client, deckId, {
      labelPrefix: `S${s.position} · ${s.name}`,
      isAborted: () => aborted,
    });

    totalCardsMarked += fcRes.markedNow;
    if (fcRes.ok) completedDecks += 1;
    else failedDecks += 1;

    const summaryTrace = fcRes.traces[fcRes.traces.length - 1];
    sendEvent({
      type: "deck-done",
      index: i,
      total: targetSessions.length,
      sessionId: s.id,
      deckId,
      knownAfter: fcRes.knownAfter,
      totalCount: fcRes.totalCount,
      markedNow: fcRes.markedNow,
      alreadyCompleted: fcRes.alreadyCompleted,
      ok: fcRes.ok,
      trace: summaryTrace,
    });
  }

  sendEvent({
    type: "done",
    courseId,
    totalDecks: targetSessions.length,
    completedDecks,
    failedDecks,
    totalCardsMarked,
    aborted,
    durationMs: Date.now() - startedAt,
  });
  res.end();
});

app.post("/api/lms/actions/raw", async (req: Request, res: Response) => {
  const { method = "GET", endpointPath, body, requireAuth = true } = req.body ?? {};
  if (!endpointPath || typeof endpointPath !== "string") {
    res.status(400).json({ ok: false, error: "Thiếu endpointPath (ví dụ: /v1/student/profile/me)." });
    return;
  }

  const allowedMethods: HttpMethod[] = ["GET", "POST", "PUT", "PATCH", "DELETE"];
  const normalizedMethod = String(method).toUpperCase() as HttpMethod;
  if (!allowedMethods.includes(normalizedMethod)) {
    res.status(400).json({ ok: false, error: `HTTP method không hợp lệ: ${method}` });
    return;
  }

  const cleanPath = endpointPath.trim();
  if (!cleanPath.startsWith("/")) {
    res.status(400).json({
      ok: false,
      error: "Chỉ cho phép relative path bắt đầu bằng '/' trên LMS baseUrl.",
    });
    return;
  }

  const client = createLmsClient(req);
  const requestBody =
    normalizedMethod === "GET" || body === undefined ? undefined : body;

  const result = await traceCall(
    {
      label: `Raw ${normalizedMethod} ${cleanPath}`,
      method: normalizedMethod,
      endpoint: cleanPath,
      requestBody,
    },
    () =>
      client.request<unknown>(cleanPath, {
        method: normalizedMethod,
        body: requestBody,
        requireAuth: Boolean(requireAuth),
      })
  );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    data: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

// ----------------------------------------------------------------------------
// Sequential Session Unlock Runner (NDJSON Streaming)
// ----------------------------------------------------------------------------

interface UnlockLessonInput {
  id: string;
  name?: string;
  durationTime?: number;
  hasVideo?: boolean;
  hasReading?: boolean;
  hasQuiz?: boolean;
  quizId?: string;
  completed?: boolean;
  videoCompleted?: boolean;
  readingCompleted?: boolean;
  quizCompleted?: boolean;
}

interface UnlockPracticeInput {
  id: string;
  name?: string;
  completed?: boolean;
}

app.post("/api/lms/sessions/:sessionId/unlock-run", async (req: Request, res: Response) => {
  const sessionId = String(req.params.sessionId);
  const {
    courseId,
    courseName,
    flashcardDeckId,
    lessons = [],
    practices = [],
    steps = {},
    skipCompleted = true,
    forceAllLessonSteps = false,
    stopOnError = false,
    delayMs = 50,
    waitForVideoDone = true,
    videoRetryIntervalSec = 5,
    maxVideoWaitSec = 360,
    payloadTemplates = {},
    aiConfig = null,
    useAiForQuiz = false,
  } = req.body ?? {};

  const client = createLmsClient(req, {
    delayMs: typeof delayMs === "number" && delayMs >= 0 ? delayMs : 50,
    maxRequests: 1000,
  });

  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  res.setHeader("Content-Type", "application/x-ndjson; charset=utf-8");
  res.setHeader("Cache-Control", "no-cache, no-transform");
  res.setHeader("Connection", "keep-alive");
  res.flushHeaders?.();

  let aborted = false;
  res.on("close", () => {
    if (!res.writableEnded) {
      aborted = true;
    }
  });

  const sendEvent = (event: Record<string, unknown>) => {
    if (res.writableEnded) return;
    res.write(`${JSON.stringify(event)}\n`);
  };

  const runStartedAt = Date.now();
  let succeeded = 0;
  let failed = 0;
  let skipped = 0;
  let executed = 0;

  const lessonList: UnlockLessonInput[] = Array.isArray(lessons) ? lessons : [];
  const practiceList: UnlockPracticeInput[] = Array.isArray(practices) ? practices : [];

  const stepConfig = {
    fetchStudyDetail: steps.fetchStudyDetail !== false,
    openLesson: steps.openLesson !== false,
    submitVideo: steps.submitVideo !== false,
    submitReading: steps.submitReading !== false,
    submitQuiz: Boolean(steps.submitQuiz),
    submitPractice: Boolean(steps.submitPractice),
    submitFlashcard: steps.submitFlashcard !== false,
  };

  sendEvent({
    type: "start",
    sessionId,
    courseId,
    totalLessons: lessonList.length,
    totalPractices: practiceList.length,
    stepConfig,
    timestamp: new Date().toISOString(),
  });

  let shouldStop = false;

  // SPEED BOOST: Pre-open unlocked incomplete lessons in parallel at t=0 so video timers start immediately!
  const preOpenedIds = new Set<string>();
  const openedAtMap = new Map<string, number>();
  if (stepConfig.openLesson && !aborted) {
    const preTargets = lessonList.filter((l) => l?.id && !(skipCompleted && l.completed));
    if (preTargets.length > 0) {
      // Only pre-open the first lesson (or lessons not explicitly marked locked) in parallel
      const unlockedTargets = preTargets.filter((l, idx) => idx === 0 || !(l as unknown as { locked?: boolean }).locked);
      await Promise.all(
        unlockedTargets.map(async (l) => {
          executed += 1;
          const oRes = await traceCall(
            {
              label: `Pre-Open · ${l.name ?? l.id}`,
              method: "POST",
              endpoint: API_ENDPOINTS.STUDENT.PROGRESS_OPEN_LESSON(l.id),
            },
            () => client.openLesson(l.id)
          );
          if (oRes.ok) {
            succeeded += 1;
            preOpenedIds.add(l.id);
            const rawCreatedAt =
              oRes.data && typeof oRes.data === "object" && typeof (oRes.data as Record<string, unknown>).createdAt === "string"
                ? Date.parse(String((oRes.data as Record<string, unknown>).createdAt))
                : NaN;
            openedAtMap.set(l.id, Number.isFinite(rawCreatedAt) ? rawCreatedAt : Date.now());
            sendEvent({
              type: "step",
              action: "open",
              lessonId: l.id,
              lessonName: l.name ?? l.id,
              trace: oRes.trace,
            });
          } else {
            const kind = classifyTranslateError(oRes.status, oRes.error, oRes.trace.messageCode);
            if (kind === "skip_cleanly") {
              skipped += 1;
            } else {
              failed += 1;
              sendEvent({
                type: "step",
                action: "open",
                lessonId: l.id,
                lessonName: l.name ?? l.id,
                trace: oRes.trace,
              });
            }
          }
        })
      );
    }
  }

  // SPEED BOOST: Run session Flashcard Deck IN PARALLEL with lessons!
  const sessionFlashcardPromise =
    stepConfig.submitFlashcard && !aborted
      ? (async () => {
          let resolvedDeckId =
            typeof flashcardDeckId === "string" && flashcardDeckId.trim()
              ? flashcardDeckId.trim()
              : undefined;
          if (!resolvedDeckId) {
            try {
              const sDetail = await client.getSessionById(sessionId);
              resolvedDeckId = extractFlashcardDeckId(sDetail);
            } catch {
              // ignore
            }
          }
          if (resolvedDeckId && !aborted) {
            executed += 1;
            const fcRes = await completeFlashcardDeck(client, resolvedDeckId, {
              labelPrefix: `Flashcard`,
              isAborted: () => aborted,
            });
            if (fcRes.ok) succeeded += 1;
            else {
              failed += 1;
              if (stopOnError) shouldStop = true;
            }
            const summaryTrace = fcRes.traces[fcRes.traces.length - 1];
            if (summaryTrace) {
              sendEvent({
                type: "step",
                action: "flashcard",
                sessionId,
                flashcardDeckId: resolvedDeckId,
                knownCount: fcRes.knownAfter,
                totalCount: fcRes.totalCount,
                trace: summaryTrace,
              });
            }
          }
        })()
      : Promise.resolve();

  for (let i = 0; i < lessonList.length && !aborted && !shouldStop; i += 1) {
    const lesson = lessonList[i];
    if (!lesson?.id) continue;

    if (skipCompleted && lesson.completed) {
      skipped += 1;
      sendEvent({
        type: "skip",
        lessonId: lesson.id,
        lessonName: lesson.name ?? lesson.id,
        reason: "Bài học đã hoàn thành (skipCompleted=true)",
        index: i,
        total: lessonList.length,
      });
      continue;
    }

    // If lesson wasn't pre-opened (e.g. sequentially locked behind previous lesson), open it NOW
    if (stepConfig.openLesson && !preOpenedIds.has(lesson.id) && !aborted && !shouldStop) {
      executed += 1;
      const openRes = await traceCall(
        {
          label: `[${i + 1}/${lessonList.length}] Open · ${lesson.name ?? lesson.id}`,
          method: "POST",
          endpoint: API_ENDPOINTS.STUDENT.PROGRESS_OPEN_LESSON(lesson.id),
        },
        () => client.openLesson(lesson.id)
      );
      if (openRes.ok) {
        succeeded += 1;
        preOpenedIds.add(lesson.id);
        const rawCreatedAt =
          openRes.data && typeof openRes.data === "object" && typeof (openRes.data as Record<string, unknown>).createdAt === "string"
            ? Date.parse(String((openRes.data as Record<string, unknown>).createdAt))
            : NaN;
        openedAtMap.set(lesson.id, Number.isFinite(rawCreatedAt) ? rawCreatedAt : Date.now());
        sendEvent({
          type: "step",
          action: "open",
          lessonId: lesson.id,
          lessonName: lesson.name ?? lesson.id,
          index: i,
          total: lessonList.length,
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
            lessonId: lesson.id,
            lessonName: lesson.name ?? lesson.id,
            reason: `Bỏ qua tự động (${openRes.error})`,
            index: i,
            total: lessonList.length,
          });
          continue;
        }
        failed += 1;
        if (stopOnError) shouldStop = true;
        sendEvent({
          type: "step",
          action: "open",
          lessonId: lesson.id,
          lessonName: lesson.name ?? lesson.id,
          index: i,
          total: lessonList.length,
          trace: openRes.trace,
        });
      }
    }

    let durationTime = lesson.durationTime;
    let hasVideo = Boolean(lesson.hasVideo);
    let hasReading = Boolean(lesson.hasReading);
    let hasQuiz = Boolean(lesson.hasQuiz);
    let videoCompleted = Boolean(lesson.videoCompleted);
    let readingCompleted = Boolean(lesson.readingCompleted);
    let quizCompleted = Boolean(lesson.quizCompleted);
    let quizId = lesson.quizId;
    let quizLockedUntil: string | undefined;
    let rawReading: Record<string, unknown> | null = null;
    let readingAiGrading = true;
    let videoQuestions: QuizQuestionInput[] = [];
    let existingVideoProgress: Record<string, unknown> | null = null;
    let videoMinWatchPercent = 80;
    let progressCreatedAtMs = openedAtMap.get(lesson.id) ?? Date.now();

    // Step 1: GET /v1/student/progress/lessons/:lessonId
    if (stepConfig.fetchStudyDetail && !aborted && !shouldStop) {
      executed += 1;
      const studyRes = await traceCall(
        {
          label: `[${i + 1}/${lessonList.length}] Study Detail · ${lesson.name ?? lesson.id}`,
          method: "GET",
          endpoint: API_ENDPOINTS.STUDENT.PROGRESS_LESSON_FOR_STUDY(lesson.id),
        },
        () => client.getLessonForStudy(lesson.id)
      );

      if (studyRes.ok) {
        succeeded += 1;
        const studyData =
          studyRes.data && typeof studyRes.data === "object"
            ? (studyRes.data as Record<string, unknown>)
            : {};
        const rawLesson =
          studyData.lesson && typeof studyData.lesson === "object"
            ? (studyData.lesson as Record<string, unknown>)
            : {};
        const rawProg =
          studyData.progress && typeof studyData.progress === "object"
            ? (studyData.progress as Record<string, unknown>)
            : {};
        const rawProgComps =
          rawProg.components && typeof rawProg.components === "object"
            ? (rawProg.components as Record<string, unknown>)
            : {};
        if (rawProgComps.video && typeof rawProgComps.video === "object") {
          existingVideoProgress = rawProgComps.video as Record<string, unknown>;
        }
        if (typeof rawProg.createdAt === "string") {
          const parsed = Date.parse(rawProg.createdAt);
          if (Number.isFinite(parsed)) progressCreatedAtMs = parsed;
        }
        const rawVideo =
          rawLesson.video && typeof rawLesson.video === "object"
            ? (rawLesson.video as Record<string, unknown>)
            : null;
        if (rawVideo && Array.isArray(rawVideo.questions)) {
          videoQuestions = rawVideo.questions as QuizQuestionInput[];
        }
        if (rawLesson.reading && typeof rawLesson.reading === "object") {
          rawReading = rawLesson.reading as Record<string, unknown>;
        }
        const cs =
          rawLesson.completionSettings && typeof rawLesson.completionSettings === "object"
            ? (rawLesson.completionSettings as Record<string, unknown>)
            : {};
        let videoRequired = true;
        let readingRequired = true;
        let quizRequired = true;
        if (cs.video && typeof cs.video === "object") {
          const vObj = cs.video as Record<string, unknown>;
          const mwp = vObj.minWatchPercent;
          if (typeof mwp === "number" && mwp > 0) videoMinWatchPercent = mwp;
          if (vObj.required === false) videoRequired = false;
        }
        if (cs.reading && typeof cs.reading === "object") {
          const rObj = cs.reading as Record<string, unknown>;
          readingAiGrading = rObj.aiGrading !== false;
          if (rObj.required === false) readingRequired = false;
        }
        if (cs.quiz && typeof cs.quiz === "object") {
          if ((cs.quiz as Record<string, unknown>).required === false) quizRequired = false;
        }
        const normalized = normalizeLesson(studyRes.data, i, sessionId);
        if (normalized) {
          durationTime = normalized.durationTime ?? durationTime;
          hasVideo = normalized.hasVideo && videoRequired && normalized.videoRequired !== false;
          hasReading = normalized.hasReading && readingRequired && normalized.readingRequired !== false;
          hasQuiz = normalized.hasQuiz && quizRequired && normalized.quizRequired !== false;
          videoCompleted = normalized.videoCompleted ?? videoCompleted;
          readingCompleted = normalized.readingCompleted ?? readingCompleted;
          quizCompleted = normalized.quizCompleted ?? quizCompleted;
          quizId = normalized.quizId ?? quizId;
          quizLockedUntil = normalized.quizLockedUntil;
          if (skipCompleted && normalized.completed) {
            skipped += 1;
            sendEvent({
              type: "step",
              action: "study",
              lessonId: lesson.id,
              lessonName: lesson.name ?? lesson.id,
              index: i,
              total: lessonList.length,
              trace: studyRes.trace,
            });
            sendEvent({
              type: "skip",
              lessonId: lesson.id,
              lessonName: lesson.name ?? lesson.id,
              reason: "Study detail xác nhận bài học đã COMPLETED",
              index: i,
              total: lessonList.length,
            });
            continue;
          }
        }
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
            lessonId: lesson.id,
            lessonName: lesson.name ?? lesson.id,
            reason: `Bỏ qua tự động (${studyRes.error})`,
            index: i,
            total: lessonList.length,
          });
          continue;
        }
        failed += 1;
        if (stopOnError) shouldStop = true;
      }

      sendEvent({
        type: "step",
        action: "study",
        lessonId: lesson.id,
        lessonName: lesson.name ?? lesson.id,
        index: i,
        total: lessonList.length,
        trace: studyRes.trace,
      });
    }

    const noTypeHint = !hasVideo && !hasReading && !hasQuiz;
    const quizLock = isQuizLockedNow(quizLockedUntil);
    const shouldRunReading =
      stepConfig.submitReading &&
      (forceAllLessonSteps || hasReading || noTypeHint) &&
      !(skipCompleted && readingCompleted && !forceAllLessonSteps) &&
      !aborted &&
      !shouldStop;
    const shouldRunQuiz =
      stepConfig.submitQuiz &&
      (forceAllLessonSteps || hasQuiz) &&
      !(skipCompleted && quizCompleted && !forceAllLessonSteps) &&
      !quizLock.locked &&
      !aborted &&
      !shouldStop;
    const shouldRunVideo =
      stepConfig.submitVideo &&
      (forceAllLessonSteps || hasVideo || noTypeHint) &&
      !(skipCompleted && videoCompleted && !forceAllLessonSteps) &&
      !aborted &&
      !shouldStop;

    if (stepConfig.submitQuiz && hasQuiz && !quizCompleted && quizLock.locked) {
      skipped += 1;
      sendEvent({
        type: "skip",
        lessonId: lesson.id,
        lessonName: lesson.name ?? lesson.id,
        reason: `Quiz đang bị khóa đến ${quizLock.untilText} — bỏ qua`,
        index: i,
        total: lessonList.length,
      });
    }

    // SPEED BOOST: Run Reading + Quiz Chain IN PARALLEL with full Video pipeline (AI Qs + instant Auto-Fix + exact ms 3x wait)!
    const readingPromise = shouldRunReading
      ? completeLessonReading({
          client,
          lessonId: lesson.id,
          lessonName: lesson.name ?? lesson.id,
          sessionId,
          courseId,
          courseName: typeof courseName === "string" ? courseName : undefined,
          labelPrefix: `[${i + 1}/${lessonList.length}]`,
          rawReading,
          readingAiGrading,
          durationTime: durationTime ?? 600,
          progressCreatedAtMs,
          readingTemplate: payloadTemplates.reading,
          aiConfig: (aiConfig as AiConfig | null) ?? null,
          aiReady: Boolean(useAiForQuiz && aiConfig),
          isAborted: () => aborted,
          onEvent: (ev) =>
            sendEvent({
              ...ev,
              index: i,
              total: lessonList.length,
            }),
        }).then((rStats) => {
          executed += rStats.executed;
          succeeded += rStats.succeeded;
          failed += rStats.failed;
          readingCompleted = rStats.done;
        })
      : Promise.resolve();

    const videoFullPromise = shouldRunVideo
      ? completeLessonVideo({
          client,
          lessonId: lesson.id,
          lessonName: lesson.name ?? lesson.id,
          sessionId,
          courseId,
          courseName: typeof courseName === "string" ? courseName : undefined,
          labelPrefix: `[${i + 1}/${lessonList.length}]`,
          durationTime: durationTime ?? 600,
          minWatchPercent: videoMinWatchPercent,
          progressCreatedAtMs,
          videoQuestions,
          existingVideoProgress,
          preSolvedVideoAnswers: null,
          videoTemplate: payloadTemplates.video,
          aiConfig: (aiConfig as AiConfig | null) ?? null,
          aiReady: Boolean(useAiForQuiz && aiConfig),
          waitForVideoDone: waitForVideoDone !== false,
          retryIntervalSec: typeof videoRetryIntervalSec === "number" ? videoRetryIntervalSec : 5,
          maxVideoWaitSec: typeof maxVideoWaitSec === "number" ? maxVideoWaitSec : 360,
          stopOnError: Boolean(stopOnError),
          isAborted: () => aborted,
          onEvent: (ev) =>
            sendEvent({
              ...ev,
              index: i,
              total: lessonList.length,
            }),
        }).then((vRes) => {
          executed += vRes.executed;
          succeeded += vRes.succeeded;
          failed += vRes.failed;
          skipped += vRes.skipped;
          if (vRes.shouldStop) shouldStop = true;
        })
      : Promise.resolve();

    let preSolvedQuiz: Awaited<ReturnType<typeof solveQuizWithAi>> | null = null;
    const quizPreSolvePromise =
      shouldRunQuiz && useAiForQuiz && aiConfig && quizId
        ? (async () => {
            executed += 1;
            const [quizFetchRes, unlockReadingContext] = await Promise.all([
              traceCall(
                {
                  label: `[${i + 1}/${lessonList.length}] Get Quiz · ${lesson.name ?? lesson.id}`,
                  method: "GET",
                  endpoint: API_ENDPOINTS.STUDENT.QUIZ_BY_ID(quizId!),
                },
                () => client.getQuizById(quizId!)
              ),
              rawReading ? extractReadingPlainText(rawReading).catch(() => "") : Promise.resolve(""),
            ]);
            if (quizFetchRes.ok) succeeded += 1;
            else {
              failed += 1;
              if (stopOnError) shouldStop = true;
            }
            sendEvent({
              type: "step",
              action: "quiz-fetch",
              lessonId: lesson.id,
              lessonName: lesson.name ?? lesson.id,
              index: i,
              total: lessonList.length,
              trace: quizFetchRes.trace,
            });
            if (!quizFetchRes.ok || aborted || shouldStop) return;

            executed += 1;
            const aiStartedAt = Date.now();
            let solved: Awaited<ReturnType<typeof solveQuizWithAi>> | null = null;
            let aiError: string | undefined;
            try {
              solved = await solveQuizWithAi(
                aiConfig as AiConfig,
                quizFetchRes.data as QuizInput,
                {
                  courseName: typeof courseName === "string" ? courseName : undefined,
                  lessonName: lesson.name,
                  highAccuracy: true,
                  readingContext: unlockReadingContext || undefined,
                }
              );
            } catch (err: unknown) {
              aiError = err instanceof Error ? err.message : String(err);
            }

            const aiOk = Boolean(solved && solved.missingQuestionIds.length === 0);
            if (aiOk) {
              succeeded += 1;
              preSolvedQuiz = solved;
            } else {
              failed += 1;
              if (stopOnError) shouldStop = true;
            }

            sendEvent({
              type: "step",
              action: "quiz-ai",
              lessonId: lesson.id,
              lessonName: lesson.name ?? lesson.id,
              index: i,
              total: lessonList.length,
              trace: {
                id: crypto.randomUUID(),
                timestamp: new Date().toISOString(),
                label: `[${i + 1}/${lessonList.length}] AI Solve Quiz (${solved?.usedModel ?? (aiConfig as AiConfig).model}) · ${lesson.name ?? lesson.id}`,
                method: "POST",
                endpoint: `/api/ai/solve-quiz [${solved?.usedModel ?? (aiConfig as AiConfig).provider}]`,
                status: aiOk ? 200 : 502,
                ok: aiOk,
                durationMs: Date.now() - aiStartedAt,
                response: solved
                  ? {
                      usedModel: solved.usedModel,
                      attemptedModels: solved.attemptedModels,
                      solvedCount: solved.solvedCount,
                      totalQuestions: solved.totalQuestions,
                      missingQuestionIds: solved.missingQuestionIds,
                      missingDetails: solved.missingDetails,
                      answers: solved.answers,
                      reasons: solved.reasons,
                    }
                  : undefined,
                error:
                  aiError ||
                  (solved && solved.missingQuestionIds.length > 0
                    ? `AI bỏ sót ${solved.missingQuestionIds.length}/${solved.totalQuestions} câu${
                        solved.missingDetails?.length
                          ? ` [${solved.missingDetails.map((d) => `${d.shortKey}:${d.type}/${d.kind}`).join(", ")}]`
                          : ""
                      } — hủy nộp để không tốn lượt maxAttempts.`
                    : undefined),
              },
            });
          })()
        : Promise.resolve();

    const readingAndQuizChain = (async () => {
      await Promise.all([readingPromise, quizPreSolvePromise]);

      // Step 4: Submit Quiz ONLY AFTER Reading has passed
      if (shouldRunQuiz && !aborted && !shouldStop) {
        if (useAiForQuiz && aiConfig && quizId) {
          if (preSolvedQuiz && (!hasReading || readingCompleted)) {
            executed += 1;
            const body = { answers: (preSolvedQuiz as Awaited<ReturnType<typeof solveQuizWithAi>>).answers };
            const quizRes = await traceCall(
              {
                label: `[${i + 1}/${lessonList.length}] Submit AI Quiz · ${lesson.name ?? lesson.id}`,
                method: "POST",
                endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_QUIZ(lesson.id),
                requestBody: body,
              },
              () => client.submitQuizProgress(lesson.id, body)
            );
            if (quizRes.ok) {
              succeeded += 1;
              sendEvent({
                type: "step",
                action: "quiz",
                lessonId: lesson.id,
                lessonName: lesson.name ?? lesson.id,
                index: i,
                total: lessonList.length,
                trace: quizRes.trace,
              });
            } else {
              const kind = classifyTranslateError(
                quizRes.status,
                quizRes.error,
                quizRes.trace.messageCode
              );
              if (kind === "skip_cleanly") {
                skipped += 1;
                sendEvent({
                  type: "skip",
                  lessonId: lesson.id,
                  lessonName: lesson.name ?? lesson.id,
                  reason: `Bỏ qua Quiz (${quizRes.error})`,
                  index: i,
                  total: lessonList.length,
                });
              } else {
                failed += 1;
                if (stopOnError) shouldStop = true;
                sendEvent({
                  type: "step",
                  action: "quiz",
                  lessonId: lesson.id,
                  lessonName: lesson.name ?? lesson.id,
                  index: i,
                  total: lessonList.length,
                  trace: quizRes.trace,
                });
              }
            }
          }
        } else {
          executed += 1;
          const body = interpolatePayload(payloadTemplates.quiz ?? {}, {
            lessonId: lesson.id,
            sessionId,
            courseId,
            quizId,
          });
          const quizRes = await traceCall(
            {
              label: `[${i + 1}/${lessonList.length}] Quiz · ${lesson.name ?? lesson.id}`,
              method: "POST",
              endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_QUIZ(lesson.id),
              requestBody: body,
            },
            () => client.submitQuizProgress(lesson.id, body)
          );
          if (quizRes.ok) succeeded += 1;
          else {
            failed += 1;
            if (stopOnError) shouldStop = true;
          }
          sendEvent({
            type: "step",
            action: "quiz",
            lessonId: lesson.id,
            lessonName: lesson.name ?? lesson.id,
            index: i,
            total: lessonList.length,
            trace: quizRes.trace,
          });
        }
      }
    })();

    await Promise.all([readingAndQuizChain, videoFullPromise]);
  }

  await sessionFlashcardPromise;

  // Practices in session
  if (stepConfig.submitPractice && !aborted && !shouldStop) {
    for (let pIdx = 0; pIdx < practiceList.length && !aborted && !shouldStop; pIdx += 1) {
      const practice = practiceList[pIdx];
      if (!practice?.id) continue;
      if (skipCompleted && practice.completed) {
        skipped += 1;
        sendEvent({
          type: "skip",
          practiceId: practice.id,
          lessonName: practice.name ?? practice.id,
          reason: "Practice đã hoàn thành",
        });
        continue;
      }

      executed += 1;
      const body = interpolatePayload(payloadTemplates.practice ?? {}, {
        sessionId,
        practiceId: practice.id,
        courseId,
      });
      const pracRes = await traceCall(
        {
          label: `Practice · ${practice.name ?? practice.id}`,
          method: "POST",
          endpoint: API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_PRACTICE(sessionId, practice.id),
          requestBody: body,
        },
        () => client.submitPracticeProgress(sessionId, practice.id, body)
      );
      if (pracRes.ok) succeeded += 1;
      else {
        failed += 1;
        if (stopOnError) shouldStop = true;
      }
      sendEvent({
        type: "step",
        action: "practice",
        practiceId: practice.id,
        lessonName: practice.name ?? practice.id,
        trace: pracRes.trace,
      });
    }
  }

  sendEvent({
    type: "done",
    sessionId,
    executed,
    succeeded,
    failed,
    skipped,
    aborted,
    stoppedOnError: shouldStop,
    durationMs: Date.now() - runStartedAt,
  });

  res.end();
});

// ----------------------------------------------------------------------------
// Full Course Auto-Sync & Sequential Auto-Progress Runner (NDJSON Streaming)
// ----------------------------------------------------------------------------

app.post("/api/lms/courses/:courseId/sync-run", async (req: Request, res: Response) => {
  const courseId = String(req.params.courseId);
  const {
    courseName,
    maxSessions = 0,
    includeCompletedFlashcards = true,
    steps = {},
    waitForVideoDone = true,
    videoRetryIntervalSec = 5,
    maxVideoWaitSec = 360,
    stopOnError = false,
    delayMs = 50,
    payloadTemplates = {},
    aiConfig = null,
    useAiForQuiz = true,
  } = req.body ?? {};

  const client = createLmsClient(req, {
    delayMs: typeof delayMs === "number" && delayMs >= 0 ? delayMs : 50,
    maxRequests: 5000,
  });

  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  await runCourseAutoSync(req, res, client, {
    courseId,
    courseName: typeof courseName === "string" ? courseName : undefined,
    maxSessions: typeof maxSessions === "number" ? maxSessions : 0,
    includeCompletedFlashcards: includeCompletedFlashcards !== false,
    steps: {
      openLesson: steps.openLesson !== false,
      submitVideo: steps.submitVideo !== false,
      submitReading: steps.submitReading !== false,
      submitQuiz: steps.submitQuiz !== false,
      submitPractice: Boolean(steps.submitPractice),
      submitFlashcard: steps.submitFlashcard !== false,
    },
    waitForVideoDone: waitForVideoDone !== false,
    videoRetryIntervalSec:
      typeof videoRetryIntervalSec === "number" ? videoRetryIntervalSec : 5,
    maxVideoWaitSec:
      typeof maxVideoWaitSec === "number" ? maxVideoWaitSec : 360,
    stopOnError: Boolean(stopOnError),
    payloadTemplates: payloadTemplates ?? {},
    aiConfig: aiConfig ?? null,
    useAiForQuiz: useAiForQuiz !== false,
  });
});

// ----------------------------------------------------------------------------
// Multi-Course Parallel Unlock Runner (NDJSON Streaming — overlaps video timers across courses!)
// ----------------------------------------------------------------------------

app.post("/api/lms/courses/multi-sync-run", async (req: Request, res: Response) => {
  const {
    courses = [],
    maxSessions = 1,
    includeCompletedFlashcards = true,
    steps = {},
    waitForVideoDone = true,
    videoRetryIntervalSec = 5,
    maxVideoWaitSec = 360,
    stopOnError = false,
    delayMs = 50,
    payloadTemplates = {},
    aiConfig = null,
    useAiForQuiz = true,
  } = req.body ?? {};

  const targetCourses = Array.isArray(courses)
    ? (courses as Array<{ courseId?: string; courseName?: string }>).filter(
        (c) => typeof c?.courseId === "string" && c.courseId.trim()
      )
    : [];

  if (targetCourses.length === 0) {
    res.status(400).json({ ok: false, error: "Chọn ít nhất 1 khóa học để chạy song song." });
    return;
  }

  const checkClient = createLmsClient(req);
  if (!checkClient.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  res.setHeader("Content-Type", "application/x-ndjson; charset=utf-8");
  res.setHeader("Cache-Control", "no-cache, no-transform");
  res.setHeader("Connection", "keep-alive");
  res.flushHeaders?.();

  let aborted = false;
  res.on("close", () => {
    if (!res.writableEnded) aborted = true;
  });

  const sendEvent = (event: Record<string, unknown>) => {
    if (res.writableEnded) return;
    res.write(`${JSON.stringify(event)}\n`);
  };

  const startedAt = Date.now();
  sendEvent({
    type: "multi-start",
    courses: targetCourses,
    timestamp: new Date().toISOString(),
  });

  await Promise.all(
    targetCourses.map(async (tc) => {
      const courseId = tc.courseId!.trim();
      const courseName = typeof tc.courseName === "string" ? tc.courseName : courseId;
      const client = createLmsClient(req, {
        delayMs: typeof delayMs === "number" && delayMs >= 0 ? delayMs : 50,
        maxRequests: 3000,
      });
      try {
        await runCourseAutoSync(
          req,
          res,
          client,
          {
            courseId,
            courseName,
            maxSessions: typeof maxSessions === "number" ? maxSessions : 1,
            includeCompletedFlashcards: includeCompletedFlashcards !== false,
            steps: {
              openLesson: steps.openLesson !== false,
              submitVideo: steps.submitVideo !== false,
              submitReading: steps.submitReading !== false,
              submitQuiz: steps.submitQuiz !== false,
              submitPractice: Boolean(steps.submitPractice),
              submitFlashcard: steps.submitFlashcard !== false,
            },
            waitForVideoDone: waitForVideoDone !== false,
            videoRetryIntervalSec:
              typeof videoRetryIntervalSec === "number" ? videoRetryIntervalSec : 5,
            maxVideoWaitSec:
              typeof maxVideoWaitSec === "number" ? maxVideoWaitSec : 360,
            stopOnError: Boolean(stopOnError),
            payloadTemplates: payloadTemplates ?? {},
            aiConfig: aiConfig ?? null,
            useAiForQuiz: useAiForQuiz !== false,
          },
          {
            sendEvent: (ev) => sendEvent({ ...ev, courseId, courseName }),
            isAborted: () => aborted,
          }
        );
      } catch (err) {
        sendEvent({
          type: "status",
          courseId,
          courseName,
          message: `[${courseName}] Lỗi: ${err instanceof Error ? err.message : String(err)}`,
        });
      }
    })
  );

  sendEvent({
    type: "multi-done",
    totalCourses: targetCourses.length,
    aborted,
    durationMs: Date.now() - startedAt,
  });
  res.end();
});

// ----------------------------------------------------------------------------
// LMS Homework Viewer, AI Solution Solver (with AI-0 / 0đ Striker) & GitHub PAT Pusher
// ----------------------------------------------------------------------------

app.get("/api/lms/sessions/:sessionId/homeworks", async (req: Request, res: Response) => {
  const sessionId = String(req.params.sessionId);
  const client = createLmsClient(req);
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  const [hwCall, subsCall, orderOptCall] = await Promise.all([
    traceCall(
      {
        label: `Homework Session ${sessionId.slice(-6)}`,
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.HOMEWORK_BY_SESSION(sessionId),
      },
      () => client.getHomeworkBySession(sessionId)
    ),
    traceCall(
      {
        label: `Homework Submissions ${sessionId.slice(-6)}`,
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.HOMEWORK_SUBMISSIONS(sessionId),
      },
      () => client.getHomeworkSubmissions(sessionId)
    ),
    traceCall(
      {
        label: `Homework Order Options ${sessionId.slice(-6)}`,
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.HOMEWORK_ORDER_OPTIONS(sessionId),
      },
      () => client.getHomeworkOrderOptions(sessionId)
    ),
  ]);

  const traces = [hwCall.trace, subsCall.trace, orderOptCall.trace];
  if (!hwCall.ok) {
    res.status(hwCall.status || 502).json({
      ok: false,
      error: hwCall.error,
      traces,
    });
    return;
  }

  const rawData =
    hwCall.data && typeof hwCall.data === "object"
      ? (hwCall.data as Record<string, unknown>)
      : {};
  const rawItems = Array.isArray(rawData.items) ? rawData.items : [];
  const submissions = subsCall.ok && Array.isArray(subsCall.data) ? subsCall.data : [];

  const items = rawItems
    .filter((x): x is Record<string, unknown> => Boolean(x && typeof x === "object"))
    .map((item) => {
      const description = typeof item.description === "string" ? item.description : "";
      const sanitized = sanitizeHomeworkDescription(description);
      const starterUrls = extractGithubStarterUrls(description);
      return {
        ...item,
        id: String(item.id ?? item._id ?? ""),
        sanitized,
        starterUrls,
      };
    });

  const orderData =
    orderOptCall.ok && orderOptCall.data && typeof orderOptCall.data === "object"
      ? (orderOptCall.data as Record<string, unknown>)
      : null;

  res.json({
    ok: true,
    sessionId,
    items,
    progress: rawData.progress ?? null,
    canOrder: Boolean(rawData.canOrder),
    sessionResult: rawData.sessionResult ?? null,
    defaultDueAt: typeof rawData.defaultDueAt === "string" ? rawData.defaultDueAt : null,
    submissions,
    orderOptions: orderData && Array.isArray(orderData.items) ? orderData.items : [],
    traces,
  });
});

app.get("/api/lms/courses/:courseId/homeworks-scan", async (req: Request, res: Response) => {
  const courseId = String(req.params.courseId);
  const client = createLmsClient(req, { delayMs: 40, maxRequests: 500 });
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token." });
    return;
  }

  const [pdCall, slCall] = await Promise.all([
    traceCall(
      {
        label: "HW Scan · Progress Detail",
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.PROGRESS_COURSE_DETAIL(courseId),
      },
      () => client.getCourseProgressDetail(courseId)
    ),
    traceCall(
      {
        label: "HW Scan · Sessions",
        method: "GET",
        endpoint: API_ENDPOINTS.STUDENT.SESSIONS_BY_COURSE(courseId),
      },
      () => client.getSessionsByCourse(courseId)
    ),
  ]);

  const sessions = normalizeCourseSessions(courseId, {
    progressDetail: pdCall.ok ? pdCall.data : undefined,
    sessionsList: slCall.ok ? slCall.data : undefined,
  });

  // Scan unlocked sessions (and practice sessions) in concurrent batches of 5
  const candidateSessions = sessions.filter((s) => !s.locked);
  const results: Array<{
    sessionId: string;
    sessionName: string;
    position: number;
    totalCount: number;
    submittedCount: number;
    progressPct: number;
    canOrder: boolean;
    defaultDueAt: string | null;
    closed: boolean;
    sessionResultStatus: string | null;
  }> = [];

  const BATCH = 5;
  for (let i = 0; i < candidateSessions.length; i += BATCH) {
    const slice = candidateSessions.slice(i, i + BATCH);
    const batchRes = await Promise.all(
      slice.map(async (s) => {
        try {
          const data = (await client.getHomeworkBySession(s.id)) as Record<string, unknown> | null;
          if (!data || typeof data !== "object") return null;
          const items = Array.isArray(data.items) ? data.items : [];
          const prog =
            data.progress && typeof data.progress === "object"
              ? (data.progress as Record<string, unknown>)
              : {};
          const sr =
            data.sessionResult && typeof data.sessionResult === "object"
              ? (data.sessionResult as Record<string, unknown>)
              : null;
          const totalCount =
            typeof prog.totalCount === "number" ? prog.totalCount : items.length;
          if (totalCount === 0 && !data.canOrder) return null;
          return {
            sessionId: s.id,
            sessionName: s.name,
            position: s.position,
            totalCount,
            submittedCount: typeof prog.submittedCount === "number" ? prog.submittedCount : 0,
            progressPct: typeof prog.progressPct === "number" ? prog.progressPct : 0,
            canOrder: Boolean(data.canOrder),
            defaultDueAt: typeof data.defaultDueAt === "string" ? data.defaultDueAt : null,
            closed: Boolean(sr?.closedAt),
            sessionResultStatus: typeof sr?.status === "string" ? sr.status : null,
          };
        } catch {
          return null;
        }
      })
    );
    for (const r of batchRes) {
      if (r) results.push(r);
    }
  }

  results.sort((a, b) => b.position - a.position);

  res.json({
    ok: true,
    courseId,
    sessionsWithHomework: results,
    traces: [pdCall.trace, slCall.trace],
  });
});

app.post("/api/lms/homework/submit", async (req: Request, res: Response) => {
  const { sessionId, homeworkId, githubUrl, branch = "main" } = req.body ?? {};
  if (!sessionId || !homeworkId || !githubUrl) {
    res.status(400).json({
      ok: false,
      error: "Thiếu sessionId, homeworkId hoặc githubUrl để nộp bài tập.",
    });
    return;
  }

  const cleanUrl = String(githubUrl).trim();
  if (!/^https?:\/\//i.test(cleanUrl)) {
    res.status(400).json({
      ok: false,
      error: "Đường dẫn bài làm phải bắt đầu bằng https:// hoặc http://",
    });
    return;
  }

  const client = createLmsClient(req);
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token LMS." });
    return;
  }

  // Exact verified Rikkei LMS DTO: { sessionId, homeworkId, githubUrl, branch: "main" }
  const payload = {
    sessionId: String(sessionId),
    homeworkId: String(homeworkId),
    githubUrl: cleanUrl,
    branch: typeof branch === "string" && branch.trim() ? branch.trim() : "main",
  };

  const result = await traceCall(
    {
      label: `Submit Homework ${String(homeworkId).slice(-6)}`,
      method: "POST",
      endpoint: API_ENDPOINTS.STUDENT.HOMEWORK_SUBMIT,
      requestBody: payload,
    },
    () => client.submitHomework(payload)
  );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    data: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

app.post("/api/lms/homework/order", async (req: Request, res: Response) => {
  const { sessionId, homeworkId } = req.body ?? {};
  if (!sessionId || !homeworkId) {
    res.status(400).json({ ok: false, error: "Thiếu sessionId hoặc homeworkId." });
    return;
  }

  const client = createLmsClient(req);
  if (!client.hasCredentials()) {
    res.status(401).json({ ok: false, error: "Chưa cấu hình Access Token LMS." });
    return;
  }

  const payload = { sessionId: String(sessionId), homeworkId: String(homeworkId) };
  const result = await traceCall(
    {
      label: `Order Homework ${String(homeworkId).slice(-6)}`,
      method: "POST",
      endpoint: API_ENDPOINTS.STUDENT.HOMEWORK_ORDER,
      requestBody: payload,
    },
    () => client.orderHomework(payload)
  );

  res.status(result.ok ? 200 : result.status || 502).json({
    ok: result.ok,
    data: result.ok ? result.data : null,
    error: result.ok ? undefined : result.error,
    traces: [result.trace],
  });
});

app.post("/api/ai/solve-homework", async (req: Request, res: Response) => {
  const {
    aiConfig,
    title,
    description,
    courseName,
    sessionName,
    sessionPosition,
    starterFiles,
    existingRepoFiles,
    extraInstruction,
    customStripLines,
  } = req.body ?? {};

  if (!aiConfig || !aiConfig.provider) {
    res.status(400).json({ ok: false, error: "Chưa cấu hình AI ở mục Cài Đặt." });
    return;
  }
  if (!description || typeof description !== "string") {
    res.status(400).json({ ok: false, error: "Thiếu nội dung đề bài tập." });
    return;
  }

  const startedAt = Date.now();
  try {
    const solved = await solveHomeworkWithAi(aiConfig as AiConfig, {
      title: typeof title === "string" ? title : "Bài tập lập trình",
      description,
      courseName: typeof courseName === "string" ? courseName : undefined,
      sessionName: typeof sessionName === "string" ? sessionName : undefined,
      sessionPosition: typeof sessionPosition === "number" ? sessionPosition : undefined,
      starterFiles: Array.isArray(starterFiles)
        ? (starterFiles as GithubFileInput[])
        : undefined,
      existingRepoFiles: Array.isArray(existingRepoFiles)
        ? (existingRepoFiles as GithubFileInput[])
        : undefined,
      extraInstruction: typeof extraInstruction === "string" ? extraInstruction : undefined,
      customStripLines: Array.isArray(customStripLines)
        ? (customStripLines as string[])
        : undefined,
    });

    const trace: ApiTraceEntry = {
      id: crypto.randomUUID(),
      timestamp: new Date().toISOString(),
      label: `AI Solve Homework (${solved.usedModel}) · ${solved.files.length} tệp`,
      method: "POST",
      endpoint: `/api/ai/solve-homework [${solved.usedModel}]`,
      status: 200,
      ok: true,
      durationMs: solved.durationMs,
      response: {
        usedModel: solved.usedModel,
        suggestedRepoName: solved.suggestedRepoName,
        removedPolicyLines: solved.removedPolicyLines,
        files: solved.files.map((f) => ({ path: f.path, length: f.content.length })),
      },
    };

    res.json({ ok: true, ...solved, traces: [trace] });
  } catch (err: unknown) {
    const msg = err instanceof Error ? err.message : String(err);
    res.status(502).json({
      ok: false,
      error: msg,
      traces: [
        {
          id: crypto.randomUUID(),
          timestamp: new Date().toISOString(),
          label: `AI Solve Homework`,
          method: "POST",
          endpoint: `/api/ai/solve-homework`,
          status: 502,
          ok: false,
          durationMs: Date.now() - startedAt,
          error: msg,
        },
      ],
    });
  }
});

app.post("/api/homework/test-python", async (req: Request, res: Response) => {
  const { files = [], testFile } = req.body ?? {};
  if (!Array.isArray(files) || files.length === 0) {
    res.status(400).json({ ok: false, error: "Chưa có tệp nào để chạy kiểm tra Python." });
    return;
  }

  const startedAt = Date.now();
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "rikkei-hw-test-"));
  try {
    const pyFiles: string[] = [];
    let detectedTestFile = typeof testFile === "string" && testFile.trim() ? testFile.trim() : "";

    for (const raw of files.slice(0, 30)) {
      if (!raw || typeof raw !== "object") continue;
      const f = raw as { path?: unknown; content?: unknown };
      const rel = String(f.path ?? "")
        .replace(/\\/g, "/")
        .replace(/^\/+|\/+$/g, "");
      if (!rel || rel.includes("..") || path.isAbsolute(rel)) continue;
      const dest = path.resolve(tmpDir, rel);
      if (!dest.startsWith(tmpDir)) continue;
      fs.mkdirSync(path.dirname(dest), { recursive: true });
      fs.writeFileSync(dest, String(f.content ?? ""), "utf8");
      if (rel.toLowerCase().endsWith(".py")) {
        pyFiles.push(rel);
        if (
          !detectedTestFile &&
          /(?:^|\/)(?:kiem_tra|test_[^/]+|tests)\.py$/i.test(rel)
        ) {
          detectedTestFile = rel;
        }
      }
    }

    if (pyFiles.length === 0) {
      res.json({
        ok: true,
        syntaxOk: true,
        ranTestFile: null,
        exitCode: 0,
        stdout: "Không có tệp .py nào trong danh sách bài làm.",
        stderr: "",
        durationMs: Date.now() - startedAt,
      });
      return;
    }

    const env = {
      ...process.env,
      PYTHONIOENCODING: "utf-8",
      PYTHONUTF8: "1",
    };

    const runPy = async (args: string[]) => {
      try {
        const { stdout, stderr } = await execFileAsync("python", args, {
          cwd: tmpDir,
          timeout: 8_000,
          maxBuffer: 1024 * 1024,
          env,
          windowsHide: true,
        });
        return { exitCode: 0, stdout: String(stdout ?? ""), stderr: String(stderr ?? "") };
      } catch (err: unknown) {
        const e = err as {
          code?: number | string;
          stdout?: string;
          stderr?: string;
          killed?: boolean;
          message?: string;
        };
        return {
          exitCode: typeof e.code === "number" ? e.code : 1,
          stdout: String(e.stdout ?? ""),
          stderr:
            String(e.stderr ?? "") ||
            (e.killed ? "Quá thời gian chạy 8 giây (timeout)." : e.message || String(err)),
        };
      }
    };

    // 1. Syntax check all .py files
    const syntaxRes = await runPy(["-m", "py_compile", ...pyFiles]);
    if (syntaxRes.exitCode !== 0) {
      res.json({
        ok: false,
        syntaxOk: false,
        ranTestFile: null,
        exitCode: syntaxRes.exitCode,
        stdout: syntaxRes.stdout,
        stderr: syntaxRes.stderr,
        durationMs: Date.now() - startedAt,
      });
      return;
    }

    // 2. Run kiem_tra.py (or detected test runner) if present
    if (detectedTestFile) {
      const testRes = await runPy([detectedTestFile]);
      res.json({
        ok: testRes.exitCode === 0,
        syntaxOk: true,
        ranTestFile: detectedTestFile,
        exitCode: testRes.exitCode,
        stdout: testRes.stdout,
        stderr: testRes.stderr,
        durationMs: Date.now() - startedAt,
      });
      return;
    }

    res.json({
      ok: true,
      syntaxOk: true,
      ranTestFile: null,
      exitCode: 0,
      stdout: `Đã kiểm tra cú pháp (py_compile) PASS cho ${pyFiles.length} tệp Python: ${pyFiles.join(", ")}`,
      stderr: "",
      durationMs: Date.now() - startedAt,
    });
  } finally {
    try {
      fs.rmSync(tmpDir, { recursive: true, force: true });
    } catch {
      // ignore cleanup errors
    }
  }
});

app.post("/api/github/folder-files", async (req: Request, res: Response) => {
  const token = String(req.body?.token ?? req.header("x-github-token") ?? "");
  const { owner, repo, branch, folderPath } = req.body ?? {};
  try {
    const result = await fetchGithubRepoFolderFiles(token, {
      owner: String(owner ?? ""),
      repo: String(repo ?? ""),
      branch: typeof branch === "string" ? branch : undefined,
      folderPath: typeof folderPath === "string" ? folderPath : undefined,
    });
    res.json({ ok: true, ...result });
  } catch (err: unknown) {
    res.status(502).json({
      ok: false,
      error: err instanceof Error ? err.message : String(err),
    });
  }
});

app.post("/api/github/folders", async (req: Request, res: Response) => {
  const token = String(req.body?.token ?? req.header("x-github-token") ?? "");
  const { owner, repo, branch } = req.body ?? {};
  try {
    const result = await listGithubFolders(token, {
      owner: String(owner ?? ""),
      repo: String(repo ?? ""),
      branch: typeof branch === "string" ? branch : undefined,
    });
    res.json({ ok: true, ...result });
  } catch (err: unknown) {
    res.status(502).json({
      ok: false,
      error: err instanceof Error ? err.message : String(err),
    });
  }
});

app.post("/api/github/verify", async (req: Request, res: Response) => {
  const token = String(req.body?.token ?? req.header("x-github-token") ?? "");
  try {
    const user = await verifyGithubToken(token);
    res.json({ ok: true, user });
  } catch (err: unknown) {
    res.status(401).json({
      ok: false,
      error: err instanceof Error ? err.message : String(err),
    });
  }
});

app.post("/api/github/repos", async (req: Request, res: Response) => {
  const token = String(req.body?.token ?? req.header("x-github-token") ?? "");
  try {
    const repos = await listGithubRepos(token);
    res.json({ ok: true, repos });
  } catch (err: unknown) {
    res.status(502).json({
      ok: false,
      error: err instanceof Error ? err.message : String(err),
    });
  }
});

app.post("/api/github/create-repo", async (req: Request, res: Response) => {
  const token = String(req.body?.token ?? req.header("x-github-token") ?? "");
  const { name, description, isPrivate = false } = req.body ?? {};
  try {
    const repo = await createGithubRepo(token, {
      name: String(name ?? ""),
      description: typeof description === "string" ? description : undefined,
      isPrivate: Boolean(isPrivate),
    });
    res.json({ ok: true, repo });
  } catch (err: unknown) {
    res.status(502).json({
      ok: false,
      error: err instanceof Error ? err.message : String(err),
    });
  }
});

app.post("/api/github/fetch-starter", async (req: Request, res: Response) => {
  const token = String(req.body?.token ?? req.header("x-github-token") ?? "");
  const url = String(req.body?.url ?? "");
  if (!url) {
    res.status(400).json({ ok: false, error: "Thiếu đường dẫn starter GitHub." });
    return;
  }
  try {
    const result = await fetchGithubStarterFiles(url, token || undefined);
    res.json({ ok: true, ...result });
  } catch (err: unknown) {
    res.status(502).json({
      ok: false,
      error: err instanceof Error ? err.message : String(err),
    });
  }
});

app.post("/api/github/push", async (req: Request, res: Response) => {
  const token = String(req.body?.token ?? req.header("x-github-token") ?? "");
  const { owner, repo, branch, folderPath, commitMessage, files, createIfMissing = true } =
    req.body ?? {};
  const startedAt = Date.now();
  try {
    const pushed = await pushFilesToGithub(token, {
      owner: typeof owner === "string" ? owner : undefined,
      repo: String(repo ?? ""),
      branch: typeof branch === "string" ? branch : undefined,
      folderPath: typeof folderPath === "string" ? folderPath : undefined,
      commitMessage: typeof commitMessage === "string" ? commitMessage : undefined,
      files: Array.isArray(files) ? (files as GithubFileInput[]) : [],
      createIfMissing: createIfMissing !== false,
    });
    res.json({
      ...pushed,
      traces: [
        {
          id: crypto.randomUUID(),
          timestamp: new Date().toISOString(),
          label: `GitHub Push · ${pushed.owner}/${pushed.repo} (${pushed.pushedFiles.length} tệp)`,
          method: "PUT",
          endpoint: pushed.submitUrl,
          status: 200,
          ok: true,
          durationMs: Date.now() - startedAt,
          response: {
            submitUrl: pushed.submitUrl,
            branch: pushed.branch,
            files: pushed.pushedFiles.map((f) => f.path),
          },
        },
      ],
    });
  } catch (err: unknown) {
    const msg = err instanceof Error ? err.message : String(err);
    res.status(502).json({
      ok: false,
      error: msg,
      traces: [
        {
          id: crypto.randomUUID(),
          timestamp: new Date().toISOString(),
          label: `GitHub Push · ${String(repo ?? "")}`,
          method: "PUT",
          endpoint: `https://api.github.com/repos/${String(repo ?? "")}`,
          status: 502,
          ok: false,
          durationMs: Date.now() - startedAt,
          error: msg,
        },
      ],
    });
  }
});

// ----------------------------------------------------------------------------
// Static Frontend (Production build in web/dist)
// ----------------------------------------------------------------------------

if (fs.existsSync(path.join(DIST_DIR, "index.html"))) {
  // Never cache index.html so browser refreshes immediately pick up new Vite hashed bundles
  app.use(
    "/assets",
    express.static(path.join(DIST_DIR, "assets"), {
      maxAge: "365d",
      immutable: true,
    })
  );
  app.use(
    express.static(DIST_DIR, {
      index: false,
      setHeaders: (res) => {
        res.setHeader("Cache-Control", "no-store, no-cache, must-revalidate");
      },
    })
  );
  app.get("*", (req: Request, res: Response) => {
    if (req.path.startsWith("/api/")) {
      res.status(404).json({ ok: false, error: `Route not found: ${req.path}` });
      return;
    }
    res.setHeader("Cache-Control", "no-store, no-cache, must-revalidate");
    res.sendFile(path.join(DIST_DIR, "index.html"));
  });
} else {
  app.get("/", (_req: Request, res: Response) => {
    res.type("html").send(`<!doctype html>
<html><body style="font-family:system-ui;background:#0f172a;color:#e2e8f0;padding:32px">
<h2>Rikkei LMS Session Unlocker — API Bridge Running</h2>
<p>Frontend dev server: <a style="color:#38bdf8" href="http://127.0.0.1:5173">http://127.0.0.1:5173</a></p>
<p>Hoặc chạy <code>npm run build</code> rồi mở lại trang này.</p>
</body></html>`);
  });
}

app.listen(PORT, HOST, () => {
  console.log(`[lms-web-server] Bound to http://${HOST}:${PORT}`);
  console.log(`[lms-web-server] Direct API client: ${API_CLIENT_PATH}`);
  console.log(`[lms-web-server] API .env target:   ${API_ENV_PATH}`);
});
