export interface NormalizedCourse {
  id: string;
  name: string;
  code?: string;
  cover?: string | null;
  description?: string;
  semesterName?: string;
  categoryName?: string;
  status?: string;
  totalSessions?: number;
  completedSessions?: number;
  progressPercent?: number;
  raw: unknown;
}

export interface NormalizedPractice {
  id: string;
  name: string;
  status?: string;
  locked: boolean;
  completed: boolean;
  raw: unknown;
}

export interface NormalizedLesson {
  id: string;
  sessionId?: string;
  name: string;
  position: number;
  type?: string;
  status?: string;
  locked: boolean;
  completed: boolean;
  durationTime?: number;
  hasVideo: boolean;
  hasReading: boolean;
  hasQuiz: boolean;
  videoRequired?: boolean;
  readingRequired?: boolean;
  quizRequired?: boolean;
  quizId?: string;
  videoCompleted?: boolean;
  readingCompleted?: boolean;
  quizCompleted?: boolean;
  videoWatchPercent?: number;
  quizBestScore?: number;
  quizAttempts?: number;
  quizLockedUntil?: string;
  progressCreatedAt?: string;
  videoMinWatchPercent?: number;
  flashcardDeckId?: string;
  raw: unknown;
}

export interface NormalizedSession {
  id: string;
  courseId?: string;
  name: string;
  position: number;
  status?: string;
  locked: boolean;
  completed: boolean;
  autoPassedEmpty?: boolean;
  progressPercent?: number;
  completedLessons: number;
  totalLessons: number;
  flashcardDeckId?: string;
  flashcardDeckName?: string;
  flashcardCardCount?: number;
  flashcardKnownCount?: number;
  lessons: NormalizedLesson[];
  practices: NormalizedPractice[];
  raw: unknown;
}

type UnknownRecord = Record<string, unknown>;

function isRecord(val: unknown): val is UnknownRecord {
  return Boolean(val) && typeof val === "object" && !Array.isArray(val);
}

function pickString(obj: UnknownRecord, keys: string[]): string | undefined {
  for (const key of keys) {
    const val = obj[key];
    if (typeof val === "string" && val.trim()) return val.trim();
    if (typeof val === "number" && Number.isFinite(val)) return String(val);
  }
  return undefined;
}

function pickNumber(obj: UnknownRecord, keys: string[]): number | undefined {
  for (const key of keys) {
    const val = obj[key];
    if (typeof val === "number" && Number.isFinite(val)) return val;
    if (typeof val === "string" && val.trim() !== "" && Number.isFinite(Number(val))) {
      return Number(val);
    }
  }
  return undefined;
}

function pickPositiveNumber(obj: UnknownRecord, keys: string[]): number | undefined {
  for (const key of keys) {
    const num = pickNumber(obj, [key]);
    if (num !== undefined && num > 0) return num;
  }
  return undefined;
}

function pickBoolean(obj: UnknownRecord, keys: string[]): boolean | undefined {
  for (const key of keys) {
    const val = obj[key];
    if (typeof val === "boolean") return val;
  }
  return undefined;
}

function extractArray(value: unknown, nestedKeys: string[] = []): unknown[] {
  if (Array.isArray(value)) return value;
  if (!isRecord(value)) return [];
  for (const key of [...nestedKeys, "items", "data", "results", "list"]) {
    if (Array.isArray(value[key])) return value[key] as unknown[];
  }
  return [];
}

function inferLocked(obj: UnknownRecord, status?: string): boolean {
  const explicitLock = pickBoolean(obj, [
    "isLocked",
    "locked",
    "is_locked",
    "lock",
  ]);
  if (explicitLock !== undefined) return explicitLock;

  const explicitUnlock = pickBoolean(obj, [
    "isUnlocked",
    "unlocked",
    "canAccess",
    "isAccessible",
    "isOpen",
  ]);
  if (explicitUnlock !== undefined) return !explicitUnlock;

  if (status) {
    const upper = status.toUpperCase();
    if (upper.includes("LOCK")) return true;
  }
  return false;
}

function inferCompleted(obj: UnknownRecord, status?: string, progressPercent?: number): boolean {
  const explicit = pickBoolean(obj, [
    "isCompleted",
    "completed",
    "isDone",
    "done",
    "isPassed",
    "passed",
    "isFinished",
  ]);
  if (explicit !== undefined) return explicit;

  if (status) {
    const upper = status.toUpperCase();
    if (
      upper === "COMPLETED" ||
      upper === "DONE" ||
      upper === "FINISHED" ||
      upper === "PASSED"
    ) {
      return true;
    }
    if (
      upper === "IN_PROGRESS" ||
      upper === "AVAILABLE" ||
      upper === "LOCKED" ||
      upper === "NOT_STARTED" ||
      upper === "PENDING"
    ) {
      return false;
    }
  }
  if (progressPercent !== undefined && progressPercent >= 100) return true;
  return false;
}

export function normalizeCourses(
  studentCoursesRaw: unknown,
  roadmapRaw?: unknown
): NormalizedCourse[] {
  const map = new Map<string, NormalizedCourse>();

  const upsertCourse = (item: unknown, extra?: { categoryName?: string }) => {
    if (!isRecord(item)) return;
    const id = pickString(item, ["id", "courseId", "_id"]);
    if (!id) return;

    const progressObj = isRecord(item.progress) ? item.progress : undefined;
    const totalSessions =
      pickNumber(item, ["totalSessions", "sessionCount", "totalSession"]) ??
      (progressObj ? pickNumber(progressObj, ["totalSessions", "total"]) : undefined);
    const completedSessions =
      pickNumber(item, ["completedSessions", "doneSessions"]) ??
      (progressObj ? pickNumber(progressObj, ["completedSessions", "completed"]) : undefined);
    const progressPercent =
      pickNumber(item, ["progressPercent", "percent", "completionRate", "completionPercent"]) ??
      (progressObj ? pickNumber(progressObj, ["percent", "progressPercent"]) : undefined) ??
      (totalSessions && completedSessions !== undefined && totalSessions > 0
        ? Math.round((completedSessions / totalSessions) * 100)
        : undefined);

    const existing = map.get(id);
    const candidate: NormalizedCourse = {
      id,
      name:
        pickString(item, ["name", "title", "courseName"]) ??
        existing?.name ??
        `Course ${id}`,
      code:
        pickString(item, ["courseCode", "code"]) ?? existing?.code,
      cover:
        pickString(item, ["courseCover", "cover", "thumbnail", "imageUrl"]) ??
        existing?.cover ??
        null,
      description:
        pickString(item, ["description", "summary"]) ?? existing?.description,
      semesterName:
        pickString(item, ["semesterName"]) ?? existing?.semesterName,
      categoryName: extra?.categoryName ?? existing?.categoryName,
      status: pickString(item, ["status"]) ?? existing?.status,
      totalSessions: totalSessions ?? existing?.totalSessions,
      completedSessions: completedSessions ?? existing?.completedSessions,
      progressPercent: progressPercent ?? existing?.progressPercent,
      raw: existing ? { ...((isRecord(existing.raw) ? existing.raw : {}) as UnknownRecord), ...item } : item,
    };

    map.set(id, candidate);
  };

  for (const item of extractArray(studentCoursesRaw, ["courses"])) {
    upsertCourse(item);
  }

  if (isRecord(roadmapRaw)) {
    const categories = extractArray(roadmapRaw.categories);
    for (const cat of categories) {
      if (!isRecord(cat)) continue;
      const catName = pickString(cat, ["name", "title"]);
      for (const c of extractArray(cat.courses)) {
        upsertCourse(c, { categoryName: catName });
      }
    }
    if (isRecord(roadmapRaw.uncategorized)) {
      for (const c of extractArray(roadmapRaw.uncategorized.courses)) {
        upsertCourse(c, { categoryName: "Uncategorized" });
      }
    }
  }

  return Array.from(map.values());
}

export function normalizePractice(item: unknown, fallbackIndex = 0): NormalizedPractice | null {
  if (!isRecord(item)) return null;
  const id = pickString(item, ["id", "practiceId", "blockId", "_id"]);
  if (!id) return null;
  const status = pickString(item, ["status", "progressStatus"]);
  return {
    id,
    name: pickString(item, ["name", "title", "practiceName"]) ?? `Practice #${fallbackIndex + 1}`,
    status,
    locked: inferLocked(item, status),
    completed: inferCompleted(item, status),
    raw: item,
  };
}

export function normalizeLesson(
  rawInput: unknown,
  fallbackIndex = 0,
  sessionId?: string,
  options?: { isAuthoringOnly?: boolean }
): NormalizedLesson | null {
  if (!isRecord(rawInput)) return null;

  // Unwrap GET /v1/student/progress/lessons/:id envelope: { lesson: {...}, progress: {...}, quizReview }
  const wrappedLesson = isRecord(rawInput.lesson) ? rawInput.lesson : undefined;
  const progressObj = isRecord(rawInput.progress) ? rawInput.progress : undefined;
  const item: UnknownRecord = wrappedLesson
    ? { ...rawInput, ...wrappedLesson }
    : rawInput;

  const id =
    pickString(item, ["id", "lessonId", "_id"]) ??
    (progressObj ? pickString(progressObj, ["lessonId"]) : undefined);
  if (!id) return null;

  const videoObj = isRecord(item.video) ? item.video : undefined;
  const readingObj = isRecord(item.reading) ? item.reading : undefined;
  const quizObj = isRecord(item.quiz) ? item.quiz : undefined;
  const completionSettings = isRecord(item.completionSettings)
    ? item.completionSettings
    : undefined;

  // Read components from either progressDetail lesson (`item.components`) or study progress (`progressObj.components`)
  const itemComponents = isRecord(item.components) ? item.components : undefined;
  const progComponents =
    progressObj && isRecord(progressObj.components)
      ? progressObj.components
      : undefined;

  const compVideo =
    (itemComponents && isRecord(itemComponents.video) ? itemComponents.video : undefined) ??
    (progComponents && isRecord(progComponents.video) ? progComponents.video : undefined);
  const compReading =
    (itemComponents && isRecord(itemComponents.reading) ? itemComponents.reading : undefined) ??
    (progComponents && isRecord(progComponents.reading) ? progComponents.reading : undefined);
  const compQuiz =
    (itemComponents && isRecord(itemComponents.quiz) ? itemComponents.quiz : undefined) ??
    (progComponents && isRecord(progComponents.quiz) ? progComponents.quiz : undefined);

  const progCompVideo =
    progComponents && isRecord(progComponents.video) ? progComponents.video : undefined;
  const progCompReading =
    progComponents && isRecord(progComponents.reading) ? progComponents.reading : undefined;
  const progCompQuiz =
    progComponents && isRecord(progComponents.quiz) ? progComponents.quiz : undefined;

  // Student progress status comes ONLY from progressObj or non-authoring progressDetail
  const status = options?.isAuthoringOnly
    ? undefined
    : (progressObj ? pickString(progressObj, ["status"]) : undefined) ??
      pickString(item, ["progressStatus", "status"]);

  const type = pickString(item, ["type", "lessonType", "kind"]);
  const typeUpper = (type ?? "").toUpperCase();

  // Prefer positive video.durationTime over top-level 0!
  const durationTime =
    (videoObj ? pickPositiveNumber(videoObj, ["durationTime", "duration", "length"]) : undefined) ??
    pickPositiveNumber(item, ["durationTime", "duration", "videoDuration", "videoLength"]) ??
    (videoObj ? pickNumber(videoObj, ["durationTime", "duration"]) : undefined) ??
    pickNumber(item, ["durationTime", "duration"]);

  const quizId =
    pickString(item, ["quizId"]) ??
    (quizObj ? pickString(quizObj, ["id", "quizId"]) : undefined) ??
    (compQuiz ? pickString(compQuiz, ["quizId"]) : undefined) ??
    (progCompQuiz ? pickString(progCompQuiz, ["quizId"]) : undefined);

  const compVideoPresent = compVideo ? pickBoolean(compVideo, ["present"]) : undefined;
  const compReadingPresent = compReading ? pickBoolean(compReading, ["present"]) : undefined;
  const compQuizPresent = compQuiz ? pickBoolean(compQuiz, ["present"]) : undefined;

  const hasVideo =
    compVideoPresent !== undefined
      ? compVideoPresent
      : Boolean(
          videoObj &&
            (pickString(videoObj, ["url"]) ||
              pickPositiveNumber(videoObj, ["durationTime", "duration"]) ||
              (Array.isArray(videoObj.questions) && videoObj.questions.length > 0))
        ) ||
        Boolean(pickString(item, ["videoUrl", "videoLink"])) ||
        pickBoolean(item, ["hasVideo"]) === true ||
        typeUpper.includes("VIDEO");

  const hasReading =
    compReadingPresent !== undefined
      ? compReadingPresent
      : Boolean(
          readingObj &&
            (pickString(readingObj, ["content", "htmlUrl", "pdf"]) ||
              (Array.isArray(readingObj.questions) && readingObj.questions.length > 0))
        ) ||
        Boolean(pickString(item, ["readingUrl", "readingContent", "pdfUrl", "htmlUrl", "pdf"])) ||
        pickBoolean(item, ["hasReading"]) === true ||
        typeUpper.includes("READ") ||
        typeUpper.includes("DOC") ||
        typeUpper.includes("SLIDE");

  const hasQuiz =
    compQuizPresent !== undefined
      ? compQuizPresent
      : Boolean(quizId || (quizObj && Object.keys(quizObj).length > 0)) ||
        pickBoolean(item, ["hasQuiz"]) === true ||
        typeUpper.includes("QUIZ") ||
        typeUpper.includes("TEST");

  const csVideo = completionSettings && isRecord(completionSettings.video) ? completionSettings.video : undefined;
  const csReading = completionSettings && isRecord(completionSettings.reading) ? completionSettings.reading : undefined;
  const csQuiz = completionSettings && isRecord(completionSettings.quiz) ? completionSettings.quiz : undefined;

  const videoRequired =
    (compVideo ? pickBoolean(compVideo, ["required"]) : undefined) ??
    (csVideo ? pickBoolean(csVideo, ["isRequired"]) : undefined);
  const readingRequired =
    (compReading ? pickBoolean(compReading, ["required"]) : undefined) ??
    (csReading ? pickBoolean(csReading, ["isRequired"]) : undefined);
  const quizRequired =
    (compQuiz ? pickBoolean(compQuiz, ["required"]) : undefined) ??
    (csQuiz ? pickBoolean(csQuiz, ["isRequired"]) : undefined);

  const videoCompleted =
    (progCompVideo ? pickBoolean(progCompVideo, ["done"]) : undefined) ??
    (compVideo ? pickBoolean(compVideo, ["done"]) : undefined) ??
    pickBoolean(item, ["videoCompleted", "isVideoCompleted"]) ??
    (progressObj ? pickBoolean(progressObj, ["videoCompleted", "isVideoCompleted"]) : undefined);

  const readingCompleted =
    (progCompReading ? pickBoolean(progCompReading, ["done"]) : undefined) ??
    (compReading ? pickBoolean(compReading, ["done"]) : undefined) ??
    pickBoolean(item, ["readingCompleted", "isReadingCompleted"]) ??
    (progressObj ? pickBoolean(progressObj, ["readingCompleted", "isReadingCompleted"]) : undefined);

  const quizCompleted =
    (progCompQuiz ? pickBoolean(progCompQuiz, ["done"]) : undefined) ??
    (compQuiz ? pickBoolean(compQuiz, ["done"]) : undefined) ??
    pickBoolean(item, ["quizCompleted", "isQuizCompleted"]) ??
    (progressObj ? pickBoolean(progressObj, ["quizCompleted", "isQuizCompleted"]) : undefined);

  const videoWatchPercent =
    (progCompVideo ? pickNumber(progCompVideo, ["watchPercent"]) : undefined) ??
    (compVideo ? pickNumber(compVideo, ["watchPercent"]) : undefined);

  const quizBestScore =
    (progCompQuiz ? pickNumber(progCompQuiz, ["bestScore"]) : undefined) ??
    (compQuiz ? pickNumber(compQuiz, ["bestScore"]) : undefined);

  const quizAttempts =
    (progCompQuiz ? pickNumber(progCompQuiz, ["attempts"]) : undefined) ??
    (compQuiz ? pickNumber(compQuiz, ["attempts"]) : undefined);

  const quizLockedUntil =
    (progCompQuiz ? pickString(progCompQuiz, ["lockedUntil"]) : undefined) ??
    (compQuiz ? pickString(compQuiz, ["lockedUntil"]) : undefined);

  const progressCreatedAt =
    (progressObj ? pickString(progressObj, ["createdAt"]) : undefined) ??
    pickString(item, ["progressCreatedAt"]);

  const videoMinWatchPercent = csVideo
    ? pickNumber(csVideo, ["minWatchPercent"])
    : undefined;

  const flashcardDeckObj = isRecord(item.flashcardDeck) ? item.flashcardDeck : undefined;
  const flashcardDeckId =
    pickString(item, ["flashcardDeckId"]) ??
    (flashcardDeckObj ? pickString(flashcardDeckObj, ["id", "_id"]) : undefined);

  const progressPercent =
    (progressObj ? pickNumber(progressObj, ["percent", "progressPercent"]) : undefined) ??
    pickNumber(item, ["progressPercent", "percent"]);

  const locked = options?.isAuthoringOnly
    ? false
    : (progressObj ? inferLocked(progressObj, status) : false) ||
      inferLocked(item, status);

  const completed = options?.isAuthoringOnly
    ? false
    : progressObj
      ? inferCompleted(progressObj, status, progressPercent)
      : inferCompleted(item, status, progressPercent);

  return {
    id,
    sessionId:
      pickString(item, ["sessionId"]) ??
      (progressObj ? pickString(progressObj, ["sessionId"]) : undefined) ??
      sessionId,
    name: pickString(item, ["name", "title", "lessonName"]) ?? `Lesson #${fallbackIndex + 1}`,
    position: pickNumber(item, ["position", "order", "orderIndex", "index"]) ?? fallbackIndex + 1,
    type,
    status,
    locked,
    completed,
    durationTime,
    hasVideo,
    hasReading,
    hasQuiz,
    videoRequired,
    readingRequired,
    quizRequired,
    quizId,
    videoCompleted,
    readingCompleted,
    quizCompleted,
    videoWatchPercent,
    quizBestScore,
    quizAttempts,
    quizLockedUntil,
    progressCreatedAt,
    videoMinWatchPercent,
    flashcardDeckId,
    raw: rawInput,
  };
}

function mergeLesson(
  base: NormalizedLesson,
  incoming: NormalizedLesson,
  incomingIsAuthoritativeProgress: boolean
): NormalizedLesson {
  return {
    ...base,
    name: incoming.name || base.name,
    position: incoming.position ?? base.position,
    type: incoming.type ?? base.type,
    status: incomingIsAuthoritativeProgress
      ? (incoming.status ?? base.status)
      : (base.status ?? incoming.status),
    locked: incomingIsAuthoritativeProgress ? incoming.locked : base.locked,
    completed: incomingIsAuthoritativeProgress ? incoming.completed : base.completed,
    durationTime:
      incoming.durationTime && incoming.durationTime > 0
        ? incoming.durationTime
        : base.durationTime,
    hasVideo: incomingIsAuthoritativeProgress
      ? incoming.hasVideo || base.hasVideo
      : base.hasVideo || incoming.hasVideo,
    hasReading: incomingIsAuthoritativeProgress
      ? incoming.hasReading || base.hasReading
      : base.hasReading || incoming.hasReading,
    hasQuiz: incomingIsAuthoritativeProgress
      ? incoming.hasQuiz || base.hasQuiz
      : base.hasQuiz || incoming.hasQuiz,
    videoRequired: incoming.videoRequired ?? base.videoRequired,
    readingRequired: incoming.readingRequired ?? base.readingRequired,
    quizRequired: incoming.quizRequired ?? base.quizRequired,
    quizId: incoming.quizId ?? base.quizId,
    videoCompleted: incomingIsAuthoritativeProgress
      ? (incoming.videoCompleted ?? base.videoCompleted)
      : (base.videoCompleted ?? incoming.videoCompleted),
    readingCompleted: incomingIsAuthoritativeProgress
      ? (incoming.readingCompleted ?? base.readingCompleted)
      : (base.readingCompleted ?? incoming.readingCompleted),
    quizCompleted: incomingIsAuthoritativeProgress
      ? (incoming.quizCompleted ?? base.quizCompleted)
      : (base.quizCompleted ?? incoming.quizCompleted),
    videoWatchPercent: incoming.videoWatchPercent ?? base.videoWatchPercent,
    quizBestScore: incoming.quizBestScore ?? base.quizBestScore,
    quizAttempts: incoming.quizAttempts ?? base.quizAttempts,
    quizLockedUntil: incoming.quizLockedUntil ?? base.quizLockedUntil,
    progressCreatedAt: incoming.progressCreatedAt ?? base.progressCreatedAt,
    videoMinWatchPercent: incoming.videoMinWatchPercent ?? base.videoMinWatchPercent,
    flashcardDeckId: incoming.flashcardDeckId ?? base.flashcardDeckId,
    raw:
      isRecord(base.raw) && isRecord(incoming.raw)
        ? { ...base.raw, ...incoming.raw }
        : incoming.raw ?? base.raw,
  };
}

export function normalizeCourseSessions(
  courseId: string,
  sources: {
    progressDetail?: unknown;
    outline?: unknown;
    sessionsList?: unknown;
  }
): NormalizedSession[] {
  const sessionMap = new Map<string, NormalizedSession>();
  const hasProgressDetail = Boolean(
    sources.progressDetail &&
      extractArray(sources.progressDetail, ["sessions", "sessionProgresses"]).length > 0
  );

  const ingestSource = (source: unknown, priorityIsProgress: boolean) => {
    const rawSessions = extractArray(source, ["sessions", "sessionProgresses", "modules", "chapters"]);
    const authoringOnly = !priorityIsProgress && hasProgressDetail;

    rawSessions.forEach((entry, idx) => {
      if (!isRecord(entry)) return;
      const id = pickString(entry, ["id", "sessionId", "_id"]);
      if (!id) return;

      const progressObj = isRecord(entry.progress) ? entry.progress : undefined;
      const status = authoringOnly
        ? undefined
        : pickString(entry, ["status", "progressStatus"]) ??
          (progressObj ? pickString(progressObj, ["status"]) : undefined);

      const rawLessons = extractArray(entry, [
        "lessons",
        "lessonProgresses",
        "sessionLessons",
        "items",
      ]);
      const rawPractices = extractArray(entry, [
        "practices",
        "sessionPractices",
        "exercises",
      ]);

      const normalizedLessons = rawLessons
        .map((l, lIdx) =>
          normalizeLesson(l, lIdx, id, { isAuthoringOnly: authoringOnly })
        )
        .filter((l): l is NormalizedLesson => l !== null);

      const normalizedPractices = rawPractices
        .map((p, pIdx) => normalizePractice(p, pIdx))
        .filter((p): p is NormalizedPractice => p !== null);

      const totalLessons =
        pickNumber(entry, ["totalLessons", "lessonCount"]) ??
        (progressObj ? pickNumber(progressObj, ["totalLessons", "total"]) : undefined) ??
        normalizedLessons.length;

      const completedLessons = authoringOnly
        ? 0
        : pickNumber(entry, ["completedLessonCount", "completedLessons", "doneLessons"]) ??
          (progressObj
            ? pickNumber(progressObj, ["completedLessonCount", "completedLessons", "completed"])
            : undefined) ??
          normalizedLessons.filter((l) => l.completed).length;

      const autoPassedEmpty = pickBoolean(entry, ["autoPassedEmpty"]);
      const flashcardDeckObj = isRecord(entry.flashcardDeck) ? entry.flashcardDeck : undefined;
      const flashcardDeckId =
        pickString(entry, ["flashcardDeckId"]) ??
        (flashcardDeckObj ? pickString(flashcardDeckObj, ["id", "_id"]) : undefined);
      const flashcardDeckName = flashcardDeckObj
        ? pickString(flashcardDeckObj, ["name", "title"])
        : undefined;
      const flashcardCardCount = flashcardDeckObj
        ? pickNumber(flashcardDeckObj, ["cardCount", "totalCount"])
        : pickNumber(entry, ["flashcardCardCount"]);

      const locked = authoringOnly
        ? false
        : inferLocked(entry, status) ||
          (progressObj ? inferLocked(progressObj, status) : false);
      const completed = authoringOnly
        ? false
        : inferCompleted(entry, status) ||
          (progressObj ? inferCompleted(progressObj, status) : false);

      const progressPercent = authoringOnly
        ? undefined
        : pickNumber(entry, ["progressPercent", "percent", "completionRate", "completionPercent"]) ??
          (progressObj ? pickNumber(progressObj, ["percent", "progressPercent"]) : undefined) ??
          (completed
            ? 100
            : totalLessons > 0
              ? Math.round((completedLessons / totalLessons) * 100)
              : 0);

      const existing = sessionMap.get(id);
      if (!existing) {
        sessionMap.set(id, {
          id,
          courseId,
          name: pickString(entry, ["name", "title", "sessionName"]) ?? `Session #${idx + 1}`,
          position: pickNumber(entry, ["position", "order", "sessionNumber", "index"]) ?? idx + 1,
          status,
          locked,
          completed,
          autoPassedEmpty,
          progressPercent,
          completedLessons,
          totalLessons,
          flashcardDeckId,
          flashcardDeckName,
          flashcardCardCount,
          lessons: normalizedLessons,
          practices: normalizedPractices,
          raw: entry,
        });
      } else {
        const lessonMap = new Map<string, NormalizedLesson>();
        for (const l of existing.lessons) lessonMap.set(l.id, l);
        for (const l of normalizedLessons) {
          const prev = lessonMap.get(l.id);
          lessonMap.set(
            l.id,
            prev ? mergeLesson(prev, l, priorityIsProgress) : l
          );
        }

        const practiceMap = new Map<string, NormalizedPractice>();
        for (const p of existing.practices) practiceMap.set(p.id, p);
        for (const p of normalizedPractices) {
          const prev = practiceMap.get(p.id);
          practiceMap.set(
            p.id,
            prev ? { ...prev, ...p, completed: priorityIsProgress ? p.completed : prev.completed } : p
          );
        }

        const mergedLessons = Array.from(lessonMap.values()).sort((a, b) => a.position - b.position);
        const mergedPractices = Array.from(practiceMap.values());
        const mergedTotal = priorityIsProgress
          ? totalLessons
          : Math.max(existing.totalLessons, totalLessons, mergedLessons.length);
        const mergedCompleted = priorityIsProgress
          ? completedLessons
          : existing.completedLessons;

        sessionMap.set(id, {
          ...existing,
          name: existing.name || pickString(entry, ["name", "title", "sessionName"]) || existing.name,
          position:
            priorityIsProgress
              ? (pickNumber(entry, ["position", "order"]) ?? existing.position)
              : existing.position,
          status: priorityIsProgress ? (status ?? existing.status) : (existing.status ?? status),
          locked: priorityIsProgress ? locked : existing.locked,
          completed: priorityIsProgress ? completed : existing.completed,
          autoPassedEmpty: autoPassedEmpty ?? existing.autoPassedEmpty,
          progressPercent: priorityIsProgress
            ? progressPercent
            : existing.progressPercent,
          completedLessons: mergedCompleted,
          totalLessons: mergedTotal,
          flashcardDeckId: flashcardDeckId ?? existing.flashcardDeckId,
          flashcardDeckName: flashcardDeckName ?? existing.flashcardDeckName,
          flashcardCardCount: flashcardCardCount ?? existing.flashcardCardCount,
          lessons: mergedLessons,
          practices: mergedPractices,
          raw:
            isRecord(existing.raw) && isRecord(entry)
              ? { ...existing.raw, ...entry }
              : existing.raw,
        });
      }
    });
  };

  // Ingest structural sources first (without letting authoring status taint student progress),
  // then override authoritatively with progressDetail!
  ingestSource(sources.sessionsList, false);
  ingestSource(sources.outline, false);
  ingestSource(sources.progressDetail, true);

  return Array.from(sessionMap.values()).sort((a, b) => a.position - b.position);
}

export function normalizeSessionDetail(
  sessionId: string,
  sources: {
    session?: unknown;
    lessons?: unknown;
    content?: unknown;
  }
): {
  lessons: NormalizedLesson[];
  practices: NormalizedPractice[];
} {
  const lessonMap = new Map<string, NormalizedLesson>();
  const practiceMap = new Map<string, NormalizedPractice>();

  const addLessons = (arr: unknown[], authoringOnly: boolean) => {
    arr.forEach((item, idx) => {
      const normalized = normalizeLesson(item, idx, sessionId, {
        isAuthoringOnly: authoringOnly,
      });
      if (!normalized) return;
      const prev = lessonMap.get(normalized.id);
      lessonMap.set(
        normalized.id,
        prev ? mergeLesson(prev, normalized, !authoringOnly) : normalized
      );
    });
  };

  const addPractices = (arr: unknown[]) => {
    arr.forEach((item, idx) => {
      const normalized = normalizePractice(item, idx);
      if (!normalized) return;
      const prev = practiceMap.get(normalized.id);
      practiceMap.set(normalized.id, prev ? { ...prev, ...normalized } : normalized);
    });
  };

  // /v1/student/lessons/session/:id returns authoring records (status: false/true), not progress
  addLessons(extractArray(sources.lessons, ["lessons"]), true);
  if (isRecord(sources.session)) {
    addLessons(extractArray(sources.session, ["lessons", "sessionLessons"]), true);
    addPractices(extractArray(sources.session, ["practices", "sessionPractices"]));
  }
  if (isRecord(sources.content)) {
    addLessons(extractArray(sources.content, ["lessons"]), true);
    addPractices(extractArray(sources.content, ["practices", "exercises"]));
    const blocks = extractArray(sources.content, ["blocks"]);
    blocks.forEach((blk, idx) => {
      if (!isRecord(blk)) return;
      const blkType = (pickString(blk, ["type", "blockType"]) ?? "").toUpperCase();
      if (blkType.includes("PRACTICE") || blkType.includes("EXERCISE")) {
        const p = normalizePractice(blk, idx);
        if (p) practiceMap.set(p.id, p);
      }
    });
  }

  return {
    lessons: Array.from(lessonMap.values()).sort((a, b) => a.position - b.position),
    practices: Array.from(practiceMap.values()),
  };
}

export interface TemplateContext {
  lessonId?: string;
  sessionId?: string;
  courseId?: string;
  practiceId?: string;
  quizId?: string;
  duration?: number;
}

export function interpolatePayload(
  template: unknown,
  ctx: TemplateContext
): Record<string, unknown> {
  const duration =
    typeof ctx.duration === "number" && Number.isFinite(ctx.duration) && ctx.duration > 0
      ? Math.round(ctx.duration)
      : 600;
  const nowIso = new Date().toISOString();
  const nowEpoch = Math.floor(Date.now() / 1000);

  const exactMap: Record<string, unknown> = {
    "{{duration}}": duration,
    "{{durationMs}}": duration * 1000,
    "{{lessonId}}": ctx.lessonId ?? "",
    "{{sessionId}}": ctx.sessionId ?? "",
    "{{courseId}}": ctx.courseId ?? "",
    "{{practiceId}}": ctx.practiceId ?? "",
    "{{quizId}}": ctx.quizId ?? "",
    "{{nowIso}}": nowIso,
    "{{nowEpoch}}": nowEpoch,
  };

  const walk = (node: unknown): unknown => {
    if (typeof node === "string") {
      if (node in exactMap) return exactMap[node];
      let out = node;
      for (const [token, val] of Object.entries(exactMap)) {
        if (out.includes(token)) {
          out = out.split(token).join(String(val));
        }
      }
      return out;
    }
    if (Array.isArray(node)) {
      return node.map(walk);
    }
    if (isRecord(node)) {
      const result: Record<string, unknown> = {};
      for (const [k, v] of Object.entries(node)) {
        result[k] = walk(v);
      }
      return result;
    }
    return node;
  };

  const walked = walk(template);
  return isRecord(walked) ? walked : {};
}
