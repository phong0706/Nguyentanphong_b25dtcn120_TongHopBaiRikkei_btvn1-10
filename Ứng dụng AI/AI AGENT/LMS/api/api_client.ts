import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

// ============================================================================
// Environment Loading (reads .env beside this file; env vars only fill missing)
// ============================================================================

const CLIENT_DIR = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_ENV_PATH = path.join(CLIENT_DIR, ".env");

export interface LoadedEnv {
  [key: string]: string;
}

export function loadLocalEnv(envPath: string = DEFAULT_ENV_PATH): LoadedEnv {
  const fileValues: LoadedEnv = {};
  if (fs.existsSync(envPath)) {
    const raw = fs.readFileSync(envPath, "utf8");
    for (const line of raw.split(/\r?\n/)) {
      const trimmed = line.trim();
      if (!trimmed || trimmed.startsWith("#")) continue;
      const eq = trimmed.indexOf("=");
      if (eq <= 0) continue;
      const key = trimmed.slice(0, eq).trim();
      let val = trimmed.slice(eq + 1).trim();
      if (
        (val.startsWith('"') && val.endsWith('"')) ||
        (val.startsWith("'") && val.endsWith("'"))
      ) {
        val = val.slice(1, -1);
      }
      fileValues[key] = val;
    }
  }
  const merged: LoadedEnv = { ...fileValues };
  for (const [k, v] of Object.entries(process.env)) {
    if (v !== undefined && !(k in merged)) {
      merged[k] = v;
    }
  }
  return merged;
}

function persistEnvKeys(
  updates: Record<string, string>,
  envPath: string = DEFAULT_ENV_PATH
): void {
  const lines = fs.existsSync(envPath)
    ? fs.readFileSync(envPath, "utf8").split(/\r?\n/)
    : [];
  const remaining = new Map(Object.entries(updates));
  const out = lines.map((line) => {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) return line;
    const eq = trimmed.indexOf("=");
    if (eq <= 0) return line;
    const key = trimmed.slice(0, eq).trim();
    if (remaining.has(key)) {
      const val = remaining.get(key)!;
      remaining.delete(key);
      return `${key}=${val}`;
    }
    return line;
  });
  for (const [k, v] of remaining.entries()) {
    out.push(`${k}=${v}`);
  }
  fs.writeFileSync(envPath, out.join("\n"), "utf8");
}

// ============================================================================
// Core Types & API Envelopes
// ============================================================================

export type HttpMethod = "GET" | "POST" | "PUT" | "PATCH" | "DELETE";

export type EndpointCategory =
  | "auth"
  | "public_funnel"
  | "profile"
  | "courses"
  | "sessions_lessons"
  | "progress"
  | "homework"
  | "quizzes"
  | "notifications"
  | "schedule_attendance"
  | "results_tuition"
  | "student_services"
  | "chatbot"
  | "speaking_pronunciation"
  | "gamification"
  | "exam_bff"
  | "officer"
  | "system_upload"
  | "external_address";

export interface EndpointDescriptor {
  id: string;
  method: HttpMethod;
  service: "lms" | "gamification" | "exam_bff" | "officer" | "external_address";
  baseUrl: string;
  path: string;
  category: EndpointCategory;
  requiresAuth: boolean;
  readOnly: boolean;
  description: string;
}

export interface ApiEnvelope<T> {
  statusCode?: number;
  data: T;
  message?: string | string[];
  messageCode?: string;
  timestamp?: string;
  path?: string;
}

export interface ApiErrorPayload {
  statusCode?: number;
  messageCode?: string;
  message?: string | string[];
  reason?: string;
  error?: string;
  timestamp?: string;
  path?: string;
}

export class RikkeiApiError extends Error {
  public readonly status: number;
  public readonly payload?: unknown;
  public readonly messageCode?: string;

  constructor(status: number, message: string, payload?: unknown) {
    super(message);
    this.name = "RikkeiApiError";
    this.status = status;
    this.payload = payload;
    if (payload && typeof payload === "object" && "messageCode" in payload) {
      const code = (payload as ApiErrorPayload).messageCode;
      if (typeof code === "string") this.messageCode = code;
    }
  }
}

// ============================================================================
// Domain Interfaces (Auth, Public Funnel, Profile, Courses, Results, etc.)
// ============================================================================

export interface AuthUser {
  id: string;
  email: string;
  fullName: string;
  clientId?: string;
  userProfile?: string;
  permissions: string[];
  isActive?: boolean;
  isBlocked?: boolean;
  userType?: string;
  mustChangePassword?: boolean;
}

export interface StudentLoginRequest {
  email: string;
  password: string;
  clientId?: string;
  recaptchaToken: string;
}

export interface AuthTokenPair {
  accessToken: string;
  refreshToken: string;
}

export interface AuthSessionResponse extends AuthTokenPair {
  user: AuthUser;
}

export interface PersonalToken {
  id: string;
  name: string;
  token?: string;
  prefix?: string;
  createdAt?: string;
  lastUsedAt?: string | null;
  expiresAt?: string | null;
}

export interface OAuthApp {
  id: string;
  clientId?: string;
  name: string;
  scopes?: string[];
  createdAt?: string;
}

export interface OAuthClientInfo {
  clientId: string;
  name: string;
  redirectUri: string;
  scopes?: string[];
}

export interface OAuthApproveRequest {
  client_id: string;
  redirect_uri: string;
  state?: string;
  code_challenge?: string;
  code_challenge_method?: string;
  resource?: string;
}

export interface PublicFunnelCourse {
  id: string;
  name: string;
  description: string;
  courseCover: string;
  sessionCount: number;
  lessonCount: number;
  previewLessonCount: number;
}

export interface PublicFunnelLessonSummary {
  id: string;
  name: string;
  position?: number;
  freePreview?: boolean;
  isPreview?: boolean;
  durationTime?: number;
  type?: string;
}

export interface PublicFunnelSessionSummary {
  id: string;
  name: string;
  position: number;
  freePreview: boolean;
  lessons: PublicFunnelLessonSummary[];
}

export interface PublicFunnelCourseOutline {
  course: {
    id: string;
    name: string;
    description: string;
    courseCover: string;
  };
  sessions: PublicFunnelSessionSummary[];
}

export interface LessonVideo {
  url: string;
  durationTime: number;
}

export interface LessonReading {
  content: string;
  htmlUrl: string;
  pdf: string;
}

export interface PublicFunnelLessonDetail {
  lessonId: string;
  courseId: string;
  sessionId: string;
  name: string;
  locked: boolean;
  video: LessonVideo | null;
  reading: LessonReading | null;
  blocks: unknown[];
}

export interface PublicFunnelRegisterRequest {
  fullName: string;
  email: string;
  phone: string;
  password?: string;
  province?: string;
  ward?: string;
  recaptchaToken: string;
  courseId?: string;
  utmSource?: string;
  utmMedium?: string;
  utmCampaign?: string;
  utmContent?: string;
  utmTerm?: string;
  referrer?: string;
  landingPath?: string;
}

export interface StudentProfile {
  id: string;
  studentCode?: string;
  fullName: string;
  email: string;
  phone?: string | null;
  avatar?: string | null;
  dateOfBirth?: string | null;
  gender?: "MALE" | "FEMALE" | string | null;
  address?: string | null;
  isWhitelisted?: boolean;
  userType?: string;
  [key: string]: unknown;
}

export interface StudentProfileUpdateRequest {
  fullName?: string;
  phone?: string;
  dateOfBirth?: string;
  gender?: string;
  address?: string;
  avatar?: Blob;
  [key: string]: string | Blob | undefined;
}

export interface ChangePasswordRequest {
  currentPassword: string;
  newPassword: string;
}

export interface CapabilityProfile {
  [key: string]: unknown;
}

export interface TechnologyItem {
  id?: string;
  name: string;
  status?: boolean;
}

export interface StudentCourseSummary {
  id: string;
  name: string;
  code?: string;
  courseCode?: string;
  description?: string;
  courseCover?: string | null;
  [key: string]: unknown;
}

export interface LearningPathCourse {
  courseId: string;
  name: string;
  courseCode?: string;
  courseCover?: string | null;
  hour?: number;
  position?: number;
  semesterName?: string;
  semesterPriority?: number;
  progress?: {
    totalSessions: number;
    completedSessions: number;
    percent: number;
  };
  status?: string;
  careerTags?: Array<{ id: string; name: string }>;
}

export interface LearningPathCategory {
  categoryId: string;
  name: string;
  color?: string;
  icon?: string;
  priority?: number;
  totalCourses: number;
  completedCourses: number;
  courses: LearningPathCourse[];
}

export interface LearningPathRoadmap {
  studentId: string;
  systems: Array<{ systemId: string; name: string }>;
  activeSystemId: string | null;
  totalCourses: number;
  completedCourses: number;
  categories: LearningPathCategory[];
  uncategorized: {
    totalCourses: number;
    completedCourses: number;
    courses: LearningPathCourse[];
  };
}

export interface NotificationItem {
  id: string;
  title?: string;
  content?: string;
  categoryCode?: string;
  isRead?: boolean;
  isConfirmed?: boolean;
  isPinned?: boolean;
  createdAt?: string;
  [key: string]: unknown;
}

export interface NotificationListResponse {
  items: NotificationItem[];
  meta: {
    limit: number;
    offset: number;
    total: number;
    totalPages: number;
  };
}

export interface TimetableItem {
  id: string;
  dayOfWeek: number;
  startTime: string | null;
  endTime: string | null;
  startDate: string;
  endDate: string;
  mode: "ONLINE" | "OFFLINE" | string;
  kind: "STUDY" | "EXAM" | string;
  onlineUrl: string | null;
  room: string;
  campus: string;
  teacherName: string;
  taName: string;
  progressLabel: string | null;
  note: string | null;
  class: { id: string; name: string; classCode?: string };
  course: { id: string; name: string; courseCode?: string };
}

export interface AssignedExamItem {
  id: string;
  title: string;
  status?: string;
  durationMinutes?: number;
  questionCount?: number;
  openSessionDate?: string;
  closeSessionDate?: string;
  roomName?: string;
  campus?: string | null;
  attendanceStatus?: string;
  examType?: string;
  examCategory?: string;
  candidateOrder?: number;
  incidentStatus?: string;
  incidentReason?: string;
  retakeLocked?: boolean;
  courseId?: string;
  oralEstimatedMinutes?: number;
  oralEstimateIsAuto?: boolean;
}

export interface ExamFeedbackItem {
  sessionId: string;
  title: string;
  studentName: string;
  studentCode: string;
  systemName?: string;
  className?: string;
  courseName: string;
  score: number | null;
  maxScore: number;
  gradedAt: string;
  comment: string;
}

export interface VietnamAdminUnit {
  code: number;
  name: string;
  division_type?: string;
  codename?: string;
  phone_code?: number;
  wards?: VietnamAdminUnit[];
}

export interface ClientRunSummary {
  baseUrl: string;
  directApiBaseUrl: string;
  officerBaseUrl: string;
  endpointCount: number;
  endpoints: EndpointDescriptor[];
  publicFunnelCourses: PublicFunnelCourse[];
  publicFunnelOutlines: PublicFunnelCourseOutline[];
  publicPreviewLessonSample: PublicFunnelLessonDetail | null;
  authenticated: {
    configured: boolean;
    profile: StudentProfile | null;
    coursesCount: number | null;
  };
}

// ============================================================================
// Complete Discovered Endpoint Path Builders & Catalog
// ============================================================================

export const API_ENDPOINTS = {
  AUTH: {
    STUDENT_LOGIN: "/v1/auth/login/student",
    REFRESH_TOKEN: "/v1/auth/refresh-token",
    LOGOUT: "/v1/auth/logout",
    PERSONAL_TOKENS: "/v1/auth/personal-tokens",
    PERSONAL_TOKEN_BY_ID: (id: string) =>
      `/v1/auth/personal-tokens/${encodeURIComponent(id)}`,
    OAUTH_CLIENT_INFO: "/v1/oauth2/client-info",
    OAUTH_APPROVE: "/v1/oauth2/approve",
    OAUTH_APPS: "/v1/oauth2/apps",
    OAUTH_APP_BY_ID: (id: string) =>
      `/v1/oauth2/apps/${encodeURIComponent(id)}`,
    MCP_STUDENT: "/v1/mcp/student",
  },
  PUBLIC_FUNNEL: {
    COURSES: "/v1/public/funnel/courses",
    COURSE_OUTLINE: (courseId: string) =>
      `/v1/public/funnel/courses/${encodeURIComponent(courseId)}/outline`,
    LESSON: (lessonId: string) =>
      `/v1/public/funnel/lessons/${encodeURIComponent(lessonId)}`,
    REGISTER: "/v1/public/funnel/register",
  },
  STUDENT: {
    FUNNEL_MY_COURSES: "/v1/student/funnel/courses",
    FUNNEL_ENROLL: (courseId: string) =>
      `/v1/student/funnel/courses/${encodeURIComponent(courseId)}/enroll`,
    LEARNING_ADVICE_ALERTS: "/v1/student/learning-advice/alerts",
    LEARNING_ADVICE_COURSE: (courseId: string) =>
      `/v1/student/learning-advice/${encodeURIComponent(courseId)}`,
    TOMORROW_PREP: "/v1/student/tomorrow-prep",
    TOMORROW_PREP_COMPLETE: "/v1/student/tomorrow-prep/complete",
    PROFILE_ME: "/v1/student/profile/me",
    PROFILE_UPDATE: "/v1/student/profile/update",
    PROFILE_CHANGE_PASSWORD: "/v1/student/profile/change-password",
    CAPABILITY_ME: "/v1/student/capability-profile/me",
    TECHNOLOGIES: "/v1/student/technologies",
    COURSES: "/v1/student/courses",
    COURSES_BY_SYSTEM: (systemId: string) =>
      `/v1/student/courses/system/${encodeURIComponent(systemId)}`,
    COURSES_BY_SYSTEM_GROUPED: (systemId: string) =>
      `/v1/student/courses/system/${encodeURIComponent(systemId)}/grouped`,
    LEARNING_PATH_ROADMAP: (systemId?: string) =>
      `/v1/student/learning-path/roadmap${
        systemId ? `?systemId=${encodeURIComponent(systemId)}` : ""
      }`,
    COURSE_BY_ID: (courseId: string) =>
      `/v1/student/courses/${encodeURIComponent(courseId)}`,
    COURSE_PUBLISHED: (courseId: string) =>
      `/v1/student/courses/${encodeURIComponent(courseId)}/published`,
    COURSE_OUTLINE: (courseId: string) =>
      `/v1/student/courses/${encodeURIComponent(courseId)}/outline`,
    COURSE_SESSION_SLIDES: (courseId: string) =>
      `/v1/student/courses/${encodeURIComponent(courseId)}/session-slides`,
    SESSIONS_BY_COURSE: (courseId: string) =>
      `/v1/student/sessions/course/${encodeURIComponent(courseId)}`,
    SESSION_BY_ID: (sessionId: string) =>
      `/v1/student/sessions/${encodeURIComponent(sessionId)}`,
    SESSION_CONTENT: (sessionId: string) =>
      `/v1/student/sessions/${encodeURIComponent(sessionId)}/content`,
    SESSION_MINDMAP: (sessionId: string) =>
      `/v1/student/sessions/${encodeURIComponent(sessionId)}/mindmap`,
    SESSION_MINI_PROJECT_ENTRY: (sessionId: string) =>
      `/v1/student/sessions/${encodeURIComponent(sessionId)}/mini-project-entry`,
    SUBMIT_BLOCK: (blockId: string) =>
      `/v1/student/blocks/${encodeURIComponent(blockId)}/submit`,
    BLOCK_SUBMISSION_FILE: (blockId: string) =>
      `/v1/student/blocks/${encodeURIComponent(blockId)}/submission-file`,
    FLASHCARD_DECK_BY_ID: (deckId: string) =>
      `/v1/student/flashcard-decks/${encodeURIComponent(deckId)}`,
    FLASHCARD_DECK_PROGRESS: (deckId: string) =>
      `/v1/student/flashcard-decks/${encodeURIComponent(deckId)}/progress`,
    LESSONS_BY_SESSION: (sessionId: string) =>
      `/v1/student/lessons/session/${encodeURIComponent(sessionId)}`,
    LESSON_BY_ID: (lessonId: string) =>
      `/v1/student/lessons/${encodeURIComponent(lessonId)}`,
    QUIZ_BY_ID: (quizId: string) =>
      `/v1/student/quizzes/${encodeURIComponent(quizId)}`,
    PROGRESS_COURSE: (courseId: string) =>
      `/v1/student/progress/courses/${encodeURIComponent(courseId)}`,
    PROGRESS_COURSE_DETAIL: (courseId: string) =>
      `/v1/student/progress/courses/${encodeURIComponent(courseId)}/detail`,
    PROGRESS_LESSON_FOR_STUDY: (lessonId: string) =>
      `/v1/student/progress/lessons/${encodeURIComponent(lessonId)}`,
    PROGRESS_OPEN_LESSON: (lessonId: string) =>
      `/v1/student/progress/lessons/${encodeURIComponent(lessonId)}/open`,
    PROGRESS_SUBMIT_VIDEO: (lessonId: string) =>
      `/v1/student/progress/lessons/${encodeURIComponent(lessonId)}/video`,
    PROGRESS_SUBMIT_READING: (lessonId: string) =>
      `/v1/student/progress/lessons/${encodeURIComponent(lessonId)}/reading`,
    PROGRESS_SUBMIT_QUIZ: (lessonId: string) =>
      `/v1/student/progress/lessons/${encodeURIComponent(lessonId)}/quiz`,
    PROGRESS_SUBMIT_PRACTICE: (sessionId: string, practiceId: string) =>
      `/v1/student/progress/sessions/${encodeURIComponent(
        sessionId
      )}/practices/${encodeURIComponent(practiceId)}`,
    VIDEO_HEALTH_PLAYER_ERROR: (lessonId: string) =>
      `/v1/student/video-health/lessons/${encodeURIComponent(
        lessonId
      )}/player-error`,
    HOMEWORK_BY_SESSION: (sessionId: string) =>
      `/v1/student/homework/session/${encodeURIComponent(sessionId)}`,
    HOMEWORK_BY_ID: (homeworkId: string) =>
      `/v1/student/homework/${encodeURIComponent(homeworkId)}`,
    HOMEWORK_ORDER: "/v1/student/homework/order",
    HOMEWORK_ORDER_CANCEL: (sessionId: string, homeworkId: string) =>
      `/v1/student/homework/order/${encodeURIComponent(
        sessionId
      )}/${encodeURIComponent(homeworkId)}`,
    HOMEWORK_ORDER_OPTIONS: (sessionId: string) =>
      `/v1/student/homework/order-options/${encodeURIComponent(sessionId)}`,
    HOMEWORK_SUBMIT: "/v1/student/homework/submit",
    HOMEWORK_SUBMIT_WORKSHEET: "/v1/student/homework/submit-worksheet",
    HOMEWORK_AUDIO: "/v1/student/homework/audio",
    HOMEWORK_COMPLETION: (sessionId: string) =>
      `/v1/student/homework/completion/${encodeURIComponent(sessionId)}`,
    HOMEWORK_TEACHER_REVIEWS: (sessionId: string) =>
      `/v1/student/homework/${encodeURIComponent(sessionId)}/teacher-reviews`,
    HOMEWORK_SUBMISSIONS: (sessionId: string) =>
      `/v1/student/homework/${encodeURIComponent(sessionId)}/submissions`,
    GROUP_HOMEWORK_ASSIGNMENTS: "/v1/student/groups/homework-assignments",
    NOTIFICATIONS: "/v1/student/notifications",
    NOTIFICATIONS_CATEGORIES: "/v1/student/notifications/categories",
    NOTIFICATIONS_PINNED: "/v1/student/notifications/pinned",
    NOTIFICATIONS_ATTENTION: "/v1/student/notifications/attention",
    NOTIFICATIONS_BELL_UNREAD: "/v1/student/notifications/bell-unread",
    NOTIFICATIONS_UNREAD_COUNT: "/v1/student/notifications/unread-count",
    NOTIFICATION_BY_ID: (id: string) =>
      `/v1/student/notifications/${encodeURIComponent(id)}`,
    NOTIFICATION_VIEW: (id: string) =>
      `/v1/student/notifications/${encodeURIComponent(id)}/view`,
    NOTIFICATION_CONFIRM: (id: string) =>
      `/v1/student/notifications/${encodeURIComponent(id)}/confirm`,
    NOTIFICATIONS_CONFIRM_ALL: "/v1/student/notifications/confirm-all",
    STUDENT_CLASSES_MY: "/v1/student/student-classes/my-classes",
    TIMETABLES_MY: "/v1/student/timetables",
    SEARCH: (q: string, limit = 10) =>
      `/v1/student/search?q=${encodeURIComponent(q)}&limit=${limit}`,
    CLASS_LEARNING_RESOURCES: (classId: string) =>
      `/v1/student/classes/${encodeURIComponent(classId)}/resources`,
    SESSION_QUIZZES: "/v1/student/session-quizzes",
    SESSION_QUIZ_BY_ID: (id: string) =>
      `/v1/student/session-quizzes/${encodeURIComponent(id)}`,
    CLASS_QUIZ_SESSION_CURRENT: "/v1/student/class-quiz-sessions/current",
    CLASS_QUIZ_SESSION_SUBMIT: "/v1/student/class-quiz-sessions/submit",
    CLASS_QUIZ_SESSION_DRAFT: "/v1/student/class-quiz-sessions/draft",
    CLASS_QUIZ_SESSION_OPENED: "/v1/student/class-quiz-sessions/opened",
    CLASS_QUIZ_SESSION_RETAKE: "/v1/student/class-quiz-sessions/retake",
    CLASS_QUIZ_SESSION_BY_SESSION: "/v1/student/class-quiz-sessions/by-session",
    CLASS_QUIZ_SESSION_RESULT_DETAIL: (id: string) =>
      `/v1/student/class-quiz-sessions/results/${encodeURIComponent(id)}`,
    COURSE_CLASS_LEARNING_CRITERIA:
      "/v1/student/course-classes/learning-criteria",
    COURSE_CLASS_LEARNING_CRITERIA_DETAIL:
      "/v1/student/course-classes/learning-criteria/detail",
    COURSE_CLASS_FINALIZED_CLASSES:
      "/v1/student/course-classes/finalized-classes",
    FINAL_RESULT_TRANSCRIPT: "/v1/student/final-result/transcript",
    FINAL_RESULT_RANKING: "/v1/student/final-result/ranking",
    FINAL_RESULT_RANKING_COURSES: "/v1/student/final-result/ranking/courses",
    FINAL_RESULT_SCORE_SHEET: (courseId: string) =>
      `/v1/student/final-result/score-sheet/${encodeURIComponent(courseId)}`,
    FINAL_RESULT_BY_COURSE: (courseId: string) =>
      `/v1/student/final-result/result/${encodeURIComponent(courseId)}`,
    AUTO_RPOINT_DETAIL: (courseId: string) =>
      `/v1/student/auto-rpoint/${encodeURIComponent(courseId)}`,
    TUITION_ME: "/v1/student/tuition/me",
    ABSENCE_ALLOWANCE: "/v1/student/warnings/absence-allowance",
    ATTENDANCE_CHECK_IN: "/v1/student/attendance/check-in",
    LEAVE_REQUESTS: "/v1/student/leave-requests",
    LEAVE_REQUESTS_UPLOAD_PROOF: "/v1/student/leave-requests/upload-proof",
    LEAVE_REQUEST_BY_ID: (id: string) =>
      `/v1/student/leave-requests/${encodeURIComponent(id)}`,
    APPLICATION_REQUESTS: "/v1/student/application-requests",
    APPLICATION_REQUESTS_MY: "/v1/student/application-requests/my",
    APPLICATION_REQUESTS_UPLOAD_PROOF:
      "/v1/student/application-requests/upload-proof",
    APPLICATION_REQUESTS_RE_EXAM_COURSES:
      "/v1/student/application-requests/re-exam-courses",
    APPLICATION_REQUESTS_APPEAL_OPTIONS:
      "/v1/student/application-requests/appeal-options",
    APPLICATION_REQUEST_BY_ID: (id: string) =>
      `/v1/student/application-requests/${encodeURIComponent(id)}`,
    FORM_TEMPLATES: "/v1/student/form-templates",
    MONTHLY_FEEDBACK_CURRENT: "/v1/student/monthly-feedback/current",
    MONTHLY_FEEDBACK_PENDING: "/v1/student/monthly-feedback/pending",
    MONTHLY_FEEDBACK: "/v1/student/monthly-feedback",
  },
  CHATBOT: {
    CONVERSATIONS: "/v1/chat/conversations",
    CONVERSATION: (id: string) =>
      `/v1/chat/conversations/${encodeURIComponent(id)}`,
    CONVERSATION_MESSAGES: (id: string) =>
      `/v1/chat/conversations/${encodeURIComponent(id)}/messages`,
    CONVERSATION_MESSAGES_STREAM: (id: string) =>
      `/v1/chat/conversations/${encodeURIComponent(id)}/messages/stream`,
    CONVERSATION_SELECT_LESSON: (id: string) =>
      `/v1/chat/conversations/${encodeURIComponent(id)}/select-lesson`,
    QUOTA: "/v1/chat/quota",
    FEATURES: "/v1/chat/features",
    SUGGESTIONS: "/v1/chat/suggestions",
  },
  SPEAKING: {
    COURSES: "/v1/chat/speaking/courses",
    PRACTICES: "/v1/chat/speaking/practices",
    PRACTICE_NEXT: (id: string) =>
      `/v1/chat/speaking/practices/${encodeURIComponent(id)}/next`,
    PRACTICE_END: (id: string) =>
      `/v1/chat/speaking/practices/${encodeURIComponent(id)}/end`,
    PRACTICE_DIFFICULTY: (id: string) =>
      `/v1/chat/speaking/practices/${encodeURIComponent(id)}/difficulty`,
    STATS: "/v1/chat/speaking/stats",
    PHONEMES: "/v1/chat/speaking/phonemes",
    ROLEPLAY_SCENARIOS: "/v1/chat/speaking/roleplays/scenarios",
    ROLEPLAYS: "/v1/chat/speaking/roleplays",
    ROLEPLAY: (id: string) =>
      `/v1/chat/speaking/roleplays/${encodeURIComponent(id)}`,
    ROLEPLAY_TURNS: (id: string) =>
      `/v1/chat/speaking/roleplays/${encodeURIComponent(id)}/turns`,
    ROLEPLAY_END: (id: string) =>
      `/v1/chat/speaking/roleplays/${encodeURIComponent(id)}/end`,
  },
  PRONUNCIATION: {
    CONFIG: "/v1/chat/pronunciation/config",
    ASSESS: "/v1/chat/pronunciation/assess",
    ATTEMPTS: "/v1/chat/pronunciation/attempts",
    ATTEMPT_FEEDBACK: (id: string) =>
      `/v1/chat/pronunciation/attempts/${encodeURIComponent(id)}/feedback`,
    ATTEMPT_DRILL: (id: string) =>
      `/v1/chat/pronunciation/attempts/${encodeURIComponent(id)}/drill`,
    ATTEMPT_AUDIO: (id: string) =>
      `/v1/chat/pronunciation/attempts/${encodeURIComponent(id)}/audio`,
    WORD_BOOK: "/v1/chat/pronunciation/word-book",
    WORD_BOOK_SUMMARY: "/v1/chat/pronunciation/word-book/summary",
    WORD_BOOK_REVIEW: "/v1/chat/pronunciation/word-book/review",
    WORD_BOOK_ENTRY: (id: string) =>
      `/v1/chat/pronunciation/word-book/${encodeURIComponent(id)}`,
  },
  GAMIFICATION: {
    CHARACTER_CLASSES: "/gamification-api/character/classes",
    CHARACTER_ME: "/gamification-api/character/me",
    CHARACTER_CREATE: "/gamification-api/character",
    CHARACTER_EQUIP: "/gamification-api/character/equip",
    CHARACTER_INVENTORY: "/gamification-api/character/inventory",
    SHOP_CATALOG: "/gamification-api/shop/catalog",
    SHOP_VOUCHER_DETAIL: (id: string) =>
      `/gamification-api/shop/vouchers/${encodeURIComponent(id)}`,
    SHOP_REDEEM: "/gamification-api/shop/redeem",
    SHOP_ACTIVATE_ITEM: (id: string) =>
      `/gamification-api/shop/items/${encodeURIComponent(id)}/activate`,
    STREAK_STATUS: "/gamification-api/student/streak-status",
    XP_HISTORY: "/gamification-api/student/xp-history",
    COIN_HISTORY: "/gamification-api/student/coin-history",
    MY_VOUCHERS: "/gamification-api/student/my-vouchers",
    MARK_VOUCHER_USED: (id: string) =>
      `/gamification-api/student/my-vouchers/${encodeURIComponent(id)}/mark-used`,
    LEADERBOARD_PAGE: "/gamification-api/leaderboard",
    LEADERBOARD_ME: "/gamification-api/leaderboard/me",
  },
  EXAM_BFF: {
    LIST: "/api/exam/list",
    FEEDBACK: "/api/exam/feedback",
    ENTER: "/api/exam/enter",
  },
  OFFICER: {
    ME: "/api/officer/me",
    CLASS_ROSTER: (classId: string) =>
      `/api/officer/class/${encodeURIComponent(classId)}/roster`,
    TASKS: "/api/officer/tasks",
    TASK_DONE: (taskId: string) =>
      `/api/officer/tasks/${encodeURIComponent(taskId)}/done`,
    WEEKLY_REPORT: (classId: string) =>
      `/api/officer/class/${encodeURIComponent(classId)}/weekly-report`,
  },
  SYSTEM: {
    HEALTH: "/api/health",
    UPLOAD_IMAGE: "/api/upload/image",
    UPLOAD_FILE: "/api/upload/file",
  },
  EXTERNAL: {
    PROVINCES_BASE: "https://provinces.open-api.vn/api/v2",
    PROVINCES_LIST: "/p/",
    PROVINCE_WARDS: (code: number | string) => `/p/${code}?depth=2`,
  },
} as const;

const LMS_BASE = "https://lms-student.rikkei.edu.vn";
const DIRECT_LMS_BASE = "https://lmsapi.rikkeiedu.com";
const OFFICER_BASE = "https://sc.rikkeiedu.com";
const PROVINCES_BASE = "https://provinces.open-api.vn/api/v2";

function ep(
  id: string,
  method: HttpMethod,
  pathStr: string,
  category: EndpointCategory,
  requiresAuth: boolean,
  description: string,
  service: EndpointDescriptor["service"] = "lms",
  baseUrl: string = LMS_BASE
): EndpointDescriptor {
  return {
    id,
    method,
    service,
    baseUrl,
    path: pathStr,
    category,
    requiresAuth,
    readOnly: method === "GET",
    description,
  };
}

/** Complete machine-readable catalog of all HTTP API endpoints discovered on https://lms-student.rikkei.edu.vn */
export const API_ENDPOINT_CATALOG: readonly EndpointDescriptor[] = [
  // Auth & OAuth2 / MCP
  ep("auth.studentLogin", "POST", "/v1/auth/login/student", "auth", false, "Authenticate student with email, password, clientId='lms', and reCAPTCHA token"),
  ep("auth.refreshToken", "POST", "/v1/auth/refresh-token", "auth", false, "Exchange refreshToken for a new accessToken and refreshToken"),
  ep("auth.logout", "POST", "/v1/auth/logout", "auth", true, "Invalidate current student session"),
  ep("auth.listPersonalTokens", "GET", "/v1/auth/personal-tokens", "auth", true, "List personal access tokens (MCP/API)"),
  ep("auth.createPersonalToken", "POST", "/v1/auth/personal-tokens", "auth", true, "Create a named personal access token"),
  ep("auth.revokePersonalToken", "DELETE", "/v1/auth/personal-tokens/:id", "auth", true, "Revoke a personal access token"),
  ep("auth.listOAuthApps", "GET", "/v1/oauth2/apps", "auth", true, "List authorized OAuth2 apps"),
  ep("auth.revokeOAuthApp", "DELETE", "/v1/oauth2/apps/:id", "auth", true, "Revoke an authorized OAuth2 app"),
  ep("auth.getOAuthClientInfo", "GET", "/v1/oauth2/client-info", "auth", true, "Get OAuth2 client metadata by client_id and redirect_uri"),
  ep("auth.approveOAuth", "POST", "/v1/oauth2/approve", "auth", true, "Approve OAuth2 consent request and receive redirect URL"),
  ep("auth.mcpStudent", "POST", "/v1/mcp/student", "auth", true, "Student MCP endpoint on direct API host", "lms", DIRECT_LMS_BASE),

  // Public / Initial Funnel Endpoints
  ep("publicFunnel.courses", "GET", "/v1/public/funnel/courses", "public_funnel", false, "List public free-trial funnel courses"),
  ep("publicFunnel.courseOutline", "GET", "/v1/public/funnel/courses/:courseId/outline", "public_funnel", false, "Get public course outline with sessions and lesson summaries"),
  ep("publicFunnel.lesson", "GET", "/v1/public/funnel/lessons/:lessonId", "public_funnel", false, "Get public preview lesson details (locked flag, video, reading, blocks)"),
  ep("publicFunnel.register", "POST", "/v1/public/funnel/register", "public_funnel", false, "Register a new public free-trial funnel account (requires reCAPTCHA)"),

  // Profile & Portfolio
  ep("profile.me", "GET", "/v1/student/profile/me", "profile", true, "Get authenticated student's profile"),
  ep("profile.update", "PUT", "/v1/student/profile/update", "profile", true, "Update student profile fields and optional avatar (multipart/form-data)"),
  ep("profile.changePassword", "PATCH", "/v1/student/profile/change-password", "profile", true, "Change authenticated student's password"),
  ep("profile.capabilityGet", "GET", "/v1/student/capability-profile/me", "profile", true, "Get student capability/portfolio profile"),
  ep("profile.capabilityUpdate", "PUT", "/v1/student/capability-profile/me", "profile", true, "Update student capability/portfolio profile"),
  ep("profile.technologies", "GET", "/v1/student/technologies", "profile", true, "List available technology tags for student portfolio"),

  // Courses & Learning Path
  ep("courses.list", "GET", "/v1/student/courses", "courses", true, "List student's enrolled courses"),
  ep("courses.bySystem", "GET", "/v1/student/courses/system/:systemId", "courses", true, "List courses in a training system"),
  ep("courses.bySystemGrouped", "GET", "/v1/student/courses/system/:systemId/grouped", "courses", true, "List courses in a training system grouped by semester"),
  ep("courses.byId", "GET", "/v1/student/courses/:courseId", "courses", true, "Get course details by ID"),
  ep("courses.published", "GET", "/v1/student/courses/:courseId/published", "courses", true, "Get published curriculum metadata for a course"),
  ep("courses.outline", "GET", "/v1/student/courses/:courseId/outline", "courses", true, "Get course outline for enrolled student"),
  ep("courses.sessionSlides", "GET", "/v1/student/courses/:courseId/session-slides", "courses", true, "Get session slides for a course"),
  ep("courses.funnelMine", "GET", "/v1/student/funnel/courses", "courses", true, "List student's enrolled free-trial funnel courses"),
  ep("courses.funnelEnroll", "POST", "/v1/student/funnel/courses/:courseId/enroll", "courses", true, "Enroll authenticated student into a funnel course"),
  ep("courses.learningPathRoadmap", "GET", "/v1/student/learning-path/roadmap", "courses", true, "Get student learning path roadmap (optional systemId query)"),
  ep("courses.search", "GET", "/v1/student/search", "courses", true, "Search sessions and lessons (?q=&limit=)"),
  ep("courses.classResources", "GET", "/v1/student/classes/:classId/resources", "courses", true, "Get learning resources for a class (?courseId=&sessionId=)"),

  // Sessions, Lessons, Flashcards, Blocks
  ep("sessions.byCourse", "GET", "/v1/student/sessions/course/:courseId", "sessions_lessons", true, "List sessions belonging to a course"),
  ep("sessions.byId", "GET", "/v1/student/sessions/:sessionId", "sessions_lessons", true, "Get session detail by ID"),
  ep("sessions.content", "GET", "/v1/student/sessions/:sessionId/content", "sessions_lessons", true, "Get structured content blocks for a session"),
  ep("sessions.mindmapGet", "GET", "/v1/student/sessions/:sessionId/mindmap", "sessions_lessons", true, "Get student's mindmap for a session"),
  ep("sessions.mindmapUpdate", "PUT", "/v1/student/sessions/:sessionId/mindmap", "sessions_lessons", true, "Save student's mindmap for a session"),
  ep("sessions.miniProjectEntry", "PUT", "/v1/student/sessions/:sessionId/mini-project-entry", "sessions_lessons", true, "Submit mini-project URL for a session"),
  ep("lessons.bySession", "GET", "/v1/student/lessons/session/:sessionId", "sessions_lessons", true, "List lessons belonging to a session"),
  ep("lessons.byId", "GET", "/v1/student/lessons/:lessonId", "sessions_lessons", true, "Get lesson detail by ID"),
  ep("lessons.quizById", "GET", "/v1/student/quizzes/:quizId", "sessions_lessons", true, "Get lesson quiz detail by ID"),
  ep("flashcards.deckById", "GET", "/v1/student/flashcard-decks/:deckId", "sessions_lessons", true, "Get flashcard deck and cards"),
  ep("flashcards.progressGet", "GET", "/v1/student/flashcard-decks/:deckId/progress", "sessions_lessons", true, "Get student's progress on a flashcard deck"),
  ep("flashcards.progressUpdate", "PUT", "/v1/student/flashcard-decks/:deckId/progress", "sessions_lessons", true, "Update student's progress on a flashcard deck"),
  ep("blocks.submit", "POST", "/v1/student/blocks/:blockId/submit", "sessions_lessons", true, "Submit answer/payload for a session content block"),
  ep("blocks.uploadSubmissionFile", "POST", "/v1/student/blocks/:blockId/submission-file", "sessions_lessons", true, "Upload file attachment for a block submission (multipart)"),

  // Learning Progress & Video Health
  ep("progress.course", "GET", "/v1/student/progress/courses/:courseId", "progress", true, "Get course progress summary"),
  ep("progress.courseDetail", "GET", "/v1/student/progress/courses/:courseId/detail", "progress", true, "Get detailed per-session course progress for study view"),
  ep("progress.lessonForStudy", "GET", "/v1/student/progress/lessons/:lessonId", "progress", true, "Get lesson content and progress for study player"),
  ep("progress.openLesson", "POST", "/v1/student/progress/lessons/:lessonId/open", "progress", true, "Record opening a lesson"),
  ep("progress.submitVideo", "POST", "/v1/student/progress/lessons/:lessonId/video", "progress", true, "Report video playback progress for a lesson"),
  ep("progress.submitReading", "POST", "/v1/student/progress/lessons/:lessonId/reading", "progress", true, "Mark reading progress for a lesson"),
  ep("progress.submitQuiz", "POST", "/v1/student/progress/lessons/:lessonId/quiz", "progress", true, "Submit lesson quiz answers"),
  ep("progress.submitPractice", "POST", "/v1/student/progress/sessions/:sessionId/practices/:practiceId", "progress", true, "Submit session practice progress"),
  ep("progress.videoPlayerError", "POST", "/v1/student/video-health/lessons/:lessonId/player-error", "progress", true, "Report video player error code"),

  // Homework
  ep("homework.bySession", "GET", "/v1/student/homework/session/:sessionId", "homework", true, "List homework items for a session"),
  ep("homework.byId", "GET", "/v1/student/homework/:homeworkId", "homework", true, "Get homework item detail"),
  ep("homework.completion", "GET", "/v1/student/homework/completion/:sessionId", "homework", true, "Get homework completion status for a session"),
  ep("homework.orderOptions", "GET", "/v1/student/homework/order-options/:sessionId", "homework", true, "Get selectable homework order options for a session"),
  ep("homework.orderCreate", "POST", "/v1/student/homework/order", "homework", true, "Order/select a homework assignment"),
  ep("homework.orderCancel", "DELETE", "/v1/student/homework/order/:sessionId/:homeworkId", "homework", true, "Cancel a homework order"),
  ep("homework.submit", "POST", "/v1/student/homework/submit", "homework", true, "Submit homework answer"),
  ep("homework.submitWorksheet", "POST", "/v1/student/homework/submit-worksheet", "homework", true, "Submit worksheet homework"),
  ep("homework.uploadAudio", "POST", "/v1/student/homework/audio", "homework", true, "Upload audio recording for homework (multipart)"),
  ep("homework.submissions", "GET", "/v1/student/homework/:sessionId/submissions", "homework", true, "List student homework submissions (?homeworkId=)"),
  ep("homework.teacherReviews", "GET", "/v1/student/homework/:sessionId/teacher-reviews", "homework", true, "List teacher reviews on homework for a session"),
  ep("homework.groupAssignments", "GET", "/v1/student/groups/homework-assignments", "homework", true, "List group homework assignments"),

  // Quizzes & Class Quiz Sessions
  ep("quizzes.sessionQuizzes", "GET", "/v1/student/session-quizzes", "quizzes", true, "List session quizzes"),
  ep("quizzes.sessionQuizById", "GET", "/v1/student/session-quizzes/:id", "quizzes", true, "Get session quiz by ID"),
  ep("quizzes.classSessionCurrent", "GET", "/v1/student/class-quiz-sessions/current", "quizzes", true, "Get active class quiz session (?classId=&quizSessionId=)"),
  ep("quizzes.classSessionBySession", "GET", "/v1/student/class-quiz-sessions/by-session", "quizzes", true, "List class quiz session cards (?classId=&subjectId=&sessionId=)"),
  ep("quizzes.classSessionResultDetail", "GET", "/v1/student/class-quiz-sessions/results/:resultId", "quizzes", true, "Get class quiz session result detail"),
  ep("quizzes.classSessionOpened", "POST", "/v1/student/class-quiz-sessions/opened", "quizzes", true, "Mark class quiz session as opened"),
  ep("quizzes.classSessionDraft", "PUT", "/v1/student/class-quiz-sessions/draft", "quizzes", true, "Save class quiz session draft answers"),
  ep("quizzes.classSessionSubmit", "POST", "/v1/student/class-quiz-sessions/submit", "quizzes", true, "Submit class quiz session answers"),
  ep("quizzes.classSessionRetake", "POST", "/v1/student/class-quiz-sessions/retake", "quizzes", true, "Start a class quiz session retake"),

  // Notifications
  ep("notifications.list", "GET", "/v1/student/notifications", "notifications", true, "List student notifications (?categoryCode=&limit=&offset=)"),
  ep("notifications.categories", "GET", "/v1/student/notifications/categories", "notifications", true, "List notification categories"),
  ep("notifications.pinned", "GET", "/v1/student/notifications/pinned", "notifications", true, "List pinned notifications"),
  ep("notifications.attention", "GET", "/v1/student/notifications/attention", "notifications", true, "List urgent/attention notifications"),
  ep("notifications.bellUnread", "GET", "/v1/student/notifications/bell-unread", "notifications", true, "Get unread bell notifications and unread count"),
  ep("notifications.unreadCount", "GET", "/v1/student/notifications/unread-count", "notifications", true, "Get unread notification count"),
  ep("notifications.byId", "GET", "/v1/student/notifications/:id", "notifications", true, "Get notification detail by ID"),
  ep("notifications.view", "POST", "/v1/student/notifications/:id/view", "notifications", true, "Record viewing a notification"),
  ep("notifications.confirm", "PUT", "/v1/student/notifications/:id/confirm", "notifications", true, "Confirm reading a notification"),
  ep("notifications.confirmAll", "PUT", "/v1/student/notifications/confirm-all", "notifications", true, "Confirm all notifications as read"),

  // Schedule, Classes, Advice & Attendance
  ep("schedule.myClasses", "GET", "/v1/student/student-classes/my-classes", "schedule_attendance", true, "List student's enrolled classes"),
  ep("schedule.timetables", "GET", "/v1/student/timetables", "schedule_attendance", true, "Get student's class & exam timetables"),
  ep("schedule.learningAdviceAlerts", "GET", "/v1/student/learning-advice/alerts", "schedule_attendance", true, "Get academic learning advice alerts"),
  ep("schedule.learningAdviceCourse", "GET", "/v1/student/learning-advice/:courseId", "schedule_attendance", true, "Get course-specific learning advice (?classId=)"),
  ep("schedule.tomorrowPrep", "GET", "/v1/student/tomorrow-prep", "schedule_attendance", true, "Get preparation tasks for tomorrow's classes"),
  ep("schedule.tomorrowPrepComplete", "POST", "/v1/student/tomorrow-prep/complete", "schedule_attendance", true, "Mark a tomorrow-prep item as complete"),
  ep("schedule.attendanceCheckIn", "POST", "/v1/student/attendance/check-in", "schedule_attendance", true, "Check in for class attendance using QR/token"),

  // Results, Transcript, Criteria, Ranking, Tuition & Warnings
  ep("results.learningCriteria", "GET", "/v1/student/course-classes/learning-criteria", "results_tuition", true, "Get course-class learning criteria summary (?courseId=&classId=)"),
  ep("results.learningCriteriaDetail", "GET", "/v1/student/course-classes/learning-criteria/detail", "results_tuition", true, "Get detailed learning criteria breakdown (?courseId=&classId=)"),
  ep("results.finalizedClasses", "GET", "/v1/student/course-classes/finalized-classes", "results_tuition", true, "List finalized course classes"),
  ep("results.transcript", "GET", "/v1/student/final-result/transcript", "results_tuition", true, "Get student's academic transcript"),
  ep("results.ranking", "GET", "/v1/student/final-result/ranking", "results_tuition", true, "Get score ranking leaderboard (?size=&courseId=)"),
  ep("results.rankingCourses", "GET", "/v1/student/final-result/ranking/courses", "results_tuition", true, "List courses available for score ranking"),
  ep("results.scoreSheet", "GET", "/v1/student/final-result/score-sheet/:courseId", "results_tuition", true, "Get detailed score sheet for a course"),
  ep("results.byCourse", "GET", "/v1/student/final-result/result/:courseId", "results_tuition", true, "Get final result for a specific course"),
  ep("results.autoRpoint", "GET", "/v1/student/auto-rpoint/:courseId", "results_tuition", true, "Get auto R-point detail for a course (?classId=)"),
  ep("results.tuitionMe", "GET", "/v1/student/tuition/me", "results_tuition", true, "Get student's tuition status and schedule"),
  ep("results.absenceAllowance", "GET", "/v1/student/warnings/absence-allowance", "results_tuition", true, "Get absence allowance warnings"),

  // Student Services (Leave Requests, Application Requests, Templates, Feedback)
  ep("services.leaveRequestsList", "GET", "/v1/student/leave-requests", "student_services", true, "List student's leave requests"),
  ep("services.leaveRequestsCreate", "POST", "/v1/student/leave-requests", "student_services", true, "Create a leave request"),
  ep("services.leaveRequestsUploadProof", "POST", "/v1/student/leave-requests/upload-proof", "student_services", true, "Upload proof attachment for leave request (multipart)"),
  ep("services.leaveRequestById", "GET", "/v1/student/leave-requests/:id", "student_services", true, "Get leave request detail"),
  ep("services.leaveRequestUpdate", "PATCH", "/v1/student/leave-requests/:id", "student_services", true, "Update a leave request"),
  ep("services.applicationRequestsCreate", "POST", "/v1/student/application-requests", "student_services", true, "Create a student application request"),
  ep("services.applicationRequestsMy", "GET", "/v1/student/application-requests/my", "student_services", true, "List student's application requests (?startDate=&endDate=&type=&status=)"),
  ep("services.applicationRequestById", "GET", "/v1/student/application-requests/:id", "student_services", true, "Get application request detail"),
  ep("services.applicationReExamCourses", "GET", "/v1/student/application-requests/re-exam-courses", "student_services", true, "List eligible re-exam courses"),
  ep("services.applicationAppealOptions", "GET", "/v1/student/application-requests/appeal-options", "student_services", true, "List score appeal options"),
  ep("services.applicationUploadProof", "POST", "/v1/student/application-requests/upload-proof", "student_services", true, "Upload proof file for application request (multipart)"),
  ep("services.formTemplates", "GET", "/v1/student/form-templates", "student_services", true, "List downloadable student form templates"),
  ep("services.monthlyFeedbackCurrent", "GET", "/v1/student/monthly-feedback/current", "student_services", true, "Get current monthly feedback survey"),
  ep("services.monthlyFeedbackPending", "GET", "/v1/student/monthly-feedback/pending", "student_services", true, "List pending monthly feedback surveys"),
  ep("services.monthlyFeedbackSubmit", "POST", "/v1/student/monthly-feedback", "student_services", true, "Submit monthly feedback survey"),

  // AI Chatbot
  ep("chatbot.conversationsList", "GET", "/v1/chat/conversations", "chatbot", true, "List AI chat conversations (?scope=&lessonId=)"),
  ep("chatbot.conversationsCreate", "POST", "/v1/chat/conversations", "chatbot", true, "Create a new AI chat conversation"),
  ep("chatbot.conversationRename", "PATCH", "/v1/chat/conversations/:id", "chatbot", true, "Rename an AI chat conversation"),
  ep("chatbot.messagesList", "GET", "/v1/chat/conversations/:id/messages", "chatbot", true, "List messages in a conversation"),
  ep("chatbot.messagesSend", "POST", "/v1/chat/conversations/:id/messages", "chatbot", true, "Send a chat message (non-streaming)"),
  ep("chatbot.messagesStream", "POST", "/v1/chat/conversations/:id/messages/stream", "chatbot", true, "Send a chat message and receive SSE text/event-stream"),
  ep("chatbot.selectLesson", "POST", "/v1/chat/conversations/:id/select-lesson", "chatbot", true, "Bind a lesson context to a chat conversation"),
  ep("chatbot.quota", "GET", "/v1/chat/quota", "chatbot", true, "Get AI chat usage quota (?scope=)"),
  ep("chatbot.features", "GET", "/v1/chat/features", "chatbot", true, "Get enabled AI chat feature flags"),
  ep("chatbot.suggestions", "GET", "/v1/chat/suggestions", "chatbot", true, "Get prompt suggestions (?lessonId=&lessonTitle=)"),

  // AI Speaking & Pronunciation
  ep("speaking.courses", "GET", "/v1/chat/speaking/courses", "speaking_pronunciation", true, "List courses enabled for AI speaking practice"),
  ep("speaking.stats", "GET", "/v1/chat/speaking/stats", "speaking_pronunciation", true, "Get student speaking practice statistics"),
  ep("speaking.phonemes", "GET", "/v1/chat/speaking/phonemes", "speaking_pronunciation", true, "Get phoneme mastery progress (?language=)"),
  ep("speaking.practicesList", "GET", "/v1/chat/speaking/practices", "speaking_pronunciation", true, "List speaking practice history (?page=&limit=)"),
  ep("speaking.practicesCreate", "POST", "/v1/chat/speaking/practices", "speaking_pronunciation", true, "Start a new speaking practice session"),
  ep("speaking.practiceNext", "GET", "/v1/chat/speaking/practices/:id/next", "speaking_pronunciation", true, "Get next prompt in a speaking practice session"),
  ep("speaking.practiceEnd", "POST", "/v1/chat/speaking/practices/:id/end", "speaking_pronunciation", true, "End a speaking practice session"),
  ep("speaking.practiceDifficulty", "PATCH", "/v1/chat/speaking/practices/:id/difficulty", "speaking_pronunciation", true, "Adjust speaking practice difficulty"),
  ep("speaking.roleplayScenarios", "GET", "/v1/chat/speaking/roleplays/scenarios", "speaking_pronunciation", true, "List roleplay scenarios (?language=)"),
  ep("speaking.roleplaysList", "GET", "/v1/chat/speaking/roleplays", "speaking_pronunciation", true, "List roleplay session history (?page=&limit=)"),
  ep("speaking.roleplaysCreate", "POST", "/v1/chat/speaking/roleplays", "speaking_pronunciation", true, "Start a new roleplay session"),
  ep("speaking.roleplayById", "GET", "/v1/chat/speaking/roleplays/:id", "speaking_pronunciation", true, "Get roleplay session detail"),
  ep("speaking.roleplayTurn", "POST", "/v1/chat/speaking/roleplays/:id/turns", "speaking_pronunciation", true, "Submit audio turn in a roleplay session (multipart)"),
  ep("speaking.roleplayEnd", "POST", "/v1/chat/speaking/roleplays/:id/end", "speaking_pronunciation", true, "End a roleplay session"),
  ep("pronunciation.config", "GET", "/v1/chat/pronunciation/config", "speaking_pronunciation", true, "Get pronunciation assessment configuration"),
  ep("pronunciation.assess", "POST", "/v1/chat/pronunciation/assess", "speaking_pronunciation", true, "Assess audio pronunciation against reference text (multipart)"),
  ep("pronunciation.attemptsList", "GET", "/v1/chat/pronunciation/attempts", "speaking_pronunciation", true, "List pronunciation assessment attempts (?page=&limit=)"),
  ep("pronunciation.attemptFeedback", "GET", "/v1/chat/pronunciation/attempts/:id/feedback", "speaking_pronunciation", true, "Get AI feedback for a pronunciation attempt"),
  ep("pronunciation.attemptDrill", "GET", "/v1/chat/pronunciation/attempts/:id/drill", "speaking_pronunciation", true, "Get follow-up drill for a pronunciation attempt"),
  ep("pronunciation.attemptAudio", "GET", "/v1/chat/pronunciation/attempts/:id/audio", "speaking_pronunciation", true, "Download recorded audio blob for an attempt"),
  ep("pronunciation.wordBookList", "GET", "/v1/chat/pronunciation/word-book", "speaking_pronunciation", true, "List personal pronunciation word book (?language=&status=&limit=)"),
  ep("pronunciation.wordBookSummary", "GET", "/v1/chat/pronunciation/word-book/summary", "speaking_pronunciation", true, "Get word book summary (?language=)"),
  ep("pronunciation.wordBookReview", "GET", "/v1/chat/pronunciation/word-book/review", "speaking_pronunciation", true, "Get due word book review items (?language=&limit=)"),
  ep("pronunciation.wordBookDelete", "DELETE", "/v1/chat/pronunciation/word-book/:id", "speaking_pronunciation", true, "Remove entry from word book"),

  // Gamification API
  ep("gamification.characterClasses", "GET", "/gamification-api/character/classes", "gamification", true, "List RPG character classes", "gamification"),
  ep("gamification.characterMe", "GET", "/gamification-api/character/me", "gamification", true, "Get student's gamification character", "gamification"),
  ep("gamification.characterCreate", "POST", "/gamification-api/character", "gamification", true, "Create student's gamification character", "gamification"),
  ep("gamification.characterEquip", "POST", "/gamification-api/character/equip", "gamification", true, "Equip cosmetic/gear item on character", "gamification"),
  ep("gamification.characterInventory", "GET", "/gamification-api/character/inventory", "gamification", true, "Get student's character inventory", "gamification"),
  ep("gamification.shopCatalog", "GET", "/gamification-api/shop/catalog", "gamification", true, "List gamification shop catalog (?page=&limit=&category=)", "gamification"),
  ep("gamification.shopVoucherDetail", "GET", "/gamification-api/shop/vouchers/:id", "gamification", true, "Get shop voucher detail", "gamification"),
  ep("gamification.shopRedeem", "POST", "/gamification-api/shop/redeem", "gamification", true, "Redeem shop item or voucher", "gamification"),
  ep("gamification.shopActivateItem", "POST", "/gamification-api/shop/items/:id/activate", "gamification", true, "Activate a purchased shop item", "gamification"),
  ep("gamification.streakStatus", "GET", "/gamification-api/student/streak-status", "gamification", true, "Get daily study streak status", "gamification"),
  ep("gamification.xpHistory", "GET", "/gamification-api/student/xp-history", "gamification", true, "Get XP transaction history (?page=&limit=)", "gamification"),
  ep("gamification.coinHistory", "GET", "/gamification-api/student/coin-history", "gamification", true, "Get coin transaction history (?page=&limit=)", "gamification"),
  ep("gamification.myVouchers", "GET", "/gamification-api/student/my-vouchers", "gamification", true, "List redeemed student vouchers (?page=&limit=&status=)", "gamification"),
  ep("gamification.markVoucherUsed", "POST", "/gamification-api/student/my-vouchers/:id/mark-used", "gamification", true, "Mark a redeemed voucher as used", "gamification"),
  ep("gamification.leaderboardPage", "GET", "/gamification-api/leaderboard", "gamification", true, "Get gamification leaderboard page (?scope=&page=&limit=&systemId=)", "gamification"),
  ep("gamification.leaderboardMe", "GET", "/gamification-api/leaderboard/me", "gamification", true, "Get student's own gamification rank (?scope=&systemId=)", "gamification"),

  // Next.js BFF Exam API
  ep("examBff.list", "GET", "/api/exam/list", "exam_bff", true, "List assigned exams via Next.js BFF (cookie auth + same-origin headers)", "exam_bff"),
  ep("examBff.feedback", "GET", "/api/exam/feedback", "exam_bff", true, "Get exam grading feedbacks via Next.js BFF", "exam_bff"),
  ep("examBff.enter", "POST", "/api/exam/enter", "exam_bff", true, "Request exam portal SSO URL for an assigned exam", "exam_bff"),

  // Student Care / Officer API
  ep("officer.me", "GET", "/api/officer/me", "officer", true, "Check if student is a class officer", "officer", OFFICER_BASE),
  ep("officer.classRoster", "GET", "/api/officer/class/:classId/roster", "officer", true, "Get class roster for officer", "officer", OFFICER_BASE),
  ep("officer.tasks", "GET", "/api/officer/tasks", "officer", true, "List officer tasks", "officer", OFFICER_BASE),
  ep("officer.markTaskDone", "POST", "/api/officer/tasks/:taskId/done", "officer", true, "Mark an officer task done", "officer", OFFICER_BASE),
  ep("officer.weeklyReportGet", "GET", "/api/officer/class/:classId/weekly-report", "officer", true, "Get weekly officer report for a class", "officer", OFFICER_BASE),
  ep("officer.weeklyReportSubmit", "POST", "/api/officer/class/:classId/weekly-report", "officer", true, "Submit weekly officer report for a class", "officer", OFFICER_BASE),

  // System & Uploads
  ep("system.health", "GET", "/api/health", "system_upload", false, "Health check path declared in frontend (currently returns 404 on server)", "lms"),
  ep("system.uploadImage", "POST", "/api/upload/image", "system_upload", true, "Upload image file (multipart)", "lms"),
  ep("system.uploadFile", "POST", "/api/upload/file", "system_upload", true, "Upload generic file (multipart)", "lms"),

  // External Public Vietnam Address API (used in public funnel registration form)
  ep("externalAddress.provinces", "GET", "/p/", "external_address", false, "List Vietnam provinces/cities (provinces.open-api.vn)", "external_address", PROVINCES_BASE),
  ep("externalAddress.wards", "GET", "/p/:code?depth=2", "external_address", false, "List wards for a Vietnam province code (provinces.open-api.vn)", "external_address", PROVINCES_BASE),
];

// ============================================================================
// Client Configuration & Encapsulated Class
// ============================================================================

export interface RikkeiLmsClientOptions {
  baseUrl?: string;
  directApiBaseUrl?: string;
  officerBaseUrl?: string;
  accessToken?: string;
  refreshToken?: string;
  userAgent?: string;
  delayMs?: number;
  maxRequests?: number;
  timeoutMs?: number;
  maxRateLimitRetries?: number;
  envPath?: string;
  persistRefreshedTokens?: boolean;
}

export interface RequestOptions {
  method?: HttpMethod;
  body?: unknown;
  headers?: Record<string, string>;
  requireAuth?: boolean;
  parseAs?: "json" | "text" | "blob";
  baseUrl?: string;
  cookieAuth?: boolean;
  sameOriginHeaders?: boolean;
}

const DEFAULT_USER_AGENT = "api-client/1.0";
const DEFAULT_DELAY_MS = 250;
const DEFAULT_MAX_REQUESTS = 100;
const DEFAULT_TIMEOUT_MS = 15_000;
const DEFAULT_MAX_429_RETRIES = 2;

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function parseRetryAfterMs(headerVal: string | null): number | null {
  if (!headerVal) return null;
  const seconds = Number(headerVal);
  if (Number.isFinite(seconds) && seconds >= 0) {
    return Math.min(seconds * 1000, 60_000);
  }
  const parsedDate = Date.parse(headerVal);
  if (!Number.isNaN(parsedDate)) {
    return Math.min(Math.max(0, parsedDate - Date.now()), 60_000);
  }
  return null;
}

function extractErrorMessage(payload: unknown, fallback: string): string {
  if (typeof payload === "string" && payload.trim()) return payload.trim();
  if (payload && typeof payload === "object") {
    const obj = payload as ApiErrorPayload;
    if (Array.isArray(obj.message) && obj.message.length > 0) {
      return obj.message.map(String).join(", ");
    }
    if (typeof obj.message === "string" && obj.message.trim()) {
      return obj.message.trim();
    }
    if (typeof obj.error === "string" && obj.error.trim()) {
      return obj.error.trim();
    }
  }
  return fallback;
}

export class RikkeiLmsClient {
  public readonly baseUrl: string;
  public readonly directApiBaseUrl: string;
  public readonly officerBaseUrl: string;
  public readonly userAgent: string;
  public readonly delayMs: number;
  public readonly maxRequests: number;
  public readonly timeoutMs: number;
  public readonly maxRateLimitRetries: number;

  private accessToken: string | undefined;
  private refreshToken: string | undefined;
  private readonly envPath: string;
  private readonly persistRefreshedTokens: boolean;
  private refreshPromise: Promise<boolean> | null = null;
  private requestCount = 0;
  private lastRequestAt = 0;

  constructor(options: RikkeiLmsClientOptions = {}) {
    const envPath = options.envPath ?? DEFAULT_ENV_PATH;
    const env = loadLocalEnv(envPath);

    this.envPath = envPath;
    this.persistRefreshedTokens = options.persistRefreshedTokens ?? true;
    this.baseUrl = (
      options.baseUrl ??
      env.RIKKEI_LMS_BASE_URL ??
      LMS_BASE
    ).replace(/\/+$/, "");
    this.directApiBaseUrl = (
      options.directApiBaseUrl ??
      env.RIKKEI_LMS_DIRECT_API_URL ??
      DIRECT_LMS_BASE
    ).replace(/\/+$/, "");
    this.officerBaseUrl = (
      options.officerBaseUrl ??
      env.RIKKEI_LMS_OFFICER_API_URL ??
      OFFICER_BASE
    ).replace(/\/+$/, "");
    this.accessToken =
      options.accessToken ?? (env.RIKKEI_LMS_ACCESS_TOKEN || undefined);
    this.refreshToken =
      options.refreshToken ?? (env.RIKKEI_LMS_REFRESH_TOKEN || undefined);
    this.userAgent =
      options.userAgent ?? env.RIKKEI_LMS_USER_AGENT ?? DEFAULT_USER_AGENT;

    const envDelay = Number(env.RIKKEI_LMS_DELAY_MS);
    this.delayMs =
      options.delayMs ??
      (Number.isFinite(envDelay) && envDelay >= 0 ? envDelay : DEFAULT_DELAY_MS);

    const envMaxReq = Number(env.RIKKEI_LMS_MAX_REQUESTS);
    this.maxRequests =
      options.maxRequests ??
      (Number.isFinite(envMaxReq) && envMaxReq > 0
        ? envMaxReq
        : DEFAULT_MAX_REQUESTS);

    this.timeoutMs = options.timeoutMs ?? DEFAULT_TIMEOUT_MS;
    this.maxRateLimitRetries =
      options.maxRateLimitRetries ?? DEFAULT_MAX_429_RETRIES;
  }

  public hasCredentials(): boolean {
    return Boolean(this.accessToken || this.refreshToken);
  }

  public getRequestCount(): number {
    return this.requestCount;
  }

  public setTokens(tokens: AuthTokenPair): void {
    this.accessToken = tokens.accessToken;
    this.refreshToken = tokens.refreshToken;
    if (this.persistRefreshedTokens) {
      try {
        persistEnvKeys(
          {
            RIKKEI_LMS_ACCESS_TOKEN: tokens.accessToken,
            RIKKEI_LMS_REFRESH_TOKEN: tokens.refreshToken,
          },
          this.envPath
        );
      } catch {
        // Non-fatal if .env is read-only
      }
    }
  }

  public clearTokens(): void {
    this.accessToken = undefined;
    this.refreshToken = undefined;
  }

  private async paceAndCount(): Promise<void> {
    if (this.requestCount >= this.maxRequests) {
      throw new RikkeiApiError(
        0,
        `Request limit reached (${this.maxRequests}). Increase maxRequests or RIKKEI_LMS_MAX_REQUESTS to continue.`
      );
    }
    const elapsed = Date.now() - this.lastRequestAt;
    if (this.lastRequestAt > 0 && elapsed < this.delayMs) {
      await sleep(this.delayMs - elapsed);
    }
    this.requestCount += 1;
    this.lastRequestAt = Date.now();
  }

  private isAuthEndpoint(endpointPath: string): boolean {
    return (
      endpointPath.includes("/auth/refresh-token") ||
      endpointPath.includes("/auth/login")
    );
  }

  public async refreshAccessToken(): Promise<boolean> {
    if (!this.refreshToken) {
      this.clearTokens();
      return false;
    }
    if (!this.refreshPromise) {
      this.refreshPromise = this.executeTokenRefresh().finally(() => {
        this.refreshPromise = null;
      });
    }
    return this.refreshPromise;
  }

  private async executeTokenRefresh(): Promise<boolean> {
    if (!this.refreshToken) return false;
    await this.paceAndCount();
    try {
      const res = await fetch(
        `${this.baseUrl}${API_ENDPOINTS.AUTH.REFRESH_TOKEN}`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Accept: "application/json",
            "User-Agent": this.userAgent,
          },
          body: JSON.stringify({ refreshToken: this.refreshToken }),
          signal: AbortSignal.timeout(this.timeoutMs),
        }
      );
      if (!res.ok) {
        if (res.status === 401 || res.status === 403) {
          this.clearTokens();
        }
        return false;
      }
      const json = (await res.json()) as ApiEnvelope<AuthTokenPair>;
      if (json?.data?.accessToken && json?.data?.refreshToken) {
        this.setTokens(json.data);
        return true;
      }
      return false;
    } catch {
      return false;
    }
  }

  public async request<T>(
    endpointPath: string,
    options: RequestOptions = {},
    isRetryAfterRefresh = false,
    rateLimitAttempt = 0
  ): Promise<T> {
    const {
      method = "GET",
      body,
      headers: customHeaders = {},
      requireAuth = true,
      parseAs = "json",
      baseUrl = this.baseUrl,
      cookieAuth = false,
      sameOriginHeaders = false,
    } = options;

    if (requireAuth && !this.accessToken && this.refreshToken) {
      await this.refreshAccessToken();
    }

    await this.paceAndCount();

    const headers = new Headers(customHeaders);
    if (!headers.has("User-Agent")) {
      headers.set("User-Agent", this.userAgent);
    }
    if (!headers.has("Accept")) {
      headers.set("Accept", "application/json");
    }

    let requestBody: BodyInit | undefined;
    if (body instanceof FormData) {
      requestBody = body;
      headers.delete("Content-Type");
    } else if (body !== undefined) {
      requestBody = typeof body === "string" ? body : JSON.stringify(body);
      if (!headers.has("Content-Type")) {
        headers.set("Content-Type", "application/json");
      }
    }

    const tokenUsed = requireAuth ? this.accessToken : undefined;
    if (tokenUsed) {
      if (cookieAuth) {
        headers.set("Cookie", `lms_access_token=${tokenUsed}`);
      } else {
        headers.set("Authorization", `Bearer ${tokenUsed}`);
      }
    }

    if (sameOriginHeaders) {
      headers.set("Referer", `${this.baseUrl}/exams`);
      headers.set("Sec-Fetch-Site", "same-origin");
      headers.set("Sec-Fetch-Mode", "cors");
      headers.set("Sec-Fetch-Dest", "empty");
    }

    const url = endpointPath.startsWith("http")
      ? endpointPath
      : `${baseUrl}${endpointPath}`;

    const res = await fetch(url, {
      method,
      headers,
      body: requestBody,
      signal: AbortSignal.timeout(this.timeoutMs),
    });

    if (res.status === 429 && rateLimitAttempt < this.maxRateLimitRetries) {
      const waitMs =
        parseRetryAfterMs(res.headers.get("retry-after")) ??
        Math.min(2000 * (rateLimitAttempt + 1), 10_000);
      await sleep(waitMs);
      return this.request<T>(
        endpointPath,
        options,
        isRetryAfterRefresh,
        rateLimitAttempt + 1
      );
    }

    if (
      res.status === 401 &&
      requireAuth &&
      !isRetryAfterRefresh &&
      !this.isAuthEndpoint(endpointPath) &&
      this.refreshToken
    ) {
      const refreshed = await this.refreshAccessToken();
      if (refreshed) {
        return this.request<T>(endpointPath, options, true, rateLimitAttempt);
      }
    }

    if (!res.ok) {
      const contentType = res.headers.get("content-type") ?? "";
      const payload = contentType.includes("application/json")
        ? await res.json().catch(() => undefined)
        : await res.text().catch(() => undefined);
      const message = extractErrorMessage(
        payload,
        `HTTP ${res.status} ${res.statusText}`
      );
      throw new RikkeiApiError(res.status, message, payload);
    }

    if (res.status === 204) {
      return undefined as T;
    }
    if (parseAs === "text") {
      return (await res.text()) as T;
    }
    if (parseAs === "blob") {
      return (await res.blob()) as T;
    }
    const text = await res.text();
    if (!text) return undefined as T;
    return JSON.parse(text) as T;
  }

  public async requestData<T>(
    endpointPath: string,
    options: RequestOptions = {}
  ): Promise<T> {
    const res = await this.request<ApiEnvelope<T>>(endpointPath, options);
    return res.data;
  }

  // --------------------------------------------------------------------------
  // Auth & OAuth2 Endpoints
  // --------------------------------------------------------------------------

  public async studentLogin(
    payload: StudentLoginRequest
  ): Promise<AuthSessionResponse> {
    const data = await this.requestData<AuthSessionResponse>(
      API_ENDPOINTS.AUTH.STUDENT_LOGIN,
      {
        method: "POST",
        requireAuth: false,
        body: {
          email: payload.email,
          password: payload.password,
          clientId: payload.clientId ?? "lms",
          recaptchaToken: payload.recaptchaToken,
        },
      }
    );
    if (data.accessToken && data.refreshToken) {
      this.setTokens({
        accessToken: data.accessToken,
        refreshToken: data.refreshToken,
      });
    }
    return data;
  }

  public async logout(): Promise<void> {
    await this.request<unknown>(API_ENDPOINTS.AUTH.LOGOUT, { method: "POST" });
    this.clearTokens();
  }

  public async listPersonalTokens(): Promise<PersonalToken[]> {
    const res = await this.request<ApiEnvelope<PersonalToken[]>>(
      API_ENDPOINTS.AUTH.PERSONAL_TOKENS
    );
    return res?.data ?? [];
  }

  public async createPersonalToken(name: string): Promise<PersonalToken> {
    return this.requestData<PersonalToken>(API_ENDPOINTS.AUTH.PERSONAL_TOKENS, {
      method: "POST",
      body: { name },
    });
  }

  public async revokePersonalToken(id: string): Promise<void> {
    await this.request<void>(API_ENDPOINTS.AUTH.PERSONAL_TOKEN_BY_ID(id), {
      method: "DELETE",
    });
  }

  public async listOAuthApps(): Promise<OAuthApp[]> {
    const res = await this.request<ApiEnvelope<OAuthApp[]>>(
      API_ENDPOINTS.AUTH.OAUTH_APPS
    );
    return res?.data ?? [];
  }

  public async revokeOAuthApp(id: string): Promise<void> {
    await this.request<void>(API_ENDPOINTS.AUTH.OAUTH_APP_BY_ID(id), {
      method: "DELETE",
    });
  }

  public async getOAuthClientInfo(
    clientId: string,
    redirectUri: string
  ): Promise<OAuthClientInfo> {
    const qs = new URLSearchParams({
      client_id: clientId,
      redirect_uri: redirectUri,
    });
    return this.requestData<OAuthClientInfo>(
      `${API_ENDPOINTS.AUTH.OAUTH_CLIENT_INFO}?${qs.toString()}`
    );
  }

  public async approveOAuth(
    payload: OAuthApproveRequest
  ): Promise<{ redirect: string }> {
    return this.requestData<{ redirect: string }>(
      API_ENDPOINTS.AUTH.OAUTH_APPROVE,
      { method: "POST", body: payload }
    );
  }

  // --------------------------------------------------------------------------
  // Public / Initial Funnel Endpoints (No Auth Required)
  // --------------------------------------------------------------------------

  public async getPublicFunnelCourses(): Promise<PublicFunnelCourse[]> {
    return this.requestData<PublicFunnelCourse[]>(
      API_ENDPOINTS.PUBLIC_FUNNEL.COURSES,
      { requireAuth: false }
    );
  }

  public async getPublicFunnelCourseOutline(
    courseId: string
  ): Promise<PublicFunnelCourseOutline> {
    const outline = await this.requestData<PublicFunnelCourseOutline>(
      API_ENDPOINTS.PUBLIC_FUNNEL.COURSE_OUTLINE(courseId),
      { requireAuth: false }
    );
    if (outline?.course?.id && outline.course.id !== courseId) {
      throw new RikkeiApiError(
        500,
        `Course outline ID mismatch: requested ${courseId}, received ${outline.course.id}`
      );
    }
    return outline;
  }

  public async getPublicFunnelLesson(
    lessonId: string
  ): Promise<PublicFunnelLessonDetail> {
    const lesson = await this.requestData<PublicFunnelLessonDetail>(
      API_ENDPOINTS.PUBLIC_FUNNEL.LESSON(lessonId),
      { requireAuth: false }
    );
    if (lesson?.lessonId && lesson.lessonId !== lessonId) {
      throw new RikkeiApiError(
        500,
        `Lesson ID mismatch: requested ${lessonId}, received ${lesson.lessonId}`
      );
    }
    return lesson;
  }

  public async registerPublicFunnel(
    payload: PublicFunnelRegisterRequest
  ): Promise<AuthSessionResponse> {
    const res = await this.request<
      AuthSessionResponse | ApiEnvelope<AuthSessionResponse>
    >(API_ENDPOINTS.PUBLIC_FUNNEL.REGISTER, {
      method: "POST",
      requireAuth: false,
      body: payload,
    });
    return "user" in res ? res : res.data;
  }

  // --------------------------------------------------------------------------
  // Student Profile & Portfolio Endpoints
  // --------------------------------------------------------------------------

  public async getStudentProfile(): Promise<StudentProfile> {
    return this.requestData<StudentProfile>(API_ENDPOINTS.STUDENT.PROFILE_ME);
  }

  public async updateStudentProfile(
    payload: StudentProfileUpdateRequest
  ): Promise<StudentProfile> {
    const form = new FormData();
    const { avatar, ...rest } = payload;
    for (const [k, v] of Object.entries(rest)) {
      if (v !== undefined && v !== "") {
        form.append(k, String(v));
      }
    }
    if (avatar) form.append("avatar", avatar);
    return this.requestData<StudentProfile>(
      API_ENDPOINTS.STUDENT.PROFILE_UPDATE,
      { method: "PUT", body: form }
    );
  }

  public async changeStudentPassword(
    payload: ChangePasswordRequest
  ): Promise<void> {
    await this.request<void>(API_ENDPOINTS.STUDENT.PROFILE_CHANGE_PASSWORD, {
      method: "PATCH",
      body: payload,
    });
  }

  public async getCapabilityProfile(): Promise<CapabilityProfile> {
    return this.requestData<CapabilityProfile>(
      API_ENDPOINTS.STUDENT.CAPABILITY_ME
    );
  }

  public async updateCapabilityProfile(
    payload: CapabilityProfile
  ): Promise<CapabilityProfile> {
    return this.requestData<CapabilityProfile>(
      API_ENDPOINTS.STUDENT.CAPABILITY_ME,
      { method: "PUT", body: payload }
    );
  }

  public async getTechnologies(): Promise<TechnologyItem[]> {
    return this.requestData<TechnologyItem[]>(
      API_ENDPOINTS.STUDENT.TECHNOLOGIES
    );
  }

  // --------------------------------------------------------------------------
  // Student Courses, Sessions, Lessons, Progress & Search
  // --------------------------------------------------------------------------

  public async getStudentCourses(): Promise<StudentCourseSummary[]> {
    return this.requestData<StudentCourseSummary[]>(
      API_ENDPOINTS.STUDENT.COURSES
    );
  }

  public async getCoursesBySystem(
    systemId: string
  ): Promise<StudentCourseSummary[]> {
    return this.requestData<StudentCourseSummary[]>(
      API_ENDPOINTS.STUDENT.COURSES_BY_SYSTEM(systemId)
    );
  }

  public async getCoursesBySystemGrouped(
    systemId: string
  ): Promise<{ systemId: string; semesters: unknown[] }> {
    const data = await this.requestData<{ semesters?: unknown[] }>(
      API_ENDPOINTS.STUDENT.COURSES_BY_SYSTEM_GROUPED(systemId)
    );
    return {
      systemId,
      semesters: Array.isArray(data?.semesters) ? data.semesters : [],
    };
  }

  public async getCourseById(courseId: string): Promise<StudentCourseSummary> {
    return this.requestData<StudentCourseSummary>(
      API_ENDPOINTS.STUDENT.COURSE_BY_ID(courseId)
    );
  }

  public async getCoursePublished(courseId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.COURSE_PUBLISHED(courseId)
    );
  }

  public async getCourseOutline(courseId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.COURSE_OUTLINE(courseId)
    );
  }

  public async getCourseSessionSlides(courseId: string): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.COURSE_SESSION_SLIDES(courseId)
    );
    return Array.isArray(data) ? data : [];
  }

  public async getMyFunnelCourses(): Promise<PublicFunnelCourse[]> {
    return this.requestData<PublicFunnelCourse[]>(
      API_ENDPOINTS.STUDENT.FUNNEL_MY_COURSES
    );
  }

  public async enrollFunnelCourse(courseId: string): Promise<void> {
    await this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.FUNNEL_ENROLL(courseId),
      { method: "POST" }
    );
  }

  public async getLearningPathRoadmap(
    systemId?: string
  ): Promise<LearningPathRoadmap> {
    return this.requestData<LearningPathRoadmap>(
      API_ENDPOINTS.STUDENT.LEARNING_PATH_ROADMAP(systemId)
    );
  }

  public async searchStudentContent(
    query: string,
    limit = 10
  ): Promise<{ sessions: unknown[]; lessons: unknown[] }> {
    const data = await this.requestData<{
      sessions?: unknown[];
      lessons?: unknown[];
    }>(API_ENDPOINTS.STUDENT.SEARCH(query, limit));
    return {
      sessions: Array.isArray(data?.sessions) ? data.sessions : [],
      lessons: Array.isArray(data?.lessons) ? data.lessons : [],
    };
  }

  public async getSessionsByCourse(courseId: string): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.SESSIONS_BY_COURSE(courseId)
    );
    return Array.isArray(data) ? data : [];
  }

  public async getSessionById(sessionId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.SESSION_BY_ID(sessionId)
    );
  }

  public async getSessionContent(sessionId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.SESSION_CONTENT(sessionId)
    );
  }

  public async getSessionMindmap(sessionId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.SESSION_MINDMAP(sessionId)
    );
  }

  public async updateSessionMindmap(
    sessionId: string,
    payload: unknown
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.SESSION_MINDMAP(sessionId),
      { method: "PUT", body: payload }
    );
  }

  public async submitMiniProjectEntry(
    sessionId: string,
    submissionUrl: string
  ): Promise<void> {
    await this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.SESSION_MINI_PROJECT_ENTRY(sessionId),
      { method: "PUT", body: { submissionUrl } }
    );
  }

  public async getLessonsBySession(sessionId: string): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.LESSONS_BY_SESSION(sessionId)
    );
    return Array.isArray(data) ? data : [];
  }

  public async getLessonById(lessonId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.LESSON_BY_ID(lessonId)
    );
  }

  public async getQuizById(quizId: string): Promise<unknown> {
    return this.requestData<unknown>(API_ENDPOINTS.STUDENT.QUIZ_BY_ID(quizId));
  }

  public async getFlashcardDeck(deckId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.FLASHCARD_DECK_BY_ID(deckId)
    );
  }

  public async getFlashcardDeckProgress(deckId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.FLASHCARD_DECK_PROGRESS(deckId)
    );
  }

  public async updateFlashcardDeckProgress(
    deckId: string,
    payload: unknown
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.FLASHCARD_DECK_PROGRESS(deckId),
      { method: "PUT", body: payload }
    );
  }

  public async submitBlock(blockId: string, payload: unknown): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.SUBMIT_BLOCK(blockId),
      { method: "POST", body: payload }
    );
  }

  public async uploadBlockSubmissionFile(
    blockId: string,
    file: Blob
  ): Promise<unknown> {
    const form = new FormData();
    form.append("file", file);
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.BLOCK_SUBMISSION_FILE(blockId),
      { method: "POST", body: form }
    );
  }

  public async getCourseProgress(courseId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.PROGRESS_COURSE(courseId)
    );
  }

  public async getCourseProgressDetail(courseId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.PROGRESS_COURSE_DETAIL(courseId)
    );
  }

  public async getLessonForStudy(lessonId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.PROGRESS_LESSON_FOR_STUDY(lessonId)
    );
  }

  public async openLesson(lessonId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.PROGRESS_OPEN_LESSON(lessonId),
      { method: "POST" }
    );
  }

  public async submitVideoProgress(
    lessonId: string,
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_VIDEO(lessonId),
      { method: "POST", body: payload }
    );
  }

  public async submitReadingProgress(
    lessonId: string,
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_READING(lessonId),
      { method: "POST", body: payload }
    );
  }

  public async submitQuizProgress(
    lessonId: string,
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_QUIZ(lessonId),
      { method: "POST", body: payload }
    );
  }

  public async submitPracticeProgress(
    sessionId: string,
    practiceId: string,
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.PROGRESS_SUBMIT_PRACTICE(sessionId, practiceId),
      { method: "POST", body: payload }
    );
  }

  public async reportVideoPlayerError(
    lessonId: string,
    code: string | number
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.VIDEO_HEALTH_PLAYER_ERROR(lessonId),
      { method: "POST", body: { code } }
    );
  }

  public async getClassLearningResources(
    classId: string,
    params?: { courseId?: string; sessionId?: string }
  ): Promise<unknown[]> {
    const qs = new URLSearchParams();
    if (params?.courseId) qs.set("courseId", params.courseId);
    if (params?.sessionId) qs.set("sessionId", params.sessionId);
    const suffix = qs.toString() ? `?${qs.toString()}` : "";
    const data = await this.requestData<unknown[]>(
      `${API_ENDPOINTS.STUDENT.CLASS_LEARNING_RESOURCES(classId)}${suffix}`
    );
    return Array.isArray(data) ? data : [];
  }

  // --------------------------------------------------------------------------
  // Homework & Quizzes
  // --------------------------------------------------------------------------

  public async getHomeworkBySession(sessionId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.HOMEWORK_BY_SESSION(sessionId)
    );
  }

  public async getHomeworkById(homeworkId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.HOMEWORK_BY_ID(homeworkId)
    );
  }

  public async getHomeworkCompletion(sessionId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.HOMEWORK_COMPLETION(sessionId)
    );
  }

  public async getHomeworkOrderOptions(sessionId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.HOMEWORK_ORDER_OPTIONS(sessionId)
    );
  }

  public async orderHomework(payload: Record<string, unknown>): Promise<unknown> {
    return this.requestData<unknown>(API_ENDPOINTS.STUDENT.HOMEWORK_ORDER, {
      method: "POST",
      body: payload,
    });
  }

  public async cancelHomeworkOrder(
    sessionId: string,
    homeworkId: string
  ): Promise<void> {
    await this.requestData<void>(
      API_ENDPOINTS.STUDENT.HOMEWORK_ORDER_CANCEL(sessionId, homeworkId),
      { method: "DELETE" }
    );
  }

  public async submitHomework(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(API_ENDPOINTS.STUDENT.HOMEWORK_SUBMIT, {
      method: "POST",
      body: payload,
    });
  }

  public async submitHomeworkWorksheet(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.HOMEWORK_SUBMIT_WORKSHEET,
      { method: "POST", body: payload }
    );
  }

  public async uploadHomeworkAudio(
    audioBlob: Blob,
    filename = "recording.wav"
  ): Promise<{ url: string }> {
    const form = new FormData();
    form.append("file", audioBlob, filename);
    return this.requestData<{ url: string }>(
      API_ENDPOINTS.STUDENT.HOMEWORK_AUDIO,
      { method: "POST", body: form }
    );
  }

  public async getHomeworkSubmissions(
    sessionId: string,
    homeworkId?: string
  ): Promise<unknown> {
    const suffix = homeworkId
      ? `?homeworkId=${encodeURIComponent(homeworkId)}`
      : "";
    return this.requestData<unknown>(
      `${API_ENDPOINTS.STUDENT.HOMEWORK_SUBMISSIONS(sessionId)}${suffix}`
    );
  }

  public async getHomeworkTeacherReviews(sessionId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.HOMEWORK_TEACHER_REVIEWS(sessionId)
    );
  }

  public async getGroupHomeworkAssignments(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.GROUP_HOMEWORK_ASSIGNMENTS
    );
    return Array.isArray(data) ? data : [];
  }

  public async getSessionQuizzes(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.SESSION_QUIZZES
    );
    return Array.isArray(data) ? data : [];
  }

  public async getSessionQuizById(id: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.SESSION_QUIZ_BY_ID(id)
    );
  }

  public async getCurrentClassQuizSession(params?: {
    classId?: string;
    quizSessionId?: string;
  }): Promise<unknown> {
    const qs = new URLSearchParams();
    if (params?.classId) qs.set("classId", params.classId);
    if (params?.quizSessionId) qs.set("quizSessionId", params.quizSessionId);
    const suffix = qs.toString() ? `?${qs.toString()}` : "";
    return this.requestData<unknown>(
      `${API_ENDPOINTS.STUDENT.CLASS_QUIZ_SESSION_CURRENT}${suffix}`
    );
  }

  public async getClassQuizSessionsBySession(
    classId: string,
    subjectId: string,
    sessionId: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({ classId, subjectId, sessionId });
    return this.requestData<unknown>(
      `${API_ENDPOINTS.STUDENT.CLASS_QUIZ_SESSION_BY_SESSION}?${qs.toString()}`
    );
  }

  public async getClassQuizResultDetail(resultId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.CLASS_QUIZ_SESSION_RESULT_DETAIL(resultId)
    );
  }

  public async markClassQuizOpened(quizSessionId: string): Promise<void> {
    await this.requestData<void>(
      API_ENDPOINTS.STUDENT.CLASS_QUIZ_SESSION_OPENED,
      { method: "POST", body: { quizSessionId } }
    );
  }

  public async saveClassQuizDraft(
    payload: Record<string, unknown>
  ): Promise<void> {
    await this.requestData<void>(
      API_ENDPOINTS.STUDENT.CLASS_QUIZ_SESSION_DRAFT,
      { method: "PUT", body: payload }
    );
  }

  public async submitClassQuizSession(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.CLASS_QUIZ_SESSION_SUBMIT,
      { method: "POST", body: payload }
    );
  }

  public async retakeClassQuizSession(quizSessionId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.CLASS_QUIZ_SESSION_RETAKE,
      { method: "POST", body: { quizSessionId } }
    );
  }

  // --------------------------------------------------------------------------
  // Notifications
  // --------------------------------------------------------------------------

  public async getNotifications(params?: {
    categoryCode?: string;
    limit?: number;
    offset?: number;
  }): Promise<NotificationListResponse> {
    const qs = new URLSearchParams();
    if (params?.categoryCode) qs.set("categoryCode", params.categoryCode);
    if (params?.limit != null) qs.set("limit", String(params.limit));
    if (params?.offset != null) qs.set("offset", String(params.offset));
    const suffix = qs.toString() ? `?${qs.toString()}` : "";
    return this.requestData<NotificationListResponse>(
      `${API_ENDPOINTS.STUDENT.NOTIFICATIONS}${suffix}`
    );
  }

  public async getNotificationCategories(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.NOTIFICATIONS_CATEGORIES
    );
    return Array.isArray(data) ? data : [];
  }

  public async getPinnedNotifications(): Promise<NotificationItem[]> {
    const data = await this.requestData<NotificationItem[]>(
      API_ENDPOINTS.STUDENT.NOTIFICATIONS_PINNED
    );
    return Array.isArray(data) ? data : [];
  }

  public async getAttentionNotifications(): Promise<NotificationItem[]> {
    const data = await this.requestData<NotificationItem[]>(
      API_ENDPOINTS.STUDENT.NOTIFICATIONS_ATTENTION
    );
    return Array.isArray(data) ? data : [];
  }

  public async getBellUnreadNotifications(): Promise<{
    items: NotificationItem[];
    unreadCount: number;
  }> {
    return this.requestData<{
      items: NotificationItem[];
      unreadCount: number;
    }>(API_ENDPOINTS.STUDENT.NOTIFICATIONS_BELL_UNREAD);
  }

  public async getUnreadNotificationCount(): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.NOTIFICATIONS_UNREAD_COUNT
    );
  }

  public async getNotificationById(id: string): Promise<NotificationItem> {
    return this.requestData<NotificationItem>(
      API_ENDPOINTS.STUDENT.NOTIFICATION_BY_ID(id)
    );
  }

  public async recordNotificationView(id: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.NOTIFICATION_VIEW(id),
      { method: "POST" }
    );
  }

  public async confirmNotificationRead(id: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.NOTIFICATION_CONFIRM(id),
      { method: "PUT" }
    );
  }

  public async confirmAllNotifications(): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.NOTIFICATIONS_CONFIRM_ALL,
      { method: "PUT" }
    );
  }

  // --------------------------------------------------------------------------
  // Schedule, Classes, Advice, Results, Tuition & Student Services
  // --------------------------------------------------------------------------

  public async getMyClasses(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.STUDENT_CLASSES_MY
    );
    return Array.isArray(data) ? data : [];
  }

  public async getMyTimetables(): Promise<TimetableItem[]> {
    const data = await this.requestData<TimetableItem[]>(
      API_ENDPOINTS.STUDENT.TIMETABLES_MY
    );
    return Array.isArray(data) ? data : [];
  }

  public async getLearningAdviceAlerts(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.LEARNING_ADVICE_ALERTS
    );
    return Array.isArray(data) ? data : [];
  }

  public async getLearningAdviceForCourse(
    courseId: string,
    classId: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({ classId });
    return this.requestData<unknown>(
      `${API_ENDPOINTS.STUDENT.LEARNING_ADVICE_COURSE(courseId)}?${qs.toString()}`
    );
  }

  public async getTomorrowPrep(): Promise<unknown> {
    return this.requestData<unknown>(API_ENDPOINTS.STUDENT.TOMORROW_PREP);
  }

  public async completeTomorrowPrep(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.TOMORROW_PREP_COMPLETE,
      { method: "POST", body: payload }
    );
  }

  public async attendanceCheckIn(token: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.ATTENDANCE_CHECK_IN,
      { method: "POST", body: { token } }
    );
  }

  public async getLearningCriteria(
    courseId: string,
    classId: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({ courseId, classId });
    return this.requestData<unknown>(
      `${API_ENDPOINTS.STUDENT.COURSE_CLASS_LEARNING_CRITERIA}?${qs.toString()}`
    );
  }

  public async getLearningCriteriaDetail(
    courseId: string,
    classId: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({ courseId, classId });
    return this.requestData<unknown>(
      `${API_ENDPOINTS.STUDENT.COURSE_CLASS_LEARNING_CRITERIA_DETAIL}?${qs.toString()}`
    );
  }

  public async getFinalizedClasses(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.COURSE_CLASS_FINALIZED_CLASSES
    );
    return Array.isArray(data) ? data : [];
  }

  public async getTranscript(): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.FINAL_RESULT_TRANSCRIPT
    );
  }

  public async getFinalResultRanking(
    size = 20,
    courseId?: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({ size: String(size) });
    if (courseId) qs.set("courseId", courseId);
    return this.requestData<unknown>(
      `${API_ENDPOINTS.STUDENT.FINAL_RESULT_RANKING}?${qs.toString()}`
    );
  }

  public async getFinalResultRankingCourses(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.FINAL_RESULT_RANKING_COURSES
    );
    return Array.isArray(data) ? data : [];
  }

  public async getScoreSheet(courseId: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.FINAL_RESULT_SCORE_SHEET(courseId)
    );
  }

  public async getFinalResultByCourse(courseId: string): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.FINAL_RESULT_BY_COURSE(courseId)
    );
    return Array.isArray(data) ? data : [];
  }

  public async getAutoRpointDetail(
    courseId: string,
    classId: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({ classId });
    return this.requestData<unknown>(
      `${API_ENDPOINTS.STUDENT.AUTO_RPOINT_DETAIL(courseId)}?${qs.toString()}`
    );
  }

  public async getMyTuition(): Promise<unknown> {
    return this.requestData<unknown>(API_ENDPOINTS.STUDENT.TUITION_ME);
  }

  public async getMyAbsenceAllowance(): Promise<unknown> {
    return this.requestData<unknown>(API_ENDPOINTS.STUDENT.ABSENCE_ALLOWANCE);
  }

  public async getLeaveRequests(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.LEAVE_REQUESTS
    );
    return Array.isArray(data) ? data : [];
  }

  public async createLeaveRequest(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(API_ENDPOINTS.STUDENT.LEAVE_REQUESTS, {
      method: "POST",
      body: payload,
    });
  }

  public async getLeaveRequestById(id: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.LEAVE_REQUEST_BY_ID(id)
    );
  }

  public async updateLeaveRequest(
    id: string,
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.LEAVE_REQUEST_BY_ID(id),
      { method: "PATCH", body: payload }
    );
  }

  public async uploadLeaveRequestProof(file: Blob): Promise<{ url: string }> {
    const form = new FormData();
    form.append("file", file);
    return this.requestData<{ url: string }>(
      API_ENDPOINTS.STUDENT.LEAVE_REQUESTS_UPLOAD_PROOF,
      { method: "POST", body: form }
    );
  }

  public async getMyApplicationRequests(filters?: {
    startDate?: string;
    endDate?: string;
    type?: string;
    status?: string;
  }): Promise<unknown[]> {
    const qs = new URLSearchParams();
    if (filters?.startDate) qs.append("startDate", filters.startDate);
    if (filters?.endDate) qs.append("endDate", filters.endDate);
    if (filters?.type && filters.type !== "ALL") qs.append("type", filters.type);
    if (filters?.status && filters.status !== "ALL")
      qs.append("status", filters.status);
    const suffix = qs.toString() ? `?${qs.toString()}` : "";
    const data = await this.requestData<unknown[]>(
      `${API_ENDPOINTS.STUDENT.APPLICATION_REQUESTS_MY}${suffix}`
    );
    return Array.isArray(data) ? data : [];
  }

  public async getApplicationRequestById(id: string): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.APPLICATION_REQUEST_BY_ID(id)
    );
  }

  public async createApplicationRequest(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.APPLICATION_REQUESTS,
      { method: "POST", body: payload }
    );
  }

  public async getReExamCourses(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.APPLICATION_REQUESTS_RE_EXAM_COURSES
    );
    return Array.isArray(data) ? data : [];
  }

  public async getAppealOptions(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.APPLICATION_REQUESTS_APPEAL_OPTIONS
    );
    return Array.isArray(data) ? data : [];
  }

  public async uploadApplicationProof(file: Blob): Promise<{ url: string }> {
    const form = new FormData();
    form.append("file", file);
    return this.requestData<{ url: string }>(
      API_ENDPOINTS.STUDENT.APPLICATION_REQUESTS_UPLOAD_PROOF,
      { method: "POST", body: form }
    );
  }

  public async getFormTemplates(): Promise<unknown[]> {
    const data = await this.requestData<unknown[]>(
      API_ENDPOINTS.STUDENT.FORM_TEMPLATES
    );
    return Array.isArray(data) ? data : [];
  }

  public async getCurrentMonthlyFeedback(): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.MONTHLY_FEEDBACK_CURRENT
    );
  }

  public async getPendingMonthlyFeedback(): Promise<unknown> {
    return this.requestData<unknown>(
      API_ENDPOINTS.STUDENT.MONTHLY_FEEDBACK_PENDING
    );
  }

  public async submitMonthlyFeedback(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.requestData<unknown>(API_ENDPOINTS.STUDENT.MONTHLY_FEEDBACK, {
      method: "POST",
      body: payload,
    });
  }

  // --------------------------------------------------------------------------
  // AI Chatbot, Speaking & Pronunciation
  // --------------------------------------------------------------------------

  public async listChatConversations(
    scope?: string,
    lessonId?: string
  ): Promise<unknown> {
    const qs = new URLSearchParams();
    if (scope) qs.set("scope", scope);
    if (scope === "LEARNING" && lessonId) qs.set("lessonId", lessonId);
    const suffix = qs.toString() ? `?${qs.toString()}` : "";
    return this.request<unknown>(
      `${API_ENDPOINTS.CHATBOT.CONVERSATIONS}${suffix}`
    );
  }

  public async createChatConversation(
    payload: Record<string, unknown> = {}
  ): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.CHATBOT.CONVERSATIONS, {
      method: "POST",
      body: payload,
    });
  }

  public async renameChatConversation(
    id: string,
    title: string
  ): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.CHATBOT.CONVERSATION(id), {
      method: "PATCH",
      body: { title },
    });
  }

  public async listChatMessages(conversationId: string): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.CHATBOT.CONVERSATION_MESSAGES(conversationId)
    );
  }

  public async sendChatMessage(
    conversationId: string,
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.CHATBOT.CONVERSATION_MESSAGES(conversationId),
      { method: "POST", body: payload }
    );
  }

  public async selectChatLesson(
    conversationId: string,
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.CHATBOT.CONVERSATION_SELECT_LESSON(conversationId),
      { method: "POST", body: payload }
    );
  }

  public async getChatQuota(scope?: string): Promise<unknown> {
    const suffix = scope ? `?scope=${encodeURIComponent(scope)}` : "";
    return this.request<unknown>(`${API_ENDPOINTS.CHATBOT.QUOTA}${suffix}`);
  }

  public async getChatFeatures(): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.CHATBOT.FEATURES);
  }

  public async getChatSuggestions(params?: {
    lessonId?: string;
    lessonTitle?: string;
  }): Promise<unknown> {
    const qs = new URLSearchParams();
    if (params?.lessonId) qs.set("lessonId", params.lessonId);
    if (params?.lessonTitle) qs.set("lessonTitle", params.lessonTitle);
    const suffix = qs.toString() ? `?${qs.toString()}` : "";
    return this.request<unknown>(
      `${API_ENDPOINTS.CHATBOT.SUGGESTIONS}${suffix}`
    );
  }

  public async getSpeakingCourses(): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.SPEAKING.COURSES);
  }

  public async getSpeakingStats(): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.SPEAKING.STATS);
  }

  public async getSpeakingPhonemes(language?: string): Promise<unknown> {
    const suffix = language ? `?language=${encodeURIComponent(language)}` : "";
    return this.request<unknown>(`${API_ENDPOINTS.SPEAKING.PHONEMES}${suffix}`);
  }

  public async listSpeakingPractices(page = 1, limit = 20): Promise<unknown> {
    const qs = new URLSearchParams({
      page: String(page),
      limit: String(limit),
    });
    return this.request<unknown>(
      `${API_ENDPOINTS.SPEAKING.PRACTICES}?${qs.toString()}`
    );
  }

  public async startSpeakingPractice(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.SPEAKING.PRACTICES, {
      method: "POST",
      body: payload,
    });
  }

  public async getNextSpeakingItem(practiceId: string): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.SPEAKING.PRACTICE_NEXT(practiceId)
    );
  }

  public async endSpeakingPractice(practiceId: string): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.SPEAKING.PRACTICE_END(practiceId),
      { method: "POST" }
    );
  }

  public async updateSpeakingPracticeDifficulty(
    practiceId: string,
    difficulty: string
  ): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.SPEAKING.PRACTICE_DIFFICULTY(practiceId),
      { method: "PATCH", body: { difficulty } }
    );
  }

  public async getRoleplayScenarios(language?: string): Promise<unknown> {
    const suffix = language ? `?language=${encodeURIComponent(language)}` : "";
    return this.request<unknown>(
      `${API_ENDPOINTS.SPEAKING.ROLEPLAY_SCENARIOS}${suffix}`
    );
  }

  public async listRoleplays(page = 1, limit = 20): Promise<unknown> {
    const qs = new URLSearchParams({
      page: String(page),
      limit: String(limit),
    });
    return this.request<unknown>(
      `${API_ENDPOINTS.SPEAKING.ROLEPLAYS}?${qs.toString()}`
    );
  }

  public async startRoleplay(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.SPEAKING.ROLEPLAYS, {
      method: "POST",
      body: payload,
    });
  }

  public async getRoleplayById(id: string): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.SPEAKING.ROLEPLAY(id));
  }

  public async submitRoleplayTurn(id: string, audio: Blob): Promise<unknown> {
    const form = new FormData();
    form.append("audio", audio, "recording.wav");
    return this.request<unknown>(API_ENDPOINTS.SPEAKING.ROLEPLAY_TURNS(id), {
      method: "POST",
      body: form,
    });
  }

  public async endRoleplay(id: string): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.SPEAKING.ROLEPLAY_END(id), {
      method: "POST",
    });
  }

  public async getPronunciationConfig(): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.PRONUNCIATION.CONFIG);
  }

  public async assessPronunciation(params: {
    audio: Blob;
    referenceText: string;
    language: string;
    practiceId?: string;
    itemId?: string;
    sessionId?: string;
  }): Promise<unknown> {
    const form = new FormData();
    form.append("audio", params.audio, "recording.wav");
    form.append("referenceText", params.referenceText);
    form.append("language", params.language);
    if (params.practiceId) form.append("practiceId", params.practiceId);
    if (params.itemId) form.append("itemId", params.itemId);
    if (params.sessionId) form.append("sessionId", params.sessionId);
    return this.request<unknown>(API_ENDPOINTS.PRONUNCIATION.ASSESS, {
      method: "POST",
      body: form,
    });
  }

  public async listPronunciationAttempts(
    page = 1,
    limit = 20
  ): Promise<unknown> {
    const qs = new URLSearchParams({
      page: String(page),
      limit: String(limit),
    });
    return this.request<unknown>(
      `${API_ENDPOINTS.PRONUNCIATION.ATTEMPTS}?${qs.toString()}`
    );
  }

  public async getPronunciationFeedback(attemptId: string): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.PRONUNCIATION.ATTEMPT_FEEDBACK(attemptId)
    );
  }

  public async getPronunciationDrill(attemptId: string): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.PRONUNCIATION.ATTEMPT_DRILL(attemptId)
    );
  }

  public async getPronunciationAudio(attemptId: string): Promise<Blob> {
    return this.request<Blob>(
      API_ENDPOINTS.PRONUNCIATION.ATTEMPT_AUDIO(attemptId),
      { parseAs: "blob" }
    );
  }

  public async listWordBook(params: {
    language?: string;
    status?: string;
    limit?: number;
  } = {}): Promise<unknown> {
    const qs = new URLSearchParams();
    if (params.language) qs.set("language", params.language);
    if (params.status) qs.set("status", params.status);
    if (params.limit != null) qs.set("limit", String(params.limit));
    const suffix = qs.toString() ? `?${qs.toString()}` : "";
    return this.request<unknown>(
      `${API_ENDPOINTS.PRONUNCIATION.WORD_BOOK}${suffix}`
    );
  }

  public async getWordBookSummary(language?: string): Promise<unknown> {
    const suffix = language ? `?language=${encodeURIComponent(language)}` : "";
    return this.request<unknown>(
      `${API_ENDPOINTS.PRONUNCIATION.WORD_BOOK_SUMMARY}${suffix}`
    );
  }

  public async getWordBookReview(params: {
    language?: string;
    limit?: number;
  } = {}): Promise<unknown> {
    const qs = new URLSearchParams();
    if (params.language) qs.set("language", params.language);
    if (params.limit != null) qs.set("limit", String(params.limit));
    const suffix = qs.toString() ? `?${qs.toString()}` : "";
    return this.request<unknown>(
      `${API_ENDPOINTS.PRONUNCIATION.WORD_BOOK_REVIEW}${suffix}`
    );
  }

  public async deleteWordBookEntry(id: string): Promise<void> {
    await this.request<void>(API_ENDPOINTS.PRONUNCIATION.WORD_BOOK_ENTRY(id), {
      method: "DELETE",
    });
  }

  // --------------------------------------------------------------------------
  // Gamification API (/gamification-api/*)
  // --------------------------------------------------------------------------

  public async getGamificationCharacterClasses(): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.GAMIFICATION.CHARACTER_CLASSES);
  }

  public async getGamificationCharacterMe(): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.GAMIFICATION.CHARACTER_ME);
  }

  public async createGamificationCharacter(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.GAMIFICATION.CHARACTER_CREATE, {
      method: "POST",
      body: payload,
    });
  }

  public async equipGamificationItem(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.GAMIFICATION.CHARACTER_EQUIP, {
      method: "POST",
      body: payload,
    });
  }

  public async getGamificationInventory(): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.GAMIFICATION.CHARACTER_INVENTORY
    );
  }

  public async getGamificationShopCatalog(
    page = 1,
    limit = 20,
    category?: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({
      page: String(page),
      limit: String(limit),
    });
    if (category) qs.append("category", category);
    return this.request<unknown>(
      `${API_ENDPOINTS.GAMIFICATION.SHOP_CATALOG}?${qs.toString()}`
    );
  }

  public async getGamificationVoucherDetail(id: string): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.GAMIFICATION.SHOP_VOUCHER_DETAIL(id)
    );
  }

  public async redeemGamificationItem(
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.GAMIFICATION.SHOP_REDEEM, {
      method: "POST",
      body: payload,
    });
  }

  public async activateGamificationItem(id: string): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.GAMIFICATION.SHOP_ACTIVATE_ITEM(id),
      { method: "POST" }
    );
  }

  public async getGamificationStreakStatus(): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.GAMIFICATION.STREAK_STATUS);
  }

  public async getGamificationXpHistory(page = 1, limit = 20): Promise<unknown> {
    const qs = new URLSearchParams({
      page: String(page),
      limit: String(limit),
    });
    return this.request<unknown>(
      `${API_ENDPOINTS.GAMIFICATION.XP_HISTORY}?${qs.toString()}`
    );
  }

  public async getGamificationCoinHistory(
    page = 1,
    limit = 20
  ): Promise<unknown> {
    const qs = new URLSearchParams({
      page: String(page),
      limit: String(limit),
    });
    return this.request<unknown>(
      `${API_ENDPOINTS.GAMIFICATION.COIN_HISTORY}?${qs.toString()}`
    );
  }

  public async getGamificationMyVouchers(
    page = 1,
    limit = 20,
    status?: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({
      page: String(page),
      limit: String(limit),
    });
    if (status && status !== "all") qs.append("status", status);
    return this.request<unknown>(
      `${API_ENDPOINTS.GAMIFICATION.MY_VOUCHERS}?${qs.toString()}`
    );
  }

  public async markGamificationVoucherUsed(id: string): Promise<unknown> {
    return this.request<unknown>(
      API_ENDPOINTS.GAMIFICATION.MARK_VOUCHER_USED(id),
      { method: "POST" }
    );
  }

  public async getGamificationLeaderboard(
    scope: string,
    page = 1,
    limit = 20,
    systemId?: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({
      scope,
      page: String(page),
      limit: String(limit),
    });
    if (scope === "SYSTEM" && systemId) qs.append("systemId", systemId);
    return this.request<unknown>(
      `${API_ENDPOINTS.GAMIFICATION.LEADERBOARD_PAGE}?${qs.toString()}`
    );
  }

  public async getGamificationMyRank(
    scope: string,
    systemId?: string
  ): Promise<unknown> {
    const qs = new URLSearchParams({ scope });
    if (scope === "SYSTEM" && systemId) qs.append("systemId", systemId);
    return this.request<unknown>(
      `${API_ENDPOINTS.GAMIFICATION.LEADERBOARD_ME}?${qs.toString()}`
    );
  }

  // --------------------------------------------------------------------------
  // Next.js BFF Exam Endpoints (/api/exam/*)
  // --------------------------------------------------------------------------

  public async getAssignedExams(): Promise<AssignedExamItem[]> {
    const res = await this.request<{ items?: AssignedExamItem[] }>(
      API_ENDPOINTS.EXAM_BFF.LIST,
      { cookieAuth: true, sameOriginHeaders: true }
    );
    return res?.items ?? [];
  }

  public async getExamFeedbacks(): Promise<ExamFeedbackItem[]> {
    const res = await this.request<{ items?: ExamFeedbackItem[] }>(
      API_ENDPOINTS.EXAM_BFF.FEEDBACK,
      { cookieAuth: true, sameOriginHeaders: true }
    );
    return res?.items ?? [];
  }

  public async enterExam(
    examId: string,
    type: string
  ): Promise<{ ssoUrl: string | null }> {
    const res = await this.request<{ ssoUrl?: string | null }>(
      API_ENDPOINTS.EXAM_BFF.ENTER,
      {
        method: "POST",
        body: { examId, type },
        cookieAuth: true,
        sameOriginHeaders: true,
      }
    );
    return { ssoUrl: res?.ssoUrl ?? null };
  }

  // --------------------------------------------------------------------------
  // Student Care / Officer API (https://sc.rikkeiedu.com/api/officer/*)
  // --------------------------------------------------------------------------

  public async getOfficerMe(): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.OFFICER.ME, {
      baseUrl: this.officerBaseUrl,
    });
  }

  public async getOfficerClassRoster(classId: string): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.OFFICER.CLASS_ROSTER(classId), {
      baseUrl: this.officerBaseUrl,
    });
  }

  public async getOfficerTasks(): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.OFFICER.TASKS, {
      baseUrl: this.officerBaseUrl,
    });
  }

  public async markOfficerTaskDone(
    taskId: string,
    note?: string
  ): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.OFFICER.TASK_DONE(taskId), {
      method: "POST",
      body: { note },
      baseUrl: this.officerBaseUrl,
    });
  }

  public async getOfficerWeeklyReport(classId: string): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.OFFICER.WEEKLY_REPORT(classId), {
      baseUrl: this.officerBaseUrl,
    });
  }

  public async submitOfficerWeeklyReport(
    classId: string,
    payload: Record<string, unknown>
  ): Promise<unknown> {
    return this.request<unknown>(API_ENDPOINTS.OFFICER.WEEKLY_REPORT(classId), {
      method: "POST",
      body: payload,
      baseUrl: this.officerBaseUrl,
    });
  }

  // --------------------------------------------------------------------------
  // External Vietnam Address Lookup (Public)
  // --------------------------------------------------------------------------

  public async getVietnamProvinces(): Promise<VietnamAdminUnit[]> {
    return this.request<VietnamAdminUnit[]>(
      API_ENDPOINTS.EXTERNAL.PROVINCES_LIST,
      {
        baseUrl: API_ENDPOINTS.EXTERNAL.PROVINCES_BASE,
        requireAuth: false,
      }
    );
  }

  public async getVietnamWards(
    provinceCode: number | string
  ): Promise<VietnamAdminUnit[]> {
    const data = await this.request<{ wards?: VietnamAdminUnit[] }>(
      API_ENDPOINTS.EXTERNAL.PROVINCE_WARDS(provinceCode),
      {
        baseUrl: API_ENDPOINTS.EXTERNAL.PROVINCES_BASE,
        requireAuth: false,
      }
    );
    return data?.wards ?? [];
  }
}

// ============================================================================
// Standalone Functional Wrappers (Convenience Exports)
// ============================================================================

const getDefaultClient = (() => {
  let instance: RikkeiLmsClient | null = null;
  return () => (instance ??= new RikkeiLmsClient());
})();

export async function getPublicFunnelCourses(
  client: RikkeiLmsClient = getDefaultClient()
): Promise<PublicFunnelCourse[]> {
  return client.getPublicFunnelCourses();
}

export async function getPublicFunnelCourseOutline(
  courseId: string,
  client: RikkeiLmsClient = getDefaultClient()
): Promise<PublicFunnelCourseOutline> {
  return client.getPublicFunnelCourseOutline(courseId);
}

export async function getPublicFunnelLesson(
  lessonId: string,
  client: RikkeiLmsClient = getDefaultClient()
): Promise<PublicFunnelLessonDetail> {
  return client.getPublicFunnelLesson(lessonId);
}

export async function studentLogin(
  payload: StudentLoginRequest,
  client: RikkeiLmsClient = getDefaultClient()
): Promise<AuthSessionResponse> {
  return client.studentLogin(payload);
}

export async function refreshAccessToken(
  client: RikkeiLmsClient = getDefaultClient()
): Promise<boolean> {
  return client.refreshAccessToken();
}

export async function getStudentProfile(
  client: RikkeiLmsClient = getDefaultClient()
): Promise<StudentProfile> {
  return client.getStudentProfile();
}

export async function getStudentCourses(
  client: RikkeiLmsClient = getDefaultClient()
): Promise<StudentCourseSummary[]> {
  return client.getStudentCourses();
}

export async function getLearningPathRoadmap(
  systemId?: string,
  client: RikkeiLmsClient = getDefaultClient()
): Promise<LearningPathRoadmap> {
  return client.getLearningPathRoadmap(systemId);
}

export async function getMyTimetables(
  client: RikkeiLmsClient = getDefaultClient()
): Promise<TimetableItem[]> {
  return client.getMyTimetables();
}

export async function getNotifications(
  params?: { categoryCode?: string; limit?: number; offset?: number },
  client: RikkeiLmsClient = getDefaultClient()
): Promise<NotificationListResponse> {
  return client.getNotifications(params);
}

export async function getAssignedExams(
  client: RikkeiLmsClient = getDefaultClient()
): Promise<AssignedExamItem[]> {
  return client.getAssignedExams();
}

export async function getVietnamProvinces(
  client: RikkeiLmsClient = getDefaultClient()
): Promise<VietnamAdminUnit[]> {
  return client.getVietnamProvinces();
}

// ============================================================================
// Main Entrypoint (Read-only live verification + structured JSON stdout)
// ============================================================================

async function main(): Promise<void> {
  const client = new RikkeiLmsClient();
  console.error(
    `[rikkei-lms] Inspecting ${client.baseUrl} (${API_ENDPOINT_CATALOG.length} discovered endpoints)`
  );

  const courses = await client.getPublicFunnelCourses();
  console.error(
    `[rikkei-lms] Fetched ${courses.length} public funnel courses`
  );

  const outlines: PublicFunnelCourseOutline[] = [];
  let previewLessonSample: PublicFunnelLessonDetail | null = null;

  for (const course of courses) {
    const outline = await client.getPublicFunnelCourseOutline(course.id);
    outlines.push(outline);

    if (!previewLessonSample) {
      const previewSession = outline.sessions.find(
        (s) => s.freePreview && s.lessons.length > 0
      );
      const firstLesson =
        previewSession?.lessons[0] ??
        outline.sessions.find((s) => s.lessons.length > 0)?.lessons[0];
      if (firstLesson && course.previewLessonCount > 0) {
        previewLessonSample = await client.getPublicFunnelLesson(
          firstLesson.id
        );
      }
    }
  }

  let profile: StudentProfile | null = null;
  let coursesCount: number | null = null;
  const configured = client.hasCredentials();

  if (configured) {
    console.error(
      "[rikkei-lms] Credentials detected in .env; fetching authenticated profile and courses..."
    );
    profile = await client.getStudentProfile();
    const enrolledCourses = await client.getStudentCourses();
    coursesCount = enrolledCourses.length;
  } else {
    console.error(
      "[rikkei-lms] No student JWT in .env; skipping authenticated endpoints (set RIKKEI_LMS_ACCESS_TOKEN / RIKKEI_LMS_REFRESH_TOKEN to enable)."
    );
  }

  const output: ClientRunSummary = {
    baseUrl: client.baseUrl,
    directApiBaseUrl: client.directApiBaseUrl,
    officerBaseUrl: client.officerBaseUrl,
    endpointCount: API_ENDPOINT_CATALOG.length,
    endpoints: [...API_ENDPOINT_CATALOG],
    publicFunnelCourses: courses,
    publicFunnelOutlines: outlines,
    publicPreviewLessonSample: previewLessonSample,
    authenticated: {
      configured,
      profile,
      coursesCount,
    },
  };

  process.stdout.write(`${JSON.stringify(output, null, 2)}\n`);
  console.error(
    `[rikkei-lms] Done (${client.getRequestCount()} HTTP requests made).`
  );
}

const isMainModule =
  process.argv[1] !== undefined &&
  path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);

if (isMainModule) {
  main().catch((err: unknown) => {
    const message =
      err instanceof RikkeiApiError
        ? `API error ${err.status}: ${err.message}`
        : err instanceof Error
          ? err.message
          : String(err);
    console.error(`[rikkei-lms] Error: ${message}`);
    process.exitCode = 1;
  });
}
