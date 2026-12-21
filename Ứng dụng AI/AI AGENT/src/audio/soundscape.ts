import type { CultureId } from '../data/types';

const NOTE_FREQ: Record<string, number> = {
  G2: 98.0,
  A2: 110.0,
  B2: 123.47,
  C3: 130.81,
  D3: 146.83,
  E3: 164.81,
  'F#3': 185.0,
  G3: 196.0,
  'G#3': 207.65,
  A3: 220.0,
  Bb3: 233.08,
  B3: 246.94,
  C4: 261.63,
  'C#4': 277.18,
  D4: 293.66,
  E4: 329.63,
  F4: 349.23,
  'F#4': 369.99,
  G4: 392.0,
  'G#4': 415.3,
  A4: 440.0,
  Bb4: 466.16,
  B4: 493.88,
  C5: 523.25,
  'C#5': 554.37,
  D5: 587.33,
  E5: 659.25,
  F5: 698.46,
  'F#5': 739.99,
  G5: 783.99,
  'G#5': 830.61,
  A5: 880.0,
  Bb5: 932.33,
  B5: 987.77,
  C6: 1046.5,
  'C#6': 1108.73,
  D6: 1174.66,
  E6: 1318.51,
};

function createHallImpulse(ctx: AudioContext, duration = 2.7, decay = 2.4): AudioBuffer {
  const sampleRate = ctx.sampleRate;
  const length = Math.floor(sampleRate * duration);
  const buffer = ctx.createBuffer(2, length, sampleRate);
  for (let ch = 0; ch < 2; ch++) {
    const data = buffer.getChannelData(ch);
    let lp = 0;
    for (let i = 0; i < length; i++) {
      const env = Math.pow(1 - i / length, decay);
      const white = Math.random() * 2 - 1;
      // Gentle warm low-pass smoothing on reverb tail (wooden parlor warmth)
      lp = lp * 0.72 + white * 0.28;
      data[i] = lp * env * 0.42;
    }
  }
  return buffer;
}

const AMBIENT_CHORDS: string[][] = [
  ['D3', 'A3', 'F#4', 'E5'],
  ['B2', 'F#3', 'D4', 'A4'],
  ['G2', 'D3', 'B3', 'F#4'],
  ['A2', 'E3', 'C#4', 'G4'],
];

const CELESTA_MOTIF = [
  'A5', 'F#5', 'D5', 'E5', 'A5', 'B5', 'A5', 'F#5',
  'D6', 'C#6', 'B5', 'A5', 'F#5', 'E5', 'D5', 'A5',
];

const ERA_CHIMES: Array<[string, string]> = [
  ['D5', 'A5'],
  ['E5', 'B5'],
  ['F#5', 'C#6'],
  ['A5', 'D6'],
];

interface CulturalMotifSpec {
  notes: string[];
  stepSec: number;
  timbre: 'pluck' | 'brass' | 'celesta' | 'bell' | 'harpsichord' | 'harp' | 'koto' | 'guitar';
}

const CULTURAL_MOTIFS: Record<CultureId, CulturalMotifSpec> = {
  vietnam: {
    notes: ['D5', 'E5', 'G5', 'A5', 'B5', 'A5', 'G5', 'D5'],
    stepSec: 0.26,
    timbre: 'pluck',
  },
  germany: {
    notes: ['C4', 'E4', 'G4', 'C5', 'B4', 'G4', 'E4', 'C4'],
    stepSec: 0.34,
    timbre: 'brass',
  },
  france: {
    notes: ['G5', 'B5', 'D6', 'F#5', 'A5', 'D6', 'B5', 'G5'],
    stepSec: 0.28,
    timbre: 'celesta',
  },
  uk: {
    notes: ['C6', 'B5', 'A5', 'G5', 'F5', 'E5', 'D5', 'C5'],
    stepSec: 0.24,
    timbre: 'bell',
  },
  italy: {
    notes: ['A4', 'C#5', 'E5', 'A5', 'F#5', 'E5', 'C#5', 'A4'],
    stepSec: 0.21,
    timbre: 'harpsichord',
  },
  norway: {
    notes: ['D4', 'A4', 'D5', 'E5', 'F5', 'A5', 'E5', 'D5'],
    stepSec: 0.32,
    timbre: 'harp',
  },
  japan: {
    notes: ['D5', 'E5', 'F5', 'A5', 'Bb5', 'A5', 'F5', 'D5'],
    stepSec: 0.29,
    timbre: 'koto',
  },
  philippines: {
    notes: ['E5', 'G#5', 'B5', 'C#6', 'B5', 'G#5', 'F#5', 'E5'],
    stepSec: 0.23,
    timbre: 'pluck',
  },
  mexico: {
    notes: ['E4', 'G4', 'B4', 'E5', 'D5', 'B4', 'G4', 'E4'],
    stepSec: 0.24,
    timbre: 'guitar',
  },
  australia: {
    notes: ['C5', 'D5', 'G5', 'A5', 'E6', 'D6', 'G5', 'C5'],
    stepSec: 0.27,
    timbre: 'harp',
  },
};

export class WinterSoundscape {
  private ctx: AudioContext | null = null;
  private masterGain: GainNode | null = null;
  private dryBus: GainNode | null = null;
  private wetBus: GainNode | null = null;
  private convolver: ConvolverNode | null = null;

  private ambientPlaying = false;
  private volume = 0.55;
  private disposed = false;

  private padTimer: number | null = null;
  private celestaTimer: number | null = null;
  private chordIndex = 0;
  private noteIndex = 0;

  private ensureContext(): AudioContext | null {
    if (this.disposed) return null;
    if (!this.ctx) {
      const AudioCtx =
        window.AudioContext ||
        (window as unknown as { webkitAudioContext: typeof AudioContext })
          .webkitAudioContext;
      if (!AudioCtx) return null;
      this.ctx = new AudioCtx();

      this.masterGain = this.ctx.createGain();
      this.masterGain.gain.value = this.volume * 0.72;
      this.masterGain.connect(this.ctx.destination);

      this.dryBus = this.ctx.createGain();
      this.dryBus.gain.value = 0.68;
      this.dryBus.connect(this.masterGain);

      this.convolver = this.ctx.createConvolver();
      this.convolver.buffer = createHallImpulse(this.ctx, 2.8, 2.35);

      this.wetBus = this.ctx.createGain();
      this.wetBus.gain.value = 0.48;
      this.convolver.connect(this.wetBus);
      this.wetBus.connect(this.masterGain);
    }

    if (this.ctx.state === 'suspended') {
      void this.ctx.resume();
    }
    return this.ctx;
  }

  private routeNode(node: AudioNode) {
    if (this.dryBus) node.connect(this.dryBus);
    if (this.convolver) node.connect(this.convolver);
  }

  public isPlaying(): boolean {
    return this.ambientPlaying;
  }

  public setVolume(nextVol: number) {
    this.volume = Math.max(0, Math.min(1, nextVol));
    if (this.ctx && this.masterGain) {
      this.masterGain.gain.setTargetAtTime(
        this.volume * 0.72,
        this.ctx.currentTime,
        0.08
      );
    }
  }

  public toggleAmbient(): boolean {
    if (this.ambientPlaying) {
      this.stopAmbient();
      return false;
    } else {
      this.startAmbient();
      return true;
    }
  }

  public startAmbient() {
    const ctx = this.ensureContext();
    if (!ctx || this.ambientPlaying) return;
    this.ambientPlaying = true;

    // Kick off warm chord pad immediately & schedule chord progressions every 7.2s
    this.triggerPadChord();
    this.padTimer = window.setInterval(() => {
      if (this.ambientPlaying) this.triggerPadChord();
    }, 7200);

    // Schedule delicate Celesta / music-box arpeggio with organic spacing
    const scheduleNextNote = () => {
      if (!this.ambientPlaying || this.disposed) return;
      const note = CELESTA_MOTIF[this.noteIndex % CELESTA_MOTIF.length];
      this.noteIndex++;
      this.playCelestaNote(NOTE_FREQ[note] ?? 587.33, 0.14, 2.5);
      const pauseMs =
        this.noteIndex % 4 === 0 ? 1850 + Math.random() * 450 : 980 + Math.random() * 340;
      this.celestaTimer = window.setTimeout(scheduleNextNote, pauseMs);
    };
    this.celestaTimer = window.setTimeout(scheduleNextNote, 550);
  }

  public stopAmbient() {
    this.ambientPlaying = false;
    if (this.padTimer !== null) {
      clearInterval(this.padTimer);
      this.padTimer = null;
    }
    if (this.celestaTimer !== null) {
      clearTimeout(this.celestaTimer);
      this.celestaTimer = null;
    }
  }

  private triggerPadChord() {
    const ctx = this.ctx;
    if (!ctx) return;
    const now = ctx.currentTime;
    const chord = AMBIENT_CHORDS[this.chordIndex % AMBIENT_CHORDS.length];
    this.chordIndex++;

    const filter = ctx.createBiquadFilter();
    filter.type = 'lowpass';
    filter.frequency.setValueAtTime(340, now);
    filter.frequency.linearRampToValueAtTime(560, now + 3.6);
    filter.frequency.linearRampToValueAtTime(320, now + 7.6);
    filter.Q.value = 0.8;

    const env = ctx.createGain();
    env.gain.setValueAtTime(0.0001, now);
    env.gain.linearRampToValueAtTime(0.095, now + 2.4);
    env.gain.setValueAtTime(0.088, now + 5.0);
    env.gain.exponentialRampToValueAtTime(0.0001, now + 8.4);

    filter.connect(env);
    this.routeNode(env);

    chord.forEach((n, idx) => {
      const freq = NOTE_FREQ[n] ?? 220;
      const osc = ctx.createOscillator();
      osc.type = idx === 0 ? 'sine' : 'triangle';
      osc.frequency.setValueAtTime(freq, now);
      osc.detune.setValueAtTime((idx - 1.5) * 4.5, now);
      osc.connect(filter);
      osc.start(now);
      osc.stop(now + 8.5);
    });
  }

  private playCelestaNote(freq: number, gainPeak = 0.16, duration = 2.4, startOffset = 0) {
    const ctx = this.ctx;
    if (!ctx) return;
    const t = ctx.currentTime + startOffset;

    // Fundamental pure celesta tone
    const fund = ctx.createOscillator();
    fund.type = 'sine';
    fund.frequency.setValueAtTime(freq, t);

    // Metallic music-box / celesta overtone (2.756x inharmonic tine partial)
    const tine = ctx.createOscillator();
    tine.type = 'sine';
    tine.frequency.setValueAtTime(freq * 2.756, t);

    // Subtle octave warmth
    const oct = ctx.createOscillator();
    oct.type = 'triangle';
    oct.frequency.setValueAtTime(freq * 2.0, t);

    const fundGain = ctx.createGain();
    fundGain.gain.setValueAtTime(0.0001, t);
    fundGain.gain.linearRampToValueAtTime(gainPeak, t + 0.012);
    fundGain.gain.exponentialRampToValueAtTime(0.0001, t + duration);

    const tineGain = ctx.createGain();
    tineGain.gain.setValueAtTime(0.0001, t);
    tineGain.gain.linearRampToValueAtTime(gainPeak * 0.24, t + 0.006);
    tineGain.gain.exponentialRampToValueAtTime(0.0001, t + duration * 0.24);

    const octGain = ctx.createGain();
    octGain.gain.setValueAtTime(0.0001, t);
    octGain.gain.linearRampToValueAtTime(gainPeak * 0.14, t + 0.015);
    octGain.gain.exponentialRampToValueAtTime(0.0001, t + duration * 0.52);

    fund.connect(fundGain);
    tine.connect(tineGain);
    oct.connect(octGain);

    this.routeNode(fundGain);
    this.routeNode(tineGain);
    this.routeNode(octGain);

    fund.start(t);
    tine.start(t);
    oct.start(t);
    fund.stop(t + duration + 0.05);
    tine.stop(t + duration * 0.3 + 0.05);
    oct.stop(t + duration * 0.6 + 0.05);
  }

  public playEraChime(eraIndex: number) {
    if (!this.ambientPlaying) return;
    const ctx = this.ensureContext();
    if (!ctx) return;
    const pair = ERA_CHIMES[eraIndex % ERA_CHIMES.length];
    this.playCelestaNote(NOTE_FREQ[pair[0]] ?? 587.33, 0.16, 2.2, 0);
    this.playCelestaNote(NOTE_FREQ[pair[1]] ?? 880.0, 0.14, 2.8, 0.17);
  }

  public playBrassTap() {
    if (!this.ambientPlaying) return;
    const ctx = this.ensureContext();
    if (!ctx) return;
    const t = ctx.currentTime;
    const osc = ctx.createOscillator();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(1174.66, t);
    osc.frequency.exponentialRampToValueAtTime(880, t + 0.12);
    const g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, t);
    g.gain.linearRampToValueAtTime(0.11, t + 0.006);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 0.42);
    osc.connect(g);
    this.routeNode(g);
    osc.start(t);
    osc.stop(t + 0.46);
  }

  /**
   * Plays a bespoke synthesized musical phrase styled to the selected culture's
   * scale and instrumental timbre inside the World Traditions Atlas.
   */
  public playCultureMotif(cultureId: CultureId): number {
    const ctx = this.ensureContext();
    if (!ctx) return 0;
    const spec = CULTURAL_MOTIFS[cultureId];
    if (!spec) return 0;

    spec.notes.forEach((noteName, i) => {
      const freq = NOTE_FREQ[noteName] ?? 440;
      const offset = i * spec.stepSec;
      const t = ctx.currentTime + offset;

      if (spec.timbre === 'celesta') {
        this.playCelestaNote(freq, 0.19, 1.9, offset);
        return;
      }

      const osc = ctx.createOscillator();
      const filt = ctx.createBiquadFilter();
      const env = ctx.createGain();

      let dur = 1.4;
      if (spec.timbre === 'pluck' || spec.timbre === 'koto') {
        osc.type = 'triangle';
        filt.type = 'lowpass';
        filt.frequency.setValueAtTime(spec.timbre === 'koto' ? 2800 : 2200, t);
        filt.frequency.exponentialRampToValueAtTime(480, t + 0.9);
        if (spec.timbre === 'pluck' && i === 3) {
          // Subtle Vietnamese đàn tranh ornament pitch bend
          osc.frequency.setValueAtTime(freq * 0.96, t);
          osc.frequency.exponentialRampToValueAtTime(freq, t + 0.14);
        } else {
          osc.frequency.setValueAtTime(freq, t);
        }
        env.gain.setValueAtTime(0.0001, t);
        env.gain.linearRampToValueAtTime(0.18, t + 0.008);
        env.gain.exponentialRampToValueAtTime(0.0001, t + 1.35);
        dur = 1.4;
      } else if (spec.timbre === 'brass') {
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(freq, t);
        filt.type = 'lowpass';
        filt.frequency.setValueAtTime(620, t);
        filt.frequency.linearRampToValueAtTime(1180, t + 0.14);
        filt.frequency.exponentialRampToValueAtTime(480, t + 1.1);
        env.gain.setValueAtTime(0.0001, t);
        env.gain.linearRampToValueAtTime(0.11, t + 0.07);
        env.gain.exponentialRampToValueAtTime(0.0001, t + 1.2);
        dur = 1.25;
      } else if (spec.timbre === 'bell') {
        this.playCelestaNote(freq, 0.21, 2.3, offset);
        return;
      } else if (spec.timbre === 'harpsichord') {
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(freq, t);
        filt.type = 'bandpass';
        filt.frequency.setValueAtTime(1850, t);
        filt.Q.value = 1.2;
        env.gain.setValueAtTime(0.0001, t);
        env.gain.linearRampToValueAtTime(0.15, t + 0.005);
        env.gain.exponentialRampToValueAtTime(0.0001, t + 0.85);
        dur = 0.9;
      } else if (spec.timbre === 'guitar') {
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(freq, t);
        filt.type = 'lowpass';
        filt.frequency.setValueAtTime(1450, t);
        filt.frequency.exponentialRampToValueAtTime(340, t + 1.2);
        env.gain.setValueAtTime(0.0001, t);
        env.gain.linearRampToValueAtTime(0.2, t + 0.01);
        env.gain.exponentialRampToValueAtTime(0.0001, t + 1.45);
        dur = 1.5;
      } else {
        // Harp
        osc.type = 'sine';
        osc.frequency.setValueAtTime(freq, t);
        filt.type = 'lowpass';
        filt.frequency.setValueAtTime(2400, t);
        env.gain.setValueAtTime(0.0001, t);
        env.gain.linearRampToValueAtTime(0.19, t + 0.012);
        env.gain.exponentialRampToValueAtTime(0.0001, t + 1.9);
        dur = 1.95;
      }

      osc.connect(filt);
      filt.connect(env);
      this.routeNode(env);
      osc.start(t);
      osc.stop(t + dur + 0.05);
    });

    return Math.ceil((spec.notes.length * spec.stepSec + 0.9) * 1000);
  }

  public dispose() {
    this.disposed = true;
    this.stopAmbient();
    if (this.ctx) {
      void this.ctx.close();
      this.ctx = null;
    }
    this.masterGain = null;
    this.dryBus = null;
    this.wetBus = null;
    this.convolver = null;
  }
}
