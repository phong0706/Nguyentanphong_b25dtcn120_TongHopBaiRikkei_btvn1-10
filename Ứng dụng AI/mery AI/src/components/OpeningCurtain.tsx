import { useEffect, useState } from 'react';
import { BellIcon, SkipIcon } from './Icons';

interface OpeningCurtainProps {
  visible: boolean;
  onEnterWithMusic: () => void;
  onEnterSilent: () => void;
  reducedMotion: boolean;
}

/**
 * Luxurious Cinematic Christmas Opening Sequence (Mở màn):
 * Midnight-sapphire velvet curtain + animated golden Bethlehem Star filigree crest +
 * soft cathedral light rays + explicit entrance with Carol of the Bells (or smooth auto-reveal).
 */
export function OpeningCurtain({
  visible,
  onEnterWithMusic,
  onEnterSilent,
  reducedMotion,
}: OpeningCurtainProps) {
  const [closing, setClosing] = useState(false);
  const [progress, setProgress] = useState(0);

  useEffect(() => {
    if (!visible || reducedMotion) return;

    const durationMs = 4600;
    const start = performance.now();
    let rafId = 0;

    const tick = (now: number) => {
      const p = Math.min(1, (now - start) / durationMs);
      setProgress(p);
      if (p < 1) {
        rafId = window.requestAnimationFrame(tick);
      } else {
        setClosing(true);
        window.setTimeout(() => onEnterSilent(), 780);
      }
    };
    rafId = window.requestAnimationFrame(tick);

    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        setClosing(true);
        window.setTimeout(() => onEnterSilent(), 450);
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => {
      window.cancelAnimationFrame(rafId);
      window.removeEventListener('keydown', onKeyDown);
    };
  }, [visible, reducedMotion, onEnterSilent]);

  if (!visible) return null;

  const handleStartWithMusic = () => {
    setClosing(true);
    onEnterWithMusic();
  };

  const handleSkip = () => {
    setClosing(true);
    window.setTimeout(() => onEnterSilent(), 480);
  };

  return (
    <div
      className={`opening-curtain ${closing ? 'opening-curtain--closing' : ''}`}
      role="dialog"
      aria-modal="true"
      aria-label="Mở màn Nocturne & Liturgy — Khởi nguyên mùa Giáng sinh"
    >
      {/* Left & Right Velvet Curtain Wings that Part Smoothly on Exit */}
      <div className="opening-curtain__wing opening-curtain__wing--left" aria-hidden="true" />
      <div className="opening-curtain__wing opening-curtain__wing--right" aria-hidden="true" />
      <div className="opening-curtain__glow" aria-hidden="true" />

      <div className="opening-curtain__stage">
        {/* Animated Golden Bethlehem Star & Cathedral Rose Filigree Crest */}
        <svg
          className="opening-crest"
          viewBox="0 0 180 180"
          width="118"
          height="118"
          fill="none"
          aria-hidden="true"
        >
          <circle
            cx="90"
            cy="90"
            r="74"
            stroke="#f2be54"
            strokeWidth="0.9"
            strokeOpacity="0.45"
            className="opening-crest__stroke"
          />
          <circle
            cx="90"
            cy="90"
            r="56"
            stroke="#ffe08a"
            strokeWidth="0.7"
            strokeOpacity="0.65"
            strokeDasharray="3 5"
          />
          {/* 8-Point Bethlehem Star */}
          <path
            d="M90 12 L100 76 L168 90 L100 104 L90 168 L80 104 L12 90 L80 76 Z"
            stroke="#ffe296"
            strokeWidth="1.25"
            fill="rgba(242, 190, 84, 0.08)"
            className="opening-crest__stroke"
          />
          <path
            d="M90 36 L98 82 L144 90 L98 98 L90 144 L82 98 L36 90 L82 82 Z"
            stroke="#f2be54"
            strokeWidth="0.9"
            transform="rotate(45 90 90)"
            className="opening-crest__stroke"
          />
          <circle cx="90" cy="90" r="6" fill="#ffe599" />
        </svg>

        <p className="opening-curtain__latin">NOCTURNE &amp; LITURGY · MMXXVI</p>
        <h2 className="opening-curtain__title">
          Khởi nguyên <em>mùa Giáng sinh</em>
        </h2>
        <p className="opening-curtain__subtitle">
          Biên niên sử thị giác 4K, Cung thánh Chuông đồng &amp; Đại phong cầm 3D cùng bản thu hợp
          xướng có lời <em>Carol of the Bells</em>
        </p>

        <div className="opening-curtain__actions">
          <button
            type="button"
            className="choir-play-hero-btn"
            onClick={handleStartWithMusic}
          >
            <BellIcon />
            <span>Mở màn &amp; Nghe Hợp xướng có lời</span>
          </button>

          <button
            type="button"
            className="editorial-btn editorial-btn--ghost"
            onClick={handleSkip}
          >
            <SkipIcon />
            <span>Vào ngay · Bỏ qua</span>
          </button>
        </div>

        <div className="opening-curtain__meter" aria-hidden="true">
          <div
            className="opening-curtain__meter-fill"
            style={{ transform: `scaleX(${Math.max(0.05, progress)})` }}
          />
        </div>
      </div>
    </div>
  );
}
