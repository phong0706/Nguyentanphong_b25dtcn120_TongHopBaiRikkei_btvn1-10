import { useState } from "react";
import {
  Bot,
  CheckCircle2,
  Eye,
  EyeOff,
  FolderSync,
  Github,
  KeyRound,
  Loader2,
  RefreshCw,
  Save,
  ShieldCheck,
  Sparkles,
  Trash2,
} from "lucide-react";
import {
  fetchAiModelsApi,
  listGithubReposApi,
  testAiConfigApi,
  verifyGithubTokenApi,
} from "../api";
import type {
  AiConfig,
  AiProvider,
  ApiEnvStatus,
  ConnectionConfig,
  GithubConfig,
  GithubRepoSummary,
  GithubUserInfo,
  StudentProfile,
} from "../types";

interface SettingsPanelProps {
  config: ConnectionConfig;
  onChangeConfig: (next: ConnectionConfig) => void;
  profile: StudentProfile | null;
  envStatus: ApiEnvStatus | null;
  verifying: boolean;
  refreshing: boolean;
  savingEnv: boolean;
  onVerify: () => void;
  onRefreshToken: () => void;
  onLoadEnv: () => void;
  onSaveEnv: () => void;
  onClearBrowserSession: () => void;
  aiConfig: AiConfig;
  onChangeAiConfig: (next: AiConfig) => void;
  isAiReady: boolean;
  githubConfig: GithubConfig;
  onChangeGithubConfig: (next: GithubConfig) => void;
  githubUser: GithubUserInfo | null;
  githubRepos: GithubRepoSummary[];
  onGithubVerified: (user: GithubUserInfo | null, repos: GithubRepoSummary[]) => void;
}

const AI_PRESET_MODELS: Record<AiProvider, string[]> = {
  gemini: [
    "auto-fastest",
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.8-flash",
    "gemini-3.6-flash",
    "gemini-3-flash-preview",
    "gemini-2.5-flash",
  ],
  openai: ["gpt-4o-mini", "gpt-4.1-mini", "gpt-4o", "deepseek-chat"],
  ollama: ["qwen2.5:7b", "llama3.1:8b", "gemma3:12b"],
};

const AI_DEFAULT_BASE: Record<AiProvider, string> = {
  gemini: "https://generativelanguage.googleapis.com/v1beta",
  openai: "https://api.openai.com/v1",
  ollama: "http://127.0.0.1:11434",
};

export function SettingsPanel({
  config,
  onChangeConfig,
  profile,
  envStatus,
  verifying,
  refreshing,
  savingEnv,
  onVerify,
  onRefreshToken,
  onLoadEnv,
  onSaveEnv,
  onClearBrowserSession,
  aiConfig,
  onChangeAiConfig,
  isAiReady,
  githubConfig,
  onChangeGithubConfig,
  githubUser,
  githubRepos,
  onGithubVerified,
}: SettingsPanelProps) {
  const [showLmsToken, setShowLmsToken] = useState(false);
  const [showAiKey, setShowAiKey] = useState(false);
  const [showGhToken, setShowGhToken] = useState(false);

  const [testingAi, setTestingAi] = useState(false);
  const [loadingModels, setLoadingModels] = useState(false);
  const [liveModels, setLiveModels] = useState<string[]>([]);
  const [aiStatus, setAiStatus] = useState<{ ok: boolean; text: string } | null>(null);

  const [verifyingGh, setVerifyingGh] = useState(false);
  const [ghStatus, setGhStatus] = useState<{ ok: boolean; text: string } | null>(null);

  const switchProvider = (provider: AiProvider) => {
    onChangeAiConfig({
      ...aiConfig,
      provider,
      baseUrl: AI_DEFAULT_BASE[provider],
      model: AI_PRESET_MODELS[provider][0],
    });
    setLiveModels([]);
    setAiStatus(null);
  };

  const handleLoadModels = async () => {
    setLoadingModels(true);
    setAiStatus(null);
    try {
      const res = await fetchAiModelsApi(aiConfig);
      if (res.ok && res.models) {
        setLiveModels(res.models);
        setAiStatus({ ok: true, text: `Đã tải ${res.models.length} model khả dụng.` });
      } else {
        setAiStatus({ ok: false, text: res.error || "Không tải được danh sách model." });
      }
    } catch (err) {
      setAiStatus({ ok: false, text: err instanceof Error ? err.message : String(err) });
    } finally {
      setLoadingModels(false);
    }
  };

  const handleTestAi = async () => {
    setTestingAi(true);
    setAiStatus(null);
    try {
      const res = await testAiConfigApi(aiConfig);
      if (res.ok) {
        setAiStatus({
          ok: true,
          text: `Kết nối OK · ${res.usedModel || res.model} (${res.durationMs}ms)`,
        });
      } else {
        setAiStatus({ ok: false, text: res.error || "Test AI thất bại." });
      }
    } catch (err) {
      setAiStatus({ ok: false, text: err instanceof Error ? err.message : String(err) });
    } finally {
      setTestingAi(false);
    }
  };

  const handleVerifyGithub = async () => {
    if (!githubConfig.token.trim()) {
      setGhStatus({ ok: false, text: "Hãy dán GitHub Personal Access Token trước." });
      return;
    }
    setVerifyingGh(true);
    setGhStatus(null);
    try {
      const [userRes, reposRes] = await Promise.all([
        verifyGithubTokenApi(githubConfig.token),
        listGithubReposApi(githubConfig.token),
      ]);
      if (userRes.ok && userRes.user) {
        const repos = reposRes.ok && reposRes.repos ? reposRes.repos : [];
        onGithubVerified(userRes.user, repos);
        setGhStatus({
          ok: true,
          text: `Đã kết nối @${userRes.user.login} (${repos.length} repo).`,
        });
      } else {
        onGithubVerified(null, []);
        setGhStatus({ ok: false, text: userRes.error || "GitHub Token không hợp lệ." });
      }
    } catch (err) {
      setGhStatus({ ok: false, text: err instanceof Error ? err.message : String(err) });
    } finally {
      setVerifyingGh(false);
    }
  };

  const quickModels =
    liveModels.length > 0
      ? aiConfig.provider === "gemini"
        ? ["auto-fastest", ...liveModels.filter((m) => m !== "auto-fastest").slice(0, 8)]
        : liveModels.slice(0, 8)
      : AI_PRESET_MODELS[aiConfig.provider];

  return (
    <div className="settings-page">
      <div className="settings-grid">
        {/* Card 1: Rikkei LMS Token */}
        <section className="clean-card">
          <div className="clean-card-head">
            <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
              <KeyRound size={16} style={{ color: "var(--accent)" }} />
              <span className="clean-card-title">1. Rikkei LMS Token</span>
            </div>
            {profile ? (
              <span className="badge badge-success">
                <CheckCircle2 size={11} />
                {profile.fullName}
              </span>
            ) : (
              <span className="badge badge-warning">Chưa xác thực</span>
            )}
          </div>

          <form className="clean-card-body" onSubmit={(e) => e.preventDefault()} autoComplete="off">
            <div className="field">
              <label className="field-label" htmlFor="lms-access-token">
                <span>Access Token (JWT)</span>
                <span style={{ fontSize: 11, color: "var(--text-muted)" }}>
                  Lưu trong trình duyệt
                </span>
              </label>
              <div className="input-wrap">
                <input
                  id="lms-access-token"
                  name="lmsAccessToken"
                  autoComplete="off"
                  type={showLmsToken ? "text" : "password"}
                  className="input mono has-suffix"
                  placeholder="Dán JWT Access Token từ Rikkei LMS..."
                  value={config.accessToken}
                  onChange={(e) =>
                    onChangeConfig({
                      ...config,
                      accessToken: e.target.value.replace(/^Bearer\s+/i, "").trim(),
                    })
                  }
                />
                <button
                  type="button"
                  className="input-suffix-btn"
                  onClick={() => setShowLmsToken((v) => !v)}
                  aria-label="Hiện/ẩn LMS Token"
                >
                  {showLmsToken ? <EyeOff size={14} /> : <Eye size={14} />}
                </button>
              </div>
            </div>

            <div className="field">
              <label className="field-label" htmlFor="lms-refresh-token">
                <span>Refresh Token (tùy chọn)</span>
              </label>
              <input
                id="lms-refresh-token"
                type="password"
                className="input mono"
                placeholder="Tự làm mới token khi hết hạn 401..."
                value={config.refreshToken}
                onChange={(e) =>
                  onChangeConfig({ ...config, refreshToken: e.target.value.trim() })
                }
              />
            </div>

            <div className="field">
              <label className="field-label" htmlFor="lms-delay-ms">
                <span>Delay giữa các request (ms)</span>
              </label>
              <input
                id="lms-delay-ms"
                type="number"
                min={0}
                max={5000}
                step={10}
                className="input mono"
                value={config.delayMs}
                onChange={(e) =>
                  onChangeConfig({ ...config, delayMs: Math.max(0, Number(e.target.value) || 0) })
                }
              />
            </div>

            <div className="btn-group" style={{ marginTop: 4 }}>
              <button
                type="button"
                className="btn btn-primary btn-sm"
                onClick={onVerify}
                disabled={verifying || !config.accessToken.trim()}
              >
                {verifying ? <Loader2 size={13} className="spin" /> : <ShieldCheck size={13} />}
                Xác thực & Tải khóa học
              </button>
              <button
                type="button"
                className="btn btn-sm"
                onClick={onRefreshToken}
                disabled={refreshing || !config.refreshToken.trim()}
              >
                {refreshing ? <Loader2 size={13} className="spin" /> : <RefreshCw size={13} />}
                Refresh
              </button>
              <button type="button" className="btn btn-sm" onClick={onLoadEnv}>
                <FolderSync size={13} />
                Đọc .env
              </button>
              <button
                type="button"
                className="btn btn-sm"
                onClick={onSaveEnv}
                disabled={savingEnv || !config.accessToken.trim()}
              >
                {savingEnv ? <Loader2 size={13} className="spin" /> : <Save size={13} />}
                Lưu .env
              </button>
              <button
                type="button"
                className="btn btn-sm btn-ghost"
                onClick={onClearBrowserSession}
                title="Xóa token khỏi trình duyệt"
              >
                <Trash2 size={13} />
              </button>
            </div>

            {envStatus && (
              <div style={{ fontSize: 11, color: "var(--text-muted)" }}>
                api/.env: {envStatus.hasAccessToken ? "Đã có token" : "Chưa có token"}
              </div>
            )}
          </form>
        </section>

        {/* Card 2: GitHub PAT Token */}
        <section className="clean-card">
          <div className="clean-card-head">
            <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
              <Github size={16} style={{ color: "var(--purple)" }} />
              <span className="clean-card-title">2. GitHub Token (Nộp Bài Tập)</span>
            </div>
            {githubUser ? (
              <span className="badge badge-success">
                <CheckCircle2 size={11} />@{githubUser.login}
              </span>
            ) : (
              <span className="badge">Chưa kết nối</span>
            )}
          </div>

          <form className="clean-card-body" onSubmit={(e) => e.preventDefault()} autoComplete="off">
            <div className="field">
              <label className="field-label" htmlFor="gh-pat-token">
                <span>GitHub Personal Access Token</span>
                <span style={{ fontSize: 11, color: "var(--text-muted)" }}>
                  Cần quyền <code>repo</code>
                </span>
              </label>
              <div className="input-wrap">
                <input
                  id="gh-pat-token"
                  type={showGhToken ? "text" : "password"}
                  className="input mono has-suffix"
                  placeholder="ghp_... hoặc github_pat_..."
                  value={githubConfig.token}
                  onChange={(e) =>
                    onChangeGithubConfig({ ...githubConfig, token: e.target.value.trim() })
                  }
                />
                <button
                  type="button"
                  className="input-suffix-btn"
                  onClick={() => setShowGhToken((v) => !v)}
                  aria-label="Hiện/ẩn GitHub Token"
                >
                  {showGhToken ? <EyeOff size={14} /> : <Eye size={14} />}
                </button>
              </div>
            </div>

            <div style={{ display: "grid", gridTemplateColumns: "1fr 110px", gap: 8 }}>
              <div className="field">
                <label className="field-label" htmlFor="gh-default-repo">
                  Repo mặc định (tùy chọn)
                </label>
                <input
                  id="gh-default-repo"
                  type="text"
                  className="input mono"
                  placeholder="Để trống để tự tạo repo theo tên bài"
                  value={githubConfig.defaultRepo}
                  onChange={(e) =>
                    onChangeGithubConfig({ ...githubConfig, defaultRepo: e.target.value })
                  }
                />
              </div>
              <div className="field">
                <label className="field-label" htmlFor="gh-default-branch">
                  Branch
                </label>
                <input
                  id="gh-default-branch"
                  type="text"
                  className="input mono"
                  value={githubConfig.defaultBranch}
                  onChange={(e) =>
                    onChangeGithubConfig({
                      ...githubConfig,
                      defaultBranch: e.target.value.trim() || "main",
                    })
                  }
                />
              </div>
            </div>

            <div className="btn-group">
              <button
                type="button"
                className="btn btn-primary btn-sm"
                onClick={handleVerifyGithub}
                disabled={verifyingGh || !githubConfig.token.trim()}
              >
                {verifyingGh ? <Loader2 size={13} className="spin" /> : <Github size={13} />}
                Kiểm tra & Tải danh sách Repo
              </button>
              {githubRepos.length > 0 && (
                <span className="badge badge-purple">{githubRepos.length} repo đã sẵn sàng</span>
              )}
            </div>

            {ghStatus && (
              <div className={`alert ${ghStatus.ok ? "alert-success" : "alert-error"}`}>
                {ghStatus.text}
              </div>
            )}

            <div style={{ fontSize: 11.5, color: "var(--text-muted)", lineHeight: 1.5 }}>
              Tạo token tại{" "}
              <a
                href="https://github.com/settings/tokens/new?scopes=repo&description=Rikkei-LMS-Homework"
                target="_blank"
                rel="noreferrer"
                style={{ color: "var(--accent)" }}
              >
                github.com/settings/tokens
              </a>{" "}
              (tick quyền <code>repo</code>). Hệ thống sẽ tự đẩy code lên repo <b>public</b> và nộp link thẳng lên Rikkei LMS.
            </div>
          </form>
        </section>

        {/* Card 3: AI Solver */}
        <section className="clean-card">
          <div className="clean-card-head">
            <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
              <Bot size={16} style={{ color: "var(--success)" }} />
              <span className="clean-card-title">3. AI Giải Quiz · Bài Đọc · Bài Tập</span>
            </div>
            {isAiReady ? (
              <span className="badge badge-success">
                <Sparkles size={11} />
                Sẵn sàng
              </span>
            ) : (
              <span className="badge badge-warning">Chưa có key</span>
            )}
          </div>

          <form className="clean-card-body" onSubmit={(e) => e.preventDefault()} autoComplete="off">
            <div className="btn-group">
              {(["gemini", "openai", "ollama"] as AiProvider[]).map((p) => (
                <button
                  key={p}
                  type="button"
                  className={`btn btn-xs ${aiConfig.provider === p ? "btn-primary" : ""}`}
                  onClick={() => switchProvider(p)}
                >
                  {p === "gemini" ? "Gemini" : p === "openai" ? "OpenAI / Compat" : "Ollama Local"}
                </button>
              ))}
            </div>

            {aiConfig.provider !== "ollama" && (
              <div className="field">
                <label className="field-label" htmlFor="ai-api-key">
                  <span>API Key ({aiConfig.provider})</span>
                  {aiConfig.provider === "gemini" && (
                    <span style={{ fontSize: 11, color: "var(--text-muted)" }}>
                      Hỗ trợ nhiều key cách nhau dấu phẩy (xoay vòng tránh 429)
                    </span>
                  )}
                </label>
                <div className="input-wrap">
                  <input
                    id="ai-api-key"
                    type={showAiKey ? "text" : "password"}
                    className="input mono has-suffix"
                    placeholder={aiConfig.provider === "gemini" ? "AIzaSy... (hoặc key1,key2)" : "sk-..."}
                    value={aiConfig.apiKey}
                    onChange={(e) =>
                      onChangeAiConfig({ ...aiConfig, apiKey: e.target.value.trim() })
                    }
                  />
                  <button
                    type="button"
                    className="input-suffix-btn"
                    onClick={() => setShowAiKey((v) => !v)}
                    aria-label="Hiện/ẩn AI Key"
                  >
                    {showAiKey ? <EyeOff size={14} /> : <Eye size={14} />}
                  </button>
                </div>
              </div>
            )}

            <div className="field">
              <div className="field-label">
                <label htmlFor="ai-model-input">Model</label>
                <button
                  type="button"
                  className="btn btn-xs"
                  onClick={handleLoadModels}
                  disabled={loadingModels}
                >
                  {loadingModels ? <Loader2 size={11} className="spin" /> : <RefreshCw size={11} />}
                  Tải ds model
                </button>
              </div>
              <input
                id="ai-model-input"
                type="text"
                className="input mono"
                value={aiConfig.model}
                onChange={(e) => onChangeAiConfig({ ...aiConfig, model: e.target.value })}
              />
              <div className="btn-group" style={{ marginTop: 4 }}>
                {quickModels.map((m) => (
                  <button
                    key={m}
                    type="button"
                    className={`btn btn-xs ${aiConfig.model === m ? "btn-primary" : ""}`}
                    onClick={() => onChangeAiConfig({ ...aiConfig, model: m })}
                  >
                    {m}
                  </button>
                ))}
              </div>
            </div>

            <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
              <label className="check-pill">
                <input
                  type="checkbox"
                  checked={aiConfig.fastMode}
                  onChange={() => onChangeAiConfig({ ...aiConfig, fastMode: !aiConfig.fastMode })}
                />
                ⚡ Chế độ nhanh nhất (timeout nhảy model 10–14s, ưu tiên model không treo)
              </label>
              <label className="check-pill">
                <input
                  type="checkbox"
                  checked={aiConfig.autoFallback}
                  onChange={() =>
                    onChangeAiConfig({ ...aiConfig, autoFallback: !aiConfig.autoFallback })
                  }
                />
                Tự chuyển model khi 503 High Demand / 429 / Timeout
              </label>
            </div>

            <div className="btn-group">
              <button
                type="button"
                className="btn btn-success btn-sm"
                onClick={handleTestAi}
                disabled={testingAi || !isAiReady}
              >
                {testingAi ? <Loader2 size={13} className="spin" /> : <Bot size={13} />}
                Test kết nối AI
              </button>
            </div>

            {aiStatus && (
              <div className={`alert ${aiStatus.ok ? "alert-success" : "alert-error"}`}>
                {aiStatus.text}
              </div>
            )}
          </form>
        </section>
      </div>
    </div>
  );
}
