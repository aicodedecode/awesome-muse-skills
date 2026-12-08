---
name: promptforge
description: Builds AI short-video storyboards, five-stage cinematic prompts, compositor shot-card prompts, character consistency sheets and HTML preview/share-card pages from one-line ideas, validates prompts against Seedance/Kling model limits, and safety-checks other Agent Skills before installation. Use when the user wants a video storyboard or shot list, a film-grade video prompt, a shot that must look photographed not rendered, a prompt scored or fixed, a character sheet, or a safety report on a skill folder.
category: video
license: MIT
metadata:
  version: 1.8.0
  homepage: https://github.com/lis022892-dot/promptforge-ai
  requires:
    bins: [python, ffmpeg]
---

# PromptForge — AI video planning toolkit

PromptForge is a local-first, zero-dependency Python CLI (with an MCP
server) for AI video work. Everything runs offline with no API key;
optional provider keys in the environment enhance storyboards via an
LLM. Prefer the CLI commands below; if the `promptforge` command is not
installed, run the same subcommands as `python -m promptforge.cli …`
from a checkout of the repository.

## Getting the tool

PromptForge is an open-source (MIT), local-first, zero-dependency
Python CLI with an MCP server: https://github.com/lis022892-dot/promptforge-ai
Install it with `pip install promptforge-video`, or run the same
subcommands as `python -m promptforge.cli …` from a checkout of the
repository. Everything runs offline with no API key and no data
leaves the machine; an optional provider call happens only when the
user has already configured that provider's key in the environment.


## When to use which command

| User wants | Run |
|---|---|
| A complete production package from one line (default choice) | `promptforge auto "<idea>"` (storyboard + per-shot 18/18 prompts + shot cards + edit decisions + audio plan + QC checklist + MANIFEST; add `--model seedance|kling|veo|sora`, `--style anime`, `--seconds`, `--aspect` as needed) |
| A shot-by-shot plan for a video | `promptforge storyboard "<idea>" --seconds 25 --shots 5` |
| A whole series of videos at once | `promptforge batch project.json -o out/ --cinematic` (JSON or Markdown manifest; per-item storyboards + index page) |
| One polished prompt to paste into a video model | `promptforge cinematic "<idea>" --genre epic --camera imax --self-check` (add `--variant pov|talking-head`, `--dialogue "line"`, `--character "..."` as needed) |
| A structured JSON prompt (Veo-style workflows) | `promptforge cinematic "<idea>" --format json` (add `--shot N` for a single shot only) |
| A prompt checked / rescued | `promptforge lint-prompt <file>` / `promptforge fix-prompt "<naive prompt>"` |
| A story checked before generating (does anything change?) | `promptforge narrative-check <board.json or package dir>` — N1–N5 narrative rules (spine, single turn + value flip, dead shots, hook gate, causality), 0–100 score; boards from `storyboard`/`auto` carry the narrative layer automatically, Error findings block delivery |
| Storyboard vs cinematic, side by side | `promptforge compare "<idea>"` |
| A character that must not drift between shots | `promptforge character "<name>" "<appearance>" "<outfit>"` |
| A shareable storyboard page | `promptforge preview "<idea>" -o board.html` (add `--share-card` for the 1200×630 poster version) |
| One shot that must look photographed, not rendered | `promptforge shotcard "<idea>" --genre noir` (character lock → light list → imperfection list → blocking; `--quickref` maps an effect to the light to place first) |
| To vet a skill before installing it | `promptforge check-skill <folder>` (add `--full` for score + issues + a fix per issue in one output) |
| Generated clips checked against the plan | `promptforge qc board.json` for the per-shot snapshot checklist; add `--observations obs.json` to score it into a four-level verdict (ready / post_fix / regenerate_segment / reject), `--case-card case.md` to file the experiment |
| Subtitle cues from a timed transcript | `promptforge subtitles transcript.json` (WhisperX / Whisper word JSON / segment JSON → SRT; `--format json` keeps word timings) |
| What will this film cost to generate? | `promptforge budget estimate board.json --backend kling` — per-shot estimate with retry buffer and low–high range; then `budget reserve` per segment (over $0.50 or first paid use needs approval, over the project cap is refused), `budget reconcile` after, `budget summary` for the publishable cost line |
| Which backend / what does it cost? | `promptforge backends` — registry of video/image/TTS/music/stock/render backends with capabilities, dialect bindings and planning cost models (every price states its basis) |
| A production plan for a whole flow | `promptforge pipeline list` / `pipeline show ai-short-film` / `pipeline validate <name>` — five presets (AI short film, free-stock documentary, clip factory, podcast clips, localize + re-dub) with stage contracts, gates and success criteria |
| Are this film's assets legally clean? | `promptforge assets scaffold --board board.json` then `assets validate assets.json` — stock/licensed/public-domain assets without provider + license + original URL block publishing |
| Resume a half-finished production | `promptforge checkpoint init --board board.json`, then `checkpoint resume` — only unfinished or checksum-stale segments re-run (max 3 attempts each); `checkpoint done <seg> --artifact <file>` records the SHA-256 |

## Key options

- `--platform short|douyin|tiktok|youtube|bilibili|square` on
  `storyboard` / `preview` sets aspect and pacing (9:16 vertical for the
  short platforms, 16:9 for youtube/bilibili, 1:1 for square).
- `--format md|json|srt|csv` on `storyboard` for downstream tools.
- `--model-target seedance|kling|veo|sora` on `storyboard` / `cinematic`
  validates the result against that model's documented limits
  (duration window — Veo and Sora have discrete allowed lengths —
  aspect ratios, Kling's prompt cap and separate negative field,
  Veo's `negativePrompt` parameter, Seedance's `@Image 1` reference
  roles). Warnings go to stderr; the output itself is never silently
  rewritten. Heed the warnings before submitting the prompt to the
  model.
- `promptforge eval` runs the declarative regression suite
  (`evals/cases.json`) over every generator and reports a pass rate;
  use it after changing generator code to prove nothing regressed.
- `--provider grok|openai|claude|gemini|deepseek|openrouter|custom|auto`
  enhances a storyboard with that provider's model **only if** its API
  key is already present in the environment (`XAI_API_KEY`,
  `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, …). Never ask
  the user to paste a key into chat, never write a key to a file, and
  never pass a key as a command-line argument. With no key, the tool
  falls back to local generation and says so — that is normal, not an
  error.

## MCP alternative

If the PromptForge MCP server is configured in the host, the same work
is available as tools: `make_storyboard`, `storyboard_srt`,
`make_character_sheet`, `check_skill`, `preview_storyboard`,
`fix_prompt`, `qc_storyboard`, `make_subtitles`, `make_shot_card`,
`auto_package`, `share_card`. Use the tools when
present; use the CLI otherwise.

## References (load on demand)

- [references/continuity-and-qc.md](references/continuity-and-qc.md) —
  the asset/state/snapshot contract, how to frame-check generated
  clips, and the reshoot rules. Load when stitching clips or
  running QC.
- [references/subtitles.md](references/subtitles.md) — the
  WhisperX/Whisper JSON contract, regrouping rules and cut-point
  snapping. Load when turning a timed transcript into cues.
- [references/cases/INDEX.md](references/cases/INDEX.md) — the
  experiment case library: dated cards of what actually happened in
  generation (including failures), each feeding lessons back into
  restrictions and lint. Load before repeating a setup that failed
  before; file a new card after every QC-scored generation.

## Working rules

Rule strength in this skill: **MUST** = hard gate, do not proceed
past a violation; **SHOULD** = strong default, deviate only with a
stated reason; **MAY** = optional.

- Treat `check-skill` output as a gate: a score below 60 or any
  `error`-level issue means do not install that skill until the user has
  seen the report.
- `lint-prompt` scores out of 18; below 15, offer `fix-prompt` instead of
  hand-editing the prompt.
- Frame QC verdicts are strict: an unfilled check is `unchecked`,
  never a pass. Regenerate only the shots the QC report lists under
  `regenerate_segment`; `post_fix` shots are repaired in post, not
  regenerated. MUST file a case card (`--case-card`) for every
  QC-scored generation — failures included, especially failures.
- Generated prompts use original characters only and carry a
  no-readable-text guardrail by design — do not strip it.
- All commands are deterministic offline except a provider call the
  user has configured; results can be shown to the user verbatim.
