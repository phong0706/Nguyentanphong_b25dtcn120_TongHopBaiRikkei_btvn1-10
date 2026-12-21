import {
  buildCarolScore,
  midiToFreq,
  STEP_DURATION_SEC,
  STEPS_PER_MEASURE,
  TOTAL_STEPS,
  VOICE_PARTS,
  type ScoreNote,
  type VoicePart,
} from './carolScore';
import {
  CAROL_TRACKS,
  getActiveLyric,
  type CarolTrackId,
  type LyricCue,
} from './carolLyrics';

export interface VoiceMixState {
  muted: boolean;
  solo: boolean;
}

export interface CarolEngineSnapshot {
  trackId: CarolTrackId;
  isPlaying: boolean;
  isLoadingTrack: boolean;
  isMuted: boolean;
  masterVolume: number;
  reverbMix: number;
  currentTimeSec: number;
  durationSec: number;
  activeMeasure: number;
  activeOstinatoIndex: number;
  activeLyric: LyricCue | null;
  voices: Record<VoicePart, VoiceMixState>;
  error: string | null;
}

/**
 * High-frequency 60fps mutable telemetry read directly inside R3F useFrame (ZERO React re-renders)
 * to drive our 3D Cast-Bronze Cathedral Bells, 36 Golden Organ Pipes, and Acoustic Ripple Rings
 * STRICTLY synced to real live choral audio playback!
 */
export interface LiveChoirTelemetry {
  isPlaying: boolean;
  isMuted: boolean;
  beatPhase: number;
  masterEnergy: number;
  bandEnergies: [number, number, number, number, number]; // Bass, Tenor, Alto, Soprano, Carillon
  bellStrikePulse: number;
  fftBins: Float32Array; // 36 bins directly driving 36 golden cathedral organ pipes!
}

export const liveChoirTelemetry: LiveChoirTelemetry = {
  isPlaying: false,
  isMuted: false,
  beatPhase: 0,
  masterEnergy: 0,
  bandEnergies: [0, 0, 0, 0, 0],
  bellStrikePulse: 0,
  fftBins: new Float32Array(36),
};

type Listener = (snapshot: CarolEngineSnapshot) => void;

interface FormantTriple {
  f1: number;
  f2: number;
  f3: number;
  q1: number;
  q2: number;
  q3: number;
}

const VOWEL_FORMANTS: Record<'ah' | 'oo' | 'eh', Record<'upper' | 'lower', FormantTriple>> = {
  ah: {
    upper: { f1: 760, f2: 1240, f3: 2850, q1: 4.5, q2: 5.5, q3: 6.5 },
    lower: { f1: 650, f2: 1080, f3: 2550, q1: 4.2, q2: 5.0, q3: 6.0 },
  },
  oo: {
    upper: { f1: 370, f2: 920, f3: 2680, q1: 5.0, q2: 6.0, q3: 7.0 },
    lower: { f1: 310, f2: 780, f3: 2350, q1: 4.8, q2: 5.5, q3: 6.5 },
  },
  eh: {
    upper: { f1: 560, f2: 1920, f3: 2780, q1: 4.5, q2: 5.5, q3: 6.5 },
    lower: { f1: 490, f2: 1680, f3: 2480, q1: 4.2, q2: 5.2, q3: 6.0 },
  },
};

function createCathedralImpulseResponse(ctx: AudioContext, durationSec = 2.6): AudioBuffer {
  const sampleRate = ctx.sampleRate;
  const length = Math.floor(sampleRate * durationSec);
  const buffer = ctx.createBuffer(2, length, sampleRate);

  let seed = 19161225;
  const rand = () => {
    seed = (seed * 16807) % 2147483647;
    return ((seed - 1) / 2147483646) * 2 - 1;
  };

  for (let ch = 0; ch < 2; ch++) {
    const data = buffer.getChannelData(ch);
    let lpState = 0;
    const earlyTapMs = [14, 29, 46, 68, 94, 125];
    for (let tIdx = 0; tIdx < earlyTapMs.length; tIdx++) {
      const tapSample = Math.floor(((earlyTapMs[tIdx] + ch * 5.2) / 1000) * sampleRate);
      if (tapSample < length) {
        data[tapSample] += (0.44 / (tIdx + 1)) * (tIdx % 2 === 0 ? 1 : -1);
      }
    }
    for (let i = 0; i < length; i++) {
      const norm = i / length;
      const decay = Math.pow(1 - norm, 2.75) * Math.exp(-norm * 1.45);
      const white = rand();
      const alpha = 0.24 * (1 - norm * 0.62);
      lpState += alpha * (white - lpState);
      data[i] += lpState * decay * 0.4;
    }
  }
  return buffer;
}

/**
 * Multi-Mode Real Recorded Choral + Interactive 5-Part Web Audio Engine:
 * - Default: Real live recorded human choir singing Carol of the Bells WITH LYRICS (English)
 * - Track 2: Real 1969 Ukrainian A Cappella Choir singing original Shchedryk WITH LYRICS
 * - Track 3: Studio Hi-Fi USAF Symphonic Band recording
 * - Track 4: Interactive 5-voice Solo/Mute SATB + Carillon Bells Web Audio synthesizer
 * All routed through true stereo Cathedral Convolution Reverb + DynamicsCompressor + live FFT Analyser.
 */
export class CarolAudioEngine {
  private ctx: AudioContext | null = null;
  private masterGain: GainNode | null = null;
  private dryBus: GainNode | null = null;
  private wetBus: GainNode | null = null;
  private convolver: ConvolverNode | null = null;
  private compressor: DynamicsCompressorNode | null = null;
  private analyser: AnalyserNode | null = null;
  private voiceGains: Partial<Record<VoicePart, GainNode>> = {};
  private freqBuf: Uint8Array<ArrayBuffer> = new Uint8Array(new ArrayBuffer(128));

  // Real Recorded AudioBuffer playback state
  private trackBuffers = new Map<CarolTrackId, AudioBuffer>();
  private activeTrackSource: AudioBufferSourceNode | null = null;
  private trackStartAudioTime = 0;
  private trackOffsetSec = 0;
  private progressTimer: number | null = null;

  // Interactive 5-voice Synth Sequencer state
  private score: Record<VoicePart, ScoreNote[]>;
  private notesByStep: Map<number, Array<{ part: VoicePart; note: ScoreNote }>> = new Map();
  private schedulerTimer: number | null = null;
  private nextStepTime = 0;
  private currentStep = 0;
  private prevHighEnergy = 0;

  private listeners = new Set<Listener>();
  private state: CarolEngineSnapshot = {
    trackId: 'english-choir',
    isPlaying: false,
    isLoadingTrack: false,
    isMuted: false,
    masterVolume: 0.85,
    reverbMix: 0.28, // Subtle natural boost on real recordings
    currentTimeSec: 0,
    durationSec: 88,
    activeMeasure: 1,
    activeOstinatoIndex: -1,
    activeLyric: getActiveLyric('english-choir', 0),
    voices: {
      soprano: { muted: false, solo: false },
      alto: { muted: false, solo: false },
      tenor: { muted: false, solo: false },
      bass: { muted: false, solo: false },
      bells: { muted: false, solo: false },
    },
    error: null,
  };

  constructor() {
    this.score = buildCarolScore();
    for (const part of VOICE_PARTS) {
      for (const note of this.score[part]) {
        const list = this.notesByStep.get(note.step) ?? [];
        list.push({ part, note });
        this.notesByStep.set(note.step, list);
      }
    }
  }

  public subscribe(listener: Listener): () => void {
    this.listeners.add(listener);
    listener(this.getSnapshot());
    return () => {
      this.listeners.delete(listener);
    };
  }

  public getSnapshot(): CarolEngineSnapshot {
    return {
      ...this.state,
      voices: {
        soprano: { ...this.state.voices.soprano },
        alto: { ...this.state.voices.alto },
        tenor: { ...this.state.voices.tenor },
        bass: { ...this.state.voices.bass },
        bells: { ...this.state.voices.bells },
      },
    };
  }

  private emit() {
    const snap = this.getSnapshot();
    this.listeners.forEach((fn) => fn(snap));
  }

  private async ensureAudioContext(): Promise<AudioContext> {
    if (!this.ctx) {
      const AudioCtx =
        window.AudioContext ||
        (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
      if (!AudioCtx) throw new Error('Trình duyệt không hỗ trợ Web Audio API.');

      const ctx = new AudioCtx();
      this.ctx = ctx;

      const compressor = ctx.createDynamicsCompressor();
      compressor.threshold.setValueAtTime(-12, ctx.currentTime);
      compressor.knee.setValueAtTime(14, ctx.currentTime);
      compressor.ratio.setValueAtTime(5, ctx.currentTime);
      compressor.attack.setValueAtTime(0.004, ctx.currentTime);
      compressor.release.setValueAtTime(0.18, ctx.currentTime);

      const masterGain = ctx.createGain();
      masterGain.gain.setValueAtTime(
        this.state.isMuted ? 0 : this.state.masterVolume,
        ctx.currentTime
      );

      const analyser = ctx.createAnalyser();
      analyser.fftSize = 256;
      analyser.smoothingTimeConstant = 0.78;
      this.freqBuf = new Uint8Array(new ArrayBuffer(analyser.frequencyBinCount));

      const dryBus = ctx.createGain();
      const wetBus = ctx.createGain();
      const convolver = ctx.createConvolver();
      convolver.buffer = createCathedralImpulseResponse(ctx, 2.6);

      dryBus.gain.setValueAtTime(1 - this.state.reverbMix * 0.35, ctx.currentTime);
      wetBus.gain.setValueAtTime(this.state.reverbMix * 0.75, ctx.currentTime);

      dryBus.connect(compressor);
      convolver.connect(wetBus);
      wetBus.connect(compressor);
      compressor.connect(masterGain);
      masterGain.connect(analyser);
      analyser.connect(ctx.destination);

      this.compressor = compressor;
      this.masterGain = masterGain;
      this.analyser = analyser;
      this.dryBus = dryBus;
      this.wetBus = wetBus;
      this.convolver = convolver;

      for (const part of VOICE_PARTS) {
        const g = ctx.createGain();
        g.gain.setValueAtTime(this.computeVoiceTargetGain(part), ctx.currentTime);
        g.connect(dryBus);
        g.connect(convolver);
        this.voiceGains[part] = g;
      }
    }

    if (this.ctx.state === 'suspended') {
      await this.ctx.resume();
    }
    return this.ctx;
  }

  private async loadTrackBuffer(ctx: AudioContext, trackId: CarolTrackId): Promise<AudioBuffer | null> {
    const meta = CAROL_TRACKS.find((t) => t.id === trackId);
    if (!meta?.url) return null;
    const cached = this.trackBuffers.get(trackId);
    if (cached) return cached;

    this.state.isLoadingTrack = true;
    this.emit();
    try {
      const res = await fetch(meta.url);
      if (!res.ok) throw new Error(`Không tải được tệp âm thanh (${res.status})`);
      const arr = await res.arrayBuffer();
      const decoded = await ctx.decodeAudioData(arr);
      this.trackBuffers.set(trackId, decoded);
      return decoded;
    } finally {
      this.state.isLoadingTrack = false;
      this.emit();
    }
  }

  public async selectTrack(trackId: CarolTrackId): Promise<void> {
    if (this.state.trackId === trackId) return;
    const wasPlaying = this.state.isPlaying;
    this.stopInternal(true);
    this.state.trackId = trackId;
    this.trackOffsetSec = 0;
    this.state.currentTimeSec = 0;
    this.state.activeMeasure = 1;
    this.state.activeOstinatoIndex = -1;
    this.state.activeLyric = getActiveLyric(trackId, 0);
    this.emit();
    if (wasPlaying) {
      await this.play();
    }
  }

  public async togglePlay(): Promise<void> {
    if (this.state.isPlaying) {
      this.pause();
    } else {
      await this.play();
    }
  }

  public async play(): Promise<void> {
    try {
      this.state.error = null;
      const ctx = await this.ensureAudioContext();
      if (this.state.isPlaying) return;

      if (this.state.trackId === 'interactive-stems') {
        this.state.isPlaying = true;
        this.applyAllVoiceGains();
        this.nextStepTime = ctx.currentTime + 0.05;
        this.schedulerTimer = window.setInterval(() => this.scheduleAhead(), 28);
        this.emit();
        return;
      }

      const buffer = await this.loadTrackBuffer(ctx, this.state.trackId);
      if (!buffer) {
        // Fallback to synth mode seamlessly if recording unavailable
        this.state.trackId = 'interactive-stems';
        await this.play();
        return;
      }

      this.state.durationSec = buffer.duration;
      const offset = this.trackOffsetSec % buffer.duration;
      const src = ctx.createBufferSource();
      src.buffer = buffer;
      src.loop = true;
      if (this.dryBus && this.convolver) {
        src.connect(this.dryBus);
        src.connect(this.convolver);
      }
      const startAt = ctx.currentTime + 0.04;
      src.start(startAt, offset);
      this.activeTrackSource = src;
      this.trackStartAudioTime = startAt - offset;
      this.state.isPlaying = true;

      // Update playback time & synced lyrics smoothly (5x/sec -> tiny React cost!)
      this.progressTimer = window.setInterval(() => {
        if (!this.ctx || !this.state.isPlaying) return;
        const t = Math.max(0, (this.ctx.currentTime - this.trackStartAudioTime) % buffer.duration);
        this.trackOffsetSec = t;
        this.state.currentTimeSec = t;
        // Estimate 3/4 carol beat & ostinato visual pulse from time
        const stepApprox = Math.floor(t / STEP_DURATION_SEC);
        this.state.activeMeasure = (Math.floor(stepApprox / STEPS_PER_MEASURE) % 32) + 1;
        const stepInBar = stepApprox % 6;
        this.state.activeOstinatoIndex =
          stepInBar < 2 ? 0 : stepInBar === 2 ? 1 : stepInBar === 3 ? 2 : 3;
        this.state.activeLyric = getActiveLyric(this.state.trackId, t);
        this.emit();
      }, 160);

      this.emit();
    } catch (err) {
      this.state.isPlaying = false;
      this.state.error =
        err instanceof Error ? err.message : 'Không thể phát âm thanh hợp xướng.';
      this.emit();
    }
  }

  public pause(): void {
    if (!this.state.isPlaying) return;
    if (this.ctx && this.state.trackId !== 'interactive-stems' && this.state.durationSec > 0) {
      this.trackOffsetSec =
        Math.max(0, (this.ctx.currentTime - this.trackStartAudioTime) % this.state.durationSec);
    }
    this.stopInternal(false);
    this.emit();
  }

  private stopInternal(resetPosition: boolean): void {
    this.state.isPlaying = false;

    if (this.schedulerTimer !== null) {
      window.clearInterval(this.schedulerTimer);
      this.schedulerTimer = null;
    }
    if (this.progressTimer !== null) {
      window.clearInterval(this.progressTimer);
      this.progressTimer = null;
    }
    if (this.activeTrackSource) {
      try {
        this.activeTrackSource.stop();
        this.activeTrackSource.disconnect();
      } catch {
        // ignore
      }
      this.activeTrackSource = null;
    }
    if (resetPosition) {
      this.trackOffsetSec = 0;
      this.currentStep = 0;
    }
    this.state.activeOstinatoIndex = -1;
  }

  /**
   * 60fps real-time FFT telemetry directly driving our 5 Cast-Bronze Cathedral Bells
   * and 36 Golden Organ Pipes strictly while playing!
   */
  public updateLiveTelemetry(): LiveChoirTelemetry {
    liveChoirTelemetry.isPlaying = this.state.isPlaying;
    liveChoirTelemetry.isMuted = this.state.isMuted;

    if (!this.analyser || !this.state.isPlaying || this.state.isMuted) {
      liveChoirTelemetry.masterEnergy *= 0.85;
      liveChoirTelemetry.bellStrikePulse *= 0.82;
      for (let i = 0; i < 5; i++) liveChoirTelemetry.bandEnergies[i] *= 0.85;
      for (let i = 0; i < liveChoirTelemetry.fftBins.length; i++) {
        liveChoirTelemetry.fftBins[i] *= 0.84;
      }
      return liveChoirTelemetry;
    }

    this.analyser.getByteFrequencyData(this.freqBuf);

    // Map 36 organ pipes across audible choral spectrum (bins 1..72)
    let sumAll = 0;
    for (let i = 0; i < 36; i++) {
      const idx = 1 + i * 2;
      const val = ((this.freqBuf[idx] + this.freqBuf[idx + 1]) * 0.5) / 255;
      liveChoirTelemetry.fftBins[i] += (val - liveChoirTelemetry.fftBins[i]) * 0.35;
      sumAll += val;
    }
    liveChoirTelemetry.masterEnergy = Math.min(1, (sumAll / 36) * 1.9);

    // 5 Musical Register Bands (Bass, Tenor, Alto, Soprano, Carillon Overtones)
    const bandAvg = (from: number, to: number) => {
      let acc = 0;
      for (let i = from; i <= to; i++) acc += this.freqBuf[i];
      return Math.min(1, acc / ((to - from + 1) * 255) * 1.65);
    };
    const b0 = bandAvg(1, 5);
    const b1 = bandAvg(6, 13);
    const b2 = bandAvg(14, 24);
    const b3 = bandAvg(25, 42);
    const b4 = bandAvg(43, 72);
    const bands = [b0, b1, b2, b3, b4];
    for (let i = 0; i < 5; i++) {
      liveChoirTelemetry.bandEnergies[i] += (bands[i] - liveChoirTelemetry.bandEnergies[i]) * 0.32;
    }

    // Crisp bell strike transient detector on upper choral/bell energy
    const deltaHigh = Math.max(0, b3 + b4 - this.prevHighEnergy);
    this.prevHighEnergy = (b3 + b4) * 0.72 + this.prevHighEnergy * 0.28;
    liveChoirTelemetry.bellStrikePulse = Math.max(
      liveChoirTelemetry.bellStrikePulse * 0.88,
      Math.min(1, deltaHigh * 2.8)
    );

    if (this.ctx) {
      const measureDur = STEPS_PER_MEASURE * STEP_DURATION_SEC;
      liveChoirTelemetry.beatPhase = ((this.ctx.currentTime % measureDur) / measureDur) * 3;
    }
    return liveChoirTelemetry;
  }

  public readVisualizerData(outBins: Float32Array): number {
    const tel = this.updateLiveTelemetry();
    const len = outBins.length;
    for (let i = 0; i < len; i++) {
      const srcIdx = Math.min(35, Math.floor((i / len) * 36));
      outBins[i] = tel.fftBins[srcIdx];
    }
    return tel.masterEnergy;
  }

  public setMasterVolume(volume: number): void {
    const v = Math.max(0, Math.min(1, volume));
    this.state.masterVolume = v;
    if (v > 0 && this.state.isMuted) this.state.isMuted = false;
    if (this.ctx && this.masterGain) {
      this.masterGain.gain.setTargetAtTime(this.state.isMuted ? 0 : v, this.ctx.currentTime, 0.025);
    }
    this.emit();
  }

  public toggleMute(): void {
    this.state.isMuted = !this.state.isMuted;
    if (this.ctx && this.masterGain) {
      this.masterGain.gain.setTargetAtTime(
        this.state.isMuted ? 0 : this.state.masterVolume,
        this.ctx.currentTime,
        0.025
      );
    }
    this.emit();
  }

  public setReverbMix(mix: number): void {
    const m = Math.max(0, Math.min(1, mix));
    this.state.reverbMix = m;
    if (this.ctx && this.dryBus && this.wetBus) {
      this.dryBus.gain.setTargetAtTime(1 - m * 0.35, this.ctx.currentTime, 0.03);
      this.wetBus.gain.setTargetAtTime(m * 0.8, this.ctx.currentTime, 0.03);
    }
    this.emit();
  }

  public toggleVoiceMute(part: VoicePart): void {
    const voice = this.state.voices[part];
    voice.muted = !voice.muted;
    if (voice.muted) voice.solo = false;
    this.applyAllVoiceGains();
    this.emit();
  }

  public toggleVoiceSolo(part: VoicePart): void {
    const voice = this.state.voices[part];
    voice.solo = !voice.solo;
    if (voice.solo) voice.muted = false;
    this.applyAllVoiceGains();
    this.emit();
  }

  public resetVoiceMix(): void {
    for (const part of VOICE_PARTS) {
      this.state.voices[part].muted = false;
      this.state.voices[part].solo = false;
    }
    this.applyAllVoiceGains();
    this.emit();
  }

  public async auditionBellNote(midi: number): Promise<void> {
    try {
      const ctx = await this.ensureAudioContext();
      const bus = this.voiceGains.bells;
      if (bus) {
        this.triggerCarillonBell(ctx, bus, midi, ctx.currentTime + 0.01, 1.9, 0.78);
        liveChoirTelemetry.bellStrikePulse = 1;
      }
    } catch {
      // ignore
    }
  }

  private computeVoiceTargetGain(part: VoicePart): number {
    const anySolo = VOICE_PARTS.some((p) => this.state.voices[p].solo);
    const v = this.state.voices[part];
    if (v.muted) return 0;
    if (anySolo && !v.solo) return 0;
    const nominalMix: Record<VoicePart, number> = {
      soprano: 0.44,
      alto: 0.38,
      tenor: 0.4,
      bass: 0.46,
      bells: 0.52,
    };
    return nominalMix[part];
  }

  private applyAllVoiceGains(): void {
    if (!this.ctx) return;
    const now = this.ctx.currentTime;
    for (const part of VOICE_PARTS) {
      const g = this.voiceGains[part];
      if (g) g.gain.setTargetAtTime(this.computeVoiceTargetGain(part), now, 0.03);
    }
  }

  private scheduleAhead(): void {
    if (!this.ctx || !this.state.isPlaying || this.state.trackId !== 'interactive-stems') return;
    while (this.nextStepTime < this.ctx.currentTime + 0.14) {
      this.scheduleStep(this.currentStep, this.nextStepTime);
      this.nextStepTime += STEP_DURATION_SEC;
      this.currentStep = (this.currentStep + 1) % TOTAL_STEPS;
    }
  }

  private scheduleStep(step: number, time: number): void {
    if (!this.ctx) return;
    const entries = this.notesByStep.get(step);
    let ostinatoCell = -1;

    if (entries) {
      for (const { part, note } of entries) {
        if (note.ostinatoIndex !== undefined && ostinatoCell === -1) {
          ostinatoCell = note.ostinatoIndex;
        }
        const bus = this.voiceGains[part];
        if (!bus) continue;
        const durSec = note.durationSteps * STEP_DURATION_SEC;
        if (part === 'bells') {
          this.triggerCarillonBell(this.ctx, bus, note.midi, time, durSec, note.velocity);
        } else {
          this.triggerChoralVoice(this.ctx, bus, part, note.midi, time, durSec, note.velocity, note.vowel ?? 'ah');
        }
      }
    }

    const delayMs = Math.max(0, (time - this.ctx.currentTime) * 1000);
    const measure = Math.floor(step / 6) + 1;
    window.setTimeout(() => {
      if (!this.state.isPlaying || this.state.trackId !== 'interactive-stems') return;
      this.state.activeMeasure = measure;
      if (ostinatoCell !== -1) this.state.activeOstinatoIndex = ostinatoCell;
      this.emit();
    }, delayMs);
  }

  private triggerChoralVoice(
    ctx: AudioContext,
    destination: GainNode,
    part: Exclude<VoicePart, 'bells'>,
    midi: number,
    startTime: number,
    durationSec: number,
    velocity: number,
    vowel: 'ah' | 'oo' | 'eh'
  ): void {
    const freq = midiToFreq(midi);
    const register = part === 'soprano' || part === 'alto' ? 'upper' : 'lower';
    const formants = VOWEL_FORMANTS[vowel][register];

    const noteGain = ctx.createGain();
    const peakGain = velocity * (part === 'bass' ? 0.34 : 0.26);
    const attack = Math.min(0.08, durationSec * 0.3);
    const release = Math.min(0.22, Math.max(0.09, durationSec * 0.35));
    const endTime = startTime + durationSec + release;

    noteGain.gain.setValueAtTime(0.0001, startTime);
    noteGain.gain.linearRampToValueAtTime(peakGain, startTime + attack);
    noteGain.gain.setValueAtTime(peakGain * 0.88, startTime + durationSec);
    noteGain.gain.exponentialRampToValueAtTime(0.0001, endTime);

    const oscA = ctx.createOscillator();
    const oscB = ctx.createOscillator();
    oscA.type = 'sawtooth';
    oscB.type = part === 'bass' ? 'triangle' : 'sawtooth';
    oscA.frequency.setValueAtTime(freq, startTime);
    oscB.frequency.setValueAtTime(freq, startTime);
    oscA.detune.setValueAtTime(-5.5, startTime);
    oscB.detune.setValueAtTime(6.2, startTime);

    const glottalLP = ctx.createBiquadFilter();
    glottalLP.type = 'lowpass';
    glottalLP.frequency.setValueAtTime(register === 'upper' ? 3800 : 2500, startTime);

    oscA.connect(glottalLP);
    oscB.connect(glottalLP);

    const fConfigs = [
      { f: formants.f1, q: formants.q1, gain: 0.72 },
      { f: formants.f2, q: formants.q2, gain: 0.44 },
      { f: formants.f3, q: formants.q3, gain: 0.18 },
    ];
    const cleanup: AudioNode[] = [oscA, oscB, glottalLP, noteGain];
    for (const fc of fConfigs) {
      const bp = ctx.createBiquadFilter();
      bp.type = 'bandpass';
      bp.frequency.setValueAtTime(fc.f, startTime);
      bp.Q.setValueAtTime(fc.q, startTime);
      const fg = ctx.createGain();
      fg.gain.setValueAtTime(fc.gain, startTime);
      glottalLP.connect(bp);
      bp.connect(fg);
      fg.connect(noteGain);
      cleanup.push(bp, fg);
    }

    noteGain.connect(destination);
    oscA.start(startTime);
    oscB.start(startTime);
    oscA.stop(endTime + 0.02);
    oscB.stop(endTime + 0.02);
    oscA.onended = () => {
      cleanup.forEach((n) => {
        try { n.disconnect(); } catch { /* ignore */ }
      });
    };
  }

  private triggerCarillonBell(
    ctx: AudioContext,
    destination: GainNode,
    midi: number,
    startTime: number,
    durationSec: number,
    velocity: number
  ): void {
    const baseFreq = midiToFreq(midi);
    const ringSec = Math.max(1.35, Math.min(3.2, durationSec * 2.1));
    const partials = [
      { ratio: 0.5, amp: 0.24, decay: ringSec * 1.15 },
      { ratio: 1.0, amp: 0.64, decay: ringSec * 0.95 },
      { ratio: 1.198, amp: 0.28, decay: ringSec * 0.72 },
      { ratio: 1.502, amp: 0.16, decay: ringSec * 0.55 },
      { ratio: 2.003, amp: 0.34, decay: ringSec * 0.45 },
    ];
    const bellMaster = ctx.createGain();
    bellMaster.gain.setValueAtTime(velocity * 0.28, startTime);
    bellMaster.connect(destination);

    let lastOsc: OscillatorNode | null = null;
    const cleanup: AudioNode[] = [bellMaster];
    for (const p of partials) {
      const freq = baseFreq * p.ratio;
      if (freq > 11000) continue;
      const osc = ctx.createOscillator();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(freq, startTime);
      const g = ctx.createGain();
      g.gain.setValueAtTime(0.0001, startTime);
      g.gain.linearRampToValueAtTime(p.amp, startTime + 0.0045);
      g.gain.exponentialRampToValueAtTime(0.0001, startTime + p.decay);
      osc.connect(g);
      g.connect(bellMaster);
      osc.start(startTime);
      osc.stop(startTime + p.decay + 0.03);
      cleanup.push(osc, g);
      lastOsc = osc;
    }
    if (lastOsc) {
      lastOsc.onended = () => {
        cleanup.forEach((n) => {
          try { n.disconnect(); } catch { /* ignore */ }
        });
      };
    }
  }

  public dispose(): void {
    this.stopInternal(true);
    try {
      this.convolver?.disconnect();
      this.compressor?.disconnect();
      this.dryBus?.disconnect();
      this.wetBus?.disconnect();
      this.masterGain?.disconnect();
      this.analyser?.disconnect();
      for (const part of VOICE_PARTS) this.voiceGains[part]?.disconnect();
    } catch {
      // ignore
    }
    if (this.ctx) {
      void this.ctx.close();
      this.ctx = null;
    }
    this.listeners.clear();
  }
}

export const carolEngine = new CarolAudioEngine();
