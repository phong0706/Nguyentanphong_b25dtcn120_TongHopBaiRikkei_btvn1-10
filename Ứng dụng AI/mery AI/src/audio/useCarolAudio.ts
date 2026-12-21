import { useCallback, useEffect, useRef, useState } from 'react';
import { carolEngine, type CarolEngineSnapshot } from './carolEngine';
import type { CarolTrackId } from './carolLyrics';
import type { VoicePart } from './carolScore';

export function useCarolAudio(binCount = 24) {
  const [snapshot, setSnapshot] = useState<CarolEngineSnapshot>(() => carolEngine.getSnapshot());
  const [audioPulse, setAudioPulse] = useState(0);
  const [spectrum, setSpectrum] = useState<number[]>(() => Array(binCount).fill(0));
  const binsBufferRef = useRef<Float32Array>(new Float32Array(binCount));

  useEffect(() => {
    return carolEngine.subscribe(setSnapshot);
  }, []);

  useEffect(() => {
    if (!snapshot.isPlaying || snapshot.isMuted) {
      setAudioPulse(0);
      setSpectrum(Array(binCount).fill(0));
      return;
    }

    let rafId = 0;
    let frameSkip = 0;
    const loop = () => {
      frameSkip = (frameSkip + 1) % 2;
      if (frameSkip === 0) {
        const pulse = carolEngine.readVisualizerData(binsBufferRef.current);
        setAudioPulse(pulse);
        setSpectrum(Array.from(binsBufferRef.current));
      }
      rafId = window.requestAnimationFrame(loop);
    };
    rafId = window.requestAnimationFrame(loop);
    return () => window.cancelAnimationFrame(rafId);
  }, [snapshot.isPlaying, snapshot.isMuted, binCount]);

  const togglePlay = useCallback(() => carolEngine.togglePlay(), []);
  const play = useCallback(() => carolEngine.play(), []);
  const pause = useCallback(() => carolEngine.pause(), []);
  const selectTrack = useCallback((id: CarolTrackId) => carolEngine.selectTrack(id), []);
  const toggleMute = useCallback(() => carolEngine.toggleMute(), []);
  const setMasterVolume = useCallback((v: number) => carolEngine.setMasterVolume(v), []);
  const setReverbMix = useCallback((m: number) => carolEngine.setReverbMix(m), []);
  const toggleVoiceMute = useCallback((p: VoicePart) => carolEngine.toggleVoiceMute(p), []);
  const toggleVoiceSolo = useCallback((p: VoicePart) => carolEngine.toggleVoiceSolo(p), []);
  const resetVoiceMix = useCallback(() => carolEngine.resetVoiceMix(), []);
  const auditionBellNote = useCallback((midi: number) => carolEngine.auditionBellNote(midi), []);

  return {
    snapshot,
    audioPulse,
    spectrum,
    togglePlay,
    play,
    pause,
    selectTrack,
    toggleMute,
    setMasterVolume,
    setReverbMix,
    toggleVoiceMute,
    toggleVoiceSolo,
    resetVoiceMix,
    auditionBellNote,
  };
}
