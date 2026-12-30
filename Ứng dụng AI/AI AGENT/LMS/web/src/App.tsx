import { useCallback, useEffect, useRef, useState } from "react";
import {
  Bot,
  FileCode2,
  Github,
  Loader2,
  Settings,
  ShieldCheck,
  UserCheck,
  X,
  Zap,
} from "lucide-react";
import {
  fetchCourseDetail,
  fetchCourses,
  fetchSessionDetail,
  getHealth,
  listGithubReposApi,
  loadEnvTokens,
  refreshAuthToken,
  runFlashcardAction,
  runSilentAiQuizAction,
  saveEnvTokens,
  streamCourseAutoSync,
  streamCourseFlashcardsSync,
  streamMultiCourseSync,
  streamUnlockSession,
  verifyGithubTokenApi,
  verifyToken,
} from "./api";
import { CourseSidebar } from "./components/CourseSidebar";
import { HomeworkWorkspace } from "./components/HomeworkWorkspace";
import { LogDrawer } from "./components/LogDrawer";
import { QuizModal } from "./components/QuizModal";
import { SessionWorkspace } from "./components/SessionWorkspace";
import { SettingsPanel } from "./components/SettingsPanel";
import { DEFAULT_PAYLOAD_TEMPLATES, DEFAULT_UNLOCK_STEPS, tryParseJsonObject } from "./presets";
import type {
  AiConfig,
  ApiEnvStatus,
  ApiTraceEntry,
  ConnectionConfig,
  CourseMeta,
  CourseSyncConfig,
  CourseSyncRunState,
  GithubConfig,
  GithubRepoSummary,
  GithubUserInfo,
  MultiCourseProgressItem,
  NormalizedCourse,
  NormalizedLesson,
  NormalizedPractice,
  NormalizedSession,
  StudentProfile,
  UnlockRunState,
} from "./types";

const STORAGE_KEYS = {
  config: "rikkei_unlocker_config_v1",
  ai: "rikkei_unlocker_ai_v1",
  courseSync: "rikkei_unlocker_course_sync_v3",
  github: "rikkei_unlocker_github_v1",
};

const DEFAULT_CONFIG: ConnectionConfig = {
  accessToken: "",
  refreshToken: "",
  baseUrl: "https://lms-student.rikkei.edu.vn",
  delayMs: 50,
};

const DEFAULT_AI_CONFIG: AiConfig = {
  provider: "gemini",
  apiKey: "",
  baseUrl: "https://generativelanguage.googleapis.com/v1beta",
  model: "auto-fastest",
  autoSubmitInModal: false,
  fastMode: true,
  autoFallback: true,
};

const DEFAULT_GITHUB_CONFIG: GithubConfig = {
  token: "",
  defaultRepo: "",
  defaultBranch: "main",
  defaultFolder: "",
};

const DEFAULT_COURSE_SYNC_CONFIG: CourseSyncConfig = {
  maxSessions: 0,
  waitForVideoDone: true,
  videoRetryIntervalSec: 5,
  maxVideoWaitSec: 360,
  autoWatchEnabled: false,
  autoWatchIntervalSec: 60,
  autoRunOnNewSession: true,
};

const INITIAL_COURSE_SYNC_RUN: CourseSyncRunState = {
  running: false,
  courseId: null,
  currentSessionLabel: "",
  currentStepLabel: "",
  sessionsProcessed: 0,
  sessionsCompletedNow: 0,
  completedTotal: 0,
  totalSessions: 0,
  executed: 0,
  succeeded: 0,
  failed: 0,
  skipped: 0,
  waitingMessage: null,
  done: false,
  aborted: false,
};

const INITIAL_RUN_STATE: UnlockRunState = {
  running: false,
  sessionId: null,
  sessionName: "",
  totalLessons: 0,
  currentIndex: 0,
  currentLabel: "",
  executed: 0,
  succeeded: 0,
  failed: 0,
  skipped: 0,
  done: false,
  aborted: false,
};

function readStorage<T>(key: string, fallback: T): T {
  try {
    const raw = localStorage.getItem(key);
    if (!raw) return fallback;
    return { ...fallback, ...JSON.parse(raw) };
  } catch {
    return fallback;
  }
}

function getDefaultParsedTemplates() {
  const v = tryParseJsonObject(DEFAULT_PAYLOAD_TEMPLATES.video);
  const r = tryParseJsonObject(DEFAULT_PAYLOAD_TEMPLATES.reading);
  const q = tryParseJsonObject(DEFAULT_PAYLOAD_TEMPLATES.quiz);
  const p = tryParseJsonObject(DEFAULT_PAYLOAD_TEMPLATES.practice);
  return {
    video: v.ok ? v.value : { watchPercent: 100, watchedSeconds: "{{duration}}", answers: [] },
    reading: r.ok ? r.value : { answers: [] },
    quiz: q.ok ? q.value : { answers: [] },
    practice: p.ok ? p.value : { answers: [], isCompleted: true },
  };
}

type AppTab = "unlock" | "homework" | "settings";

export default function App() {
  const [activeTab, setActiveTab] = useState<AppTab>("unlock");
  const [config, setConfig] = useState<ConnectionConfig>(() =>
    readStorage(STORAGE_KEYS.config, DEFAULT_CONFIG)
  );
  const [aiConfig, setAiConfig] = useState<AiConfig>(() => {
    const saved = readStorage(STORAGE_KEYS.ai, DEFAULT_AI_CONFIG);
    if (
      saved.provider === "gemini" &&
      (saved.model === "gemini-2.5-pro" || saved.model === "gemini-2.0-flash")
    ) {
      return { ...saved, model: "auto-fastest", fastMode: true, autoFallback: true };
    }
    return saved;
  });
  const [githubConfig, setGithubConfig] = useState<GithubConfig>(() =>
    readStorage(STORAGE_KEYS.github, DEFAULT_GITHUB_CONFIG)
  );
  const [syncConfig, setSyncConfig] = useState<CourseSyncConfig>(() =>
    readStorage(STORAGE_KEYS.courseSync, DEFAULT_COURSE_SYNC_CONFIG)
  );

  const isAiReady =
    aiConfig.provider === "ollama"
      ? Boolean(aiConfig.baseUrl.trim() && aiConfig.model.trim())
      : Boolean(aiConfig.apiKey.trim() && aiConfig.model.trim());

  const [envStatus, setEnvStatus] = useState<ApiEnvStatus | null>(null);
  const [profile, setProfile] = useState<StudentProfile | null>(null);
  const [githubUser, setGithubUser] = useState<GithubUserInfo | null>(null);
  const [githubRepos, setGithubRepos] = useState<GithubRepoSummary[]>([]);

  const [courses, setCourses] = useState<NormalizedCourse[]>([]);
  const [selectedCourseId, setSelectedCourseId] = useState<string | null>(null);
  const [sidebarCollapsed, setSidebarCollapsed] = useState<boolean>(() => {
    try {
      return localStorage.getItem("lms_sidebar_collapsed") === "1";
    } catch {
      return false;
    }
  });
  useEffect(() => {
    try {
      localStorage.setItem("lms_sidebar_collapsed", sidebarCollapsed ? "1" : "0");
    } catch {
      // ignore
    }
  }, [sidebarCollapsed]);

  const [selectedMultiCourseIds, setSelectedMultiCourseIds] = useState<Set<string>>(new Set());
  const [homeworkSessionTarget, setHomeworkSessionTarget] = useState<string | null>(null);

  const [courseMeta, setCourseMeta] = useState<CourseMeta | null>(null);
  const [sessions, setSessions] = useState<NormalizedSession[]>([]);

  const [verifying, setVerifying] = useState(false);
  const [refreshing, setRefreshing] = useState(false);
  const [savingEnv, setSavingEnv] = useState(false);
  const [loadingCourses, setLoadingCourses] = useState(false);
  const [loadingCourseDetail, setLoadingCourseDetail] = useState(false);
  const [loadingSessionIds, setLoadingSessionIds] = useState<Record<string, boolean>>({});
  const [busyActionKey, setBusyActionKey] = useState<string | null>(null);

  const [courseSyncRun, setCourseSyncRun] = useState<CourseSyncRunState>(INITIAL_COURSE_SYNC_RUN);
  const [multiSyncRunning, setMultiSyncRunning] = useState(false);
  const [multiSyncItems, setMultiSyncItems] = useState<MultiCourseProgressItem[]>([]);
  const [syncingFlashcards, setSyncingFlashcards] = useState(false);
  const [unlockRun, setUnlockRun] = useState<UnlockRunState>(INITIAL_RUN_STATE);

  const courseSyncAbortRef = useRef<AbortController | null>(null);
  const multiSyncAbortRef = useRef<AbortController | null>(null);
  const abortRef = useRef<AbortController | null>(null);

  const [logs, setLogs] = useState<ApiTraceEntry[]>([]);
  const [fx8dEnabled, setFx8dEnabled] = useState(true);
  const shellRef = useRef<HTMLDivElement | null>(null);
  const [toast, setToast] = useState<{ kind: "info" | "success" | "error"; text: string } | null>(
    null
  );

  // Silky-smooth 8D cursor-reactive spatial spotlight (--mx, --my)
  useEffect(() => {
    if (!fx8dEnabled) return;
    let rafId = 0;
    const onMove = (e: MouseEvent) => {
      if (rafId) return;
      rafId = requestAnimationFrame(() => {
        rafId = 0;
        const el = shellRef.current;
        if (el) {
          el.style.setProperty("--mx", `${e.clientX}px`);
          el.style.setProperty("--my", `${e.clientY}px`);
        }
      });
    };
    window.addEventListener("mousemove", onMove, { passive: true });
    return () => {
      window.removeEventListener("mousemove", onMove);
      if (rafId) cancelAnimationFrame(rafId);
    };
  }, [fx8dEnabled]);
  const [quizModal, setQuizModal] = useState<{
    lesson: NormalizedLesson;
    sessionId: string;
  } | null>(null);

  const showToast = useCallback((kind: "info" | "success" | "error", text: string) => {
    setToast({ kind, text });
  }, []);

  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(null), 4800);
    return () => clearTimeout(t);
  }, [toast]);

  const appendTraces = useCallback((traces?: ApiTraceEntry[]) => {
    if (!traces || traces.length === 0) return;
    setLogs((prev) => [...traces.slice().reverse(), ...prev].slice(0, 200));
  }, []);

  // Persist user settings in localStorage
  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEYS.config, JSON.stringify(config));
    } catch {
      // ignore
    }
  }, [config]);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEYS.ai, JSON.stringify(aiConfig));
    } catch {
      // ignore
    }
  }, [aiConfig]);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEYS.github, JSON.stringify(githubConfig));
    } catch {
      // ignore
    }
  }, [githubConfig]);

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEYS.courseSync, JSON.stringify(syncConfig));
    } catch {
      // ignore
    }
  }, [syncConfig]);

  // Initial health & silent GitHub token check
  useEffect(() => {
    getHealth()
      .then((res) => {
        if (res.ok) setEnvStatus(res.envStatus);
      })
      .catch(() => {});

    if (githubConfig.token.trim()) {
      Promise.all([
        verifyGithubTokenApi(githubConfig.token),
        listGithubReposApi(githubConfig.token),
      ])
        .then(([uRes, rRes]) => {
          if (uRes.ok && uRes.user) setGithubUser(uRes.user);
          if (rRes.ok && rRes.repos) setGithubRepos(rRes.repos);
        })
        .catch(() => {});
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const handleLoadCourses = useCallback(
    async (activeConfig: ConnectionConfig = config) => {
      if (!activeConfig.accessToken.trim()) return;
      setLoadingCourses(true);
      try {
        const res = await fetchCourses(activeConfig);
        appendTraces(res.traces);
        if (res.ok && res.courses) {
          setCourses(res.courses);
          // Auto-prune 100%-completed courses from multi-course selection
          const completedIds = new Set(
            res.courses
              .filter(
                (c) =>
                  (typeof c.progressPercent === "number" && c.progressPercent >= 100) ||
                  (typeof c.totalSessions === "number" &&
                    c.totalSessions > 0 &&
                    (c.completedSessions ?? 0) >= c.totalSessions)
              )
              .map((c) => c.id)
          );
          if (completedIds.size > 0) {
            setSelectedMultiCourseIds((prev) => {
              let changed = false;
              const next = new Set<string>();
              for (const id of prev) {
                if (completedIds.has(id)) changed = true;
                else next.add(id);
              }
              return changed ? next : prev;
            });
          }
        } else {
          showToast("error", res.error || "Không tải được danh sách khóa học.");
        }
      } catch (err) {
        showToast("error", err instanceof Error ? err.message : String(err));
      } finally {
        setLoadingCourses(false);
      }
    },
    [config, appendTraces, showToast]
  );

  const handleVerify = useCallback(async () => {
    if (!config.accessToken.trim()) {
      setActiveTab("settings");
      showToast("info", "Hãy dán Rikkei LMS Token ở mục Cài Đặt.");
      return;
    }
    setVerifying(true);
    try {
      const res = await verifyToken(config);
      appendTraces(res.traces);
      if (res.ok && res.profile) {
        setProfile(res.profile);
        showToast("success", `Đã xác thực: ${res.profile.fullName}`);
        await handleLoadCourses(config);
      } else {
        setProfile(null);
        showToast("error", res.error || "Token không hợp lệ hoặc đã hết hạn.");
      }
    } catch (err) {
      showToast("error", err instanceof Error ? err.message : String(err));
    } finally {
      setVerifying(false);
    }
  }, [appendTraces, config, handleLoadCourses, showToast]);

  // Auto-verify once on startup if token already saved in localStorage
  const autoVerifiedRef = useRef(false);
  useEffect(() => {
    if (!autoVerifiedRef.current && config.accessToken.trim()) {
      autoVerifiedRef.current = true;
      handleVerify();
    }
  }, [config.accessToken, handleVerify]);

  const handleRefreshToken = async () => {
    setRefreshing(true);
    try {
      const res = await refreshAuthToken(config);
      appendTraces(res.traces);
      if (res.ok && res.accessToken) {
        setConfig((prev) => ({
          ...prev,
          accessToken: res.accessToken!,
          refreshToken: res.refreshToken || prev.refreshToken,
        }));
        showToast("success", "Đã làm mới Access Token!");
      } else {
        showToast("error", res.error || "Làm mới token thất bại.");
      }
    } catch (err) {
      showToast("error", err instanceof Error ? err.message : String(err));
    } finally {
      setRefreshing(false);
    }
  };

  const handleLoadEnv = async () => {
    const res = await loadEnvTokens();
    if (res.ok) {
      setEnvStatus(res.envStatus);
      if (!res.accessToken && !res.refreshToken) {
        showToast("info", "File api/.env chưa có token.");
        return;
      }
      setConfig((prev) => ({
        ...prev,
        accessToken: res.accessToken || prev.accessToken,
        refreshToken: res.refreshToken || prev.refreshToken,
        baseUrl: res.baseUrl || prev.baseUrl,
        delayMs: res.delayMs ?? prev.delayMs,
      }));
      showToast("success", "Đã nạp token từ api/.env.");
    }
  };

  const handleSaveEnv = async () => {
    setSavingEnv(true);
    try {
      const res = await saveEnvTokens(config);
      if (res.ok && res.envStatus) {
        setEnvStatus(res.envStatus);
        showToast("success", "Đã lưu token vào ../api/.env.");
      } else {
        showToast("error", res.error || "Lưu thất bại.");
      }
    } finally {
      setSavingEnv(false);
    }
  };

  const handleClearBrowserSession = () => {
    localStorage.removeItem(STORAGE_KEYS.config);
    setConfig(DEFAULT_CONFIG);
    setProfile(null);
    setCourses([]);
    setSelectedCourseId(null);
    setSessions([]);
    showToast("info", "Đã xóa phiên LMS khỏi trình duyệt.");
  };

  const handleSelectCourse = useCallback(
    async (courseId: string): Promise<NormalizedSession[] | null> => {
      setSelectedCourseId(courseId);
      setHomeworkSessionTarget(null);
      setLoadingCourseDetail(true);
      try {
        const res = await fetchCourseDetail(config, courseId);
        appendTraces(res.traces);
        if (res.ok && res.sessions) {
          setSessions(res.sessions);
          setCourseMeta(res.courseMeta ?? null);
          return res.sessions;
        }
        setSessions([]);
        showToast("error", res.error || "Không tải được tiến độ khóa học.");
        return null;
      } catch (err) {
        showToast("error", err instanceof Error ? err.message : String(err));
        return null;
      } finally {
        setLoadingCourseDetail(false);
      }
    },
    [appendTraces, config, showToast]
  );

  const handleLoadSessionDetail = useCallback(
    async (
      sessionId: string
    ): Promise<{ lessons: NormalizedLesson[]; practices: NormalizedPractice[] } | null> => {
      setLoadingSessionIds((prev) => ({ ...prev, [sessionId]: true }));
      try {
        const res = await fetchSessionDetail(config, sessionId);
        appendTraces(res.traces);
        if (res.ok) {
          const loadedLessons = res.lessons ?? [];
          const loadedPractices = res.practices ?? [];
          setSessions((prev) =>
            prev.map((s) => {
              if (s.id !== sessionId) return s;
              const existingById = new Map(s.lessons.map((l) => [l.id, l]));
              const mergedLessons: NormalizedLesson[] =
                loadedLessons.length > 0
                  ? loadedLessons.map((inc) => {
                      const prevL = existingById.get(inc.id);
                      if (!prevL) return inc;
                      return {
                        ...inc,
                        status: prevL.status ?? inc.status,
                        locked: prevL.locked,
                        completed: prevL.completed || inc.completed,
                        durationTime:
                          inc.durationTime && inc.durationTime > 0
                            ? inc.durationTime
                            : prevL.durationTime,
                        hasVideo: prevL.hasVideo || inc.hasVideo,
                        hasReading: prevL.hasReading || inc.hasReading,
                        hasQuiz: prevL.hasQuiz || inc.hasQuiz,
                        quizId: inc.quizId ?? prevL.quizId,
                        videoCompleted: prevL.videoCompleted ?? inc.videoCompleted,
                        readingCompleted: prevL.readingCompleted ?? inc.readingCompleted,
                        quizCompleted: prevL.quizCompleted ?? inc.quizCompleted,
                        quizLockedUntil: prevL.quizLockedUntil ?? inc.quizLockedUntil,
                        flashcardDeckId: inc.flashcardDeckId ?? prevL.flashcardDeckId,
                      };
                    })
                  : s.lessons;
              return {
                ...s,
                lessons: mergedLessons,
                practices: loadedPractices.length > 0 ? loadedPractices : s.practices,
                totalLessons: Math.max(s.totalLessons, mergedLessons.length),
                completedLessons: Math.max(
                  s.completedLessons,
                  mergedLessons.filter((l) => l.completed).length
                ),
              };
            })
          );
          return { lessons: loadedLessons, practices: loadedPractices };
        }
        return null;
      } finally {
        setLoadingSessionIds((prev) => ({ ...prev, [sessionId]: false }));
      }
    },
    [appendTraces, config]
  );

  const selectedCourse = courses.find((c) => c.id === selectedCourseId) ?? null;

  const handleSilentAiQuiz = async (lesson: NormalizedLesson, sessionId: string) => {
    if (!isAiReady) {
      setActiveTab("settings");
      showToast("error", "Chưa nhập AI Key ở mục Cài Đặt.");
      return;
    }
    setBusyActionKey(`ai-quiz:${lesson.id}`);
    try {
      const res = await runSilentAiQuizAction(config, {
        lessonId: lesson.id,
        sessionId,
        courseId: selectedCourseId ?? undefined,
        courseName: selectedCourse?.name ?? courseMeta?.name,
        lessonName: lesson.name,
        quizId: lesson.quizId,
        aiConfig,
      });
      appendTraces(res.traces);
      if (res.ok) {
        showToast(
          res.passed ? "success" : "info",
          `AI (${res.usedModel}) nộp Quiz: ${res.score ?? "?"}% (${res.correctCount ?? "?"}/${res.totalCount ?? "?"})${res.passed ? " — ĐẠT ✓" : ""}`
        );
        if (selectedCourseId) await handleSelectCourse(selectedCourseId);
      } else {
        showToast("error", res.error || "AI giải Quiz thất bại.");
      }
    } finally {
      setBusyActionKey(null);
    }
  };

  const handleFlashcardAction = async (session: NormalizedSession) => {
    if (!session.flashcardDeckId) return;
    setBusyActionKey(`flashcard:${session.id}`);
    try {
      const res = await runFlashcardAction(config, {
        deckId: session.flashcardDeckId,
        sessionName: `S${session.position} · ${session.name}`,
      });
      appendTraces(res.traces);
      if (res.ok) {
        setSessions((prev) =>
          prev.map((s) =>
            s.id === session.id
              ? {
                  ...s,
                  flashcardKnownCount: res.knownAfter ?? s.flashcardCardCount,
                  flashcardCardCount: res.totalCount ?? s.flashcardCardCount,
                }
              : s
          )
        );
        showToast("success", `Flashcard S${session.position}: ${res.knownAfter}/${res.totalCount} thẻ ✓`);
      } else {
        showToast("error", res.error || "Unlock Flashcard thất bại.");
      }
    } finally {
      setBusyActionKey(null);
    }
  };

  const handleSyncAllFlashcards = async () => {
    if (!selectedCourseId || syncingFlashcards) return;
    setSyncingFlashcards(true);
    const controller = new AbortController();
    try {
      let summary = "Đã unlock toàn bộ Flashcard các buổi mở.";
      await streamCourseFlashcardsSync(
        config,
        selectedCourseId,
        (ev) => {
          if (ev.trace) appendTraces([ev.trace]);
          if (ev.type === "deck-done" && ev.sessionId) {
            setSessions((prev) =>
              prev.map((s) =>
                s.id === ev.sessionId
                  ? {
                      ...s,
                      flashcardKnownCount: ev.knownAfter ?? s.flashcardCardCount,
                      flashcardCardCount: ev.totalCount ?? s.flashcardCardCount,
                    }
                  : s
              )
            );
          } else if (ev.type === "done") {
            summary = `Đã xong ${ev.completedDecks}/${ev.totalDecks} bộ Flashcard (+${ev.totalCardsMarked} thẻ).`;
          }
        },
        controller.signal
      );
      showToast("success", summary);
    } finally {
      setSyncingFlashcards(false);
    }
  };

  const handleUnlockSession = async (session: NormalizedSession) => {
    let lessonsToRun = session.lessons;
    let practicesToRun = session.practices;
    if (lessonsToRun.length === 0) {
      const loaded = await handleLoadSessionDetail(session.id);
      if (loaded) {
        lessonsToRun = loaded.lessons;
        practicesToRun = loaded.practices;
      }
    }

    const controller = new AbortController();
    abortRef.current = controller;
    setUnlockRun({
      running: true,
      sessionId: session.id,
      sessionName: session.name,
      totalLessons: lessonsToRun.length,
      currentIndex: 0,
      currentLabel: "Đang khởi chạy song song...",
      executed: 0,
      succeeded: 0,
      failed: 0,
      skipped: 0,
      done: false,
      aborted: false,
    });

    try {
      await streamUnlockSession(
        config,
        {
          sessionId: session.id,
          courseId: selectedCourseId ?? undefined,
          courseName: selectedCourse?.name,
          flashcardDeckId: session.flashcardDeckId,
          lessons: lessonsToRun,
          practices: practicesToRun,
          steps: { ...DEFAULT_UNLOCK_STEPS, submitQuiz: isAiReady },
          payloadTemplates: getDefaultParsedTemplates(),
          aiConfig: isAiReady ? aiConfig : null,
          useAiForQuiz: isAiReady,
        },
        (event) => {
          if (event.type === "step" && event.trace) {
            appendTraces([event.trace]);
            setUnlockRun((prev) => ({
              ...prev,
              currentIndex: event.index ?? prev.currentIndex,
              currentLabel: event.warning ? `${event.trace!.label} — ${event.warning}` : event.trace!.label,
              executed: prev.executed + 1,
              succeeded: prev.succeeded + (event.trace!.ok ? 1 : 0),
              failed: prev.failed + (event.trace!.ok ? 0 : 1),
            }));
          } else if (event.type === "wait" || event.type === "status") {
            setUnlockRun((prev) => ({
              ...prev,
              currentLabel: event.message ?? prev.currentLabel,
            }));
          } else if (event.type === "done") {
            setUnlockRun((prev) => ({
              ...prev,
              running: false,
              done: true,
              aborted: Boolean(event.aborted),
              durationMs: event.durationMs,
              currentLabel: event.aborted ? "Đã dừng." : "Hoàn tất!",
            }));
          }
        },
        controller.signal
      );
      if (selectedCourseId) await handleSelectCourse(selectedCourseId);
    } catch (err) {
      const isAbort = err instanceof DOMException && err.name === "AbortError";
      setUnlockRun((prev) => ({ ...prev, running: false, done: true, aborted: isAbort }));
      if (!isAbort) showToast("error", err instanceof Error ? err.message : String(err));
    } finally {
      abortRef.current = null;
    }
  };

  const handleStartCourseSync = async () => {
    if (!selectedCourseId || courseSyncRun.running || unlockRun.running) return;
    const controller = new AbortController();
    courseSyncAbortRef.current = controller;

    setCourseSyncRun({
      running: true,
      courseId: selectedCourseId,
      currentSessionLabel: "Đang đồng bộ...",
      currentStepLabel: "Khởi chạy pipeline song song...",
      sessionsProcessed: 0,
      sessionsCompletedNow: 0,
      completedTotal: sessions.filter((s) => s.completed).length,
      totalSessions: sessions.length,
      executed: 0,
      succeeded: 0,
      failed: 0,
      skipped: 0,
      waitingMessage: null,
      done: false,
      aborted: false,
    });

    try {
      await streamCourseAutoSync(
        config,
        {
          courseId: selectedCourseId,
          courseName: selectedCourse?.name ?? courseMeta?.name,
          syncConfig,
          steps: { ...DEFAULT_UNLOCK_STEPS, submitQuiz: isAiReady },
          payloadTemplates: getDefaultParsedTemplates(),
          aiConfig: isAiReady ? aiConfig : null,
          useAiForQuiz: isAiReady,
        },
        (event) => {
          if (event.trace) appendTraces([event.trace]);
          if (event.type === "sync" && event.sessions) {
            setSessions(event.sessions);
            if (event.courseMeta) setCourseMeta(event.courseMeta);
            setCourseSyncRun((prev) => ({
              ...prev,
              completedTotal: event.completedSessions ?? prev.completedTotal,
              totalSessions: event.totalSessions ?? prev.totalSessions,
            }));
          } else if (event.type === "session-start") {
            setCourseSyncRun((prev) => ({
              ...prev,
              currentSessionLabel: `S${event.position} · ${event.sessionName}`,
              currentStepLabel: `Đang mở khóa Buổi ${event.position}...`,
              waitingMessage: null,
            }));
          } else if (event.type === "step" && event.trace) {
            setCourseSyncRun((prev) => ({
              ...prev,
              currentStepLabel: event.warning
                ? `${event.trace!.label} — ${event.warning}`
                : event.trace!.label,
              executed: prev.executed + 1,
              succeeded: prev.succeeded + (event.trace!.ok ? 1 : 0),
              failed: prev.failed + (event.trace!.ok ? 0 : 1),
              waitingMessage: null,
            }));
          } else if (event.type === "wait") {
            setCourseSyncRun((prev) => ({
              ...prev,
              waitingMessage: event.message ?? "Đang chờ ngưỡng video...",
            }));
          } else if (event.type === "session-done") {
            setCourseSyncRun((prev) => ({
              ...prev,
              sessionsCompletedNow: prev.sessionsCompletedNow + (event.completed ? 1 : 0),
              waitingMessage: null,
            }));
          } else if (event.type === "done") {
            setCourseSyncRun((prev) => ({
              ...prev,
              running: false,
              done: true,
              aborted: Boolean(event.aborted),
              durationMs: event.durationMs,
              waitingMessage: null,
              currentStepLabel: event.aborted
                ? "Đã dừng theo yêu cầu."
                : `Hoàn tất: xong thêm ${event.sessionsCompletedNow ?? 0} buổi.`,
            }));
          }
        },
        controller.signal
      );
      await handleSelectCourse(selectedCourseId);
      showToast("success", "Đã hoàn tất phiên Unlock!");
    } catch (err) {
      const isAbort = err instanceof DOMException && err.name === "AbortError";
      setCourseSyncRun((prev) => ({ ...prev, running: false, done: true, aborted: isAbort }));
      if (!isAbort) showToast("error", err instanceof Error ? err.message : String(err));
    } finally {
      courseSyncAbortRef.current = null;
    }
  };

  const handleStartMultiSync = async () => {
    const picked = courses.filter((c) => selectedMultiCourseIds.has(c.id));
    if (picked.length < 2 || multiSyncRunning) return;

    const controller = new AbortController();
    multiSyncAbortRef.current = controller;
    setMultiSyncRunning(true);
    setMultiSyncItems(
      picked.map((c) => ({
        courseId: c.id,
        courseName: c.name,
        status: "Đang khởi chạy song song...",
        waitingMessage: null,
        completedSessions: c.completedSessions ?? 0,
        totalSessions: c.totalSessions ?? 0,
        sessionsCompletedNow: 0,
        done: false,
      }))
    );

    try {
      await streamMultiCourseSync(
        config,
        {
          courses: picked.map((c) => ({ courseId: c.id, courseName: c.name })),
          syncConfig: { ...syncConfig, maxSessions: syncConfig.maxSessions || 1 },
          steps: { ...DEFAULT_UNLOCK_STEPS, submitQuiz: isAiReady },
          payloadTemplates: getDefaultParsedTemplates(),
          aiConfig: isAiReady ? aiConfig : null,
          useAiForQuiz: isAiReady,
        },
        (ev) => {
          if (ev.trace) appendTraces([ev.trace]);
          if (ev.courseId) {
            setMultiSyncItems((prev) =>
              prev.map((item) => {
                if (item.courseId !== ev.courseId) return item;
                if (ev.type === "sync") {
                  return {
                    ...item,
                    completedSessions: ev.completedSessions ?? item.completedSessions,
                    totalSessions: ev.totalSessions ?? item.totalSessions,
                  };
                }
                if (ev.type === "wait") {
                  return { ...item, waitingMessage: ev.message ?? item.waitingMessage };
                }
                if (ev.type === "step" && ev.trace) {
                  return { ...item, status: ev.trace.label, waitingMessage: null };
                }
                if (ev.type === "session-done") {
                  return {
                    ...item,
                    sessionsCompletedNow: item.sessionsCompletedNow + (ev.completed ? 1 : 0),
                    waitingMessage: null,
                  };
                }
                if (ev.type === "done") {
                  const completedNow = ev.sessionsCompletedNow ?? 0;
                  const hadIssue = Boolean(
                    ev.quizFailed || ((ev.failed ?? 0) > 0 && completedNow === 0)
                  );
                  return {
                    ...item,
                    done: true,
                    hasWarning: hadIssue,
                    waitingMessage: null,
                    status: hadIssue
                      ? `Chưa hoàn tất (+${completedNow} buổi · Quiz/Lỗi, ${((ev.durationMs ?? 0) / 1000).toFixed(1)}s)`
                      : `Hoàn tất (+${completedNow} buổi, ${((ev.durationMs ?? 0) / 1000).toFixed(1)}s)`,
                  };
                }
                return item;
              })
            );
          }
        },
        controller.signal
      );
      await handleLoadCourses(config);
      if (selectedCourseId) await handleSelectCourse(selectedCourseId);
      showToast("success", `Đã xong Unlock song song ${picked.length} khóa học!`);
    } catch (err) {
      const isAbort = err instanceof DOMException && err.name === "AbortError";
      if (!isAbort) showToast("error", err instanceof Error ? err.message : String(err));
    } finally {
      setMultiSyncRunning(false);
      multiSyncAbortRef.current = null;
    }
  };

  const toggleMultiCourse = (courseId: string) => {
    setSelectedMultiCourseIds((prev) => {
      const next = new Set(prev);
      if (next.has(courseId)) next.delete(courseId);
      else next.add(courseId);
      return next;
    });
  };

  return (
    <div ref={shellRef} className={`app-shell ${fx8dEnabled ? "fx-8d" : ""}`}>
      {/* Spatial 8D Ambient Aurora Orbs + Cursor Spotlight Layer */}
      {fx8dEnabled && (
        <div className="ambient-8d-layer" aria-hidden="true">
          <div className="aurora-orb orb-cyan" />
          <div className="aurora-orb orb-violet" />
          <div className="aurora-orb orb-emerald" />
          <div className="spatial-grid" />
          <div className="cursor-spotlight" />
        </div>
      )}

      {/* Compact Clean 8D Top Navigation Bar */}
      <header className="clean-topbar">
        <div className="brand">
          <div className="brand-icon">
            <Zap size={17} />
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
            <div className="brand-title">Rikkei LMS</div>
            <span className="sig-pill" title="Signature: Fong0706">
              ✦ Fong0706
            </span>
          </div>
        </div>

        <nav className="top-nav-tabs">
          <button
            type="button"
            className={`top-nav-tab ${activeTab === "unlock" ? "active" : ""}`}
            onClick={() => setActiveTab("unlock")}
          >
            <Zap size={14} />
            Unlock Tiến Độ
          </button>
          <button
            type="button"
            className={`top-nav-tab ${activeTab === "homework" ? "active" : ""}`}
            onClick={() => setActiveTab("homework")}
          >
            <FileCode2 size={14} />
            Bài Tập & GitHub
          </button>
          <button
            type="button"
            className={`top-nav-tab ${activeTab === "settings" ? "active" : ""}`}
            onClick={() => setActiveTab("settings")}
          >
            <Settings size={14} />
            Cài Đặt
            {(!profile || !isAiReady || !githubUser) && <span className="dot-warn" />}
          </button>
        </nav>

        <div className="topbar-status-group">
          <button
            type="button"
            className={`btn btn-xs ${fx8dEnabled ? "btn-8d-on" : ""}`}
            onClick={() => setFx8dEnabled((v) => !v)}
            title="Bật/tắt hiệu ứng chiều sâu 8D"
          >
            8D {fx8dEnabled ? "ON" : "OFF"}
          </button>
          {githubUser && (
            <span className="badge badge-purple" title="GitHub đã kết nối">
              <Github size={11} />@{githubUser.login}
            </span>
          )}
          {isAiReady && (
            <span className="badge badge-accent" title={`AI: ${aiConfig.provider}/${aiConfig.model}`}>
              <Bot size={11} /> AI Ready
            </span>
          )}
          {profile ? (
            <span className="badge badge-success">
              <UserCheck size={11} />
              {profile.fullName}
            </span>
          ) : (
            <button
              type="button"
              className="btn btn-xs btn-primary"
              onClick={handleVerify}
              disabled={verifying}
            >
              {verifying ? <Loader2 size={12} className="spin" /> : <ShieldCheck size={12} />}
              Đăng nhập Token
            </button>
          )}
        </div>
      </header>

      {toast && (
        <div
          style={{
            position: "fixed",
            top: 62,
            right: 16,
            zIndex: 90,
            maxWidth: 440,
            boxShadow: "0 12px 32px rgba(0,0,0,0.45)",
          }}
          className={`alert alert-${toast.kind}`}
        >
          <span style={{ flex: 1 }}>{toast.text}</span>
          <button
            type="button"
            className="btn btn-xs btn-ghost"
            style={{ padding: 2 }}
            onClick={() => setToast(null)}
          >
            <X size={13} />
          </button>
        </div>
      )}

      {/* Main 2-Column Workspace */}
      <div className={`clean-body ${activeTab === "settings" ? "full-width" : sidebarCollapsed ? "sidebar-collapsed" : ""}`}>
        {activeTab !== "settings" && (
          <CourseSidebar
            courses={courses}
            selectedCourseId={selectedCourseId}
            selectedMultiCourseIds={selectedMultiCourseIds}
            loading={loadingCourses}
            hasToken={Boolean(config.accessToken.trim())}
            onSelectCourse={handleSelectCourse}
            onToggleMultiCourse={toggleMultiCourse}
            onSelectMultiCourseIds={(ids) => setSelectedMultiCourseIds(new Set(ids))}
            onReloadCourses={() => handleLoadCourses(config)}
            collapsed={sidebarCollapsed}
            onToggleCollapse={() => setSidebarCollapsed((v) => !v)}
          />
        )}

        <main className="clean-main">
          {activeTab === "unlock" && (
            <SessionWorkspace
              course={selectedCourse}
              courseMeta={courseMeta}
              courseId={selectedCourseId}
              sessions={sessions}
              loadingCourse={loadingCourseDetail}
              loadingSessionIds={loadingSessionIds}
              busyActionKey={busyActionKey}
              syncConfig={syncConfig}
              courseSyncRun={courseSyncRun}
              multiSyncRunning={multiSyncRunning}
              multiSyncItems={multiSyncItems}
              selectedMultiCourseIds={selectedMultiCourseIds}
              isAiReady={isAiReady}
              onChangeSyncConfig={setSyncConfig}
              onStartCourseSync={handleStartCourseSync}
              onAbortCourseSync={() => courseSyncAbortRef.current?.abort()}
              onStartMultiSync={handleStartMultiSync}
              onAbortMultiSync={() => multiSyncAbortRef.current?.abort()}
              onSyncAllFlashcards={handleSyncAllFlashcards}
              syncingFlashcards={syncingFlashcards}
              unlockRun={unlockRun}
              onReloadCourse={() => selectedCourseId && handleSelectCourse(selectedCourseId)}
              onLoadSessionDetail={handleLoadSessionDetail}
              onUnlockSession={handleUnlockSession}
              onAbortUnlock={() => abortRef.current?.abort()}
              onFlashcardAction={handleFlashcardAction}
              onSilentAiQuiz={handleSilentAiQuiz}
              onOpenQuizModal={(lesson, sessionId) => setQuizModal({ lesson, sessionId })}
              onOpenSessionHomework={(sid) => {
                setHomeworkSessionTarget(sid);
                setActiveTab("homework");
              }}
              onOpenSettings={() => setActiveTab("settings")}
            />
          )}

          {activeTab === "homework" && (
            <HomeworkWorkspace
              config={config}
              course={selectedCourse}
              courseId={selectedCourseId}
              sessions={sessions}
              initialSessionId={homeworkSessionTarget}
              aiConfig={aiConfig}
              isAiReady={isAiReady}
              githubConfig={githubConfig}
              githubUser={githubUser}
              githubRepos={githubRepos}
              onUpdateGithubRepos={setGithubRepos}
              onOpenSettings={() => setActiveTab("settings")}
              onTraces={appendTraces}
              onToast={showToast}
            />
          )}

          {activeTab === "settings" && (
            <SettingsPanel
              config={config}
              onChangeConfig={setConfig}
              profile={profile}
              envStatus={envStatus}
              verifying={verifying}
              refreshing={refreshing}
              savingEnv={savingEnv}
              onVerify={handleVerify}
              onRefreshToken={handleRefreshToken}
              onLoadEnv={handleLoadEnv}
              onSaveEnv={handleSaveEnv}
              onClearBrowserSession={handleClearBrowserSession}
              aiConfig={aiConfig}
              onChangeAiConfig={setAiConfig}
              isAiReady={isAiReady}
              githubConfig={githubConfig}
              onChangeGithubConfig={setGithubConfig}
              githubUser={githubUser}
              githubRepos={githubRepos}
              onGithubVerified={(u, repos) => {
                setGithubUser(u);
                setGithubRepos(repos);
              }}
            />
          )}
        </main>
      </div>

      {/* Slim Collapsible Footer Log (collapsed by default!) */}
      <LogDrawer logs={logs} onClearLogs={() => setLogs([])} />

      {quizModal && (
        <QuizModal
          config={config}
          aiConfig={aiConfig}
          isAiReady={isAiReady}
          courseName={selectedCourse?.name}
          lesson={quizModal.lesson}
          sessionId={quizModal.sessionId}
          courseId={selectedCourseId ?? undefined}
          autoSolveOnOpen={false}
          onClose={() => setQuizModal(null)}
          onTraces={appendTraces}
          onSubmittedSuccess={() => {
            if (selectedCourseId) handleSelectCourse(selectedCourseId);
          }}
        />
      )}
    </div>
  );
}
