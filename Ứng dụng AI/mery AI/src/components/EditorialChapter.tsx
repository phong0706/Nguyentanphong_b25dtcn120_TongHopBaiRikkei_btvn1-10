import { useEffect, useRef, useState, type ReactNode } from 'react';
import type { ChapterData } from '../data/chapters';
import { ExhibitionPlate4K } from './ExhibitionPlate4K';

interface EditorialChapterProps {
  chapter: ChapterData;
  reducedMotion: boolean;
  children?: ReactNode;
}

export function EditorialChapter({
  chapter,
  reducedMotion,
  children,
}: EditorialChapterProps) {
  const sectionRef = useRef<HTMLElement>(null);
  const [revealed, setRevealed] = useState(reducedMotion);

  useEffect(() => {
    if (reducedMotion) {
      setRevealed(true);
      return;
    }
    const el = sectionRef.current;
    if (!el || typeof IntersectionObserver === 'undefined') {
      setRevealed(true);
      return;
    }
    const observer = new IntersectionObserver(
      (entries) => {
        if (entries[0]?.isIntersecting) {
          setRevealed(true);
          observer.disconnect();
        }
      },
      { rootMargin: '0px 0px -8% 0px', threshold: 0.06 }
    );
    observer.observe(el);
    return () => observer.disconnect();
  }, [reducedMotion]);

  const isReversed = chapter.index % 2 === 1;

  return (
    <article
      ref={sectionRef}
      id={chapter.id}
      data-chapter-index={chapter.index}
      className={`editorial-chapter ${chapter.index % 2 === 1 ? 'editorial-chapter--alt' : ''} ${
        isReversed ? 'editorial-chapter--reversed' : ''
      }`}
      aria-labelledby={`${chapter.id}-title`}
    >
      <header className={`chapter-header reveal-block ${revealed ? 'reveal-block--visible' : ''}`}>
        <div>
          <div className="chapter-header__meta">
            <span className="chapter-numeral">Chương {chapter.roman}</span>
            <span className="chapter-epoch">{chapter.epochTag}</span>
          </div>
          <h2 id={`${chapter.id}-title`} className="chapter-title">
            {chapter.titleVi}
          </h2>
          <p className="chapter-latin">{chapter.subtitleLatin}</p>
        </div>

        <aside className="chapter-cue-badge" aria-label="Ghi chú âm nhạc của chương">
          <span className="chapter-cue-badge__title">{chapter.musicalCue.label}</span>
          <p className="chapter-cue-badge__note">{chapter.musicalCue.noteVi}</p>
        </aside>
      </header>

      <div className="chapter-body-grid">
        <div className={`chapter-prose-col reveal-block ${revealed ? 'reveal-block--visible' : ''}`}>
          <p className="chapter-lead">{chapter.leadParagraph}</p>

          {chapter.paragraphs.map((para, idx) => (
            <p key={idx} className="chapter-paragraph">
              {para}
            </p>
          ))}

          <blockquote className="editorial-quote">
            <p>“{chapter.pullQuote.text}”</p>
            <footer>— {chapter.pullQuote.attribution}</footer>
          </blockquote>

          <aside className="marginalia-strip" aria-label={`Ghi chú lưu trữ chương ${chapter.roman}`}>
            {chapter.marginalia.map((note, idx) => (
              <div key={idx} className="marginalia-item">
                <span className="marginalia-item__year">{note.year}</span>
                <h3 className="marginalia-item__title">{note.heading}</h3>
                <p className="marginalia-item__detail">{note.detail}</p>
              </div>
            ))}
          </aside>

          <div className="timeline-ledger">
            <h3 className="timeline-ledger__heading">Biên niên khảo cứu</h3>
            <ol className="timeline-list">
              {chapter.timeline.map((item, idx) => (
                <li key={idx} className="timeline-row">
                  <div className="timeline-row__date">
                    <span>{item.date}</span>
                    <span className="timeline-row__place">{item.location}</span>
                  </div>
                  <div className="timeline-row__event">{item.event}</div>
                </li>
              ))}
            </ol>
          </div>
        </div>

        {/* Sticky 4K Photorealistic 3D-Tilt Exhibition Monolith */}
        <div className="chapter-plate-col">
          <ExhibitionPlate4K chapter={chapter} reducedMotion={reducedMotion} />
        </div>
      </div>

      {children}
    </article>
  );
}
