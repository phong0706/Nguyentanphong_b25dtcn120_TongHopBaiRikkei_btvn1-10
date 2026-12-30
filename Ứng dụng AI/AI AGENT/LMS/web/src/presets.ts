import type { PayloadKind, PayloadTemplates, UnlockStepConfig } from "./types";

export interface PayloadPreset {
  id: string;
  name: string;
  description: string;
  json: string;
}

export const PAYLOAD_PRESETS: Record<PayloadKind, PayloadPreset[]> = {
  video: [
    {
      id: "video-rikkei-verified",
      name: "Rikkei LMS Verified (watchPercent + duration + answers)",
      description: "Schema chuẩn đã verify HTTP 200 -> video.done=true trên lms-student.rikkei.edu.vn",
      json: JSON.stringify(
        {
          watchPercent: 100,
          watchedSeconds: "{{duration}}",
          watchedDuration: "{{duration}}",
          duration: "{{duration}}",
          currentTime: "{{duration}}",
          answers: [],
        },
        null,
        2
      ),
    },
    {
      id: "video-minimal-verified",
      name: "Minimal (watchPercent + answers)",
      description: "Chỉ gửi watchPercent=100 và answers=[]",
      json: JSON.stringify(
        {
          watchPercent: 100,
          answers: [],
        },
        null,
        2
      ),
    },
    {
      id: "video-empty",
      name: "Empty Object {}",
      description: "Gửi body rỗng để kiểm tra DTO validation từ server",
      json: "{}",
    },
  ],
  reading: [
    {
      id: "reading-rikkei-answers",
      name: "Rikkei LMS Reading (answers: [])",
      description: "Đúng cấu trúc components.reading trên Rikkei LMS",
      json: JSON.stringify(
        {
          answers: [],
        },
        null,
        2
      ),
    },
    {
      id: "reading-complete-flag",
      name: "Answers + isCompleted",
      description: "Gửi answers kèm cờ hoàn thành",
      json: JSON.stringify(
        {
          answers: [],
          isCompleted: true,
        },
        null,
        2
      ),
    },
    {
      id: "reading-empty",
      name: "Empty Object {}",
      description: "Gửi body rỗng để xem thông báo validation",
      json: "{}",
    },
  ],
  quiz: [
    {
      id: "quiz-rikkei-verified",
      name: "Rikkei LMS Verified (answers array)",
      description:
        "Schema chuẩn đã verify HTTP 200 (khuyên dùng nút 'Làm Quiz' trên từng bài học để không tốn lượt làm bài)",
      json: JSON.stringify(
        {
          answers: [
            {
              questionId: "REPLACE_QUESTION_ID",
              selectedOptionIds: ["REPLACE_OPTION_ID"],
            },
          ],
        },
        null,
        2
      ),
    },
    {
      id: "quiz-empty-answers",
      name: "Empty Answers (chỉ test DTO)",
      description: "Cảnh báo: sẽ bị tính 0 điểm và tốn 1 lượt maxAttempts nếu passOnSubmit=false",
      json: JSON.stringify(
        {
          answers: [],
        },
        null,
        2
      ),
    },
  ],
  practice: [
    {
      id: "practice-standard",
      name: "Standard Complete",
      description: "Đánh dấu hoàn thành bài thực hành trong session",
      json: JSON.stringify(
        {
          answers: [],
          isCompleted: true,
          status: "COMPLETED",
        },
        null,
        2
      ),
    },
    {
      id: "practice-submission",
      name: "With Submission URL / Note",
      description: "Mẫu nộp link hoặc ghi chú cho practice",
      json: JSON.stringify(
        {
          isCompleted: true,
          submissionUrl: "",
          content: "",
        },
        null,
        2
      ),
    },
    {
      id: "practice-empty",
      name: "Empty Object {}",
      description: "Gửi body rỗng để xem yêu cầu DTO từ server",
      json: "{}",
    },
  ],
};

export const DEFAULT_PAYLOAD_TEMPLATES: PayloadTemplates = {
  video: PAYLOAD_PRESETS.video[0].json,
  reading: PAYLOAD_PRESETS.reading[0].json,
  quiz: PAYLOAD_PRESETS.quiz[0].json,
  practice: PAYLOAD_PRESETS.practice[0].json,
};

export const DEFAULT_UNLOCK_STEPS: UnlockStepConfig = {
  fetchStudyDetail: true,
  openLesson: true,
  submitVideo: true,
  submitReading: true,
  submitQuiz: true,
  submitPractice: false,
  submitFlashcard: true,
  skipCompleted: true,
  forceAllLessonSteps: false,
  stopOnError: false,
};

export const TEMPLATE_VARIABLES = [
  { token: "{{duration}}", desc: "Thời lượng video (giây, số nguyên)" },
  { token: "{{durationMs}}", desc: "Thời lượng video (ms, số nguyên)" },
  { token: "{{lessonId}}", desc: "ID bài học hiện tại" },
  { token: "{{sessionId}}", desc: "ID session hiện tại" },
  { token: "{{courseId}}", desc: "ID khóa học hiện tại" },
  { token: "{{practiceId}}", desc: "ID bài thực hành" },
  { token: "{{quizId}}", desc: "ID quiz (nếu có)" },
  { token: "{{nowIso}}", desc: "Thời gian ISO hiện tại" },
];

export function tryParseJsonObject(raw: string): {
  ok: true;
  value: Record<string, unknown>;
} | {
  ok: false;
  error: string;
} {
  try {
    const parsed = JSON.parse(raw);
    if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) {
      return { ok: false, error: "Payload phải là một JSON Object ({ ... })." };
    }
    return { ok: true, value: parsed as Record<string, unknown> };
  } catch (err) {
    return {
      ok: false,
      error: err instanceof Error ? err.message : "JSON không hợp lệ",
    };
  }
}
