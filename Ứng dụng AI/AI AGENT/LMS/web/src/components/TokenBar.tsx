import { useMemo, useState } from "react";
import {
  CheckCircle2,
  ChevronDown,
  ChevronUp,
  Download,
  Eye,
  EyeOff,
  KeyRound,
  Loader2,
  Radio,
  RefreshCw,
  Save,
  ShieldAlert,
  ShieldCheck,
  Trash2,
  Unlock,
} from "lucide-react";
import type { ApiEnvStatus, ConnectionConfig, StudentProfile } from "../types";

interface TokenBarProps {
  config: ConnectionConfig;
  onChangeConfig: (next: ConnectionConfig) => void;
  profile: StudentProfile | null;
  envStatus: ApiEnvStatus | null;
  endpointCount: number;
  verifying: boolean;
  refreshing: boolean;
  savingEnv: boolean;
  testingPublic: boolean;
  onVerify: () => void;
  onRefreshToken: () => void;
  onLoadEnv: () => void;
  onSaveEnv: () => void;
  onTestPublic: () => void;
  onClearBrowserSession: () => void;
}

function decodeJwtClientSide(raw: string): {
  valid: boolean;
  email?: string;
  sub?: string;
  exp?: number;
  remainingSec?: number;
} {
  const token = raw.trim().replace(/^bearer\s+/i, "").trim();
  const parts = token.split(".");
  if (parts.length !== 3) return { valid: false };
  try {
    const normalized = parts[1].replace(/-/g, "+").replace(/_/g, "/");
    const pad = normalized.length % 4 === 0 ? "" : "=".repeat(4 - (normalized.length % 4));
    const json = atob(normalized + pad);
    const payload = JSON.parse(json) as Record<string, unknown>;
    const exp = typeof payload.exp === "number" ? payload.exp : undefined;
    const remainingSec = exp !== undefined ? exp - Math.floor(Date.now() / 1000) : undefined;
    return {
      valid: true,
      email: typeof payload.email === "string" ? payload.email : undefined,
      sub:
        typeof payload.sub === "string" || typeof payload.sub === "number"
          ? String(payload.sub)
          : typeof payload.userId === "string" || typeof payload.userId === "number"
            ? String(payload.userId)
            : undefined,
      exp,
      remainingSec,
    };
  } catch {
    return { valid: false };
  }
}

function formatDurationShort(sec: number): string {
  const abs = Math.abs(sec);
  const d = Math.floor(abs / 86400);
  const h = Math.floor((abs % 86400) / 3600);
  const m = Math.floor((abs % 3600) / 60);
  const parts: string[] = [];
  if (d > 0) parts.push(`${d}d`);
  if (h > 0) parts.push(`${h}h`);
  if (m > 0 || parts.length === 0) parts.push(`${m}m`);
  return parts.join(" ");
}

export function TokenBar({
  config,
  onChangeConfig,
  profile,
  envStatus,
  endpointCount,
  verifying,
  refreshing,
  savingEnv,
  testingPublic,
  onVerify,
  onRefreshToken,
  onLoadEnv,
  onSaveEnv,
  onTestPublic,
  onClearBrowserSession,
}: TokenBarProps) {
  const [expanded, setExpanded] = useState(true);
  const [showAccess, setShowAccess] = useState(false);
  const [showRefresh, setShowRefresh] = useState(false);

  const jwtInfo = useMemo(
    () => decodeJwtClientSide(config.accessToken),
    [config.accessToken]
  );

  const updateField = <K extends keyof ConnectionConfig>(
    key: K,
    value: ConnectionConfig[K]
  ) => {
    onChangeConfig({ ...config, [key]: value });
  };

  const cleanTokenInput = (val: string) =>
    val.trim().replace(/^bearer\s+/i, "").trim();

  return (
    <header className="topbar">
      <div className="topbar-main">
        <div className="brand">
          <div className="brand-icon">
            <Unlock size={18} strokeWidth={2.4} />
          </div>
          <div>
            <div className="brand-title">
              Rikkei LMS · Session Unlocker
              <span className="badge badge-accent">
                api_client.ts ({endpointCount || 184} endpoints)
              </span>
            </div>
            <div className="brand-sub">
              Trỏ trực tiếp tới ../api/api_client.ts · Localhost 127.0.0.1
            </div>
          </div>
        </div>

        <div className="topbar-status-group">
          {profile ? (
            <span className="badge badge-success">
              <ShieldCheck size={13} />
              {profile.fullName || profile.email}
              {profile.studentCode ? ` (${profile.studentCode})` : ""}
            </span>
          ) : (
            <span className="badge badge-warning">
              <ShieldAlert size={13} />
              Chưa xác thực Token
            </span>
          )}

          {jwtInfo.valid && jwtInfo.remainingSec !== undefined && (
            <span
              className={`badge ${
                jwtInfo.remainingSec <= 0 ? "badge-danger" : "badge-accent"
              }`}
              title={
                jwtInfo.exp
                  ? `Hết hạn lúc ${new Date(jwtInfo.exp * 1000).toLocaleString("vi-VN")}`
                  : undefined
              }
            >
              JWT:{" "}
              {jwtInfo.remainingSec <= 0
                ? `Hết hạn (${formatDurationShort(jwtInfo.remainingSec)} trước)`
                : `Còn ${formatDurationShort(jwtInfo.remainingSec)}`}
            </span>
          )}

          <button
            type="button"
            className="btn btn-sm btn-primary"
            onClick={onVerify}
            disabled={verifying || !config.accessToken.trim()}
          >
            {verifying ? (
              <Loader2 size={14} className="spin" />
            ) : (
              <CheckCircle2 size={14} />
            )}
            Xác thực & Tải khóa học
          </button>

          <button
            type="button"
            className="btn btn-sm"
            onClick={() => setExpanded((v) => !v)}
          >
            <KeyRound size={14} />
            Token & Cấu hình
            {expanded ? <ChevronUp size={14} /> : <ChevronDown size={14} />}
          </button>
        </div>
      </div>

      {expanded && (
        <div className="topbar-drawer">
          <div className="token-grid">
            <div className="field">
              <label className="field-label">
                <span>Access Token (JWT Bearer)</span>
                {jwtInfo.valid && (jwtInfo.email || jwtInfo.sub) && (
                  <span style={{ color: "var(--accent)", fontFamily: "var(--font-mono)", fontSize: 11 }}>
                    {jwtInfo.email || `sub:${jwtInfo.sub}`}
                  </span>
                )}
              </label>
              <div className="input-wrap">
                <input
                  type={showAccess ? "text" : "password"}
                  className="input mono has-suffix"
                  placeholder="Dán JWT Access Token (tự động bỏ tiền tố 'Bearer ')"
                  value={config.accessToken}
                  onChange={(e) => updateField("accessToken", cleanTokenInput(e.target.value))}
                />
                <button
                  type="button"
                  className="input-suffix-btn"
                  onClick={() => setShowAccess((v) => !v)}
                  title={showAccess ? "Ẩn token" : "Hiện token"}
                >
                  {showAccess ? <EyeOff size={14} /> : <Eye size={14} />}
                </button>
              </div>
            </div>

            <div className="field">
              <label className="field-label">
                <span>Refresh Token (tùy chọn)</span>
              </label>
              <div className="input-wrap">
                <input
                  type={showRefresh ? "text" : "password"}
                  className="input mono has-suffix"
                  placeholder="Dán Refresh Token để làm mới khi 401"
                  value={config.refreshToken}
                  onChange={(e) => updateField("refreshToken", cleanTokenInput(e.target.value))}
                />
                <button
                  type="button"
                  className="input-suffix-btn"
                  onClick={() => setShowRefresh((v) => !v)}
                  title={showRefresh ? "Ẩn token" : "Hiện token"}
                >
                  {showRefresh ? <EyeOff size={14} /> : <Eye size={14} />}
                </button>
              </div>
            </div>

            <div className="field">
              <label className="field-label">
                <span>LMS Base URL</span>
                <button
                  type="button"
                  className="btn btn-xs btn-ghost"
                  style={{ padding: "0 4px", fontSize: 10.5 }}
                  onClick={() =>
                    updateField(
                      "baseUrl",
                      config.baseUrl.includes("lmsapi.rikkeiedu.com")
                        ? "https://lms-student.rikkei.edu.vn"
                        : "https://lmsapi.rikkeiedu.com"
                    )
                  }
                >
                  Đổi host
                </button>
              </label>
              <input
                type="text"
                className="input mono"
                value={config.baseUrl}
                onChange={(e) => updateField("baseUrl", e.target.value)}
              />
            </div>

            <div className="field">
              <label className="field-label">Delay (ms)</label>
              <input
                type="number"
                min={0}
                max={10000}
                step={50}
                className="input mono"
                value={config.delayMs}
                onChange={(e) =>
                  updateField("delayMs", Math.max(0, Number(e.target.value) || 0))
                }
              />
            </div>
          </div>

          <div className="token-actions-row">
            <div className="btn-group">
              <button
                type="button"
                className="btn btn-sm"
                onClick={onRefreshToken}
                disabled={refreshing || !config.refreshToken.trim()}
                title="Gọi POST /v1/auth/refresh-token"
              >
                {refreshing ? (
                  <Loader2 size={13} className="spin" />
                ) : (
                  <RefreshCw size={13} />
                )}
                Làm mới Token
              </button>

              <button
                type="button"
                className="btn btn-sm"
                onClick={onLoadEnv}
                title="Đọc RIKKEI_LMS_ACCESS_TOKEN từ ../api/.env"
              >
                <Download size={13} />
                Đọc từ api/.env
                {envStatus?.hasAccessToken && (
                  <span className="badge badge-success" style={{ padding: "0 5px", fontSize: 10 }}>
                    có token
                  </span>
                )}
              </button>

              <button
                type="button"
                className="btn btn-sm btn-success"
                onClick={onSaveEnv}
                disabled={savingEnv}
                title="Ghi token hiện tại vào ../api/.env"
              >
                {savingEnv ? <Loader2 size={13} className="spin" /> : <Save size={13} />}
                Lưu vào api/.env
              </button>

              <button
                type="button"
                className="btn btn-sm"
                onClick={onTestPublic}
                disabled={testingPublic}
                title="Gọi GET /v1/public/funnel/courses để kiểm tra kết nối không cần token"
              >
                {testingPublic ? <Loader2 size={13} className="spin" /> : <Radio size={13} />}
                Test Public API
              </button>
            </div>

            <div className="btn-group">
              <span style={{ fontSize: 11.5, color: "var(--text-muted)" }}>
                Token tự lưu ở phiên trình duyệt (localStorage) ·{" "}
                {envStatus?.exists ? "api/.env đã tồn tại" : "api/.env chưa tạo"}
              </span>
              <button
                type="button"
                className="btn btn-xs btn-danger"
                onClick={onClearBrowserSession}
                title="Xóa token đã lưu trong trình duyệt"
              >
                <Trash2 size={12} />
                Xóa phiên
              </button>
            </div>
          </div>
        </div>
      )}
    </header>
  );
}
