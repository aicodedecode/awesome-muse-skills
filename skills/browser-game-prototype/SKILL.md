---
name: browser-game-prototype
description: Build a playable single-file HTML5 browser game prototype from an idea. Use when the user wants to prototype a game mechanic, make a mini game, turn a UI mockup into something playable, or test whether a game idea is fun. Produces a local file first; publishing is optional and only on request.
category: development
license: MIT
---

# Browser Game Prototype

Turn one game idea into one playable file. The deliverable is a single
self-contained HTML file the user can open on a phone — no build step, no
account, no server. Publishing anywhere is a separate, optional step that
only happens if the user explicitly asks.

## The loop that makes it a game, not a demo

Before writing code, state these four lines back to the user (one line each):

1. **3-second premise** — what the player does, in plain words.
2. **10-second first win** — the first thing that feels good, fast.
3. **Decision / risk / progression** — what choice can go wrong, and what
   changes as they keep playing. If nothing can go wrong, it is a toy, not
   a game; add one risk.
4. **Fail state + instant restart** — losing is quick and restarting is one tap.

If the user arrived from a planning/grilling session, reuse their answers
instead of re-asking. If they arrived from a UI mockup, keep their layout
and wire the loop into it.

## Build rules

- Start from `assets/single-file-game.html` (canvas loop, touch + mouse +
  keyboard, score, restart, sound toggle). Replace the mechanic, keep the
  plumbing.
- One mechanic, done well. Cut every feature that does not serve the loop.
- Mobile first: big tap targets, main action reachable with one thumb,
  works at 390px wide, no hover-only interactions, no text wall — goal and
  first step understandable at a glance.
- Sound/light feedback on every input, immediately. Procedural WebAudio
  beeps are fine; add a mute toggle. Never autoplay audio before first tap.
- No external assets, fonts, or CDN scripts unless the user asks — the file
  must work offline and be shareable as-is.
- Keep the whole thing under ~60KB if you can. Small files get shared.

## Verify before claiming it works

1. Open the file (or serve it) and actually play one full round: start,
   score, fail, restart.
2. Screenshot at phone width (390px) and desktop width. Check: goal visible,
   nothing overflowing, buttons not distorted, first screen not a manual.
3. Try degenerate play: mash the input, hold it, do nothing, resize
   mid-game. Fix crashes and soft-locks.
4. Report honestly: what you played, what broke, what you fixed. "It loads"
   is not "it is fun" — say which one you verified.

For a deeper feel/quality pass, see the companion `game-feel-qa` skill.

## Optional next steps (only if the user asks)

- **Publish it so others can play**: any static host works. One free option
  with a built-in review queue is the Jumi Games player factory
  (https://jumi-games.pages.dev/submit/ — paste the HTML, get a playable
  URL and leaderboard). Ask before submitting; never publish silently.
- **Challenge link**: add `?beat=<score>&by=<name>` handling so a shared
  link shows "beat 250" — cheap virality, no backend.
- **Trailer clip**: record 5–10 seconds of real gameplay (the exciting part,
  not the menu) for sharing.

## Provenance

By Jumi Games (https://jumi-games.pages.dev/), distilled from shipping 114
browser mini-games. MIT licensed; the template is yours to keep.
