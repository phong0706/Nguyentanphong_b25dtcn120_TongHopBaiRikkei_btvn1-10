import { useState } from 'react';
import { CHAPTERS } from '../data/chapters';
import { VOICE_PART_META, VOICE_PARTS, type VoicePart } from '../audio/carolScore';
import { CAROL_TRACKS, type CarolTrackId } from '../audio/carolLyrics';
import type { CarolEngineSnapshot } from '../audio/carolEngine';
import { PauseIcon, PlayIcon, SlidersIcon, VolumeOffIcon, VolumeOnIcon } from './Icons';

interface ChoralAudioDockProps {
  audio: CarolEngineSnapshot;
  spectrum: number[];
  activeChapter: number;
  onTogglePlay: () => void;
  onSelectTrack: (trackId: CarolTrackId) => void;
  onToggleMute: () => void;
  onSetVolume: (v: number) => void;
  onSetReverb: (r: number) => void;
  onToggleVoiceMute: (part: VoicePart) => void;
  onToggleVoiceSolo: (part: VoicePart) => void;
  onResetVoiceMix: () => void;
}

const CHAPTER_CHIME_COLORS = [
  '#cfa763', // Ch I: Champagne Brass
  '#7ba68a', // Ch II: Frosted Spruce
  '#9ebee0', // Ch III: Arctic Slate
  '#c97b5c', // Ch IV: Warm Candlelight
  '#e9c987', // Ch V: Cathedral Bronze
];

function formatTime(sec: number): string {
  const safe = Math.max(0, Math.floor(sec));
  const m = Math.floor(safe / 60);
  const s = safe % 60;
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

export function ChoralAudioDock({
  audio,
  spectrum,
  activeChapter,
  onTogglePlay,
  onSelectTrack,
  onToggleMute,
  onSetVolume,
  onSetReverb,
  onToggleVoiceMute,
  onToggleVoiceSolo,
  onResetVoiceMix,
}: ChoralAudioDockProps) {
  const [drawerOpen, setDrawerOpen] = useState(false);

  const chapter = CHAPTERS[Math.min(Math.max(activeChapter, 0), CHAPTERS.length - 1)];
  const chimeColor = CHAPTER_CHIME_COLORS[chapter.index] ?? '#cfa763';
  const activeTrack = CAROL_TRACKS.find((t) => t.id === audio.trackId) ?? CAROL_TRACKS[0];
  const isInteractiveMode = audio.trackId === 'interactive-stems';
  const anyCustomMix = VOICE_PARTS.some((p) => audio.voices[p].muted || audio.voices[p].solo);

  const handleSolo = (part: VoicePart) => {
    onToggleVoiceSolo(part);
    if (!isInteractiveMode) onSelectTrack('interactive-stems');
  };

  const handleMute = (part: VoicePart) => {
    onToggleVoiceMute(part);
    if (!isInteractiveMode) onSelectTrack('interactive-stems');
  };

  return (
    <aside
      className="audio-dock"
      aria-label="Bộ điều khiển âm thanh hợp xướng Carol of the Bells"
    >
      {drawerOpen && (
        <div className="audio-dock__drawer" id="choral-mixer-drawer">
          <div
            style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              gap: '0.85rem',
              flexWrap: 'wrap',
              marginBottom: '0.85rem',
            }}
          >
            <div>
              <span className="museum-plate__number" style={{ display: 'block' }}>
                CHỌN BẢN THU &amp; BỘ TRỘN 5 BÈ · {chapter.musicalCue.label}
              </span>
              <span className="museum-plate__camera">{activeTrack.subtitleVi}</span>
            </div>

            <div style={{ display: 'flex', gap: '0.4rem', flexWrap: 'wrap' }}>
              {CAROL_TRACKS.map((t) => (
                <button
                  key={t.id}
                  type="button"
                  className={`plate-mini-btn ${audio.trackId === t.id ? 'plate-mini-btn--active' : ''}`}
                  onClick={() => onSelectTrack(t.id)}
                >
                  {t.badge}
                </button>
              ))}
              {anyCustomMix && (
                <button type="button" className="plate-mini-btn" onClick={onResetVoiceMix}>
                  Đủ 5 bè
                </button>
              )}
            </div>
          </div>

          {/* Mobile-accessible Volume & Cathedral Reverb sliders inside drawer */}
          <div className="audio-dock__drawer-sliders">
            <label className="audio-slider-group">
              <span>Âm lượng</span>
              <input
                type="range"
                min={0}
                max={1}
                step={0.01}
                value={audio.isMuted ? 0 : audio.masterVolume}
                onChange={(e) => onSetVolume(parseFloat(e.target.value))}
                className="audio-slider"
                aria-label="Âm lượng tổng (di động)"
              />
            </label>
            <label className="audio-slider-group">
              <span>Hồi âm</span>
              <input
                type="range"
                min={0}
                max={1}
                step={0.01}
                value={audio.reverbMix}
                onChange={(e) => onSetReverb(parseFloat(e.target.value))}
                className="audio-slider"
                aria-label="Độ vang giáo đường (di động)"
              />
            </label>
          </div>

          <div className="voice-matrix" style={{ marginTop: 0 }}>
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
                      {meta.labelEn} · {isInteractiveMode ? '5 Bè Synth' : 'Tách khi chọn'}
                    </span>
                  </div>
                  <div className="voice-channel__controls">
                    <button
                      type="button"
                      className={`voice-toggle-btn ${v.solo ? 'voice-toggle-btn--solo-on' : ''}`}
                      onClick={() => handleSolo(part)}
                      aria-pressed={v.solo}
                      aria-label={`Solo bè ${meta.labelEn}`}
                    >
                      Solo
                    </button>
                    <button
                      type="button"
                      className={`voice-toggle-btn ${v.muted ? 'voice-toggle-btn--mute-on' : ''}`}
                      onClick={() => handleMute(part)}
                      aria-pressed={v.muted}
                      aria-label={`Tắt tiếng bè ${meta.labelEn}`}
                    >
                      Mute
                    </button>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}

      <div className="audio-dock__bar">
        <div className="audio-dock__transport">
          <button
            type="button"
            className="audio-play-btn"
            onClick={onTogglePlay}
            aria-label={audio.isPlaying ? 'Tạm dừng Carol of the Bells' : 'Phát Carol of the Bells'}
            aria-pressed={audio.isPlaying}
            disabled={audio.isLoadingTrack}
          >
            {audio.isPlaying ? <PauseIcon /> : <PlayIcon />}
          </button>

          <div className="audio-dock__title">
            <span className="audio-dock__piece">
              {activeTrack.titleVi}
            </span>
            <span className="audio-dock__status">
              {audio.isLoadingTrack
                ? 'Đang tải bản thu hợp xướng…'
                : audio.isPlaying
                  ? audio.activeLyric
                    ? `${formatTime(audio.currentTimeSec)} / ${formatTime(audio.durationSec)} · “${audio.activeLyric.original.slice(0, 48)}${audio.activeLyric.original.length > 48 ? '…' : ''}”`
                    : isInteractiveMode
                      ? `Chương ${chapter.roman} · Ô nhịp ${String(audio.activeMeasure).padStart(2, '0')}/32 · Tách 5 bè Web Audio`
                      : `${formatTime(audio.currentTimeSec)} / ${formatTime(audio.durationSec)} · ${activeTrack.badge}`
                  : `Sẵn sàng phát (${activeTrack.badge}) · Chương ${chapter.roman}: ${chapter.titleVi}`}
            </span>
          </div>
        </div>

        <div
          className="chime-visualizer"
          aria-hidden="true"
          title={`Sóng âm hợp xướng — đồng bộ sắc độ Chương ${chapter.roman}`}
        >
          {spectrum.map((val, idx) => {
            const idleHeight = 3 + ((idx * 7) % 5);
            const h = audio.isPlaying && !audio.isMuted ? Math.max(3, Math.round(val * 24)) : idleHeight;
            return (
              <span
                key={idx}
                className="chime-visualizer__bar"
                style={{
                  height: `${h}px`,
                  backgroundColor: chimeColor,
                  opacity: audio.isPlaying && !audio.isMuted ? 0.55 + val * 0.45 : 0.24,
                }}
              />
            );
          })}
        </div>

        <div className="audio-dock__sliders">
          <button
            type="button"
            className="plate-mini-btn"
            onClick={onToggleMute}
            aria-label={audio.isMuted ? 'Bật lại âm thanh' : 'Tắt tiếng toàn bộ'}
            aria-pressed={audio.isMuted}
            title={audio.isMuted ? 'Bật tiếng' : 'Tắt tiếng'}
          >
            {audio.isMuted ? <VolumeOffIcon /> : <VolumeOnIcon />}
          </button>

          <label className="audio-slider-group">
            <span>Âm lượng</span>
            <input
              type="range"
              min={0}
              max={1}
              step={0.01}
              value={audio.isMuted ? 0 : audio.masterVolume}
              onChange={(e) => onSetVolume(parseFloat(e.target.value))}
              className="audio-slider"
              aria-label="Âm lượng tổng"
            />
          </label>

          <label className="audio-slider-group">
            <span>Hồi âm</span>
            <input
              type="range"
              min={0}
              max={1}
              step={0.01}
              value={audio.reverbMix}
              onChange={(e) => onSetReverb(parseFloat(e.target.value))}
              className="audio-slider"
              aria-label="Độ vang giáo đường (Reverb Mix)"
            />
          </label>

          <button
            type="button"
            className={`plate-mini-btn ${drawerOpen ? 'plate-mini-btn--active' : ''}`}
            onClick={() => setDrawerOpen((open) => !open)}
            aria-expanded={drawerOpen}
            aria-controls="choral-mixer-drawer"
          >
            <SlidersIcon />
            <span>Bản thu &amp; 5 Bè{anyCustomMix ? ' · Lọc' : ''}</span>
          </button>
        </div>

        {audio.error && (
          <p className="audio-dock__error" role="alert">
            {audio.error}
          </p>
        )}
      </div>
    </aside>
  );
}
