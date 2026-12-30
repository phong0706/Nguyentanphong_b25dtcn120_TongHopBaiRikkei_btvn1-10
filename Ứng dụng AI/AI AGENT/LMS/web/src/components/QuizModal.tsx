import { useCallback, useEffect, useRef, useState, type ReactNode } from "react";
import {
  AlertCircle,
  ArrowLeft,
  ArrowRight,
  Bot,
  CheckCircle2,
  HelpCircle,
  Loader2,
  Lock,
  RotateCcw,
  Send,
  Sparkles,
  X,
} from "lucide-react";
import {
  fetchLessonDetail,
  fetchQuizDetail,
  runSingleAction,
  solveQuizWithAiApi,
} from "../api";
import type {
  AiConfig,
  ApiTraceEntry,
  ConnectionConfig,
  NormalizedLesson,
  QuizAnswerPayload,
} from "../types";

interface QuizOption {
  _id?: string;
  id?: string;
  content?: string;
  text?: string;
}

interface QuizBlock {
  _id?: string;
  id?: string;
  content?: string;
  text?: string;
}

interface QuizBlank {
  _id?: string;
  id?: string;
  index?: number;
  label?: string;
  placeholder?: string;
}

interface QuizPairItem {
  _id?: string;
  id?: string;
  content?: string;
  text?: string;
}

interface QuizQuestion {
  _id?: string;
  id?: string;
  content?: string;
  question?: string;
  type?: string;
  points?: number;
  options?: QuizOption[];
  blocks?: QuizBlock[];
  blanks?: QuizBlank[];
  leftItems?: QuizPairItem[];
  rightItems?: QuizPairItem[];
}

interface QuizData {
  id?: string;
  _id?: string;
  title?: string;
  passThreshold?: number;
  maxAttempts?: number;
  passOnSubmit?: boolean;
  questions?: QuizQuestion[];
}

interface QuizModalProps {
  config: ConnectionConfig;
  aiConfig: AiConfig;
  isAiReady: boolean;
  courseName?: string;
  lesson: NormalizedLesson;
  sessionId: string;
  courseId?: string;
  autoSolveOnOpen?: boolean;
  onClose: () => void;
  onTraces: (traces?: ApiTraceEntry[]) => void;
  onSubmittedSuccess: () => void;
}

function decodeHtmlEntities(input: string): string {
  return input
    .replace(/&nbsp;/gi, " ")
    .replace(/&lt;/gi, "<")
    .replace(/&gt;/gi, ">")
    .replace(/&amp;/gi, "&")
    .replace(/&quot;/gi, '"')
    .replace(/&#39;/gi, "'");
}

function renderRichQuizContent(raw?: string): ReactNode {
  if (!raw) return null;
  // Normalize block HTML tags into newlines & extract markdown/HTML images safely without raw HTML injection
  const normalized = raw
    .replace(/<br\s*\/?>/gi, "\n")
    .replace(/<\/(p|div|li|h[1-6]|pre)>/gi, "\n")
    .replace(/<(p|div|ul|ol|li|h[1-6]|pre|span|strong|em|b|i|u)[^>]*>/gi, "")
    .replace(/<\/(ul|ol|span|strong|em|b|i|u)>/gi, "")
    .replace(/<img[^>]+src=["'](https?:\/\/[^"']+)["'][^>]*>/gi, "\n![]($1)\n")
    .trim();

  const tokenRegex = /!\[([^\]]*)\]\((https?:\/\/[^)\s]+)\)|<code>([\s\S]*?)<\/code>/gi;
  const nodes: ReactNode[] = [];
  let lastIndex = 0;
  let match: RegExpExecArray | null;
  let keyIdx = 0;

  while ((match = tokenRegex.exec(normalized)) !== null) {
    if (match.index > lastIndex) {
      const plain = decodeHtmlEntities(normalized.slice(lastIndex, match.index));
      if (plain) nodes.push(<span key={`t-${keyIdx++}`}>{plain}</span>);
    }
    if (match[2]) {
      const alt = match[1] || "Hình minh họa câu hỏi";
      const src = match[2];
      nodes.push(
        <div key={`img-${keyIdx++}`} style={{ margin: "8px 0" }}>
          <img
            src={src}
            alt={alt}
            style={{
              maxWidth: "100%",
              maxHeight: 260,
              borderRadius: 6,
              border: "1px solid var(--border)",
              background: "#fff",
              display: "block",
            }}
          />
        </div>
      );
    } else if (match[3] !== undefined) {
      nodes.push(
        <code
          key={`c-${keyIdx++}`}
          style={{
            fontFamily: "var(--font-mono)",
            fontSize: "0.92em",
            padding: "1px 5px",
            borderRadius: 4,
            background: "rgba(56, 189, 248, 0.12)",
            border: "1px solid rgba(56, 189, 248, 0.25)",
          }}
        >
          {decodeHtmlEntities(match[3])}
        </code>
      );
    }
    lastIndex = match.index + match[0].length;
  }

  if (lastIndex < normalized.length) {
    const tail = decodeHtmlEntities(normalized.slice(lastIndex));
    if (tail) nodes.push(<span key={`t-${keyIdx++}`}>{tail}</span>);
  }

  return nodes.length > 0 ? nodes : decodeHtmlEntities(normalized);
}

function getQuestionKind(q: QuizQuestion): "choice" | "reorder" | "blank" | "matching" {
  const t = (q.type || "").toUpperCase();
  if (t.includes("REORDER") || t.includes("ORDER") || (q.blocks && q.blocks.length > 0)) {
    return "reorder";
  }
  if (t.includes("MATCH") || (q.leftItems && q.leftItems.length > 0)) {
    return "matching";
  }
  if (t.includes("BLANK") || t.includes("FILL") || (q.blanks && q.blanks.length > 0)) {
    return "blank";
  }
  return "choice";
}

export function QuizModal({
  config,
  aiConfig,
  isAiReady,
  courseName,
  lesson,
  sessionId,
  courseId,
  autoSolveOnOpen = false,
  onClose,
  onTraces,
  onSubmittedSuccess,
}: QuizModalProps) {
  const [loading, setLoading] = useState(true);
  const [solvingAi, setSolvingAi] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [aiNotice, setAiNotice] = useState<string | null>(null);
  const [quiz, setQuiz] = useState<QuizData | null>(null);
  const [attemptMeta, setAttemptMeta] = useState<{
    used?: number;
    bestScore?: number;
    done?: boolean;
    lockedUntil?: string;
  } | null>(null);

  // Answers state by question type
  const [selectedOptions, setSelectedOptions] = useState<Record<string, string[]>>({});
  const [orderedBlocks, setOrderedBlocks] = useState<Record<string, string[]>>({});
  const [blankValues, setBlankValues] = useState<Record<string, string[]>>({});
  const [matchedPairs, setMatchedPairs] = useState<
    Record<string, Record<string, string>>
  >({});

  const [reasons, setReasons] = useState<Record<string, string>>({});
  const [submitResult, setSubmitResult] = useState<{
    score?: number;
    correctCount?: number;
    totalCount?: number;
    passed?: boolean;
    remaining?: number;
    raw?: unknown;
  } | null>(null);

  const autoTriggeredRef = useRef(false);

  useEffect(() => {
    let active = true;
    const load = async () => {
      setLoading(true);
      setError(null);
      try {
        let resolvedQuizId = lesson.quizId;
        const detailRes = await fetchLessonDetail(config, lesson.id);
        onTraces(detailRes.traces);
        if (!active) return;

        if (detailRes.lesson) {
          resolvedQuizId = detailRes.lesson.quizId ?? resolvedQuizId;
          setAttemptMeta({
            used: detailRes.lesson.quizAttempts,
            bestScore: detailRes.lesson.quizBestScore,
            done: detailRes.lesson.quizCompleted,
            lockedUntil: detailRes.lesson.quizLockedUntil,
          });
        }

        if (!resolvedQuizId) {
          setError("Không tìm thấy quizId cho bài học này.");
          setLoading(false);
          return;
        }

        const quizRes = await fetchQuizDetail(config, resolvedQuizId);
        onTraces(quizRes.traces);
        if (!active) return;

        if (!quizRes.ok || !quizRes.quiz) {
          setError(quizRes.error || "Không tải được danh sách câu hỏi Quiz.");
        } else {
          setQuiz(quizRes.quiz as QuizData);
        }
      } catch (err) {
        if (active) setError(err instanceof Error ? err.message : String(err));
      } finally {
        if (active) setLoading(false);
      }
    };
    load();
    return () => {
      active = false;
    };
  }, [config, lesson.id, lesson.quizId, onTraces]);

  const questions = quiz?.questions ?? [];

  const submitAnswersList = useCallback(
    async (answers: QuizAnswerPayload[]) => {
      setSubmitting(true);
      setError(null);
      try {
        const res = await runSingleAction(config, "quiz", {
          lessonId: lesson.id,
          sessionId,
          courseId,
          quizId: quiz?.id ?? quiz?._id ?? lesson.quizId,
          payload: { answers },
        });
        onTraces(res.traces);

        if (!res.ok) {
          setError(res.error || "Nộp quiz thất bại.");
        } else {
          const data = (res.data ?? {}) as Record<string, unknown>;
          const resultObj = (data.result ?? {}) as Record<string, unknown>;
          const attemptObj = (data.attempt ?? {}) as Record<string, unknown>;
          setSubmitResult({
            score: typeof resultObj.score === "number" ? resultObj.score : undefined,
            correctCount:
              typeof resultObj.correctCount === "number" ? resultObj.correctCount : undefined,
            totalCount:
              typeof resultObj.totalCount === "number" ? resultObj.totalCount : undefined,
            passed: typeof resultObj.passed === "boolean" ? resultObj.passed : undefined,
            remaining:
              typeof attemptObj.remaining === "number" ? attemptObj.remaining : undefined,
            raw: res.data,
          });
          setAttemptMeta((prev) => ({
            ...prev,
            used: typeof attemptObj.used === "number" ? attemptObj.used : prev?.used,
            bestScore:
              typeof resultObj.score === "number"
                ? Math.max(prev?.bestScore ?? 0, resultObj.score)
                : prev?.bestScore,
            done: typeof resultObj.passed === "boolean" ? resultObj.passed : prev?.done,
          }));
          onSubmittedSuccess();
        }
      } catch (err) {
        setError(err instanceof Error ? err.message : String(err));
      } finally {
        setSubmitting(false);
      }
    },
    [config, courseId, lesson.id, lesson.quizId, onSubmittedSuccess, onTraces, quiz, sessionId]
  );

  const handleAiSolve = useCallback(
    async (autoSubmitAfter: boolean) => {
      if (!quiz) return;
      if (!isAiReady) {
        setError(
          "Chưa cấu hình AI API Key. Hãy mở tab 'AI Quiz' ở cột bên phải để nhập Gemini/OpenAI API key hoặc chọn Ollama Local."
        );
        return;
      }

      setSolvingAi(true);
      setError(null);
      setAiNotice(null);
      try {
        const res = await solveQuizWithAiApi({
          aiConfig,
          quiz,
          courseName,
          lessonName: lesson.name,
        });
        onTraces(res.traces);

        if (!res.ok || !res.answers) {
          setError(res.error || "AI không giải được Quiz.");
          return;
        }

        const nextOptions: Record<string, string[]> = {};
        const nextOrdered: Record<string, string[]> = {};
        const nextBlanks: Record<string, string[]> = {};
        const nextPairs: Record<string, Record<string, string>> = {};

        for (const a of res.answers) {
          if (a.selectedOptionIds && a.selectedOptionIds.length > 0) {
            nextOptions[a.questionId] = a.selectedOptionIds;
          }
          if (a.orderedBlockIds && a.orderedBlockIds.length > 0) {
            nextOrdered[a.questionId] = a.orderedBlockIds;
          }
          if (a.blankAnswers && a.blankAnswers.length > 0) {
            nextBlanks[a.questionId] = a.blankAnswers.map((b) =>
              typeof b === "string" ? b : b.value
            );
          }
          if (a.matchedPairs && a.matchedPairs.length > 0) {
            nextPairs[a.questionId] = Object.fromEntries(
              a.matchedPairs.map((p) => [p.leftId, p.rightId])
            );
          }
        }

        setSelectedOptions(nextOptions);
        setOrderedBlocks(nextOrdered);
        setBlankValues(nextBlanks);
        setMatchedPairs(nextPairs);
        setReasons(res.reasons ?? {});

        const usedName = res.usedModel || res.model || aiConfig.model;
        const skippedTries = (res.attemptedModels ?? []).filter((a) => !a.ok).length;
        const missingCount = res.missingQuestionIds?.length ?? 0;
        if (missingCount > 0) {
          setAiNotice(
            `AI (${usedName}) đã giải ${res.solvedCount}/${res.totalQuestions} câu (${res.durationMs}ms). Còn ${missingCount} câu thiếu — hãy bổ sung thủ công trước khi nộp!`
          );
          return;
        }

        setAiNotice(
          `AI (${usedName}${skippedTries > 0 ? ` · auto-fallback qua ${skippedTries} model bận` : ""}) đã giải đủ ${res.solvedCount}/${res.totalQuestions} câu trong ${((res.durationMs ?? 0) / 1000).toFixed(1)}s.`
        );

        if (autoSubmitAfter) {
          await submitAnswersList(res.answers);
        }
      } catch (err) {
        setError(err instanceof Error ? err.message : String(err));
      } finally {
        setSolvingAi(false);
      }
    },
    [aiConfig, courseName, isAiReady, lesson.name, onTraces, quiz, submitAnswersList]
  );

  useEffect(() => {
    if (
      !loading &&
      quiz &&
      autoSolveOnOpen &&
      isAiReady &&
      !autoTriggeredRef.current
    ) {
      autoTriggeredRef.current = true;
      handleAiSolve(aiConfig.autoSubmitInModal);
    }
  }, [loading, quiz, autoSolveOnOpen, isAiReady, aiConfig.autoSubmitInModal, handleAiSolve]);

  const toggleOption = (questionId: string, optionId: string, isMulti: boolean) => {
    setSelectedOptions((prev) => {
      const current = prev[questionId] ?? [];
      if (!isMulti) {
        return { ...prev, [questionId]: [optionId] };
      }
      const exists = current.includes(optionId);
      return {
        ...prev,
        [questionId]: exists
          ? current.filter((id) => id !== optionId)
          : [...current, optionId],
      };
    });
  };

  const appendBlock = (questionId: string, blockId: string) => {
    setOrderedBlocks((prev) => {
      const curr = prev[questionId] ?? [];
      if (curr.includes(blockId)) return prev;
      return { ...prev, [questionId]: [...curr, blockId] };
    });
  };

  const removeBlock = (questionId: string, blockId: string) => {
    setOrderedBlocks((prev) => ({
      ...prev,
      [questionId]: (prev[questionId] ?? []).filter((id) => id !== blockId),
    }));
  };

  const moveBlock = (questionId: string, index: number, delta: -1 | 1) => {
    setOrderedBlocks((prev) => {
      const curr = [...(prev[questionId] ?? [])];
      const nextIdx = index + delta;
      if (nextIdx < 0 || nextIdx >= curr.length) return prev;
      const tmp = curr[index];
      curr[index] = curr[nextIdx];
      curr[nextIdx] = tmp;
      return { ...prev, [questionId]: curr };
    });
  };

  const isQuestionAnswered = (q: QuizQuestion, idx: number): boolean => {
    const qId = q._id ?? q.id ?? String(idx);
    const kind = getQuestionKind(q);
    if (kind === "reorder") {
      const expected = q.blocks?.length ?? 0;
      return expected > 0 && (orderedBlocks[qId]?.length ?? 0) === expected;
    }
    if (kind === "blank") {
      const vals = blankValues[qId] ?? [];
      return vals.some((v) => v.trim().length > 0);
    }
    if (kind === "matching") {
      const expected = q.leftItems?.length ?? 0;
      const map = matchedPairs[qId] ?? {};
      return expected > 0 && Object.values(map).filter(Boolean).length === expected;
    }
    return (selectedOptions[qId]?.length ?? 0) > 0;
  };

  const answeredCount = questions.filter((q, idx) => isQuestionAnswered(q, idx)).length;

  const handleManualSubmit = () => {
    const answers: QuizAnswerPayload[] = questions.map((q, idx) => {
      const qId = q._id ?? q.id ?? String(idx);
      const kind = getQuestionKind(q);
      if (kind === "reorder") {
        return {
          questionId: qId,
          selectedOptionIds: [],
          orderedBlockIds: orderedBlocks[qId] ?? [],
          blankAnswers: [],
          matchedPairs: [],
        };
      }
      if (kind === "blank") {
        return {
          questionId: qId,
          selectedOptionIds: [],
          orderedBlockIds: [],
          blankAnswers: blankValues[qId] ?? [],
          matchedPairs: [],
        };
      }
      if (kind === "matching") {
        const map = matchedPairs[qId] ?? {};
        return {
          questionId: qId,
          selectedOptionIds: [],
          orderedBlockIds: [],
          blankAnswers: [],
          matchedPairs: Object.entries(map)
            .filter(([, rightId]) => Boolean(rightId))
            .map(([leftId, rightId]) => ({ leftId, rightId })),
        };
      }
      return {
        questionId: qId,
        selectedOptionIds: selectedOptions[qId] ?? [],
        orderedBlockIds: [],
        blankAnswers: [],
        matchedPairs: [],
      };
    });
    submitAnswersList(answers);
  };

  const remainingAttempts =
    quiz?.maxAttempts !== undefined && attemptMeta?.used !== undefined
      ? Math.max(0, quiz.maxAttempts - attemptMeta.used)
      : undefined;

  const lockUntilMs = attemptMeta?.lockedUntil ? Date.parse(attemptMeta.lockedUntil) : NaN;
  const isQuizLocked =
    (Number.isFinite(lockUntilMs) && lockUntilMs > Date.now()) ||
    remainingAttempts === 0;
  const lockUntilLabel = Number.isFinite(lockUntilMs)
    ? new Date(lockUntilMs).toLocaleTimeString("vi-VN", { hour12: false })
    : null;

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div
        className="modal-card"
        style={{ width: "min(860px, 100%)" }}
        onClick={(e) => e.stopPropagation()}
      >
        <div className="pane-header">
          <div style={{ display: "flex", alignItems: "center", gap: 8, minWidth: 0 }}>
            <HelpCircle size={16} style={{ color: "var(--warning)", flexShrink: 0 }} />
            <div style={{ minWidth: 0 }}>
              <div style={{ fontWeight: 700, fontSize: 13.5 }}>
                {quiz?.title || `Quiz · ${lesson.name}`}
              </div>
              {quiz && (
                <div style={{ fontSize: 11.5, color: "var(--text-muted)" }}>
                  Ngưỡng đạt: <b>{quiz.passThreshold ?? 80}%</b> · Đã hoàn thiện:{" "}
                  <b>
                    {answeredCount}/{questions.length}
                  </b>{" "}
                  câu
                  {attemptMeta?.bestScore !== undefined && (
                    <> · Điểm cao nhất: <b>{attemptMeta.bestScore}%</b></>
                  )}
                  {remainingAttempts !== undefined && (
                    <>
                      {" "}
                      · Lượt còn lại:{" "}
                      <b
                        style={{
                          color: remainingAttempts <= 1 ? "var(--danger)" : "var(--text-primary)",
                        }}
                      >
                        {remainingAttempts}/{quiz.maxAttempts}
                      </b>
                    </>
                  )}
                </div>
              )}
            </div>
          </div>

          <div className="btn-group">
            {!loading && questions.length > 0 && (
              <>
                <button
                  type="button"
                  className="btn btn-xs btn-primary"
                  disabled={solvingAi || submitting || isQuizLocked}
                  onClick={() => handleAiSolve(false)}
                  title={
                    isQuizLocked
                      ? "Quiz đang bị khóa do hết lượt làm lại"
                      : "AI tự chọn sẵn tất cả câu (trắc nghiệm + sắp xếp REORDER + điền từ) để bạn kiểm tra trước khi nộp"
                  }
                >
                  {solvingAi ? <Loader2 size={12} className="spin" /> : <Bot size={12} />}
                  AI Điền Đáp Án
                </button>
                <button
                  type="button"
                  className="btn btn-xs btn-success"
                  disabled={solvingAi || submitting || isQuizLocked}
                  onClick={() => handleAiSolve(true)}
                  title={
                    isQuizLocked
                      ? "Quiz đang bị khóa do hết lượt làm lại"
                      : "AI tự giải toàn bộ và bấm nộp luôn lên Rikkei LMS"
                  }
                >
                  {solvingAi || submitting ? (
                    <Loader2 size={12} className="spin" />
                  ) : (
                    <Sparkles size={12} />
                  )}
                  AI Giải & Nộp Luôn
                </button>
              </>
            )}
            <button type="button" className="btn btn-xs" onClick={onClose}>
              <X size={13} />
              Đóng
            </button>
          </div>
        </div>

        <div
          style={{
            padding: 16,
            overflowY: "auto",
            flex: 1,
            display: "flex",
            flexDirection: "column",
            gap: 12,
          }}
        >
          {loading ? (
            <div className="empty-state">
              <Loader2 size={22} className="spin" />
              <div>Đang tải câu hỏi Quiz từ Rikkei LMS...</div>
            </div>
          ) : (
            <>
              {isQuizLocked && (
                <div className="alert alert-error">
                  <Lock size={15} style={{ flexShrink: 0, marginTop: 1 }} />
                  <span>
                    Quiz đã hết lượt làm lại (0/{quiz?.maxAttempts ?? 3})
                    {lockUntilLabel
                      ? ` và đang bị Rikkei LMS khóa đến ${lockUntilLabel}.`
                      : " và đang bị Rikkei LMS tạm khóa."}
                    {" "}Các nút AI & Nộp Quiz đã được tạm khóa để tránh tốn lượt/API.
                  </span>
                </div>
              )}

              {error && (
                <div className="alert alert-error">
                  <AlertCircle size={15} style={{ flexShrink: 0, marginTop: 1 }} />
                  <span>{error}</span>
                </div>
              )}

              {aiNotice && (
                <div className="alert alert-info">
                  <Bot size={15} style={{ flexShrink: 0, marginTop: 1 }} />
                  <span>{aiNotice}</span>
                </div>
              )}

              {!isAiReady && questions.length > 0 && (
                <div
                  style={{
                    fontSize: 11.5,
                    color: "var(--text-muted)",
                    padding: "6px 10px",
                    background: "var(--bg-elevated)",
                    borderRadius: "var(--radius-sm)",
                    border: "1px dashed var(--border)",
                  }}
                >
                  Mẹo: Nhập Gemini / OpenAI API key (hoặc chọn Ollama Local) ở tab <b>AI Quiz</b> bên
                  cột phải để bấm <b>AI Điền Đáp Án</b> hoặc <b>AI Giải & Nộp Luôn</b>.
                </div>
              )}

              {submitResult && (
                <div
                  className={`alert ${
                    submitResult.passed ? "alert-success" : "alert-error"
                  }`}
                >
                  <CheckCircle2 size={16} style={{ flexShrink: 0, marginTop: 1 }} />
                  <div>
                    <strong>
                      {submitResult.passed
                        ? "ĐẠT QUIZ! Tiến độ khóa học đã được cập nhật."
                        : "CHƯA ĐẠT NGƯỠNG ĐIỂM."}
                    </strong>{" "}
                    Điểm: <b>{submitResult.score ?? "?"}%</b> (
                    {submitResult.correctCount ?? "?"}/{submitResult.totalCount ?? "?"} câu đúng)
                    {submitResult.remaining !== undefined && (
                      <span> · Còn {submitResult.remaining} lượt làm lại</span>
                    )}
                  </div>
                </div>
              )}

              {questions.map((q, idx) => {
                const qId = q._id ?? q.id ?? String(idx);
                const kind = getQuestionKind(q);
                const isMulti = (q.type ?? "").toUpperCase().includes("MULTI");
                const aiReason = reasons[qId];
                const answered = isQuestionAnswered(q, idx);

                return (
                  <div
                    key={qId}
                    style={{
                      background: "var(--bg-elevated)",
                      border: `1px solid ${
                        answered ? "rgba(52, 211, 153, 0.35)" : "var(--border)"
                      }`,
                      borderRadius: "var(--radius-md)",
                      padding: 12,
                    }}
                  >
                    <div
                      style={{
                        display: "flex",
                        alignItems: "flex-start",
                        justifyContent: "space-between",
                        gap: 8,
                        marginBottom: 8,
                      }}
                    >
                      <div style={{ fontWeight: 600, whiteSpace: "pre-wrap" }}>
                        <span style={{ color: "var(--accent)", marginRight: 6 }}>
                          Câu {idx + 1}.
                        </span>
                        {renderRichQuizContent(q.content || q.question)}
                      </div>
                      <span
                        className={`badge ${
                          kind === "reorder"
                            ? "badge-purple"
                            : kind === "blank" || kind === "matching"
                              ? "badge-warning"
                              : ""
                        }`}
                      >
                        {q.type || "SINGLE_CHOICE"}
                      </span>
                    </div>

                    {/* CHOICE QUESTIONS */}
                    {kind === "choice" && (
                      <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
                        {(q.options ?? []).map((opt, oIdx) => {
                          const optId = opt._id ?? opt.id ?? String(oIdx);
                          const isChecked = (selectedOptions[qId] ?? []).includes(optId);
                          return (
                            <label
                              key={optId}
                              style={{
                                display: "flex",
                                alignItems: "center",
                                gap: 8,
                                padding: "7px 10px",
                                borderRadius: "var(--radius-sm)",
                                border: `1px solid ${
                                  isChecked ? "var(--accent)" : "var(--border)"
                                }`,
                                background: isChecked ? "var(--accent-bg)" : "var(--bg-input)",
                                cursor: "pointer",
                              }}
                            >
                              <input
                                type={isMulti ? "checkbox" : "radio"}
                                name={`quiz-q-${qId}`}
                                checked={isChecked}
                                onChange={() => toggleOption(qId, optId, isMulti)}
                                style={{ accentColor: "var(--accent)" }}
                              />
                              <span>{renderRichQuizContent(opt.content || opt.text)}</span>
                            </label>
                          );
                        })}
                      </div>
                    )}

                    {/* REORDER QUESTIONS */}
                    {kind === "reorder" && (() => {
                      const blocks = q.blocks ?? [];
                      const blockMap = new Map(
                        blocks.map((b, bIdx) => [b._id ?? b.id ?? String(bIdx), b.content ?? b.text ?? ""])
                      );
                      const chosenIds = orderedBlocks[qId] ?? [];
                      const remainingBlocks = blocks.filter(
                        (b, bIdx) => !chosenIds.includes(b._id ?? b.id ?? String(bIdx))
                      );

                      return (
                        <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
                          <div
                            style={{
                              padding: "8px 10px",
                              borderRadius: "var(--radius-sm)",
                              background: "var(--bg-input)",
                              border: "1px solid var(--border)",
                              minHeight: 42,
                              display: "flex",
                              alignItems: "center",
                              flexWrap: "wrap",
                              gap: 6,
                            }}
                          >
                            {chosenIds.length === 0 ? (
                              <span style={{ fontSize: 12, color: "var(--text-muted)" }}>
                                Bấm vào các mảnh bên dưới theo đúng thứ tự (hoặc bấm AI Điền Đáp Án)...
                              </span>
                            ) : (
                              chosenIds.map((bId, pos) => (
                                <span
                                  key={bId}
                                  style={{
                                    display: "inline-flex",
                                    alignItems: "center",
                                    gap: 4,
                                    padding: "4px 7px",
                                    borderRadius: 6,
                                    background: "var(--accent-bg)",
                                    border: "1px solid var(--accent-border)",
                                    color: "var(--text-primary)",
                                    fontSize: 12.5,
                                    fontWeight: 600,
                                  }}
                                >
                                  <span style={{ fontSize: 10, color: "var(--accent)" }}>
                                    {pos + 1}.
                                  </span>
                                  {blockMap.get(bId)}
                                  <button
                                    type="button"
                                    className="btn btn-xs btn-ghost"
                                    style={{ padding: 1 }}
                                    disabled={pos === 0}
                                    onClick={() => moveBlock(qId, pos, -1)}
                                  >
                                    <ArrowLeft size={11} />
                                  </button>
                                  <button
                                    type="button"
                                    className="btn btn-xs btn-ghost"
                                    style={{ padding: 1 }}
                                    disabled={pos === chosenIds.length - 1}
                                    onClick={() => moveBlock(qId, pos, 1)}
                                  >
                                    <ArrowRight size={11} />
                                  </button>
                                  <button
                                    type="button"
                                    className="btn btn-xs btn-ghost"
                                    style={{ padding: 1, color: "var(--danger)" }}
                                    onClick={() => removeBlock(qId, bId)}
                                  >
                                    <X size={11} />
                                  </button>
                                </span>
                              ))
                            )}
                          </div>

                          {chosenIds.length > 0 && (
                            <div style={{ fontSize: 12, color: "var(--success)" }}>
                              Ghép thành:{" "}
                              <b>{chosenIds.map((id) => blockMap.get(id)).join(" ")}</b>
                            </div>
                          )}

                          <div style={{ display: "flex", alignItems: "center", flexWrap: "wrap", gap: 6 }}>
                            {remainingBlocks.map((b, bIdx) => {
                              const bId = b._id ?? b.id ?? String(bIdx);
                              return (
                                <button
                                  key={bId}
                                  type="button"
                                  className="btn btn-xs"
                                  onClick={() => appendBlock(qId, bId)}
                                >
                                  + {b.content || b.text}
                                </button>
                              );
                            })}
                            {chosenIds.length > 0 && (
                              <button
                                type="button"
                                className="btn btn-xs btn-ghost"
                                onClick={() =>
                                  setOrderedBlocks((prev) => ({ ...prev, [qId]: [] }))
                                }
                              >
                                <RotateCcw size={11} />
                                Xếp lại
                              </button>
                            )}
                          </div>
                        </div>
                      );
                    })()}

                    {/* FILL BLANK QUESTIONS */}
                    {kind === "blank" && (
                      <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
                        {(q.blanks && q.blanks.length > 0 ? q.blanks : [{ index: 0, label: "Đáp án" }]).map(
                          (bl, bIdx) => (
                            <input
                              key={bl._id ?? bl.id ?? bIdx}
                              type="text"
                              className="input"
                              placeholder={bl.label || bl.placeholder || `Chỗ trống #${bIdx + 1}`}
                              value={(blankValues[qId] ?? [])[bIdx] ?? ""}
                              onChange={(e) => {
                                const val = e.target.value;
                                setBlankValues((prev) => {
                                  const arr = [...(prev[qId] ?? [])];
                                  arr[bIdx] = val;
                                  return { ...prev, [qId]: arr };
                                });
                              }}
                            />
                          )
                        )}
                      </div>
                    )}

                    {/* MATCHING QUESTIONS */}
                    {kind === "matching" && (
                      <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
                        {(q.leftItems ?? []).map((left, lIdx) => {
                          const leftId = left._id ?? left.id ?? String(lIdx);
                          return (
                            <div
                              key={leftId}
                              style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 8, alignItems: "center" }}
                            >
                              <div className="code-chip" style={{ padding: "6px 8px", fontSize: 12 }}>
                                {left.content || left.text}
                              </div>
                              <select
                                className="select"
                                value={(matchedPairs[qId] ?? {})[leftId] ?? ""}
                                onChange={(e) =>
                                  setMatchedPairs((prev) => ({
                                    ...prev,
                                    [qId]: {
                                      ...(prev[qId] ?? {}),
                                      [leftId]: e.target.value,
                                    },
                                  }))
                                }
                              >
                                <option value="">-- Chọn cặp nối --</option>
                                {(q.rightItems ?? []).map((right, rIdx) => {
                                  const rightId = right._id ?? right.id ?? String(rIdx);
                                  return (
                                    <option key={rightId} value={rightId}>
                                      {right.content || right.text}
                                    </option>
                                  );
                                })}
                              </select>
                            </div>
                          );
                        })}
                      </div>
                    )}

                    {aiReason && (
                      <div
                        style={{
                          marginTop: 7,
                          fontSize: 11.5,
                          color: "var(--accent)",
                          display: "flex",
                          alignItems: "center",
                          gap: 5,
                        }}
                      >
                        <Bot size={12} />
                        <span>AI: {aiReason}</span>
                      </div>
                    )}
                  </div>
                );
              })}
            </>
          )}
        </div>

        {!loading && questions.length > 0 && (
          <div
            className="pane-header"
            style={{ borderTop: "1px solid var(--border)", borderBottom: "none" }}
          >
            <div style={{ fontSize: 12, color: "var(--text-muted)" }}>
              POST /v1/student/progress/lessons/{lesson.id}/quiz
            </div>
            <button
              type="button"
              className="btn btn-primary"
              disabled={submitting || solvingAi || answeredCount === 0 || isQuizLocked}
              onClick={handleManualSubmit}
            >
              {submitting ? <Loader2 size={14} className="spin" /> : <Send size={14} />}
              Nộp Quiz ({answeredCount}/{questions.length})
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
