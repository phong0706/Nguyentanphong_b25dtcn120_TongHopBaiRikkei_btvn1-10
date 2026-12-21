import { lazy, Suspense, useEffect, useRef, useState } from 'react';
import {
  SHCHEDRYK_OSTINATO_CELL,
  VOICE_PART_META,
  VOICE_PARTS,
  type VoicePart,
} from '../audio/carolScore';
import { CAROL_TRACKS, type CarolTrackId } from '../audio/carolLyrics';
import type { CarolEngineSnapshot } from '../audio/carolEngine';
import type { ChoirCameraView } from '../three/ChoirCathedralCanvas';
import type { GpuTier } from '../utils/webglSupport';
import { BellIcon, PauseIcon, PlayIcon } from './Icons';

const LazyChoirCathedralCanvas = lazy(() =>
  import('../three/ChoirCathedralCanvas').then((m) => ({ default: m.ChoirCathedralCanvas }))
);

interface ChoirShowcaseSectionProps {
  audio: CarolEngineSnapshot;
  gpuTier: GpuTier;
  reducedMotion: boolean;
  onTogglePlay: () => void;
  onSelectTrack: (trackId: CarolTrackId) => void;
  onToggleVoiceMute: (part: VoicePart) => void;
  onToggleVoiceSolo: (part: VoicePart) => void;
  onResetVoiceMix: () => void;
  onAuditionBellNote: (midi: number) => void;
}

const CAMERA_LABELS: Array<{ id: ChoirCameraView; label: string }> = [
  { id: 'sanctuary', label: 'Toàn cảnh Cung thánh' },
  { id: 'bells', label: 'Ngũ đại hồng chung' },
  { id: 'organ', label: '36 Ống Đại phong cầm' },
  { id: 'altar', label: 'Bệ đá & Chân nến đồng' },
];

function formatTime(sec: number): string {
  const safe = Math.max(0, Math.floor(sec));
  const m = Math.floor(safe / 60);
  const s = safe % 60;
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

export function ChoirShowcaseSection({
  audio,
  gpuTier,
  reducedMotion,
  onTogglePlay,
  onSelectTrack,
  onToggleVoiceMute,
  onToggleVoiceSolo,
  onResetVoiceMix,
  onAuditionBellNote,
}: ChoirShowcaseSectionProps) {
  const sectionRef = useRef<HTMLElement>(null);
  const [cameraView, setCameraView] = useState<ChoirCameraView>('sanctuary');
  const [inView, setInView] = useState(true);

  useEffect(() => {
    const el = sectionRef.current;
    if (!el || typeof IntersectionObserver === 'undefined') return;
    const obs = new IntersectionObserver(
      (entries) => {
        setInView(Boolean(entries[0]?.isIntersecting));
      },
      { rootMargin: '180px 0px 180px 0px', threshold: 0.01 }
    );
    obs.observe(el);
    return () => obs.disconnect();
  }, []);

  const anyCustomMix = VOICE_PARTS.some(
    (p) => audio.voices[p].muted || audio.voices[p].solo
  );
  const isActivelyPerforming = audio.isPlaying && !audio.isMuted;
  const activeTrackMeta = CAROL_TRACKS.find((t) => t.id === audio.trackId) ?? CAROL_TRACKS[0];
  const isInteractiveMode = audio.trackId === 'interactive-stems';

  const handleVoiceSolo = (part: VoicePart) => {
    onToggleVoiceSolo(part);
    if (!isInteractiveMode) {
      onSelectTrack('interactive-stems');
    }
  };

  const handleVoiceMute = (part: VoicePart) => {
    onToggleVoiceMute(part);
    if (!isInteractiveMode) {
      onSelectTrack('interactive-stems');
    }
  };

  return (
    <section
      ref={sectionRef}
      id="dan-hop-xuong-3d"
      className="choir-showcase"
      aria-labelledby="choir-showcase-title"
    >
      <div className="choir-showcase__inner">
        <header className="choir-showcase__header">
          <div>
            <p className="choir-showcase__kicker">
              KIẾN TRÚC THANH ÂM 3D · BẢN THU HỢP XƯỚNG CÓ LỜI &amp; PHỤ ĐỀ SONG NGỮ
            </p>
            <h2 id="choir-showcase-title" className="choir-showcase__title">
              Thánh đường Chuông đồng &amp; Đại phong cầm 3D
            </h2>
            <p className="choir-showcase__subtitle">
              Kiến trúc cung thánh điêu khắc gồm <strong>5 đại hồng chung đúc đồng cổ</strong>,{' '}
              <strong>36 ống Đại phong cầm đồng thau phản hồi phổ âm FFT</strong>, đôi chân nến
              năm nhánh và vòm nhà thờ Albi 4K. Mọi quả chuông, ống đàn và vòng sóng âm{' '}
              <strong>đứng im tuyệt đối khi tắt nhạc và chỉ ngân rung khi bản hợp xướng cất lời</strong>.
            </p>
          </div>

          <div className="choir-showcase__cta-group">
            <button
              type="button"
              className={`choir-play-hero-btn ${isActivelyPerforming ? 'choir-play-hero-btn--playing' : ''}`}
              onClick={onTogglePlay}
              aria-pressed={audio.isPlaying}
              disabled={audio.isLoadingTrack}
            >
              {audio.isPlaying ? <PauseIcon /> : <PlayIcon />}
              <span>
                {audio.isLoadingTrack
                  ? 'Đang tải bản thu hợp xướng…'
                  : audio.isPlaying
                    ? 'Tạm dừng Hợp xướng'
                    : 'Bật Hợp xướng có lời · Kích hoạt 3D'}
              </span>
            </button>
          </div>
        </header>

        {/* 4-Track Selector Grid: Real English Choir, Real 1969 Ukrainian Choir, USAF Band, Interactive 5-Part Synth */}
        <div
          className="track-selector-grid"
          role="radiogroup"
          aria-label="Chọn bản thu Carol of the Bells / Shchedryk"
        >
          {CAROL_TRACKS.map((track) => {
            const active = audio.trackId === track.id;
            return (
              <button
                key={track.id}
                type="button"
                role="radio"
                aria-checked={active}
                className={`track-option-btn ${active ? 'track-option-btn--active' : ''}`}
                onClick={() => onSelectTrack(track.id)}
              >
                <span className="track-option-btn__badge">{track.badge}</span>
                <span className="track-option-btn__title">{track.titleVi}</span>
                <span className="track-option-btn__sub">{track.subtitleVi}</span>
              </button>
            );
          })}
        </div>

        <div className="choir-stage-frame">
          <div className="choir-stage-hud-top">
            <span
              className={`choir-live-pill ${isActivelyPerforming ? 'choir-live-pill--live' : ''}`}
              role="status"
            >
              <span className="choir-live-pill__dot" aria-hidden="true" />
              {audio.isLoadingTrack
                ? `Đang giải mã bản thu ${activeTrackMeta.titleVi}…`
                : isActivelyPerforming
                  ? `${activeTrackMeta.titleVi} · ${
                      isInteractiveMode
                        ? `Ô nhịp ${String(audio.activeMeasure).padStart(2, '0')}/32`
                        : `${formatTime(audio.currentTimeSec)} / ${formatTime(audio.durationSec)}`
                    } · Kéo chuột xoay góc nhìn`
                  : 'Cung thánh đang tĩnh lặng · Bật nhạc để 5 chuông đồng & 36 ống đàn cộng hưởng'}
            </span>

            <div className="choir-cam-pills" role="group" aria-label="Chọn góc quay cung thánh 3D">
              {CAMERA_LABELS.map((cam) => (
                <button
                  key={cam.id}
                  type="button"
                  className={`plate-mini-btn ${cameraView === cam.id ? 'plate-mini-btn--active' : ''}`}
                  onClick={() => setCameraView(cam.id)}
                  aria-pressed={cameraView === cam.id}
                >
                  {cam.label}
                </button>
              ))}
            </div>
          </div>

          <div className="choir-stage-viewport">
            <Suspense
              fallback={
                <div className="specimen-fallback-note" role="status">
                  Đang thắp sáng Cung thánh Chuông đồng &amp; Đại phong cầm 3D…
                </div>
              }
            >
              <LazyChoirCathedralCanvas
                cameraView={cameraView}
                gpuTier={gpuTier}
                reducedMotion={reducedMotion}
                isVisible={inView}
              />
            </Suspense>

            {/* Live Synchronized Bilingual Lyrics Overlay when Real Vocal Choir is Playing */}
            {isActivelyPerforming && audio.activeLyric && (
              <div className="choir-lyrics-overlay" aria-live="polite">
                <p className="choir-lyrics-overlay__orig">{audio.activeLyric.original}</p>
                <p className="choir-lyrics-overlay__vi">{audio.activeLyric.translationVi}</p>
              </div>
            )}

            {!isActivelyPerforming && (
              <div className="choir-paused-ribbon">
                <button
                  type="button"
                  className="choir-play-hero-btn"
                  onClick={onTogglePlay}
                  disabled={audio.isLoadingTrack}
                >
                  <BellIcon />
                  <span>
                    {audio.isLoadingTrack
                      ? 'Đang tải bản thu hợp xướng…'
                      : 'Bật nhạc Carol of the Bells (có lời) để kích hoạt 3D'}
                  </span>
                </button>
              </div>
            )}
          </div>
        </div>

        <div className="choir-controls-bar">
          <div className="choir-controls-row">
            <div>
              <span className="museum-plate__number">
                BỘ TÁCH 5 BÈ ĐỐI ÂM (SOLO / MUTE) &amp; MÔ-TÍP CHUÔNG 4 NỐT SHCHEDRYK
              </span>
              <p className="museum-plate__camera" style={{ margin: '0.28rem 0 0' }}>
                {isInteractiveMode
                  ? 'Đang ở chế độ Tách 5 bè Web Audio: bật Solo hoặc Mute từng bè để khảo sát đối âm của Leontovych.'
                  : 'Đang phát bản thu nguyên khối. Nhấp Solo/Mute bất kỳ bè nào bên dưới để chuyển ngay sang chế độ Tách 5 bè, hoặc gõ thử 4 nốt chuông đồng.'}
              </p>
            </div>
            {anyCustomMix && (
              <button
                type="button"
                className="editorial-btn editorial-btn--ghost"
                onClick={onResetVoiceMix}
              >
                Bật lại đủ 5 bè
              </button>
            )}
          </div>

          <div className="voice-matrix" style={{ marginTop: '0.9rem' }}>
            {VOICE_PARTS.map((part) => {
              const meta = VOICE_PART_META[part];
              const v = audio.voices[part];
              return (
                <div
                  key={part}
                  className={`voice-channel ${v.muted ? 'voice-channel--muted' : ''} ${
                    v.solo ? 'voice-channel--solo' : ''
                  }`}
                >
                  <div>
                    <span className="voice-channel__name">{meta.labelVi}</span>
                    <span className="voice-channel__sub">
                      {meta.labelEn} · {meta.rangeLabel}
                    </span>
                  </div>
                  <div className="voice-channel__controls">
                    <button
                      type="button"
                      className={`voice-toggle-btn ${v.solo ? 'voice-toggle-btn--solo-on' : ''}`}
                      onClick={() => handleVoiceSolo(part)}
                      aria-pressed={v.solo}
                    >
                      Solo
                    </button>
                    <button
                      type="button"
                      className={`voice-toggle-btn ${v.muted ? 'voice-toggle-btn--mute-on' : ''}`}
                      onClick={() => handleVoiceMute(part)}
                      aria-pressed={v.muted}
                    >
                      Mute
                    </button>
                  </div>
                </div>
              );
            })}
          </div>

          <div className="ostinato-cells" style={{ marginBottom: 0 }}>
            {SHCHEDRYK_OSTINATO_CELL.map((cell) => {
              const isLit = isActivelyPerforming && audio.activeOstinatoIndex === cell.noteIndex;
              return (
                <button
                  key={cell.noteIndex}
                  type="button"
                  className={`ostinato-cell ${isLit ? 'ostinato-cell--active' : ''}`}
                  onClick={() => onAuditionBellNote(cell.midi)}
                  aria-label={`Gõ thử nốt chuông ${cell.name}`}
                >
                  <span className="ostinato-cell__note">{cell.name}</span>
                  <span className="ostinato-cell__latin">
                    {cell.latin} · {cell.duration}
                  </span>
                </button>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
}
