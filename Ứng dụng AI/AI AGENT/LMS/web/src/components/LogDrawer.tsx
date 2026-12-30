import { useMemo, useState } from "react";
import {
  ChevronDown,
  ChevronUp,
  Copy,
  Maximize2,
  TerminalSquare,
  Trash2,
} from "lucide-react";
import type { ApiTraceEntry } from "../types";

interface LogDrawerProps {
  logs: ApiTraceEntry[];
  onClearLogs: () => void;
}

type DrawerSize = "collapsed" | "open" | "tall";

export function LogDrawer({ logs, onClearLogs }: LogDrawerProps) {
  const [size, setSize] = useState<DrawerSize>("collapsed");
  const [filter, setFilter] = useState<"all" | "ok" | "error">("all");
  const [search, setSearch] = useState("");
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [copiedKey, setCopiedKey] = useState<string | null>(null);

  const okCount = useMemo(() => logs.filter((l) => l.ok).length, [logs]);
  const errCount = logs.length - okCount;

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    return logs.filter((item) => {
      if (filter === "ok" && !item.ok) return false;
      if (filter === "error" && item.ok) return false;
      if (!q) return true;
      return (
        item.label.toLowerCase().includes(q) ||
        item.endpoint.toLowerCase().includes(q) ||
        (item.error ?? "").toLowerCase().includes(q) ||
        String(item.status).includes(q)
      );
    });
  }, [logs, filter, search]);

  const selected = useMemo(
    () => filtered.find((l) => l.id === selectedId) ?? filtered[0] ?? null,
    [filtered, selectedId]
  );

  const copyJson = (key: string, data: unknown) => {
    navigator.clipboard?.writeText(JSON.stringify(data, null, 2));
    setCopiedKey(key);
    setTimeout(() => setCopiedKey(null), 1200);
  };

  return (
    <section className={`log-drawer ${size}`}>
      <div className="log-header">
        <div style={{ display: "flex", alignItems: "center", gap: 8, flexWrap: "wrap" }}>
          <button
            type="button"
            className="btn btn-xs btn-ghost"
            onClick={() => setSize((s) => (s === "collapsed" ? "open" : "collapsed"))}
            style={{ color: "var(--text-primary)", fontWeight: 700 }}
          >
            <TerminalSquare size={14} style={{ color: "var(--accent)" }} />
            Live API Request / Response Log
            {size === "collapsed" ? <ChevronUp size={13} /> : <ChevronDown size={13} />}
          </button>

          <span className="badge">Tổng: {logs.length}</span>
          <span className="badge badge-success">OK: {okCount}</span>
          {errCount > 0 && <span className="badge badge-danger">Lỗi: {errCount}</span>}
        </div>

        <div className="btn-group">
          {size !== "collapsed" && (
            <>
              <input
                id="log-filter-input"
                name="logFilter"
                aria-label="Lọc log"
                type="text"
                className="input"
                placeholder="Lọc log..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                style={{ width: 160, padding: "3px 8px", fontSize: 11.5 }}
              />
              <button
                type="button"
                className={`btn btn-xs ${filter === "all" ? "btn-primary" : ""}`}
                onClick={() => setFilter("all")}
              >
                Tất cả
              </button>
              <button
                type="button"
                className={`btn btn-xs ${filter === "ok" ? "btn-success" : ""}`}
                onClick={() => setFilter("ok")}
              >
                OK
              </button>
              <button
                type="button"
                className={`btn btn-xs ${filter === "error" ? "btn-danger" : ""}`}
                onClick={() => setFilter("error")}
              >
                Lỗi
              </button>
              <button
                type="button"
                className="btn btn-xs"
                onClick={() => setSize((s) => (s === "tall" ? "open" : "tall"))}
                title="Đổi chiều cao bảng log"
              >
                <Maximize2 size={11} />
                {size === "tall" ? "Thu gọn" : "Mở rộng"}
              </button>
              <button
                type="button"
                className="btn btn-xs btn-ghost"
                onClick={onClearLogs}
                disabled={logs.length === 0}
                title="Xóa toàn bộ log"
              >
                <Trash2 size={12} />
              </button>
            </>
          )}
          <span className="footer-sig">✦ Signature · Fong0706</span>
        </div>
      </div>

      {size !== "collapsed" && (
        <div className="log-split">
          <div className="log-list">
            {filtered.length === 0 ? (
              <div style={{ padding: 20, color: "var(--text-muted)", fontSize: 12 }}>
                {logs.length === 0 ? (
                  <>
                    Chưa có log request nào. Mọi lệnh gọi tới <code>api_client.ts</code> sẽ hiện trực tiếp ở đây.
                  </>
                ) : (
                  "Không có log nào khớp bộ lọc hiện tại."
                )}
              </div>
            ) : (
              filtered.map((item) => {
                const isSelected = selected?.id === item.id;
                const timeStr = new Date(item.timestamp).toLocaleTimeString("vi-VN", {
                  hour12: false,
                });
                return (
                  <div
                    key={item.id}
                    className={`log-row ${isSelected ? "selected" : ""}`}
                    onClick={() => setSelectedId(item.id)}
                  >
                    <span style={{ fontFamily: "var(--font-mono)", fontSize: 10.5, color: "var(--text-muted)" }}>
                      {timeStr}
                    </span>
                    <span className={`method-tag method-${item.method}`}>{item.method}</span>
                    <span
                      className={`badge ${item.ok ? "badge-success" : "badge-danger"}`}
                      style={{ minWidth: 38, justifyContent: "center" }}
                    >
                      {item.status || "ERR"}
                    </span>
                    <div style={{ minWidth: 0, flex: 1 }}>
                      <div
                        style={{
                          fontWeight: 500,
                          whiteSpace: "nowrap",
                          overflow: "hidden",
                          textOverflow: "ellipsis",
                        }}
                      >
                        {item.label}
                      </div>
                      <div
                        style={{
                          fontFamily: "var(--font-mono)",
                          fontSize: 10.5,
                          color: item.ok ? "var(--text-muted)" : "var(--danger)",
                          whiteSpace: "nowrap",
                          overflow: "hidden",
                          textOverflow: "ellipsis",
                        }}
                      >
                        {item.ok ? item.endpoint : `${item.endpoint} · ${item.error}`}
                      </div>
                    </div>
                    <span style={{ fontFamily: "var(--font-mono)", fontSize: 10.5, color: "var(--text-muted)" }}>
                      {item.durationMs}ms
                    </span>
                  </div>
                );
              })
            )}
          </div>

          <div className="log-detail">
            {!selected ? (
              <div style={{ color: "var(--text-muted)", fontSize: 12 }}>
                Chọn một dòng log ở cột trái để xem chi tiết Request Body và Raw Response JSON.
              </div>
            ) : (
              <>
                <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", gap: 8, flexWrap: "wrap" }}>
                  <div style={{ fontFamily: "var(--font-mono)", fontSize: 11.5 }}>
                    <span className={`method-tag method-${selected.method}`} style={{ marginRight: 6 }}>
                      {selected.method}
                    </span>
                    <span style={{ color: "var(--accent)" }}>{selected.endpoint}</span>
                  </div>
                  <div className="btn-group">
                    <span className={`badge ${selected.ok ? "badge-success" : "badge-danger"}`}>
                      HTTP {selected.status || "ERR"} · {selected.durationMs}ms
                    </span>
                    {selected.messageCode && (
                      <span className="badge badge-warning">{selected.messageCode}</span>
                    )}
                  </div>
                </div>

                {selected.error && (
                  <div className="alert alert-error">
                    <strong>Lỗi:</strong> {selected.error}
                  </div>
                )}

                {selected.requestBody !== undefined && (
                  <div>
                    <div
                      style={{
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "space-between",
                        marginBottom: 4,
                        fontSize: 11,
                        fontWeight: 600,
                        color: "var(--text-secondary)",
                      }}
                    >
                      <span>REQUEST BODY</span>
                      <button
                        type="button"
                        className="btn btn-xs btn-ghost"
                        onClick={() => copyJson("req", selected.requestBody)}
                      >
                        <Copy size={11} />
                        {copiedKey === "req" ? "Đã copy" : "Copy"}
                      </button>
                    </div>
                    <pre className="json-pre">
                      {JSON.stringify(selected.requestBody, null, 2)}
                    </pre>
                  </div>
                )}

                <div>
                  <div
                    style={{
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "space-between",
                      marginBottom: 4,
                      fontSize: 11,
                      fontWeight: 600,
                      color: "var(--text-secondary)",
                    }}
                  >
                    <span>RAW RESPONSE</span>
                    <button
                      type="button"
                      className="btn btn-xs btn-ghost"
                      onClick={() => copyJson("res", selected.response ?? selected.error)}
                    >
                      <Copy size={11} />
                      {copiedKey === "res" ? "Đã copy" : "Copy"}
                    </button>
                  </div>
                  <pre className="json-pre">
                    {selected.response !== undefined
                      ? JSON.stringify(selected.response, null, 2)
                      : selected.error ?? "(empty)"}
                  </pre>
                </div>
              </>
            )}
          </div>
        </div>
      )}
    </section>
  );
}
