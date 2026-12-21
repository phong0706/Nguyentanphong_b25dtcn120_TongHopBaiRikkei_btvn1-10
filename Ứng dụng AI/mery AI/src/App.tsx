import { useCallback, useEffect, useMemo, useState } from 'react';
import { CHAPTERS } from './data/chapters';
import { OpeningCurtain } from './components/OpeningCurtain';
import { HeroOverlay } from './components/HeroOverlay';
import { ChoirShowcaseSection } from './components/ChoirShowcaseSection';
import { ChapterRail } from './components/ChapterRail';
import { EditorialChapter } from './components/EditorialChapter';
import { CarolInteractiveLedger } from './components/CarolInteractiveLedger';
import { ChoralAudioDock } from './components/ChoralAudioDock';
import { ColophonFooter } from './components/ColophonFooter';
import { SnowfallOverlay } from './components/SnowfallOverlay';
import { useCarolAudio } from './audio/useCarolAudio';
import { detectWebGLCapability, usePrefersReducedMotion } from './utils/webglSupport';

export function App() {
  const reducedMotion = usePrefersReducedMotion();
  const gpuInfo = useMemo(() => detectWebGLCapability(), []);

  const [openingVisible, setOpeningVisible] = useState(!reducedMotion);
  const [openingKey, setOpeningKey] = useState(0);
  const [snowEnabled, setSnowEnabled] = useState(true);
  const [scrollProgress, setScrollProgress] = useState(0);
  const [activeChapter, setActiveChapter] = useState(0);
  const [railVisible, setRailVisible] = useState(false);

  const {
    snapshot: audio,
    spectrum,
    togglePlay,
    play,
    selectTrack,
    toggleMute,
    setMasterVolume,
    setReverbMix,
    toggleVoiceMute,
    toggleVoiceSolo,
    resetVoiceMix,
    auditionBellNote,
  } = useCarolAudio(24);

  const handleEnterWithMusic = useCallback(() => {
    void play();
    window.setTimeout(() => setOpeningVisible(false), 680);
  }, [play]);

  const handleEnterSilent = useCallback(() => {
    setOpeningVisible(false);
  }, []);

  const handleReplayOpening = useCallback(() => {
    setOpeningKey((k) => k + 1);
    setOpeningVisible(true);
  }, []);

  const handleLaunchChoirShowcase = useCallback(() => {
    if (!audio.isPlaying) {
      void play();
    }
    const target = document.getElementById('dan-hop-xuong-3d');
    if (target) {
      target.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth' });
    }
  }, [audio.isPlaying, play, reducedMotion]);

  // Passive scroll listener (zero scroll blocking)
  useEffect(() => {
    let rafId = 0;
    const updateScroll = () => {
      rafId = 0;
      const y = window.scrollY;
      const vh = window.innerHeight;
      const maxScroll = Math.max(1, document.documentElement.scrollHeight - vh);
      setScrollProgress(Math.min(1, Math.max(0, y / maxScroll)));
      setRailVisible(y > vh * 0.65);
    };

    const onScroll = () => {
      if (!rafId) {
        rafId = window.requestAnimationFrame(updateScroll);
      }
    };

    updateScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });
    return () => {
      if (rafId) window.cancelAnimationFrame(rafId);
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onScroll);
    };
  }, []);

  // IntersectionObserver for active chapter tracking
  useEffect(() => {
    if (typeof IntersectionObserver === 'undefined') return;
    const nodes = Array.from(document.querySelectorAll<HTMLElement>('article[data-chapter-index]'));
    if (!nodes.length) return;

    const ratios = new Map<number, number>();
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          const idx = Number(entry.target.getAttribute('data-chapter-index'));
          if (!Number.isNaN(idx)) {
            ratios.set(idx, entry.intersectionRatio);
          }
        }
        let bestIdx = 0;
        let bestRatio = -1;
        ratios.forEach((ratio, idx) => {
          if (ratio > bestRatio) {
            bestRatio = ratio;
            bestIdx = idx;
          }
        });
        if (bestRatio > 0.04) {
          setActiveChapter(bestIdx);
        }
      },
      { threshold: [0, 0.1, 0.25, 0.5, 0.75] }
    );

    nodes.forEach((n) => observer.observe(n));
    return () => observer.disconnect();
  }, []);

  return (
    <div className="app-root">
      <a href="#main-content" className="skip-link">
        Chuyển tới nội dung chính
      </a>

      {/* Quiet-Luxury Velvet Opening Curtain Sequence (Mở màn) */}
      <OpeningCurtain
        key={openingKey}
        visible={openingVisible}
        onEnterWithMusic={handleEnterWithMusic}
        onEnterSilent={handleEnterSilent}
        reducedMotion={reducedMotion}
      />

      {/* Pre-Baked 60fps Delicate Snowfall Overlay */}
      <SnowfallOverlay enabled={snowEnabled} reducedMotion={reducedMotion} />

      {/* Minimal Sticky Chapter Rail */}
      <ChapterRail
        activeChapter={activeChapter}
        scrollProgress={scrollProgress}
        visible={railVisible}
      />

      <div className="editorial-shell">
        <HeroOverlay
          isPlayingAudio={audio.isPlaying}
          onToggleAudio={togglePlay}
          onLaunchChoirShowcase={handleLaunchChoirShowcase}
          onReplayOpening={handleReplayOpening}
          snowEnabled={snowEnabled}
          onToggleSnow={() => setSnowEnabled((s) => !s)}
          reducedMotion={reducedMotion}
        />

        {/* CENTERPIECE ARCHITECTURAL 3D CATHEDRAL CARILLON BELLS & 36-PIPE ORGAN SANCTUARY */}
        <ChoirShowcaseSection
          audio={audio}
          gpuTier={gpuInfo.tier}
          reducedMotion={reducedMotion}
          onTogglePlay={togglePlay}
          onSelectTrack={selectTrack}
          onToggleVoiceMute={toggleVoiceMute}
          onToggleVoiceSolo={toggleVoiceSolo}
          onResetVoiceMix={resetVoiceMix}
          onAuditionBellNote={auditionBellNote}
        />

        <main id="main-content" className="content-wrapper">
          {CHAPTERS.map((chapter) => (
            <EditorialChapter
              key={chapter.id}
              chapter={chapter}
              reducedMotion={reducedMotion}
            >
              {chapter.index === 4 && (
                <CarolInteractiveLedger
                  audio={audio}
                  onTogglePlay={togglePlay}
                  onSelectTrack={selectTrack}
                  onToggleVoiceMute={toggleVoiceMute}
                  onToggleVoiceSolo={toggleVoiceSolo}
                  onResetVoiceMix={resetVoiceMix}
                  onAuditionBellNote={auditionBellNote}
                />
              )}
            </EditorialChapter>
          ))}

          <ColophonFooter
            gpuTier={gpuInfo.tier}
            gpuRenderer={gpuInfo.renderer}
            activeTrackId={audio.trackId}
          />
        </main>
      </div>

      {/* Persistent Minimal Choral Audio Controller */}
      <ChoralAudioDock
        audio={audio}
        spectrum={spectrum}
        activeChapter={activeChapter}
        onTogglePlay={togglePlay}
        onSelectTrack={selectTrack}
        onToggleMute={toggleMute}
        onSetVolume={setMasterVolume}
        onSetReverb={setReverbMix}
        onToggleVoiceMute={toggleVoiceMute}
        onToggleVoiceSolo={toggleVoiceSolo}
        onResetVoiceMix={resetVoiceMix}
      />
    </div>
  );
}

export default App;
