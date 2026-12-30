# Rikkei Education Student LMS — TypeScript API Client

Typed TypeScript ESM client wrapping the HTTP API endpoints used by [https://lms-student.rikkei.edu.vn/](https://lms-student.rikkei.edu.vn/).

## Architecture & Services Discovered

Inspecting the Next.js App Router frontend at `https://lms-student.rikkei.edu.vn` revealed five API surfaces (184 endpoints total, listed in `API_ENDPOINT_CATALOG`):

1. **Primary LMS API (`https://lms-student.rikkei.edu.vn/v1/*`, proxied to `https://lmsapi.rikkeiedu.com/v1/*`)**
   - **Authentication & OAuth2 / MCP** (`/v1/auth/*`, `/v1/oauth2/*`, `/v1/mcp/student`): student email/password login (`clientId: "lms"`, requires reCAPTCHA), JWT token refresh, logout, personal tokens, and OAuth2 consent/apps.
   - **Public / Initial Funnel Endpoints** (`/v1/public/funnel/*`): unauthenticated access to free-trial courses, course outlines, preview lessons, and public registration.
   - **Student Profile & Portfolio** (`/v1/student/profile/*`, `/v1/student/capability-profile/me`, `/v1/student/technologies`).
   - **Courses, Curriculum, Sessions, Lessons & Progress** (`/v1/student/courses/*`, `/v1/student/sessions/*`, `/v1/student/lessons/*`, `/v1/student/progress/*`, `/v1/student/learning-path/roadmap`, `/v1/student/flashcard-decks/*`, `/v1/student/blocks/*`, `/v1/student/search`).
   - **Homework & Quizzes** (`/v1/student/homework/*`, `/v1/student/groups/homework-assignments`, `/v1/student/session-quizzes*`, `/v1/student/class-quiz-sessions/*`).
   - **Notifications, Timetables, Advice & Attendance** (`/v1/student/notifications*`, `/v1/student/student-classes/my-classes`, `/v1/student/timetables`, `/v1/student/learning-advice/*`, `/v1/student/tomorrow-prep*`, `/v1/student/attendance/check-in`).
   - **Academic Results, Ranking & Tuition** (`/v1/student/course-classes/*`, `/v1/student/final-result/*`, `/v1/student/auto-rpoint/*`, `/v1/student/tuition/me`, `/v1/student/warnings/absence-allowance`).
   - **Student Services** (`/v1/student/leave-requests*`, `/v1/student/application-requests*`, `/v1/student/form-templates`, `/v1/student/monthly-feedback*`).
   - **AI Chatbot, Speaking & Pronunciation** (`/v1/chat/*`, `/v1/chat/speaking/*`, `/v1/chat/pronunciation/*`, including SSE streaming at `/v1/chat/conversations/:id/messages/stream`).
   - **System / Uploads** (`/api/health`, `/api/upload/image`, `/api/upload/file`). Note: `/api/health` is declared in the frontend bundle but currently responds with HTTP 404 JSON on both the proxy and direct API host.
2. **Gamification API (`https://lms-student.rikkei.edu.vn/gamification-api/*`)**
   - Character classes, character creation/equip/inventory, shop catalog/vouchers/redemption, daily streak, XP/coin history, and leaderboard.
3. **Next.js BFF Exam API (`https://lms-student.rikkei.edu.vn/api/exam/*`)**
   - `GET /api/exam/list`, `GET /api/exam/feedback`, `POST /api/exam/enter`. Uses the `lms_access_token` cookie and enforces same-origin browser headers (`Sec-Fetch-Site`, `Sec-Fetch-Mode`, `Sec-Fetch-Dest`, `Referer`); plain requests without these headers receive HTTP 403.
4. **Student Care / Officer API (`https://sc.rikkeiedu.com/api/officer/*`)**
   - Class officer status, class roster, tasks, and weekly reports, authenticated with the same LMS Bearer JWT.
5. **External Public Address API (`https://provinces.open-api.vn/api/v2/*`)**
   - Vietnam provinces and wards used by the public funnel registration form.

## Authentication & Configuration

All runtime configuration is read from `.env` in this directory (standard environment variables only fill in keys not defined in `.env`). See `.env.example`:

```dotenv
RIKKEI_LMS_BASE_URL=https://lms-student.rikkei.edu.vn
RIKKEI_LMS_DIRECT_API_URL=https://lmsapi.rikkeiedu.com
RIKKEI_LMS_OFFICER_API_URL=https://sc.rikkeiedu.com
RIKKEI_LMS_ACCESS_TOKEN=your_jwt_access_token_here
RIKKEI_LMS_REFRESH_TOKEN=your_jwt_refresh_token_here
RIKKEI_LMS_DELAY_MS=250
RIKKEI_LMS_MAX_REQUESTS=100
```

- **Auth mechanism**: `Authorization: Bearer <accessToken>` for `/v1/*`, `/gamification-api/*`, and `sc.rikkeiedu.com/api/officer/*`; `Cookie: lms_access_token=<accessToken>` for `/api/exam/*`.
- **Automatic token refresh**: On HTTP 401, if `RIKKEI_LMS_REFRESH_TOKEN` is set, the client automatically sends `POST /v1/auth/refresh-token` with `{ "refreshToken": "..." }`, updates tokens in memory and in `.env`, and retries the failed request once.
- **reCAPTCHA on login**: `POST /v1/auth/login/student` and `POST /v1/public/funnel/register` require a human-completed Google reCAPTCHA token (`recaptchaToken`). This client never attempts to solve or bypass reCAPTCHA; pass an existing JWT pair in `.env` or supply a user-obtained `recaptchaToken`.

## Installation & Usage

```bash
npm install
npx tsx api_client.ts
```

When run directly, `api_client.ts` prints a single JSON object on `stdout` containing the full discovered `endpoints` catalog plus live read-only data from the public funnel endpoints (and authenticated profile/courses if tokens are configured in `.env`). Progress and status messages are written to `stderr`.

### Programmatic Usage

```ts
import {
  RikkeiLmsClient,
  API_ENDPOINT_CATALOG,
  getPublicFunnelCourses,
} from "./api_client.js";

// Public endpoints (no credentials required)
const publicCourses = await getPublicFunnelCourses();

// Authenticated student endpoints (reads .env automatically)
const client = new RikkeiLmsClient();
if (client.hasCredentials()) {
  const profile = await client.getStudentProfile();
  const courses = await client.getStudentCourses();
  const timetables = await client.getMyTimetables();
  console.log({ profile, courses, timetables, totalEndpoints: API_ENDPOINT_CATALOG.length });
}
```

## Tested vs. Untested Endpoints

- **Live-tested (read-only HTTP 200)**:
  - `GET /v1/public/funnel/courses`
  - `GET /v1/public/funnel/courses/:courseId/outline`
  - `GET /v1/public/funnel/lessons/:lessonId` (both locked and unlocked preview lessons)
  - `GET https://provinces.open-api.vn/api/v2/p/`
- **Live-probed unauthenticated behavior (read-only)**:
  - `GET /v1/student/profile/me` and `GET /v1/student/courses` -> HTTP 401 (`TOKEN_IS_EMPTY`)
  - `GET /gamification-api/character/classes`, `/shop/catalog`, `/character/me` -> HTTP 401 (`Unauthorized`)
  - `GET /api/exam/list` -> HTTP 403 without browser `Sec-Fetch-*` / `Referer` headers; HTTP 401 (`{"items":[]}`) with them
  - `GET https://sc.rikkeiedu.com/api/officer/me` -> HTTP 401
  - `GET /api/health` -> HTTP 404 JSON
- **Untested endpoints**:
  - All authenticated `GET` endpoints (require a valid student JWT, which was not provided and cannot be obtained without user credentials and human reCAPTCHA completion).
  - All mutating `POST` / `PUT` / `PATCH` / `DELETE` endpoints (never replayed against the live site to avoid modifying site state).

## Permission and limits

- **Permission**: Reads publicly accessible funnel course endpoints open to everyone and, when credentials are supplied in `.env`, the authenticated student's own account endpoints via the site's private web APIs; ownership or written permission from the site operator is to confirm before you run it.
- **Terms and robots.txt**: `https://lms-student.rikkei.edu.vn/robots.txt` returned HTTP 404 (no `robots.txt` file present, no Crawl-delay specified) when checked on 2026-12-28; a privacy policy was observed at `https://lms-student.rikkei.edu.vn/privacy-policy` and no separate terms-of-service page was found or read—the user must review the site's policies before use.
- **Pace**: Enforces a minimum `250 ms` delay between requests (`DEFAULT_DELAY_MS`) and a cap of `100` requests per run (`DEFAULT_MAX_REQUESTS`), both configurable via `RikkeiLmsClient` constructor options or `RIKKEI_LMS_DELAY_MS` and `RIKKEI_LMS_MAX_REQUESTS` in `.env`.
- **When it stops**: On HTTP `401`, attempts one automatic token refresh via `POST /v1/auth/refresh-token` if a refresh token is present, otherwise clears tokens and throws `RikkeiApiError`; on HTTP `403`, stops immediately and throws `RikkeiApiError`; on HTTP `429`, waits for the duration in `Retry-After` (capped at 60 seconds, falling back to linear backoff) for up to `2` retries before throwing.
- **How it presents itself**: Sends `User-Agent: api-client/1.0` by default (configurable via `RIKKEI_LMS_USER_AGENT` in `.env` or `userAgent` option) and identifies no person or company.
- **What it changes**: The default CLI run (`npx tsx api_client.ts`) only reads; the exported client class also wraps write methods (`POST`, `PUT`, `PATCH`, `DELETE`) for authentication, profile/password updates, submissions, requests, chat, and gamification, which are only invoked when explicitly called by user code.
- **Personal data**: Public funnel endpoints return no personal data; authenticated endpoints (when tokens are provided) can return student personal data such as full name, student code, email address, phone number, date of birth, gender, address, avatar, academic records, tuition, and attendance; retention period is to be decided by the user.
