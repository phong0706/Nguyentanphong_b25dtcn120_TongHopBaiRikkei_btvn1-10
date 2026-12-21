import { CHAPTERS } from '../data/chapters';

interface ChapterRailProps {
  activeChapter: number;
  scrollProgress: number;
  visible: boolean;
}

export function ChapterRail({ activeChapter, scrollProgress, visible }: ChapterRailProps) {
  return (
    <nav
      className={`chapter-rail ${visible ? 'chapter-rail--visible' : ''}`}
      aria-label="Mục lục các chương biên niên sử"
    >
      <div className="chapter-rail__track">
        {CHAPTERS.map((chapter) => {
          const isActive = activeChapter === chapter.index;
          return (
            <a
              key={chapter.id}
              href={`#${chapter.id}`}
              className={`chapter-rail__link ${isActive ? 'chapter-rail__link--active' : ''}`}
              aria-current={isActive ? 'location' : undefined}
              title={`Chương ${chapter.roman}: ${chapter.titleVi}`}
            >
              <span className="chapter-rail__roman">{chapter.roman}</span>
              <span className="chapter-rail__label">{chapter.titleVi}</span>
            </a>
          );
        })}
      </div>
      <div className="chapter-rail__progress" aria-hidden="true">
        <div
          className="chapter-rail__progress-fill"
          style={{ transform: `scaleX(${Math.max(0.02, Math.min(1, scrollProgress))})` }}
        />
      </div>
    </nav>
  );
}
