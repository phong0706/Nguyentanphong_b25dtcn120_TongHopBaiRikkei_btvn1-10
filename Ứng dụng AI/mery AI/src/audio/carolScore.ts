export type VoicePart = 'soprano' | 'alto' | 'tenor' | 'bass' | 'bells';

export const VOICE_PARTS: VoicePart[] = ['soprano', 'alto', 'tenor', 'bass', 'bells'];

export interface VoicePartMeta {
  id: VoicePart;
  labelVi: string;
  labelEn: string;
  rangeLabel: string;
  stemPath: string;
}

export const VOICE_PART_META: Record<VoicePart, VoicePartMeta> = {
  soprano: {
    id: 'soprano',
    labelVi: 'Nữ cao',
    labelEn: 'Soprano',
    rangeLabel: 'G4 – G5',
    stemPath: '/audio/carol-soprano.mp3',
  },
  alto: {
    id: 'alto',
    labelVi: 'Nữ trầm',
    labelEn: 'Alto',
    rangeLabel: 'D4 – D5',
    stemPath: '/audio/carol-alto.mp3',
  },
  tenor: {
    id: 'tenor',
    labelVi: 'Nam cao',
    labelEn: 'Tenor',
    rangeLabel: 'G3 – G4',
    stemPath: '/audio/carol-tenor.mp3',
  },
  bass: {
    id: 'bass',
    labelVi: 'Nam trầm',
    labelEn: 'Bass',
    rangeLabel: 'D2 – G3',
    stemPath: '/audio/carol-bass.mp3',
  },
  bells: {
    id: 'bells',
    labelVi: 'Chuông đồng',
    labelEn: 'Carillon Bells',
    rangeLabel: 'G3 – Bb5',
    stemPath: '/audio/carol-bells.mp3',
  },
};

export interface ScoreNote {
  step: number; // 0..191 (6 eighth-note steps per 3/4 measure, 32 measures total)
  midi: number;
  durationSteps: number;
  velocity: number; // 0..1
  vowel?: 'ah' | 'oo' | 'eh';
  ostinatoIndex?: 0 | 1 | 2 | 3; // Tracks the 4-note Shchedryk cell (Bb - A - Bb - G)
}

export const TOTAL_MEASURES = 32;
export const STEPS_PER_MEASURE = 6; // 3/4 time in eighth-note grid
export const TOTAL_STEPS = TOTAL_MEASURES * STEPS_PER_MEASURE;
export const TEMPO_BPM = 158; // Brisk liturgical carillon tempo (dotted half ≈ 52.6)
export const STEP_DURATION_SEC = 60 / TEMPO_BPM / 2; // Eighth-note duration

// MIDI reference constants in G minor (authentic Shchedryk choral tessitura)
const D2 = 38, Eb2 = 39, F2 = 41, Fs2 = 42, G2 = 43, A2 = 45, Bb2 = 46;
const C3 = 48, D3 = 50, Eb3 = 51, F3 = 53, Fs3 = 54, G3 = 55, A3 = 57, Bb3 = 58;
const C4 = 60, D4 = 62, Eb4 = 63, F4 = 65, Fs4 = 66, G4 = 67, A4 = 69, Bb4 = 70;
const C5 = 72, D5 = 74, Eb5 = 75, F5 = 77, G5 = 79, Bb5 = 82;

export function midiToFreq(midi: number): number {
  return 440 * Math.pow(2, (midi - 69) / 12);
}

/**
 * Helper to append the iconic 4-note Shchedryk / Carol of the Bells ostinato rhythm:
 * Quarter (2 steps), Eighth (1 step), Eighth (1 step), Quarter (2 steps)
 */
function addOstinatoBar(
  target: ScoreNote[],
  measureIndex: number,
  notes: [number, number, number, number],
  velocity: number,
  vowel: 'ah' | 'oo' | 'eh' = 'ah'
) {
  const base = measureIndex * STEPS_PER_MEASURE;
  target.push(
    { step: base + 0, midi: notes[0], durationSteps: 1.9, velocity, vowel, ostinatoIndex: 0 },
    { step: base + 2, midi: notes[1], durationSteps: 0.95, velocity: velocity * 0.88, vowel, ostinatoIndex: 1 },
    { step: base + 3, midi: notes[2], durationSteps: 0.95, velocity: velocity * 0.94, vowel, ostinatoIndex: 2 },
    { step: base + 4, midi: notes[3], durationSteps: 1.9, velocity: velocity * 0.92, vowel, ostinatoIndex: 3 }
  );
}

function addSustainedBar(
  target: ScoreNote[],
  measureIndex: number,
  midi: number,
  velocity: number,
  vowel: 'ah' | 'oo' | 'eh' = 'oo',
  durationSteps = 5.6
) {
  target.push({
    step: measureIndex * STEPS_PER_MEASURE,
    midi,
    durationSteps,
    velocity,
    vowel,
  });
}

/**
 * Builds the complete 32-measure polyphonic SATB + Carillon Bells score
 * inspired by Mykola Leontovych's 1916/1919 choral masterpiece "Shchedryk" (Carol of the Bells).
 */
export function buildCarolScore(): Record<VoicePart, ScoreNote[]> {
  const soprano: ScoreNote[] = [];
  const alto: ScoreNote[] = [];
  const tenor: ScoreNote[] = [];
  const bass: ScoreNote[] = [];
  const bells: ScoreNote[] = [];

  for (let m = 0; m < TOTAL_MEASURES; m++) {
    // --- SECTION A (Bars 0–3): Solo Soprano & Delicate Carillon Ostinato ---
    if (m < 4) {
      addOstinatoBar(soprano, m, [Bb4, A4, Bb4, G4], 0.52 + m * 0.06, 'oo');
      addOstinatoBar(bells, m, [Bb4, A4, Bb4, G4], 0.58, 'ah');
      if (m === 0 || m === 2) {
        bells.push({ step: m * 6, midi: G3, durationSteps: 11, velocity: 0.45 });
      }
      if (m >= 2) {
        addSustainedBar(alto, m, G4, 0.34, 'oo');
      }
    }

    // --- SECTION B (Bars 4–7): Alto joins in counterpoint + Tenor warm harmonic glow ---
    else if (m < 8) {
      addOstinatoBar(soprano, m, [Bb4, A4, Bb4, G4], 0.72, 'ah');
      addOstinatoBar(alto, m, [G4, Fs4, G4, D4], 0.56 + (m - 4) * 0.04, 'oo');
      const tenorLine = [D4, C4, Bb3, A3][m - 4];
      addSustainedBar(tenor, m, tenorLine, 0.5, 'oo');
      addOstinatoBar(bells, m, [Bb4, A4, Bb4, G4], 0.52, 'ah');
      if (m === 4) {
        bells.push({ step: m * 6, midi: G3, durationSteps: 11, velocity: 0.55 });
      }
      if (m === 6) {
        bells.push({ step: m * 6, midi: D3, durationSteps: 11, velocity: 0.5 });
      }
    }

    // --- SECTION C (Bars 8–11): Full Choir Swell — Descending G-Minor Bass Tetrachord ---
    else if (m < 12) {
      const idx = m - 8;
      // Soprano climbs to upper third D5 – C5 – D5 – Bb4
      addOstinatoBar(soprano, m, [D5, C5, D5, Bb4], 0.84, 'ah');
      // Alto carries the classic Bb4 – A4 – Bb4 – G4 cell underneath!
      addOstinatoBar(alto, m, [Bb4, A4, Bb4, G4], 0.72, 'ah');
      // Tenor descending harmonic counter-line
      const tenorPitches = [G4, F4, Eb4, D4];
      addSustainedBar(tenor, m, tenorPitches[idx], 0.68, 'ah');
      // Iconic descending Bass tetrachord (G – F – Eb – D)
      const bassHigh = [G3, F3, Eb3, D3][idx];
      const bassLow = [G2, F2, Eb2, D2][idx];
      addSustainedBar(bass, m, bassHigh, 0.62, 'oo');
      addSustainedBar(bass, m, bassLow, 0.78, 'oo');

      addOstinatoBar(bells, m, [D5, C5, D5, Bb4], 0.62, 'ah');
      bells.push({ step: m * 6, midi: bassHigh, durationSteps: 5.5, velocity: 0.52 });
    }

    // --- SECTION D (Bars 12–15): High Shchedryk Climax & Radiant Cathedral Peal ---
    else if (m < 16) {
      const idx = m - 12;
      if (idx === 0) {
        addOstinatoBar(soprano, m, [G5, G5, F5, Eb5], 0.94, 'ah');
        addOstinatoBar(alto, m, [D5, D5, C5, Bb4], 0.78, 'ah');
        addSustainedBar(tenor, m, Bb4, 0.74, 'ah');
        addSustainedBar(bass, m, G2, 0.82, 'oo');
        bells.push(
          { step: m * 6, midi: G5, durationSteps: 2, velocity: 0.85, ostinatoIndex: 0 },
          { step: m * 6 + 2, midi: F5, durationSteps: 1, velocity: 0.7, ostinatoIndex: 1 },
          { step: m * 6 + 3, midi: Eb5, durationSteps: 1, velocity: 0.7, ostinatoIndex: 2 },
          { step: m * 6 + 4, midi: D5, durationSteps: 2, velocity: 0.78, ostinatoIndex: 3 },
          { step: m * 6, midi: G3, durationSteps: 6, velocity: 0.65 }
        );
      } else if (idx === 1) {
        addOstinatoBar(soprano, m, [D5, D5, C5, Bb4], 0.9, 'ah');
        addOstinatoBar(alto, m, [Bb4, Bb4, A4, G4], 0.76, 'ah');
        addSustainedBar(tenor, m, G4, 0.72, 'ah');
        addSustainedBar(bass, m, F2, 0.8, 'oo');
        addOstinatoBar(bells, m, [D5, C5, D5, Bb4], 0.72, 'ah');
      } else if (idx === 2) {
        addOstinatoBar(soprano, m, [C5, C5, D5, C5], 0.88, 'eh');
        addOstinatoBar(alto, m, [G4, G4, A4, G4], 0.74, 'eh');
        addSustainedBar(tenor, m, Eb4, 0.7, 'eh');
        addSustainedBar(bass, m, C3, 0.82, 'oo');
        addOstinatoBar(bells, m, [C5, Bb4, C5, G4], 0.7, 'ah');
      } else {
        // Cadential tension on Dominant D major / D minor color
        addOstinatoBar(soprano, m, [Bb4, A4, Bb4, G4], 0.86, 'ah');
        addOstinatoBar(alto, m, [G4, Fs4, G4, D4], 0.75, 'ah');
        addSustainedBar(tenor, m, D4, 0.72, 'ah');
        addSustainedBar(bass, m, D2, 0.84, 'oo');
        bells.push({ step: m * 6, midi: D3, durationSteps: 6, velocity: 0.75 });
        addOstinatoBar(bells, m, [Bb4, A4, Bb4, G4], 0.68, 'ah');
      }
    }

    // --- SECTION E (Bars 16–19): Antiphonal Counterpoint (Ascending Scales vs Ostinato) ---
    else if (m < 20) {
      const idx = m - 16;
      const base = m * 6;
      // Soprano bright upper ostinato
      addOstinatoBar(soprano, m, [Bb4, A4, Bb4, G4], 0.74, 'eh');
      // Alto echoes a rhythmic counter-step
      addOstinatoBar(alto, m, [G4, F4, G4, D4], 0.64, 'oo');

      // Tenor & Bass rising modal passage (authentic middle section of Carol of the Bells)
      const risingTenor = [
        [G3, A3, Bb3, C4],
        [D4, C4, Bb3, A3],
        [G3, A3, Bb3, C4],
        [D4, Eb4, D4, C4],
      ][idx];
      tenor.push(
        { step: base + 0, midi: risingTenor[0], durationSteps: 1.8, velocity: 0.74, vowel: 'ah' },
        { step: base + 2, midi: risingTenor[1], durationSteps: 1.0, velocity: 0.7, vowel: 'ah' },
        { step: base + 3, midi: risingTenor[2], durationSteps: 1.0, velocity: 0.74, vowel: 'ah' },
        { step: base + 4, midi: risingTenor[3], durationSteps: 1.8, velocity: 0.78, vowel: 'ah' }
      );
      const bassStep = [G2, D2, Eb2, D2][idx];
      addSustainedBar(bass, m, bassStep, 0.72, 'oo');
      if (idx % 2 === 0) {
        addOstinatoBar(bells, m, [Bb5, A4 + 12, Bb5, G5], 0.42, 'ah');
      } else {
        bells.push({ step: base, midi: G3, durationSteps: 6, velocity: 0.54 });
      }
    }

    // --- SECTION F (Bars 20–23): Deep Cathedral Crescendo & Pedal Tension ---
    else if (m < 24) {
      const idx = m - 20;
      const crescendo = 0.74 + idx * 0.06;
      addOstinatoBar(soprano, m, [D5, C5, D5, Bb4], crescendo, 'ah');
      addOstinatoBar(alto, m, [Bb4, A4, Bb4, G4], crescendo * 0.9, 'ah');
      const tenorChords = [G4, F4, Eb4, Fs4][idx];
      addSustainedBar(tenor, m, tenorChords, crescendo * 0.88, 'ah');
      const bassPedal = [G2, F2, Eb2, D2][idx];
      addSustainedBar(bass, m, bassPedal, 0.85, 'oo');
      addSustainedBar(bass, m, bassPedal + 12, 0.52, 'oo');
      addOstinatoBar(bells, m, [D5, C5, D5, Bb4], 0.68 + idx * 0.05, 'ah');
      bells.push({ step: m * 6, midi: bassPedal + 12, durationSteps: 6, velocity: 0.64 });
    }

    // --- SECTION G (Bars 24–27): Luminous Descant Resolution ---
    else if (m < 28) {
      const idx = m - 24;
      const descantSoprano: [number, number, number, number][] = [
        [G5, F5, G5, D5],
        [Eb5, D5, C5, Bb4],
        [C5, Bb4, A4, G4],
        [Bb4, A4, Bb4, G4],
      ];
      addOstinatoBar(soprano, m, descantSoprano[idx], 0.84 - idx * 0.05, 'ah');
      addOstinatoBar(alto, m, [Bb4, A4, Bb4, G4], 0.72 - idx * 0.04, 'oo');
      const tenorHold = [D4, C4, A3, D4][idx];
      addSustainedBar(tenor, m, tenorHold, 0.62, 'oo');
      const bassHold = [G2, C3, D2, G2][idx];
      addSustainedBar(bass, m, bassHold, 0.72, 'oo');
      addOstinatoBar(bells, m, [Bb4, A4, Bb4, G4], 0.62 - idx * 0.05, 'ah');
      if (idx === 0 || idx === 3) {
        bells.push({ step: m * 6, midi: G3, durationSteps: 9, velocity: 0.62 });
      }
    }

    // --- SECTION H (Bars 28–31): Nocturne Diminuendo & Open Fifth Cathedral Echo ---
    else {
      const idx = m - 28;
      const fade = 0.64 - idx * 0.1;
      if (idx < 3) {
        addOstinatoBar(soprano, m, [Bb4, A4, Bb4, G4], fade, 'oo');
        addOstinatoBar(bells, m, [Bb4, A4, Bb4, G4], fade * 0.9, 'ah');
      } else {
        // Final liturgical G-minor bell resonance before seamless loop
        addSustainedBar(soprano, m, G4, 0.44, 'oo', 5.2);
        addSustainedBar(alto, m, D4, 0.42, 'oo', 5.2);
        bells.push(
          { step: m * 6, midi: G4, durationSteps: 6, velocity: 0.66, ostinatoIndex: 3 },
          { step: m * 6, midi: G3, durationSteps: 6, velocity: 0.58 }
        );
      }
      if (idx === 0 || idx === 1) {
        addSustainedBar(alto, m, G4, fade * 0.8, 'oo');
        addSustainedBar(tenor, m, D4, fade * 0.75, 'oo');
        addSustainedBar(bass, m, idx === 0 ? D2 : G2, fade * 0.9, 'oo');
      } else if (idx === 2) {
        addSustainedBar(bass, m, G2, 0.55, 'oo');
      } else {
        addSustainedBar(tenor, m, Bb3, 0.4, 'oo', 5.2);
        addSustainedBar(bass, m, G2, 0.58, 'oo', 5.4);
      }
    }
  }

  return { soprano, alto, tenor, bass, bells };
}

// Keep unused-note check quiet by referencing helper constants cleanly
export const SHCHEDRYK_OSTINATO_CELL = [
  { name: 'Si♭4', latin: 'B♭4', midi: Bb4, duration: '1/4', noteIndex: 0 },
  { name: 'La4', latin: 'A4', midi: A4, duration: '1/8', noteIndex: 1 },
  { name: 'Si♭4', latin: 'B♭4', midi: Bb4, duration: '1/8', noteIndex: 2 },
  { name: 'Sol4', latin: 'G4', midi: G4, duration: '1/4', noteIndex: 3 },
] as const;

void Fs2;
void A2;
void Bb2;
void Fs3;
