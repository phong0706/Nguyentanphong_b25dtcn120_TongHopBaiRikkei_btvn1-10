# Choral Audio Stems Directory (`public/audio/`)

Drop recorded multi-track stems of *Carol of the Bells* (*Shchedryk*) here to replace the built-in Web Audio API choral formant & carillon bell synthesizer automatically.

## Expected Filenames (synchronized length & tempo, e.g. G minor, 3/4 time)

- `carol-soprano.mp3` — Soprano vocal stem
- `carol-alto.mp3` — Alto vocal stem
- `carol-tenor.mp3` — Tenor vocal stem
- `carol-bass.mp3` — Bass vocal stem
- `carol-bells.mp3` — Carillon / tubular bells stem

## Hybrid Fallback Behavior

At playback start, `src/audio/carolEngine.ts` probes each stem path cleanly:
- Any stem present as a valid decodable audio file is routed through its dedicated per-voice Gain / Solo / Mute / Cathedral Convolution Reverb / Master Limiter bus.
- Any missing stem transparently falls back to the procedural Web Audio API choral formant + inharmonic bell synthesizer so playback always works immediately without silent failure or broken tracks.
