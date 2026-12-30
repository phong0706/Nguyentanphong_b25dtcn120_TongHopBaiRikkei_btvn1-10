import { useMemo, useState } from "react";
import { BookOpen, Loader2, PanelLeftClose, PanelLeftOpen, RefreshCw, Search } from "lucide-react";
import type { NormalizedCourse } from "../types";

interface CourseSidebarProps {
  courses: NormalizedCourse[];
  selectedCourseId: string | null;
  selectedMultiCourseIds: Set<string>;
  loading: boolean;
  hasToken: boolean;
  onSelectCourse: (courseId: string) => void;
  onToggleMultiCourse: (courseId: string) => void;
  onSelectMultiCourseIds?: (ids: string[]) => void;
  onReloadCourses: () => void;
  collapsed?: boolean;
  onToggleCollapse?: () => void;
}

export function CourseSidebar({
  courses,
  selectedCourseId,
  selectedMultiCourseIds,
  loading,
  hasToken,
  onSelectCourse,
  onToggleMultiCourse,
  onSelectMultiCourseIds,
  onReloadCourses,
  collapsed = false,
  onToggleCollapse,
}: CourseSidebarProps) {
  const [query, setQuery] = useState("");
  const [courseTab, setCourseTab] = useState<"active" | "all" | "completed">("active");

  const isCourseCompleted = (c: NormalizedCourse) =>
    c.status === "completed" ||
    (c.progressPercent !== undefined && c.progressPercent >= 100) ||
    (c.totalSessions !== undefined &&
      c.totalSessions > 0 &&
      (c.completedSessions ?? 0) >= c.totalSessions);

  const isCourseInProgress = (c: NormalizedCourse) =>
    !isCourseCompleted(c) &&
    ((c.completedSessions ?? 0) > 0 ||
      (c.progressPercent !== undefined && c.progressPercent > 0) ||
      c.status === "in_progress");

  const activeCount = useMemo(() => courses.filter(isCourseInProgress).length, [courses]);
  const completedCount = useMemo(() => courses.filter(isCourseCompleted).length, [courses]);

  const effectiveTab = courseTab === "active" && activeCount === 0 && courses.length > 0 ? "all" : courseTab;

  const filteredCourses = useMemo(() => {
    const q = query.trim().toLowerCase();
    const list = courses.filter((c) => {
      if (effectiveTab === "active" && !isCourseInProgress(c)) return false;
      if (effectiveTab === "completed" && !isCourseCompleted(c)) return false;
      if (!q) return true;
      return (
        c.name.toLowerCase().includes(q) ||
        (c.code ?? "").toLowerCase().includes(q) ||
        c.id.toLowerCase().includes(q)
      );
    });
    return [...list].sort((a, b) => (b.completedSessions ?? 0) - (a.completedSessions ?? 0));
  }, [courses, query, effectiveTab]);

  if (collapsed) {
    return (
      <aside
        className="clean-sidebar sidebar-rail"
        onClick={onToggleCollapse}
        title="Mở danh sách khóa học"
      >
        <button
          type="button"
          className="btn btn-xs rail-open-btn"
          onClick={(e) => {
            e.stopPropagation();
            onToggleCollapse?.();
          }}
          title="Mở danh sách khóa học"
        >
          <PanelLeftOpen size={15} />
        </button>
        <div className="rail-label">Khóa học ({courses.length})</div>
      </aside>
    );
  }

  return (
    <aside className="clean-sidebar">
      <div className="pane-header">
        <div className="pane-title">
          <BookOpen size={14} />
          Khóa học ({courses.length})
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 4 }}>
          <button
            type="button"
            className="btn btn-xs"
            onClick={onReloadCourses}
            disabled={loading || !hasToken}
            title="Tải lại danh sách khóa học"
          >
            {loading ? <Loader2 size={12} className="spin" /> : <RefreshCw size={12} />}
          </button>
          {onToggleCollapse && (
            <button
              type="button"
              className="btn btn-xs sidebar-collapse-btn"
              onClick={onToggleCollapse}
              title="Thu gọn danh sách khóa học"
            >
              <PanelLeftClose size={13} />
              <span>Ẩn</span>
            </button>
          )}
        </div>
      </div>

      <div style={{ padding: "10px 12px 6px", display: "flex", flexDirection: "column", gap: 8 }}>
        <div className="input-wrap">
          <input
            id="course-search-input"
            name="courseSearch"
            aria-label="Tìm khóa học"
            type="text"
            className="input"
            placeholder="Tìm khóa học..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            style={{ paddingLeft: 30 }}
          />
          <Search
            size={13}
            style={{ position: "absolute", left: 10, color: "var(--text-muted)", pointerEvents: "none" }}
          />
        </div>

        {courses.length > 0 && (
          <div className="sidebar-filter-grid">
            <button
              type="button"
              className={`btn btn-xs ${effectiveTab === "active" ? "btn-primary" : ""}`}
              onClick={() => setCourseTab("active")}
            >
              Học ({activeCount})
            </button>
            <button
              type="button"
              className={`btn btn-xs ${effectiveTab === "all" ? "btn-primary" : ""}`}
              onClick={() => setCourseTab("all")}
            >
              Tất cả ({courses.length})
            </button>
            <button
              type="button"
              className={`btn btn-xs ${effectiveTab === "completed" ? "btn-success" : ""}`}
              onClick={() => setCourseTab("completed")}
            >
              Xong ({completedCount})
            </button>
          </div>
        )}

        {onSelectMultiCourseIds && activeCount >= 2 && (
          <div style={{ display: "flex", gap: 6 }}>
            <button
              type="button"
              className="btn btn-xs"
              style={{ flex: 1, fontSize: 11 }}
              onClick={() => {
                const activeIds = courses
                  .filter((c) => isCourseInProgress(c) && (c.totalSessions ?? 0) > 0)
                  .map((c) => c.id);
                const allSelected =
                  activeIds.length > 0 && activeIds.every((id) => selectedMultiCourseIds.has(id));
                onSelectMultiCourseIds(allSelected ? [] : activeIds);
              }}
              title="Chọn tất cả môn đang học để chạy song song tối đa tốc độ (N môn × 3×)"
            >
              {selectedMultiCourseIds.size >= 2
                ? `Bỏ chọn (${selectedMultiCourseIds.size} môn)`
                : `Chọn tất cả đang học (${activeCount})`}
            </button>
          </div>
        )}
      </div>

      <div className="pane-scroll">
        {loading && courses.length === 0 ? (
          <div className="empty-state">
            <Loader2 size={20} className="spin" />
            <div>Đang tải khóa học...</div>
          </div>
        ) : filteredCourses.length === 0 ? (
          <div className="empty-state">
            <BookOpen size={22} />
            <div style={{ fontSize: 12 }}>
              {hasToken ? "Không tìm thấy khóa học." : "Nhập LMS Token ở mục Cài Đặt để tải khóa học."}
            </div>
          </div>
        ) : (
          filteredCourses.map((course) => {
            const isActive = course.id === selectedCourseId;
            const isChecked = selectedMultiCourseIds.has(course.id);
            const pct =
              course.progressPercent !== undefined
                ? Math.max(0, Math.min(100, Math.round(course.progressPercent)))
                : null;
            return (
              <div
                key={course.id}
                className={`course-item ${isActive ? "active" : ""}`}
                onClick={() => onSelectCourse(course.id)}
              >
                <div style={{ display: "flex", alignItems: "flex-start", gap: 8 }}>
                  <input
                    type="checkbox"
                    checked={isChecked}
                    title="Tick để chạy Unlock song song nhiều khóa học"
                    onClick={(e) => e.stopPropagation()}
                    onChange={() => onToggleMultiCourse(course.id)}
                    style={{ marginTop: 3, accentColor: "var(--purple)", cursor: "pointer" }}
                  />
                  <div style={{ minWidth: 0, flex: 1 }}>
                    <div className="course-name">{course.name}</div>
                    <div className="course-meta" style={{ marginTop: 3 }}>
                      <span className="code-chip">{course.code || course.id.slice(0, 10)}</span>
                      {course.totalSessions !== undefined && (
                        <span>
                          {course.completedSessions ?? 0}/{course.totalSessions} buổi
                        </span>
                      )}
                    </div>
                    {pct !== null && (
                      <div className="progress-track" style={{ marginTop: 5 }}>
                        <div className="progress-fill" style={{ width: `${pct}%` }} />
                      </div>
                    )}
                  </div>
                </div>
              </div>
            );
          })
        )}
      </div>
    </aside>
  );
}
