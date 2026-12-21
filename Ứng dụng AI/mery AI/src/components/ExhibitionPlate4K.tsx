import { useCallback, useEffect, useState, type MouseEvent } from 'react';
import { MATERIAL_BIBLE_SWATCHES } from '../data/materialBibleSpec';
import type { ChapterData } from '../data/chapters';

interface ExhibitionPlate4KProps {
  chapter: ChapterData;
  reducedMotion: boolean;
}

/**
 * 4K Photorealistic Exhibition Monolith with Interactive 3D Perspective Depth-Tilt,
 * Dynamic Warm Candlelight Specular Sheen Glaze, and Fullscreen 4K Lightbox Zoom.
 */
export function ExhibitionPlate4K({ chapter, reducedMotion }: ExhibitionPlate4KProps) {
  const { plate } = chapter;
  const [tilt, setTilt] = useState({ rx: 0, ry: 0, gx: 50, gy: 50, hovering: false });
  const [lightboxOpen, setLightboxOpen] = useState(false);

  useEffect(() => {
    if (!lightboxOpen) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setLightboxOpen(false);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [lightboxOpen]);

  const handleMouseMove = useCallback(
    (e: MouseEvent<HTMLDivElement>) => {
      if (reducedMotion) return;
      const rect = e.currentTarget.getBoundingClientRect();
      const nx = (e.clientX - rect.left) / rect.width; // 0..1
      const ny = (e.clientY - rect.top) / rect.height; // 0..1
      setTilt({
        rx: (0.5 - ny) * 8.5,
        ry: (nx - 0.5) * 10.5,
        gx: nx * 100,
        gy: ny * 100,
        hovering: true,
      });
    },
    [reducedMotion]
  );

  const handleMouseLeave = useCallback(() => {
    setTilt({ rx: 0, ry: 0, gx: 50, gy: 50, hovering: false });
  }, []);

  return (
    <>
      <figure className="museum-plate">
        <div className="museum-plate__header">
          <span className="museum-plate__number">{plate.plateNumber}</span>
          <span className="plate-4k-badge">{plate.resolutionTag}</span>
        </div>

        <div
          className="exhibition-monolith"
          onMouseMove={handleMouseMove}
          onMouseLeave={handleMouseLeave}
          style={{
            transform: reducedMotion
              ? undefined
              : `perspective(1100px) rotateX(${tilt.rx.toFixed(2)}deg) rotateY(${tilt.ry.toFixed(2)}deg)`,
          }}
        >
          <span className="museum-plate__corner museum-plate__corner--tl" aria-hidden="true" />
          <span className="museum-plate__corner museum-plate__corner--br" aria-hidden="true" />

          <img
            src={plate.imageSrc}
            alt={plate.altVi}
            width={1600}
            height={1200}
            loading="lazy"
            decoding="async"
            className="exhibition-monolith__img"
          />

          {/* Living Warm Candlelight Specular Glaze responding to pointer angle */}
          <div
            className="exhibition-monolith__sheen"
            style={{
              opacity: tilt.hovering ? 1 : 0.35,
              background: `radial-gradient(circle at ${tilt.gx}% ${tilt.gy}%, rgba(255, 224, 148, 0.24) 0%, rgba(255, 206, 120, 0.06) 36%, transparent 68%)`,
            }}
            aria-hidden="true"
          />

          <button
            type="button"
            className="exhibition-zoom-btn"
            onClick={() => setLightboxOpen(true)}
            aria-label={`Xem ảnh 4K toàn màn hình: ${plate.titleVi}`}
          >
            Xem 4K Toàn Màn Hình
          </button>
        </div>

        <figcaption>
          <p className="museum-plate__caption">
            <strong>{plate.titleVi}.</strong> {plate.captionVi}
          </p>
          <div className="museum-plate__camera" style={{ marginTop: '0.45rem' }}>
            {plate.cameraNote}
          </div>
          <div className="material-swatches" aria-label="Bảng chất liệu mỹ thuật">
            {plate.materialKeys.map((key) => {
              const swatch = MATERIAL_BIBLE_SWATCHES[key];
              if (!swatch) return null;
              return (
                <span key={swatch.id} className="material-swatch" title={`${swatch.nameEn} · ${swatch.finish}`}>
                  <span
                    className="material-swatch__chip"
                    style={{ backgroundColor: swatch.hex }}
                    aria-hidden="true"
                  />
                  <span>{swatch.nameVi}</span>
                </span>
              );
            })}
          </div>
        </figcaption>
      </figure>

      {/* Fullscreen 4K Cinema Lightbox */}
      {lightboxOpen && (
        <div
          className="lightbox-4k"
          role="dialog"
          aria-modal="true"
          aria-label={`Bản họa 4K: ${plate.titleVi}`}
          onClick={() => setLightboxOpen(false)}
        >
          <div className="lightbox-4k__inner" onClick={(e) => e.stopPropagation()}>
            <button
              type="button"
              className="editorial-btn lightbox-4k__close"
              onClick={() => setLightboxOpen(false)}
            >
              Đóng (Esc)
            </button>
            <img src={plate.imageSrc} alt={plate.altVi} className="lightbox-4k__img" />
            <p className="lightbox-4k__caption">
              <strong>{plate.titleVi}</strong> — {plate.captionVi}
            </p>
          </div>
        </div>
      )}
    </>
  );
}
