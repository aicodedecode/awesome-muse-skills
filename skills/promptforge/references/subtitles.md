# Subtitles from word timings — reference

Load this file when the user has a transcript with timings
(WhisperX output, Whisper word JSON, or segment JSON) and wants
subtitle cues, clip boundaries, or a timing check.

## Command

```bash
promptforge subtitles transcript.json                 # SRT to stdout
promptforge subtitles transcript.json --format json   # cues + word contract
promptforge subtitles transcript.json --max-chars 20  # CJK-friendly
promptforge subtitles transcript.json --speaker-labels -o out.srt
```

## Input contract (sniffed automatically)

1. **WhisperX JSON** — `segments[].words[]` with `word`, `start`,
   `end`, `score` (alignment confidence) and optional `speaker`
   (`SPEAKER_00` style, word-level wins over segment-level).
   A missing `score` means "not aligned", not zero.
2. **Whisper word JSON** — same shape without `score`; timings
   are trusted one notch less.
3. **Segment JSON** — `segments[]` with `start`/`end`/`text`
   only; each segment becomes one cue.

Words with missing timestamps (WhisperX cannot align tokens like
"2014.") are interpolated between neighbours and flagged
`timing_source: "interpolated"` in JSON output. Words scoring
below 0.4 are text-only: never anchor a cut point on them. Cues
containing such words are marked `low_confidence`.

## Regrouping rules

- Hard breaks: speaker change, sentence-ending punctuation,
  silence longer than `--gap` (default 0.6 s).
- Soft limits: `--max-chars` (42), `--max-seconds` (7.0),
  `--max-cps` reading speed (20 chars/s). Soft breaks prefer
  commas and conjunctions; reading speed never shreds a cue
  into one/two-word fragments.
- Cues shorter than `--min-seconds` (0.8) are extended, never
  into the next cue.
- CJK text joins without spaces; use `--max-chars 20` and a
  lower `--max-cps` (about 9) for Chinese/Japanese/Korean.

## Working rules

- Keep the JSON form as the source of truth; render SRT last,
  because editors re-time SRT and word timings would be lost.
- For clip planning, snap boundaries to word starts: start =
  first word start − 0.15 s pad, end = last word end + 0.25 s.
  Speaker changes after a pause of 0.3 s or more are the
  strongest natural seams.
- PromptForge never runs WhisperX itself (zero-dependency rule);
  it only consumes the JSON. If the user has audio but no
  transcript, say a transcription step is needed first.
