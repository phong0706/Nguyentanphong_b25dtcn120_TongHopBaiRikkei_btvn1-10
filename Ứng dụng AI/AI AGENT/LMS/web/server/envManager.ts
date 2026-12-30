import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { loadLocalEnv } from "../../api/api_client.ts";

const SERVER_DIR = path.dirname(fileURLToPath(import.meta.url));
export const API_DIR = path.resolve(SERVER_DIR, "../../api");
export const API_CLIENT_PATH = path.join(API_DIR, "api_client.ts");
export const API_ENV_PATH = path.join(API_DIR, ".env");
export const API_ENV_EXAMPLE_PATH = path.join(API_DIR, ".env.example");

const PLACEHOLDER_TOKENS = new Set([
  "",
  "your_jwt_access_token_here",
  "your_jwt_refresh_token_here",
]);

export interface DecodedJwtInfo {
  validJwt: boolean;
  header?: Record<string, unknown>;
  payload?: Record<string, unknown>;
  exp?: number;
  iat?: number;
  isExpired?: boolean;
  expiresInSeconds?: number;
  email?: string;
  sub?: string;
  fullName?: string;
}

export interface ApiEnvStatus {
  envPath: string;
  apiClientPath: string;
  exists: boolean;
  hasAccessToken: boolean;
  hasRefreshToken: boolean;
  accessTokenPreview: string | null;
  refreshTokenPreview: string | null;
  baseUrl: string;
  delayMs: number;
  maxRequests: number;
  accessJwt: DecodedJwtInfo | null;
}

export function stripBearerPrefix(raw: string | undefined): string {
  if (!raw) return "";
  const trimmed = raw.trim();
  if (/^bearer\s+/i.test(trimmed)) {
    return trimmed.replace(/^bearer\s+/i, "").trim();
  }
  return trimmed;
}

export function maskToken(token: string | undefined): string | null {
  const clean = stripBearerPrefix(token);
  if (!clean || PLACEHOLDER_TOKENS.has(clean)) return null;
  if (clean.length <= 16) {
    return `${clean.slice(0, 4)}...${clean.slice(-4)}`;
  }
  return `${clean.slice(0, 12)}...${clean.slice(-8)} (${clean.length} chars)`;
}

function decodeBase64UrlJson(segment: string): Record<string, unknown> | undefined {
  try {
    const normalized = segment.replace(/-/g, "+").replace(/_/g, "/");
    const pad = normalized.length % 4 === 0 ? "" : "=".repeat(4 - (normalized.length % 4));
    const jsonStr = Buffer.from(normalized + pad, "base64").toString("utf8");
    const parsed = JSON.parse(jsonStr);
    if (parsed && typeof parsed === "object" && !Array.isArray(parsed)) {
      return parsed as Record<string, unknown>;
    }
  } catch {
    return undefined;
  }
  return undefined;
}

export function decodeJwtPayload(rawToken: string | undefined): DecodedJwtInfo {
  const token = stripBearerPrefix(rawToken);
  if (!token) return { validJwt: false };
  const parts = token.split(".");
  if (parts.length !== 3) return { validJwt: false };

  const header = decodeBase64UrlJson(parts[0]);
  const payload = decodeBase64UrlJson(parts[1]);
  if (!payload) return { validJwt: false };

  const exp = typeof payload.exp === "number" ? payload.exp : undefined;
  const iat = typeof payload.iat === "number" ? payload.iat : undefined;
  const nowSec = Math.floor(Date.now() / 1000);
  const expiresInSeconds = exp !== undefined ? exp - nowSec : undefined;
  const isExpired = expiresInSeconds !== undefined ? expiresInSeconds <= 0 : undefined;

  const email =
    typeof payload.email === "string"
      ? payload.email
      : typeof payload.userEmail === "string"
        ? payload.userEmail
        : undefined;
  const sub =
    typeof payload.sub === "string" || typeof payload.sub === "number"
      ? String(payload.sub)
      : typeof payload.userId === "string" || typeof payload.userId === "number"
        ? String(payload.userId)
        : typeof payload.id === "string" || typeof payload.id === "number"
          ? String(payload.id)
          : undefined;
  const fullName =
    typeof payload.fullName === "string"
      ? payload.fullName
      : typeof payload.name === "string"
        ? payload.name
        : undefined;

  return {
    validJwt: true,
    header,
    payload,
    exp,
    iat,
    isExpired,
    expiresInSeconds,
    email,
    sub,
    fullName,
  };
}

function readRawEnvFileOnly(envPath: string): Record<string, string> {
  const out: Record<string, string> = {};
  if (!fs.existsSync(envPath)) return out;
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
    out[key] = val;
  }
  return out;
}

export function getApiEnvStatus(): ApiEnvStatus {
  const exists = fs.existsSync(API_ENV_PATH);
  const env = loadLocalEnv(API_ENV_PATH);
  const rawFile = readRawEnvFileOnly(API_ENV_PATH);

  const rawAccess = stripBearerPrefix(rawFile.RIKKEI_LMS_ACCESS_TOKEN ?? env.RIKKEI_LMS_ACCESS_TOKEN);
  const rawRefresh = stripBearerPrefix(rawFile.RIKKEI_LMS_REFRESH_TOKEN ?? env.RIKKEI_LMS_REFRESH_TOKEN);

  const hasAccessToken = Boolean(rawAccess && !PLACEHOLDER_TOKENS.has(rawAccess));
  const hasRefreshToken = Boolean(rawRefresh && !PLACEHOLDER_TOKENS.has(rawRefresh));

  const parsedDelay = Number(env.RIKKEI_LMS_DELAY_MS);
  const parsedMax = Number(env.RIKKEI_LMS_MAX_REQUESTS);

  return {
    envPath: API_ENV_PATH,
    apiClientPath: API_CLIENT_PATH,
    exists,
    hasAccessToken,
    hasRefreshToken,
    accessTokenPreview: hasAccessToken ? maskToken(rawAccess) : null,
    refreshTokenPreview: hasRefreshToken ? maskToken(rawRefresh) : null,
    baseUrl: (env.RIKKEI_LMS_BASE_URL || "https://lms-student.rikkei.edu.vn").replace(/\/+$/, ""),
    delayMs: Number.isFinite(parsedDelay) && parsedDelay >= 0 ? parsedDelay : 250,
    maxRequests: Number.isFinite(parsedMax) && parsedMax > 0 ? parsedMax : 100,
    accessJwt: hasAccessToken ? decodeJwtPayload(rawAccess) : null,
  };
}

export function loadApiEnvCredentials(): {
  accessToken: string;
  refreshToken: string;
  baseUrl: string;
  delayMs: number;
  exists: boolean;
} {
  const exists = fs.existsSync(API_ENV_PATH);
  const rawFile = readRawEnvFileOnly(API_ENV_PATH);
  const merged = loadLocalEnv(API_ENV_PATH);

  const rawAccess = stripBearerPrefix(rawFile.RIKKEI_LMS_ACCESS_TOKEN ?? merged.RIKKEI_LMS_ACCESS_TOKEN);
  const rawRefresh = stripBearerPrefix(rawFile.RIKKEI_LMS_REFRESH_TOKEN ?? merged.RIKKEI_LMS_REFRESH_TOKEN);

  const accessToken = PLACEHOLDER_TOKENS.has(rawAccess) ? "" : rawAccess;
  const refreshToken = PLACEHOLDER_TOKENS.has(rawRefresh) ? "" : rawRefresh;
  const baseUrl = (merged.RIKKEI_LMS_BASE_URL || "https://lms-student.rikkei.edu.vn").replace(/\/+$/, "");
  const parsedDelay = Number(merged.RIKKEI_LMS_DELAY_MS);
  const delayMs = Number.isFinite(parsedDelay) && parsedDelay >= 0 ? parsedDelay : 250;

  return { accessToken, refreshToken, baseUrl, delayMs, exists };
}

export function saveApiEnvCredentials(input: {
  accessToken?: string;
  refreshToken?: string;
  baseUrl?: string;
  delayMs?: number;
}): ApiEnvStatus {
  const updates: Record<string, string> = {};
  if (input.accessToken !== undefined) {
    updates.RIKKEI_LMS_ACCESS_TOKEN = stripBearerPrefix(input.accessToken);
  }
  if (input.refreshToken !== undefined) {
    updates.RIKKEI_LMS_REFRESH_TOKEN = stripBearerPrefix(input.refreshToken);
  }
  if (input.baseUrl !== undefined && input.baseUrl.trim()) {
    updates.RIKKEI_LMS_BASE_URL = input.baseUrl.trim().replace(/\/+$/, "");
  }
  if (input.delayMs !== undefined && Number.isFinite(input.delayMs) && input.delayMs >= 0) {
    updates.RIKKEI_LMS_DELAY_MS = String(Math.round(input.delayMs));
  }

  let initialContent = "";
  if (fs.existsSync(API_ENV_PATH)) {
    initialContent = fs.readFileSync(API_ENV_PATH, "utf8");
  } else if (fs.existsSync(API_ENV_EXAMPLE_PATH)) {
    initialContent = fs.readFileSync(API_ENV_EXAMPLE_PATH, "utf8");
  } else {
    initialContent = [
      "RIKKEI_LMS_BASE_URL=https://lms-student.rikkei.edu.vn",
      "RIKKEI_LMS_DIRECT_API_URL=https://lmsapi.rikkeiedu.com",
      "RIKKEI_LMS_OFFICER_API_URL=https://sc.rikkeiedu.com",
      "RIKKEI_LMS_ACCESS_TOKEN=",
      "RIKKEI_LMS_REFRESH_TOKEN=",
      "RIKKEI_LMS_DELAY_MS=250",
      "RIKKEI_LMS_MAX_REQUESTS=100",
    ].join("\n");
  }

  const lines = initialContent.split(/\r?\n/);
  const remaining = new Map(Object.entries(updates));
  const out = lines.map((line) => {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("#")) return line;
    const eq = trimmed.indexOf("=");
    if (eq <= 0) return line;
    const key = trimmed.slice(0, eq).trim();
    if (remaining.has(key)) {
      const value = remaining.get(key)!;
      remaining.delete(key);
      return `${key}=${value}`;
    }
    return line;
  });

  for (const [k, v] of remaining.entries()) {
    out.push(`${k}=${v}`);
  }

  fs.writeFileSync(API_ENV_PATH, `${out.join("\n").replace(/\n*$/, "\n")}`, "utf8");
  return getApiEnvStatus();
}
