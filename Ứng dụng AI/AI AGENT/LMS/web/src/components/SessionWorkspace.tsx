import { useState } from "react";
import {
  Bot,
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  Clock,
  FileCode2,
  FileText,
  HelpCircle,
  Layers,
  Loader2,
  Lock,
  Play,
  RefreshCw,
  Square,
  Unlock,
  Video,
  Zap,
} from "lucide-react";
import type {
  CourseMeta,
  CourseSyncConfig,
  CourseSyncRunState,
  MultiCourseProgressItem,
  NormalizedCourse,
  NormalizedLesson,
  NormalizedSession,
  UnlockRunState,
} from "../types";

interface SessionWorkspaceProps {
  course: NormalizedCourse | null;
  courseMeta: CourseMeta | null;
  courseId: string | null;
  sessions: NormalizedSession[];
  loadingCourse: boolean;
  loadingSessionIds: Record<string, boolean>;
  busyActionKey: string | null;
  syncConfig: CourseSyncConfig;
  courseSyncRun: CourseSyncRunState;
  multiSyncRunning: boolean;
  multiSyncItems: MultiCourseProgressItem[];
  selectedMultiCourseIds: Set<string>;
  isAiReady: boolean;
  onChangeSyncConfig: (next: CourseSyncConfig) => void;
  onStartCourseSync: () => void;
  onAbortCourseSync: () => void;
  onStartMultiSync: () => void;
  onAbortMultiSync: () => void;
  onSyncAllFlashcards: () => void;
  syncingFlashcards: boolean;
  unlockRun: UnlockRunState;
  onReloadCourse: () => void;
  onLoadSessionDetail: (sessionId: string) => void;
  onUnlockSession: (session: NormalizedSession) => void;
  onAbortUnlock: () => void;
  onFlashcardAction: (session: NormalizedSession) => void;
  onSilentAiQuiz: (lesson: NormalizedLesson, sessionId: string) => void;
  onOpenQuizModal: (lesson: NormalizedLesson, sessionId: string) => void;
  onOpenSessionHomework: (sessionId: string) => void;
  onOpenSettings: () => void;
}

function formatQuizLockTime(lockedUntil?: string): string | null {
  if (!lockedUntil) return null;
  const ts = Date.parse(lockedUntil);
  if (!Number.isFinite(ts) || ts <= Date.now()) return null;
  return new Date(ts).toLocaleTimeString("vi-VN", { hour12: false });
}

function formatDuration(sec?: number): string | null {
  if (!sec || sec <= 0) return null;
  const mins = Math.floor(sec / 60);
  const rem = Math.round(sec % 60);
  if (mins === 0) return `${rem}s`;
  return rem > 0 ? `${mins}m ${rem}s` : `${mins}m`;
}

export function SessionWorkspace({
  course,
  courseMeta,
  courseId,
  sessions,
  loadingCourse,
  loadingSessionIds,
  busyActionKey,
  syncConfig,
  courseSyncRun,
  multiSyncRunning,
  multiSyncItems,
  selectedMultiCourseIds,
  isAiReady,
  onChangeSyncConfig,
  onStartCourseSync,
  onAbortCourseSync,
  onStartMultiSync,
  onAbortMultiSync,
  onSyncAllFlashcards,
  syncingFlashcards,
  unlockRun,
  onReloadCourse,
  onLoadSessionDetail,
  onUnlockSession,
  onAbortUnlock,
  onFlashcardAction,
  onSilentAiQuiz,
  onOpenQuizModal,
  onOpenSessionHomework,
  onOpenSettings,
}: SessionWorkspaceProps) {
  const [expandedSessions, setExpandedSessions] = useState<Record<string, boolean>>({});
  const [sessionFilter, setSessionFilter] = useState<"all" | "pending" | "done">("all");

  const toggleExpand = (session: NormalizedSession) => {
    const nextOpen = !expandedSessions[session.id];
    setExpandedSessions((prev) => ({ ...prev, [session.id]: nextOpen }));
    if (nextOpen && session.lessons.length === 0 && !loadingSessionIds[session.id]) {
      onLoadSessionDetail(session.id);
    }
  };

  const totalSessions = sessions.length;
  const completedSessions = sessions.filter((s) => s.completed).length;
  const lockedSessions = sessions.filter((s) => s.locked).length;
  const isSequential =
    courseMeta?.accessMode?.toUpperCase() === "SEQUENTIAL" ||
    (lockedSessions > 0 && courseMeta?.openLearning !== true);

  const currentActiveSession = sessions.find((s) => !s.locked && !s.completed) ?? null;
  const anyRunning =
    unlockRun.running || courseSyncRun.running || syncingFlashcards || multiSyncRunning;

  const unlockedFlashcardCount = sessions.filter(
    (s) => !s.locked && Boolean(s.flashcardDeckId)
  ).length;

  const visibleSessions = sessions.filter((s) => {
    if (sessionFilter === "pending") return !s.completed;
    if (sessionFilter === "done") return s.completed;
    return true;
  });

  const overallPct =
    totalSessions > 0 ? Math.round((completedSessions / totalSessions) * 100) : 0;

  return (
    <div className="clean-workspace">
      {/* Multi-Course Parallel Progress Banner (when running 2+ courses simultaneously) */}
      {(multiSyncRunning || multiSyncItems.length > 0) && (
        <section className="hero-card" style={{ borderColor: "var(--purple)" }}>
          <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", gap: 10 }}>
            <div style={{ display: "flex", alignItems: "center", gap: 8, fontWeight: 700 }}>
              {multiSyncRunning ? (
                <Loader2 size={15} className="spin" style={{ color: "var(--purple)" }} />
              ) : (
                <CheckCircle2 size={15} style={{ color: "var(--success)" }} />
              )}
              <span>Unlock Song Song Nhiều Khóa ({multiSyncItems.length} khóa)</span>
            </div>
            {multiSyncRunning && (
              <button type="button" className="btn btn-xs btn-danger" onClick={onAbortMultiSync}>
                <Square size={11} /> Dừng tất cả
              </button>
            )}
          </div>
          <div className="multi-sync-grid">
            {multiSyncItems.map((item) => (
              <div key={item.courseId} className="multi-sync-item">
                <div style={{ display: "flex", justifyContent: "space-between", gap: 6, fontWeight: 600, fontSize: 12.5 }}>
                  <span style={{ overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>
                    {item.courseName}
                  </span>
                  <span
                    className={`badge ${
                      item.done
                        ? item.hasWarning
                          ? "badge-warning"
                          : "badge-success"
                        : "badge-accent"
                    }`}
                  >
                    {item.completedSessions}/{item.totalSessions} (+{item.sessionsCompletedNow})
                  </span>
                </div>
                <div
                  style={{
                    fontSize: 11.5,
                    color: item.waitingMessage || item.hasWarning
                      ? "var(--warning)"
                      : "var(--text-secondary)",
                    marginTop: 4,
                  }}
                >
                  {item.waitingMessage || item.status}
                </div>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* Course Header & 1-Click Turbo Unlock Bar */}
      {courseId && (
        <section className="hero-card">
          <div className="hero-top">
            <div style={{ minWidth: 0, flex: 1 }}>
              <div style={{ display: "flex", alignItems: "center", gap: 8, flexWrap: "wrap" }}>
                <h2 style={{ margin: 0, fontSize: 16, fontWeight: 700 }}>
                  {course?.name || `Course ${courseId}`}
                </h2>
                {totalSessions > 0 && (
                  <span className="badge badge-success">
                    {completedSessions}/{totalSessions} buổi ({overallPct}%)
                  </span>
                )}
                {lockedSessions > 0 && (
                  <span className="badge">
                    <Lock size={10} /> {lockedSessions} đang khóa
                  </span>
                )}
              </div>

              {totalSessions > 0 && (
                <div className="progress-track" style={{ marginTop: 8, height: 6 }}>
                  <div className="progress-fill" style={{ width: `${overallPct}%` }} />
                </div>
              )}
            </div>

            <div className="btn-group">
              {selectedMultiCourseIds.size >= 2 && (
                <button
                  type="button"
                  className="btn btn-sm"
                  style={{
                    borderColor: "rgba(167, 139, 250, 0.5)",
                    background: "rgba(167, 139, 250, 0.14)",
                    color: "var(--purple)",
                    fontWeight: 600,
                  }}
                  disabled={anyRunning}
                  onClick={onStartMultiSync}
                  title="Chạy song song các khóa đã tick ở cột trái để chồng thời gian chờ video lên nhau (nhanh gấp 2-3x)"
                >
                  <Zap size={13} />
                  Unlock song song ({selectedMultiCourseIds.size} khóa)
                </button>
              )}

              {courseSyncRun.running ? (
                <button type="button" className="btn btn-danger" onClick={onAbortCourseSync}>
                  <Square size={13} /> Dừng UNLOCK
                </button>
              ) : (
                <button
                  type="button"
                  className="btn btn-primary"
                  disabled={anyRunning || sessions.length === 0}
                  onClick={onStartCourseSync}
                >
                  <Zap size={14} />
                  UNLOCK TẤT CẢ
                </button>
              )}

              {unlockedFlashcardCount > 0 && (
                <button
                  type="button"
                  className="btn btn-sm btn-success"
                  disabled={anyRunning}
                  onClick={onSyncAllFlashcards}
                  title="Unlock nhanh toàn bộ bộ Flashcard các buổi đã mở"
                >
                  {syncingFlashcards ? <Loader2 size={13} className="spin" /> : <Layers size={13} />}
                  Flashcard ({unlockedFlashcardCount})
                </button>
              )}

              <button
                type="button"
                className="btn btn-sm"
                onClick={onReloadCourse}
                disabled={loadingCourse}
                title="Tải lại tiến độ mới nhất từ LMS"
              >
                {loadingCourse ? <Loader2 size={13} className="spin" /> : <RefreshCw size={13} />}
              </button>
            </div>
          </div>

          {/* Slim Control Row */}
          <div className="hero-controls">
            <div style={{ display: "flex", alignItems: "center", gap: 10, flexWrap: "wrap" }}>
              <label style={{ display: "inline-flex", alignItems: "center", gap: 6, fontSize: 12, color: "var(--text-secondary)" }}>
                <span>Số buổi/lượt:</span>
                <select
                  className="select"
                  style={{ width: 125, padding: "4px 8px", fontSize: 12 }}
                  value={syncConfig.maxSessions}
                  onChange={(e) =>
                    onChangeSyncConfig({ ...syncConfig, maxSessions: Number(e.target.value) || 0 })
                  }
                >
                  <option value={0}>Tất cả còn lại</option>
                  <option value={1}>1 buổi</option>
                  <option value={3}>3 buổi</option>
                  <option value={5}>5 buổi</option>
                  <option value={10}>10 buổi</option>
                </select>
              </label>

              <label className="check-pill">
                <input
                  type="checkbox"
                  checked={syncConfig.waitForVideoDone}
                  onChange={() =>
                    onChangeSyncConfig({
                      ...syncConfig,
                      waitForVideoDone: !syncConfig.waitForVideoDone,
                    })
                  }
                />
                Chờ chốt video (ngưỡng 3×)
              </label>

              {!isAiReady && (
                <button
                  type="button"
                  className="btn btn-xs btn-ghost"
                  style={{ color: "var(--warning)" }}
                  onClick={onOpenSettings}
                >
                  ⚠ Chưa có AI Key — bấm để nhập
                </button>
              )}
            </div>

            <div className="btn-group">
              <button
                type="button"
                className={`btn btn-xs ${sessionFilter === "all" ? "btn-primary" : ""}`}
                onClick={() => setSessionFilter("all")}
              >
                Tất cả ({totalSessions})
              </button>
              <button
                type="button"
                className={`btn btn-xs ${sessionFilter === "pending" ? "btn-primary" : ""}`}
                onClick={() => setSessionFilter("pending")}
              >
                Chưa xong ({totalSessions - completedSessions})
              </button>
              <button
                type="button"
                className={`btn btn-xs ${sessionFilter === "done" ? "btn-success" : ""}`}
                onClick={() => setSessionFilter("done")}
              >
                Xong ({completedSessions})
              </button>
            </div>
          </div>

          {/* Live Run Progress (Course Sync or Single Session) */}
          {(courseSyncRun.running || courseSyncRun.done) && courseSyncRun.courseId === courseId && (
            <div className="run-status-banner">
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: 8, flexWrap: "wrap" }}>
                <div style={{ display: "flex", alignItems: "center", gap: 8, fontWeight: 600 }}>
                  {courseSyncRun.running ? (
                    <Loader2 size={14} className="spin" style={{ color: "var(--accent)" }} />
                  ) : (
                    <CheckCircle2 size={14} style={{ color: "var(--success)" }} />
                  )}
                  <span>{courseSyncRun.currentSessionLabel || "Đang xử lý..."}</span>
                </div>
                <div className="btn-group">
                  <span className="badge badge-success">+{courseSyncRun.sessionsCompletedNow} buổi</span>
                  <span className="badge">OK: {courseSyncRun.succeeded}</span>
                  {courseSyncRun.failed > 0 && (
                    <span className="badge badge-danger">Lỗi: {courseSyncRun.failed}</span>
                  )}
                  {courseSyncRun.durationMs !== undefined && (
                    <span className="badge">{(courseSyncRun.durationMs / 1000).toFixed(1)}s</span>
                  )}
                </div>
              </div>
              <div style={{ fontSize: 12, color: courseSyncRun.waitingMessage ? "var(--warning)" : "var(--text-secondary)" }}>
                {courseSyncRun.waitingMessage ? (
                  <span style={{ display: "inline-flex", alignItems: "center", gap: 6 }}>
                    <Clock size={12} /> {courseSyncRun.waitingMessage}
                  </span>
                ) : (
                  courseSyncRun.currentStepLabel
                )}
              </div>
            </div>
          )}

          {(unlockRun.running || unlockRun.done) && unlockRun.sessionId && (
            <div className="run-status-banner">
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: 8 }}>
                <div style={{ display: "flex", alignItems: "center", gap: 8, fontWeight: 600 }}>
                  {unlockRun.running ? (
                    <Loader2 size={14} className="spin" style={{ color: "var(--accent)" }} />
                  ) : (
                    <CheckCircle2 size={14} style={{ color: "var(--success)" }} />
                  )}
                  <span>{unlockRun.sessionName}</span>
                </div>
                <div className="btn-group">
                  <span className="badge badge-success">OK: {unlockRun.succeeded}</span>
                  {unlockRun.failed > 0 && <span className="badge badge-danger">Lỗi: {unlockRun.failed}</span>}
                  {unlockRun.durationMs !== undefined && (
                    <span className="badge">{(unlockRun.durationMs / 1000).toFixed(1)}s</span>
                  )}
                  {unlockRun.running && (
                    <button type="button" className="btn btn-xs btn-danger" onClick={onAbortUnlock}>
                      <Square size={10} /> Dừng
                    </button>
                  )}
                </div>
              </div>
              <div style={{ fontSize: 12, color: "var(--text-secondary)" }}>{unlockRun.currentLabel}</div>
            </div>
          )}
        </section>
      )}

      {/* Sessions List */}
      <div className="sessions-scroll">
        {loadingCourse ? (
          <div className="empty-state">
            <Loader2 size={26} className="spin" style={{ color: "var(--accent)" }} />
            <div>Đang tải tiến độ khóa học...</div>
          </div>
        ) : !courseId ? (
          <div className="empty-state">
            <Zap size={36} style={{ opacity: 0.35, color: "var(--accent)" }} />
            <div style={{ fontSize: 15, fontWeight: 700 }}>Chọn một khóa học ở cột trái để bắt đầu</div>
            <div style={{ fontSize: 12.5, color: "var(--text-muted)", maxWidth: 440 }}>
              Bạn có thể tick nhiều khóa học ở cột trái để chạy <b>Unlock song song</b> (chồng thời gian chờ video lên nhau giúp nhanh gấp 2–3×), hoặc chuyển sang tab <b>Bài Tập & GitHub</b> để xem đề, lọc AI-0 và nộp bài.
            </div>
          </div>
        ) : visibleSessions.length === 0 ? (
          <div className="empty-state">
            <div>Không có buổi học nào thuộc mục lọc này.</div>
          </div>
        ) : (
          visibleSessions.map((session) => {
            const isExpanded = Boolean(expandedSessions[session.id]);
            const isLoadingSession = Boolean(loadingSessionIds[session.id]);
            const isThisRunning = unlockRun.running && unlockRun.sessionId === session.id;
            const pct =
              session.progressPercent !== undefined
                ? Math.max(0, Math.min(100, Math.round(session.progressPercent)))
                : session.totalLessons > 0
                  ? Math.round((session.completedLessons / session.totalLessons) * 100)
                  : session.completed
                    ? 100
                    : 0;

            return (
              <div
                key={session.id}
                className={`session-card ${session.locked ? "locked" : ""} ${
                  session.completed ? "completed" : ""
                }`}
              >
                <div className="session-header" onClick={() => toggleExpand(session)}>
                  <div className="session-title-area">
                    {isExpanded ? <ChevronDown size={15} /> : <ChevronRight size={15} />}
                    <span className="session-pos">S{session.position}</span>
                    <div style={{ minWidth: 0, flex: 1 }}>
                      <div className="session-name" title={session.name}>
                        {session.name}
                      </div>
                      <div style={{ display: "flex", alignItems: "center", gap: 6, marginTop: 2, flexWrap: "wrap" }}>
                        <span style={{ fontSize: 11.5, color: "var(--text-muted)" }}>
                          {session.completedLessons}/{session.totalLessons} bài · {pct}%
                        </span>
                        {session.flashcardDeckId && (
                          <span className="badge badge-purple">
                            Flashcard {session.flashcardKnownCount !== undefined
                              ? `${session.flashcardKnownCount}/${session.flashcardCardCount ?? "?"}`
                              : `${session.flashcardCardCount ?? "?"} thẻ`}
                          </span>
                        )}
                      </div>
                    </div>
                  </div>

                  <div className="btn-group" onClick={(e) => e.stopPropagation()}>
                    {session.completed ? (
                      <span className="badge badge-success">
                        <CheckCircle2 size={11} /> Xong
                      </span>
                    ) : session.locked ? (
                      <span className="badge badge-danger">
                        <Lock size={11} /> Khóa
                      </span>
                    ) : (
                      <span className="badge badge-accent">
                        <Unlock size={11} /> Đang mở
                      </span>
                    )}

                    {!session.locked && (
                      <button
                        type="button"
                        className="btn btn-xs"
                        onClick={() => onOpenSessionHomework(session.id)}
                        title="Mở đề bài tập (BTVN) buổi này và nộp qua GitHub"
                      >
                        <FileCode2 size={12} />
                        Bài tập
                      </button>
                    )}

                    {session.flashcardDeckId && !session.locked && (
                      <button
                        type="button"
                        className="btn btn-xs btn-success"
                        disabled={busyActionKey !== null || anyRunning}
                        onClick={() => onFlashcardAction(session)}
                      >
                        {busyActionKey === `flashcard:${session.id}` ? (
                          <Loader2 size={12} className="spin" />
                        ) : (
                          <Layers size={12} />
                        )}
                        Flashcard
                      </button>
                    )}

                    {!(session.locked && isSequential) ? (
                      <button
                        type="button"
                        className="btn btn-xs btn-primary"
                        disabled={anyRunning}
                        onClick={() => {
                          setExpandedSessions((prev) => ({ ...prev, [session.id]: true }));
                          onUnlockSession(session);
                        }}
                      >
                        {isThisRunning ? <Loader2 size={12} className="spin" /> : <Play size={12} />}
                        {session.completed ? "Chạy lại" : "Unlock"}
                      </button>
                    ) : (
                      <span className="badge" style={{ fontSize: 10.5 }}>
                        {currentActiveSession ? `Cần xong S${currentActiveSession.position}` : "Khóa tuần tự"}
                      </span>
                    )}
                  </div>
                </div>

                {isExpanded && (
                  <div className="session-body">
                    {isLoadingSession ? (
                      <div style={{ padding: 10, color: "var(--text-muted)", display: "flex", alignItems: "center", gap: 8 }}>
                        <Loader2 size={14} className="spin" /> Đang tải bài học...
                      </div>
                    ) : session.lessons.length === 0 ? (
                      <div style={{ padding: 8, color: "var(--text-muted)", fontSize: 12 }}>
                        Buổi thực hành / không có bài học lý thuyết. Bấm <b>Bài tập</b> để xem đề BTVN và nộp GitHub.
                      </div>
                    ) : (
                      session.lessons.map((lesson) => {
                        const dur = formatDuration(lesson.durationTime);
                        const lockStr = formatQuizLockTime(lesson.quizLockedUntil);
                        return (
                          <div key={lesson.id} className={`lesson-row ${lesson.completed ? "completed" : ""}`}>
                            <div className="lesson-left">
                              <div style={{ minWidth: 0 }}>
                                <div className="lesson-name">
                                  <span style={{ color: "var(--text-muted)", marginRight: 6 }}>
                                    #{lesson.position}
                                  </span>
                                  {lesson.name}
                                </div>
                                <div className="lesson-sub">
                                  {lesson.completed ? (
                                    <span className="badge badge-success">Hoàn thành</span>
                                  ) : lesson.locked ? (
                                    <span className="badge badge-danger">Đang khóa</span>
                                  ) : (
                                    <span className="badge">Chưa xong</span>
                                  )}
                                  {lesson.hasVideo && (
                                    <span className={`badge ${lesson.videoCompleted ? "badge-success" : "badge-accent"}`}>
                                      <Video size={10} /> Video{dur ? ` ${dur}` : ""}
                                      {lesson.videoCompleted ? " ✓" : " ✗"}
                                    </span>
                                  )}
                                  {lesson.hasReading && (
                                    <span className={`badge ${lesson.readingCompleted ? "badge-success" : "badge-purple"}`}>
                                      <FileText size={10} /> Bài đọc
                                      {lesson.readingCompleted ? " ✓" : " ✗"}
                                    </span>
                                  )}
                                  {lesson.hasQuiz && (
                                    <span
                                      className={`badge ${
                                        lesson.quizCompleted
                                          ? "badge-success"
                                          : lockStr
                                            ? "badge-danger"
                                            : "badge-warning"
                                      }`}
                                    >
                                      {lockStr ? <Lock size={10} /> : <HelpCircle size={10} />} Quiz
                                      {lesson.quizCompleted ? " ✓" : lockStr ? ` khóa ${lockStr}` : " ✗"}
                                    </span>
                                  )}
                                </div>
                              </div>
                            </div>

                            <div className="btn-group">
                              {lesson.hasQuiz && isAiReady && !lesson.quizCompleted && (
                                <button
                                  type="button"
                                  className="btn btn-xs btn-primary"
                                  disabled={busyActionKey !== null || anyRunning || Boolean(lockStr)}
                                  onClick={() => onSilentAiQuiz(lesson, session.id)}
                                >
                                  {busyActionKey === `ai-quiz:${lesson.id}` ? (
                                    <Loader2 size={11} className="spin" />
                                  ) : (
                                    <Bot size={11} />
                                  )}
                                  AI Quiz
                                </button>
                              )}
                              {lesson.hasQuiz && (
                                <button
                                  type="button"
                                  className="btn btn-xs"
                                  disabled={busyActionKey !== null || anyRunning}
                                  onClick={() => onOpenQuizModal(lesson, session.id)}
                                >
                                  <HelpCircle size={11} />
                                  Mở Quiz
                                </button>
                              )}
                            </div>
                          </div>
                        );
                      })
                    )}
                  </div>
                )}
              </div>
            );
          })
        )}
      </div>
    </div>
  );
}
