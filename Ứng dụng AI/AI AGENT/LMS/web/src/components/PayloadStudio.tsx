import { useMemo, useState } from "react";
import {
  AlertCircle,
  Bot,
  Braces,
  Check,
  CheckCircle2,
  Eye,
  EyeOff,
  Loader2,
  RefreshCw,
  RotateCcw,
  Send,
  Sparkles,
  Terminal,
} from "lucide-react";
import { fetchAiModelsApi, testAiConfigApi } from "../api";
import {
  DEFAULT_PAYLOAD_TEMPLATES,
  PAYLOAD_PRESETS,
  TEMPLATE_VARIABLES,
  tryParseJsonObject,
} from "../presets";
import type {
  AiConfig,
  AiProvider,
  EndpointDescriptor,
  PayloadKind,
  PayloadTemplates,
} from "../types";

interface PayloadStudioProps {
  templates: PayloadTemplates;
  onChangeTemplates: (next: PayloadTemplates) => void;
  aiConfig: AiConfig;
  onChangeAiConfig: (next: AiConfig) => void;
  isAiReady: boolean;
  catalog: EndpointDescriptor[];
  runningRaw: boolean;
  onRunRaw: (params: {
    method: string;
    endpointPath: string;
    body?: unknown;
    requireAuth: boolean;
  }) => void;
}

const PAYLOAD_TABS: Array<{ key: PayloadKind; label: string; endpointHint: string }> = [
  { key: "video", label: "Video", endpointHint: "POST /v1/student/progress/lessons/:id/video" },
  { key: "reading", label: "Reading", endpointHint: "POST /v1/student/progress/lessons/:id/reading" },
  { key: "quiz", label: "Quiz", endpointHint: "POST /v1/student/progress/lessons/:id/quiz" },
  { key: "practice", label: "Practice", endpointHint: "POST /v1/student/progress/sessions/:sid/practices/:pid" },
];

const PROVIDER_DEFAULTS: Record<
  AiProvider,
  { baseUrl: string; model: string; presets: string[]; needsKey: boolean; hint: string }
> = {
  gemini: {
    baseUrl: "https://generativelanguage.googleapis.com/v1beta",
    model: "auto-fastest",
    presets: [
      "auto-fastest",
      "gemini-3.5-flash-lite",
      "gemini-3.1-flash-lite",
      "gemini-flash-lite-latest",
      "gemini-2.5-flash-lite",
      "gemini-3.8-flash",
      "gemini-3.7-flash",
      "gemini-3.6-flash",
      "gemini-3.5-flash",
      "gemini-3-flash",
      "gemini-3-flash-preview",
      "gemini-flash-latest",
      "gemini-2.5-flash",
      "gemini-3.1-pro",
      "gemini-3-pro",
      "gemini-pro-latest",
    ],
    needsKey: true,
    hint: "Chọn 'auto-fastest' để tự ưu tiên model Flash-Lite/Flash mới nhất & tự động nhảy model khi gặp lỗi 503 high demand.",
  },
  openai: {
    baseUrl: "https://api.openai.com/v1",
    model: "gpt-4o-mini",
    presets: ["gpt-4o-mini", "gpt-4.1-mini", "gpt-4.1-nano", "gpt-4o", "deepseek-chat", "llama-3.3-70b-versatile"],
    needsKey: true,
    hint: "Hỗ trợ OpenAI, OpenRouter, Groq, DeepSeek, LM Studio hoặc bất kỳ endpoint OpenAI-compatible nào.",
  },
  ollama: {
    baseUrl: "http://127.0.0.1:11434",
    model: "qwen2.5:7b",
    presets: ["qwen2.5:7b", "qwen2.5:3b", "qwen2.5:14b", "llama3.2:3b", "llama3.1:8b", "gemma3:4b"],
    needsKey: false,
    hint: "Chạy miễn phí 100% trên máy cục bộ bằng Ollama (không cần API key).",
  },
};

export function PayloadStudio({
  templates,
  onChangeTemplates,
  aiConfig,
  onChangeAiConfig,
  isAiReady,
  catalog,
  runningRaw,
  onRunRaw,
}: PayloadStudioProps) {
  const [studioTab, setStudioTab] = useState<"ai" | "payloads" | "raw">("ai");
  const [activeKind, setActiveKind] = useState<PayloadKind>("video");
  const [copiedVar, setCopiedVar] = useState<string | null>(null);

  // AI settings state
  const [showApiKey, setShowApiKey] = useState(false);
  const [testingAi, setTestingAi] = useState(false);
  const [loadingModels, setLoadingModels] = useState(false);
  const [liveModels, setLiveModels] = useState<string[]>([]);
  const [aiTestResult, setAiTestResult] = useState<{
    ok: boolean;
    text: string;
  } | null>(null);

  // Raw API Caller state
  const [catalogFilter, setCatalogFilter] = useState("");
  const [rawMethod, setRawMethod] = useState("GET");
  const [rawPath, setRawPath] = useState("/v1/student/profile/me");
  const [rawRequireAuth, setRawRequireAuth] = useState(true);
  const [rawBodyText, setRawBodyText] = useState("{}");

  const currentJson = templates[activeKind];
  const validation = useMemo(() => tryParseJsonObject(currentJson), [currentJson]);

  const rawBodyValidation = useMemo(() => {
    if (rawMethod === "GET") return { ok: true as const, value: undefined };
    if (!rawBodyText.trim()) return { ok: true as const, value: {} };
    try {
      return { ok: true as const, value: JSON.parse(rawBodyText) as unknown };
    } catch (err) {
      return {
        ok: false as const,
        error: err instanceof Error ? err.message : "JSON không hợp lệ",
      };
    }
  }, [rawMethod, rawBodyText]);

  const filteredCatalog = useMemo(() => {
    const q = catalogFilter.trim().toLowerCase();
    const lmsEndpoints = catalog.filter((e) => e.service === "lms");
    if (!q) return lmsEndpoints.slice(0, 80);
    return lmsEndpoints
      .filter(
        (e) =>
          e.path.toLowerCase().includes(q) ||
          e.id.toLowerCase().includes(q) ||
          e.description.toLowerCase().includes(q) ||
          e.category.toLowerCase().includes(q)
      )
      .slice(0, 60);
  }, [catalog, catalogFilter]);

  const handleFormatJson = () => {
    const parsed = tryParseJsonObject(currentJson);
    if (parsed.ok) {
      onChangeTemplates({
        ...templates,
        [activeKind]: JSON.stringify(parsed.value, null, 2),
      });
    }
  };

  const handleCopyVariable = (token: string) => {
    navigator.clipboard?.writeText(token);
    setCopiedVar(token);
    setTimeout(() => setCopiedVar(null), 1200);
  };

  const handleSwitchProvider = (provider: AiProvider) => {
    const defaults = PROVIDER_DEFAULTS[provider];
    setAiTestResult(null);
    setLiveModels([]);
    onChangeAiConfig({
      ...aiConfig,
      provider,
      baseUrl: defaults.baseUrl,
      model: defaults.model,
    });
  };

  const handleLoadModels = async () => {
    setLoadingModels(true);
    setAiTestResult(null);
    try {
      const res = await fetchAiModelsApi(aiConfig);
      if (res.ok && res.models) {
        setLiveModels(res.models);
        if (res.models.length > 0) {
          setAiTestResult({
            ok: true,
            text: `Tìm thấy ${res.models.length} model khả dụng từ ${res.provider}. Chọn 1 model bên dưới.`,
          });
        } else {
          setAiTestResult({
            ok: false,
            text: "Không thấy model nào được trả về.",
          });
        }
      } else {
        setAiTestResult({
          ok: false,
          text: res.error || "Không tải được danh sách model.",
        });
      }
    } catch (err) {
      setAiTestResult({
        ok: false,
        text: err instanceof Error ? err.message : String(err),
      });
    } finally {
      setLoadingModels(false);
    }
  };

  const handleTestAi = async () => {
    setTestingAi(true);
    setAiTestResult(null);
    try {
      const res = await testAiConfigApi(aiConfig);
      if (res.ok) {
        const failedTries = (res.attemptedModels ?? []).filter((a) => !a.ok).length;
        setAiTestResult({
          ok: true,
          text:
            failedTries > 0
              ? `Thành công qua Auto-Fallback → ${res.usedModel} (${res.durationMs}ms, bỏ qua ${failedTries} model quá tải/không hỗ trợ).`
              : `Kết nối thành công tới ${res.provider}/${res.usedModel || res.model} (${res.durationMs}ms).`,
        });
      } else {
        setAiTestResult({
          ok: false,
          text: res.error || "Không kết nối được AI provider.",
        });
      }
    } catch (err) {
      setAiTestResult({
        ok: false,
        text: err instanceof Error ? err.message : String(err),
      });
    } finally {
      setTestingAi(false);
    }
  };

  const activeMeta = PAYLOAD_TABS.find((t) => t.key === activeKind)!;
  const providerMeta = PROVIDER_DEFAULTS[aiConfig.provider];

  return (
    <aside className="pane pane-right">
      <div className="tabs">
        <button
          type="button"
          className={`tab-btn ${studioTab === "ai" ? "active" : ""}`}
          onClick={() => setStudioTab("ai")}
        >
          <Bot size={13} />
          AI Quiz
          <span
            style={{
              width: 7,
              height: 7,
              borderRadius: "50%",
              background: isAiReady ? "var(--success)" : "var(--warning)",
              display: "inline-block",
            }}
          />
        </button>
        <button
          type="button"
          className={`tab-btn ${studioTab === "payloads" ? "active" : ""}`}
          onClick={() => setStudioTab("payloads")}
        >
          <Braces size={13} />
          Payload
        </button>
        <button
          type="button"
          className={`tab-btn ${studioTab === "raw" ? "active" : ""}`}
          onClick={() => setStudioTab("raw")}
        >
          <Terminal size={13} />
          Raw API
        </button>
      </div>

      <div className="pane-scroll">
        {studioTab === "ai" ? (
          <div style={{ display: "flex", flexDirection: "column", gap: 11 }}>
            <div className="alert alert-info" style={{ fontSize: 11.5 }}>
              <Bot size={15} style={{ flexShrink: 0, marginTop: 1 }} />
              <span>
                Cấu hình AI để tự chọn đáp án trong <b>Làm Quiz</b> hoặc tự chạy luôn khi bật{" "}
                <b>5. AI Tự Làm Quiz</b> ở thanh Unlock Session.
              </span>
            </div>

            <div className="field">
              <label className="field-label">Chọn AI Provider</label>
              <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 5 }}>
                {(["gemini", "openai", "ollama"] as AiProvider[]).map((p) => (
                  <button
                    key={p}
                    type="button"
                    className={`subtab ${aiConfig.provider === p ? "active" : ""}`}
                    onClick={() => handleSwitchProvider(p)}
                  >
                    {p === "gemini" ? "Gemini" : p === "openai" ? "OpenAI / Compat" : "Ollama Local"}
                  </button>
                ))}
              </div>
              <div style={{ fontSize: 11, color: "var(--text-muted)", marginTop: 2 }}>
                {providerMeta.hint}
              </div>
            </div>

            {providerMeta.needsKey && (
              <div className="field">
                <label className="field-label">
                  <span>API Key ({aiConfig.provider === "gemini" ? "Gemini" : "Bearer Key"})</span>
                  <span style={{ fontSize: 10.5, color: "var(--text-muted)" }}>
                    Lưu cục bộ trên trình duyệt
                  </span>
                </label>
                <div className="input-wrap">
                  <input
                    type={showApiKey ? "text" : "password"}
                    className="input mono has-suffix"
                    placeholder={
                      aiConfig.provider === "gemini" ? "AIzaSy..." : "sk-..."
                    }
                    value={aiConfig.apiKey}
                    onChange={(e) =>
                      onChangeAiConfig({ ...aiConfig, apiKey: e.target.value.trim() })
                    }
                  />
                  <button
                    type="button"
                    className="input-suffix-btn"
                    onClick={() => setShowApiKey((v) => !v)}
                  >
                    {showApiKey ? <EyeOff size={14} /> : <Eye size={14} />}
                  </button>
                </div>
              </div>
            )}

            <div className="field">
              <div className="field-label">
                <span>Model</span>
                <button
                  type="button"
                  className="btn btn-xs btn-ghost"
                  style={{ padding: "0 5px", fontSize: 10.5 }}
                  disabled={loadingModels || (providerMeta.needsKey && !aiConfig.apiKey.trim())}
                  onClick={handleLoadModels}
                  title="Gọi API lấy danh sách model thực tế khả dụng cho API key của bạn"
                >
                  {loadingModels ? <Loader2 size={11} className="spin" /> : <RefreshCw size={11} />}
                  Tải ds model
                </button>
              </div>
              <input
                type="text"
                className="input mono"
                value={aiConfig.model}
                onChange={(e) =>
                  onChangeAiConfig({
                    ...aiConfig,
                    model: e.target.value.trim().replace(/^models\//i, ""),
                  })
                }
              />
              {liveModels.length > 0 && (
                <select
                  className="select mono"
                  value={liveModels.includes(aiConfig.model) ? aiConfig.model : ""}
                  onChange={(e) => {
                    if (e.target.value) {
                      onChangeAiConfig({ ...aiConfig, model: e.target.value });
                    }
                  }}
                >
                  <option value="">-- Chọn từ {liveModels.length} model khả dụng --</option>
                  {liveModels.map((m) => (
                    <option key={m} value={m}>
                      {m}
                    </option>
                  ))}
                </select>
              )}
              <div className="var-chips">
                {providerMeta.presets.map((m) => (
                  <button
                    key={m}
                    type="button"
                    className="var-chip"
                    onClick={() => onChangeAiConfig({ ...aiConfig, model: m })}
                  >
                    {m}
                  </button>
                ))}
              </div>
            </div>

            <div className="field">
              <label className="field-label">API Base URL</label>
              <input
                type="text"
                className="input mono"
                value={aiConfig.baseUrl}
                onChange={(e) =>
                  onChangeAiConfig({ ...aiConfig, baseUrl: e.target.value })
                }
              />
            </div>

            <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
              <label className="check-pill" title="Giảm thinking xuống mức LOW/0 và bỏ giải thích dài để nhận đáp án nhanh nhất (~1-2 giây)">
                <input
                  type="checkbox"
                  checked={aiConfig.fastMode}
                  onChange={(e) =>
                    onChangeAiConfig({ ...aiConfig, fastMode: e.target.checked })
                  }
                />
                ⚡ Chế độ nhanh nhất (Low Thinking · JSON tối gọn)
              </label>

              <label className="check-pill" title="Khi model đang chọn báo high demand (503), quá quota (429) hoặc ngừng hỗ trợ (404), tự động chuyển sang model khả dụng nhanh kế tiếp">
                <input
                  type="checkbox"
                  checked={aiConfig.autoFallback}
                  onChange={(e) =>
                    onChangeAiConfig({ ...aiConfig, autoFallback: e.target.checked })
                  }
                />
                Tự nhảy model khác khi gặp 503 High Demand / 429 / 404
              </label>

              <label className="check-pill">
                <input
                  type="checkbox"
                  checked={aiConfig.autoSubmitInModal}
                  onChange={(e) =>
                    onChangeAiConfig({
                      ...aiConfig,
                      autoSubmitInModal: e.target.checked,
                    })
                  }
                />
                Tự động bấm Nộp ngay sau khi AI giải trong Quiz Modal
              </label>
            </div>

            <button
              type="button"
              className="btn btn-primary"
              disabled={testingAi || (providerMeta.needsKey && !aiConfig.apiKey.trim())}
              onClick={handleTestAi}
            >
              {testingAi ? <Loader2 size={14} className="spin" /> : <CheckCircle2 size={14} />}
              Test kết nối AI
            </button>

            {aiTestResult && (
              <div
                className={`alert ${aiTestResult.ok ? "alert-success" : "alert-error"}`}
              >
                {aiTestResult.ok ? (
                  <CheckCircle2 size={14} style={{ flexShrink: 0, marginTop: 1 }} />
                ) : (
                  <AlertCircle size={14} style={{ flexShrink: 0, marginTop: 1 }} />
                )}
                <span>{aiTestResult.text}</span>
              </div>
            )}

            <div
              style={{
                padding: 10,
                background: "var(--bg-input)",
                border: "1px solid var(--border)",
                borderRadius: "var(--radius-sm)",
                fontSize: 11.5,
                color: "var(--text-muted)",
                lineHeight: 1.5,
              }}
            >
              <b>Cơ chế bảo vệ lượt làm bài (maxAttempts):</b>
              <br />
              Backend kiểm tra toàn bộ ID phương án AI trả về so với đề thật. Nếu AI bỏ sót câu nào,
              hệ thống sẽ <b>không tự nộp</b> để tránh mất lượt <code>maxAttempts</code>.
            </div>
          </div>
        ) : studioTab === "payloads" ? (
          <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
            <div className="subtabs">
              {PAYLOAD_TABS.map((t) => (
                <button
                  key={t.key}
                  type="button"
                  className={`subtab ${activeKind === t.key ? "active" : ""}`}
                  onClick={() => setActiveKind(t.key)}
                >
                  {t.label}
                </button>
              ))}
            </div>

            <div className="code-chip" style={{ padding: "5px 8px", fontSize: 11 }}>
              {activeMeta.endpointHint}
            </div>

            <div className="field">
              <label className="field-label">Chọn nhanh Preset mẫu</label>
              <select
                className="select"
                value=""
                onChange={(e) => {
                  const chosen = PAYLOAD_PRESETS[activeKind].find(
                    (p) => p.id === e.target.value
                  );
                  if (chosen) {
                    onChangeTemplates({
                      ...templates,
                      [activeKind]: chosen.json,
                    });
                  }
                }}
              >
                <option value="">-- Áp dụng preset mẫu --</option>
                {PAYLOAD_PRESETS[activeKind].map((preset) => (
                  <option key={preset.id} value={preset.id}>
                    {preset.name}
                  </option>
                ))}
              </select>
            </div>

            <div className="field">
              <div className="field-label">
                <span>Body JSON gửi đi</span>
                {validation.ok ? (
                  <span style={{ color: "var(--success)", display: "inline-flex", alignItems: "center", gap: 4 }}>
                    <Check size={12} /> JSON hợp lệ
                  </span>
                ) : (
                  <span style={{ color: "var(--danger)", display: "inline-flex", alignItems: "center", gap: 4 }}>
                    <AlertCircle size={12} /> Lỗi cú pháp
                  </span>
                )}
              </div>
              <textarea
                className="textarea mono"
                rows={12}
                spellCheck={false}
                value={currentJson}
                onChange={(e) =>
                  onChangeTemplates({
                    ...templates,
                    [activeKind]: e.target.value,
                  })
                }
              />
              {!validation.ok && (
                <div className="alert alert-error" style={{ marginTop: 4 }}>
                  <AlertCircle size={14} style={{ flexShrink: 0, marginTop: 1 }} />
                  <span>{validation.error}</span>
                </div>
              )}
            </div>

            <div className="btn-group">
              <button
                type="button"
                className="btn btn-xs"
                onClick={handleFormatJson}
                disabled={!validation.ok}
              >
                <Sparkles size={12} />
                Format JSON
              </button>
              <button
                type="button"
                className="btn btn-xs"
                onClick={() =>
                  onChangeTemplates({
                    ...templates,
                    [activeKind]: DEFAULT_PAYLOAD_TEMPLATES[activeKind],
                  })
                }
              >
                <RotateCcw size={12} />
                Mặc định
              </button>
            </div>

            <div
              style={{
                padding: 10,
                background: "var(--bg-input)",
                border: "1px solid var(--border)",
                borderRadius: "var(--radius-sm)",
              }}
            >
              <div style={{ fontSize: 11.5, fontWeight: 600, color: "var(--text-secondary)" }}>
                Biến động tự thay thế (bấm để copy)
              </div>
              <div className="var-chips">
                {TEMPLATE_VARIABLES.map((v) => (
                  <button
                    key={v.token}
                    type="button"
                    className="var-chip"
                    title={v.desc}
                    onClick={() => handleCopyVariable(v.token)}
                  >
                    {copiedVar === v.token ? "Copied!" : v.token}
                  </button>
                ))}
              </div>
            </div>
          </div>
        ) : (
          <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
            <div className="field">
              <label className="field-label">Chọn từ catalog api_client.ts ({catalog.length} endpoints)</label>
              <input
                type="text"
                className="input"
                placeholder="Lọc endpoint (vd: progress, session, homework)..."
                value={catalogFilter}
                onChange={(e) => setCatalogFilter(e.target.value)}
              />
              <select
                className="select"
                value=""
                onChange={(e) => {
                  const found = catalog.find((ep) => ep.id === e.target.value);
                  if (found) {
                    setRawMethod(found.method);
                    setRawPath(found.path);
                    setRawRequireAuth(found.requiresAuth);
                  }
                }}
              >
                <option value="">-- Chọn nhanh endpoint --</option>
                {filteredCatalog.map((ep) => (
                  <option key={ep.id} value={ep.id}>
                    [{ep.method}] {ep.path} — {ep.description.slice(0, 48)}
                  </option>
                ))}
              </select>
            </div>

            <div style={{ display: "grid", gridTemplateColumns: "92px 1fr", gap: 6 }}>
              <select
                className="select mono"
                value={rawMethod}
                onChange={(e) => setRawMethod(e.target.value)}
              >
                <option value="GET">GET</option>
                <option value="POST">POST</option>
                <option value="PUT">PUT</option>
                <option value="PATCH">PATCH</option>
                <option value="DELETE">DELETE</option>
              </select>
              <input
                type="text"
                className="input mono"
                placeholder="/v1/student/..."
                value={rawPath}
                onChange={(e) => setRawPath(e.target.value)}
              />
            </div>

            <label className="check-pill">
              <input
                type="checkbox"
                checked={rawRequireAuth}
                onChange={(e) => setRawRequireAuth(e.target.checked)}
              />
              Gửi kèm Authorization: Bearer Token
            </label>

            {rawMethod !== "GET" && (
              <div className="field">
                <label className="field-label">
                  <span>Request JSON Body</span>
                  {!rawBodyValidation.ok && (
                    <span style={{ color: "var(--danger)" }}>JSON lỗi</span>
                  )}
                </label>
                <textarea
                  className="textarea mono"
                  rows={9}
                  spellCheck={false}
                  value={rawBodyText}
                  onChange={(e) => setRawBodyText(e.target.value)}
                />
              </div>
            )}

            <button
              type="button"
              className="btn btn-primary"
              disabled={runningRaw || !rawPath.trim() || !rawBodyValidation.ok}
              onClick={() => {
                if (!rawBodyValidation.ok) return;
                onRunRaw({
                  method: rawMethod,
                  endpointPath: rawPath.trim(),
                  body: rawBodyValidation.value,
                  requireAuth: rawRequireAuth,
                });
              }}
            >
              {runningRaw ? <Loader2 size={14} className="spin" /> : <Send size={14} />}
              Gửi qua RikkeiLmsClient
            </button>
          </div>
        )}
      </div>
    </aside>
  );
}
