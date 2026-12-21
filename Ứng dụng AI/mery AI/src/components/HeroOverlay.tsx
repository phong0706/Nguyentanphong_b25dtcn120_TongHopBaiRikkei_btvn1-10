import { useCallback, useState, type MouseEvent } from 'react';
import { ArrowDownIcon, BellIcon, PauseIcon, PlayIcon } from './Icons';

interface HeroOverlayProps {
  isPlayingAudio: boolean;
  onToggleAudio: () => void;
  onLaunchChoirShowcase: () => void;
  onReplayOpening: () => void;
  snowEnabled: boolean;
  onToggleSnow: () => void;
  reducedMotion: boolean;
}

/**
 * Quiet-Luxury Obsidian Museum Hero:
 * Seamless dark-chiaroscuro Frosted Alsace Spruce sculpture feathered into #070708 obsidian,
 * paired with asymmetric Vietnamese editorial typography and zero UI/dock collisions.
 */
export function HeroOverlay({
  isPlayingAudio,
  onToggleAudio,
  onLaunchChoirShowcase,
  onReplayOpening,
  snowEnabled,
  onToggleSnow,
  reducedMotion,
}: HeroOverlayProps) {
  const [parallax, setParallax] = useState({ x: 0, y: 0 });

  const handleMouseMove = useCallback(
    (e: MouseEvent<HTMLElement>) => {
      if (reducedMotion) return;
      const nx = e.clientX / window.innerWidth - 0.5;
      const ny = e.clientY / window.innerHeight - 0.5;
      setParallax({ x: -nx * 14, y: -ny * 10 });
    },
    [reducedMotion]
  );

  return (
    <header
      className="hero-stage"
      id="top"
      aria-label="Nocturne & Liturgy — Khởi nguyên mùa Giáng sinh"
      onMouseMove={handleMouseMove}
    >
      {/* Seamless Right-Anchored Dark Chiaroscuro Sculpture melting into obsidian ground */}
      <div className="hero-sculpture-backdrop" aria-hidden="true">
        <img
          src="/media/plate-pine-4k.jpg"
          alt=""
          className="hero-sculpture-backdrop__img"
          style={{
            transform: reducedMotion
              ? 'scale(1.02)'
              : `translate3d(${parallax.x.toFixed(1)}px, ${parallax.y.toFixed(1)}px, 0) scale(1.04)`,
          }}
        />
        <div className="hero-sculpture-backdrop__veil" />
      </div>

      <div className="hero-topbar">
        <div className="hero-masthead">
          <span className="hero-masthead__latin">Nocturne &amp; Liturgy · MMXXVI</span>
          <span className="hero-masthead__sub">
            Biên niên sử thị giác 4K · Thánh đường Chuông &amp; Đại phong cầm 3D · Hợp xướng Carol of the Bells
          </span>
        </div>

        <div className="hero-topbar__actions">
          <button
            type="button"
            className="editorial-btn editorial-btn--ghost"
            onClick={onReplayOpening}
          >
            <span>Mở màn</span>
          </button>

          <button
            type="button"
            className={`editorial-btn editorial-btn--ghost ${snowEnabled ? 'editorial-btn--snow-on' : ''}`}
            onClick={onToggleSnow}
            aria-pressed={snowEnabled}
          >
            <span>Tuyết rơi: {snowEnabled ? 'Bật' : 'Tắt'}</span>
          </button>

          <button
            type="button"
            className="editorial-btn editorial-btn--primary"
            onClick={onToggleAudio}
            aria-pressed={isPlayingAudio}
          >
            {isPlayingAudio ? <PauseIcon /> : <BellIcon />}
            <span>{isPlayingAudio ? 'Tạm dừng hợp xướng' : 'Nghe Carol of the Bells'}</span>
          </button>
        </div>
      </div>

      <div className="hero-title-block">
        <div className="hero-kicker">
          <span className="hero-kicker__dot" aria-hidden="true" />
          <span>Dạ khúc &amp; Phụng vụ · Đêm Đông chí · Bản thu Hợp xướng có lời</span>
        </div>

        <h1 className="hero-title">
          <span className="hero-title__line">Khởi nguyên</span>
          <span className="hero-title__line">
            <span className="hero-title__italic">mùa Giáng sinh</span>
          </span>
        </h1>

        <p className="hero-deck">
          Hành trình trầm mặc qua ánh nến sáp ong, đá vôi cổ và gỗ óc chó chạm khắc — từ Thánh giá
          Rôma thế kỷ IV, Cây vân sam Strasbourg 1605, Tuần lộc vùng Sápmi, đêm hội Thánh Nicholas
          xứ Hà Lan đến <strong>Thánh đường Chuông đồng &amp; Đại phong cầm 3D</strong> cộng hưởng
          trực tiếp theo bản thu hợp xướng có lời <em>Carol of the Bells</em>.
        </p>
      </div>

      <div className="hero-footer-bar">
        <div className="hero-audio-invite">
          <button
            type="button"
            className="choir-play-hero-btn"
            onClick={onLaunchChoirShowcase}
          >
            {isPlayingAudio ? <PauseIcon /> : <PlayIcon />}
            <span>
              {isPlayingAudio
                ? 'Đang vang lên Carol of the Bells · Xem Thánh đường 3D'
                : 'Bật Hợp xướng có lời & Xem Thánh đường 3D'}
            </span>
          </button>
          <span className="hero-audio-invite__hint">
            Bản thu dàn hợp xướng hát trực tiếp (tiếng Anh &amp; Ukraina 1969) kèm phụ đề song ngữ
            và 5 đại hồng chung + 36 ống phong cầm 3D chuyển động theo từng thanh âm.
          </span>
        </div>

        <a href="#dan-hop-xuong-3d" className="hero-scroll-cue">
          <span>Vào Cung thánh 3D</span>
          <ArrowDownIcon />
        </a>
      </div>
    </header>
  );
}
