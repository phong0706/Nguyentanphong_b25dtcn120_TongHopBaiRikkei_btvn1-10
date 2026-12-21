import {
  SHCHEDRYK_OSTINATO_CELL,
  VOICE_PART_META,
  VOICE_PARTS,
  type VoicePart,
} from '../audio/carolScore';
import { CAROL_TRACKS, type CarolTrackId } from '../audio/carolLyrics';
import type { CarolEngineSnapshot } from '../audio/carolEngine';
import { PauseIcon, PlayIcon } from './Icons';

interface CarolInteractiveLedgerProps {
  audio: CarolEngineSnapshot;
  onTogglePlay: () => void;
  onSelectTrack: (trackId: CarolTrackId) => void;
  onToggleVoiceMute: (part: VoicePart) => void;
  onToggleVoiceSolo: (part: VoicePart) => void;
  onResetVoiceMix: () => void;
  onAuditionBellNote: (midi: number) => void;
}

/**
 * Interactive Musicological Ledger inside Chapter V:
 * Visualizes Mykola Leontovych's 4-note Shchedryk Ostinato cell (Bb – A – Bb – G)
 * synced live to playback, real choral vocal switch (English / 1969 Ukrainian / Interactive 5-Part),
 * and direct SATB + Carillon Bells Solo/Mute mixing.
 */
export function CarolInteractiveLedger({
  audio,
  onTogglePlay,
  onSelectTrack,
  onToggleVoiceMute,
  onToggleVoiceSolo,
  onResetVoiceMix,
  onAuditionBellNote,
}: CarolInteractiveLedgerProps) {
  const isInteractiveMode = audio.trackId === 'interactive-stems';
  const anyCustomMix = VOICE_PARTS.some(
    (p) => audio.voices[p].muted || audio.voices[p].solo
  );

  const handleSolo = (part: VoicePart) => {
    onToggleVoiceSolo(part);
    if (!isInteractiveMode) onSelectTrack('interactive-stems');
  };

  const handleMute = (part: VoicePart) => {
    onToggleVoiceMute(part);
    if (!isInteractiveMode) onSelectTrack('interactive-stems');
  };

  return (
    <section
      className="carol-ledger"
      aria-label="Khảo sát cấu trúc bốn nốt Shchedryk và bộ tách bè hợp xướng"
    >
      <div className="carol-ledger__top">
        <div>
          <p className="carol-ledger__kicker">
            SHCHEDRYK · SOL THỨ (G MINOR) · NHỊP 3/4 · Ô NHỊP {String(audio.activeMeasure).padStart(2, '0')} / 32
          </p>
          <h3 className="carol-ledger__title">
            Tế bào Ostinato bốn nốt &amp; Đối âm năm bè
          </h3>
        </div>

        <div style={{ display: 'flex', gap: '0.6rem', flexWrap: 'wrap' }}>
          <button
            type="button"
            className="editorial-btn editorial-btn--primary"
            onClick={onTogglePlay}
            aria-pressed={audio.isPlaying}
          >
            {audio.isPlaying ? <PauseIcon /> : <PlayIcon />}
            <span>{audio.isPlaying ? 'Tạm dừng bản hợp xướng' : 'Khởi tấu Shchedryk'}</span>
          </button>

          {anyCustomMix && (
            <button
              type="button"
              className="editorial-btn editorial-btn--ghost"
              onClick={onResetVoiceMix}
            >
              Khôi phục 5 bè
            </button>
          )}
        </div>
      </div>

      {/* Quick Track Switch Pills inside Chapter V */}
      <div style={{ display: 'flex', gap: '0.45rem', flexWrap: 'wrap', marginTop: '1rem' }}>
        {CAROL_TRACKS.map((t) => (
          <button
            key={t.id}
            type="button"
            className={`plate-mini-btn ${audio.trackId === t.id ? 'plate-mini-btn--active' : ''}`}
            onClick={() => onSelectTrack(t.id)}
          >
            {t.titleVi}
          </button>
        ))}
      </div>

      {/* Live Bilingual Lyric Display when a vocal choir track is active */}
      {audio.activeLyric && (
        <div
          style={{
            marginTop: '1.15rem',
            padding: '0.9rem 1.15rem',
            borderLeft: '2px solid var(--accent-brass)',
            background: 'rgba(207, 167, 99, 0.06)',
          }}
          aria-live="polite"
        >
          <p
            style={{
              margin: 0,
              fontFamily: 'var(--font-display)',
              fontStyle: 'italic',
              fontSize: '1.25rem',
              color: 'var(--ink-ivory)',
              lineHeight: 1.4,
            }}
          >
            {audio.activeLyric.original}
          </p>
          <p
            style={{
              margin: '0.28rem 0 0',
              fontFamily: 'var(--font-sans)',
              fontSize: '0.82rem',
              color: 'var(--accent-brass-bright)',
              fontWeight: 300,
            }}
          >
            {audio.activeLyric.translationVi}
          </p>
        </div>
      )}

      {/* 4-Note Interactive Ostinato Motif — Click any note to ring a live synthesized cathedral bell */}
      <div className="ostinato-cells" role="group" aria-label="Bốn nốt mô-típ lặp Shchedryk, nhấp để gõ chuông thử">
        {SHCHEDRYK_OSTINATO_CELL.map((cell) => {
          const isLit = audio.isPlaying && audio.activeOstinatoIndex === cell.noteIndex;
          return (
            <button
              key={cell.noteIndex}
              type="button"
              className={`ostinato-cell ${isLit ? 'ostinato-cell--active' : ''}`}
              onClick={() => onAuditionBellNote(cell.midi)}
              aria-label={`Gõ thử nốt ${cell.name} (${cell.latin}), trường độ ${cell.duration}`}
            >
              <span className="ostinato-cell__note">{cell.name}</span>
              <span className="ostinato-cell__latin">{cell.latin}</span>
              <span className="ostinato-cell__dur">Trường độ {cell.duration}</span>
            </button>
          );
        })}
      </div>

      <p className="museum-plate__camera" style={{ margin: '0 0 0.85rem' }}>
        Nhấp vào từng nốt phía trên để gõ thử chuông đồng giáo đường, hoặc chọn Solo / Mute từng bè bên dưới để chuyển sang chế độ Tách 5 bè lắng nghe kỹ thuật đối âm của Mykola Leontovych:
      </p>

      {/* Five-Voice Interactive Mixer Matrix */}
      <div className="voice-matrix" role="group" aria-label="Điều khiển Solo và Mute 5 bè hợp xướng">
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
                <span className="voice-channel__sub" style={{ color: 'var(--accent-brass)' }}>
                  {isInteractiveMode ? 'Đang tách bè' : 'Web Audio 5 Bè'}
                </span>
              </div>
              <div className="voice-channel__controls">
                <button
                  type="button"
                  className={`voice-toggle-btn ${v.solo ? 'voice-toggle-btn--solo-on' : ''}`}
                  onClick={() => handleSolo(part)}
                  aria-pressed={v.solo}
                  aria-label={`Nghe riêng bè ${meta.labelVi} (${meta.labelEn})`}
                >
                  Solo
                </button>
                <button
                  type="button"
                  className={`voice-toggle-btn ${v.muted ? 'voice-toggle-btn--mute-on' : ''}`}
                  onClick={() => handleMute(part)}
                  aria-pressed={v.muted}
                  aria-label={`Tắt tiếng bè ${meta.labelVi} (${meta.labelEn})`}
                >
                  Mute
                </button>
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
}
