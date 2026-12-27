---
name: game-feel-qa
description: Playtest and QA a browser game for game feel, mobile playability, and first-screen clarity. Use when the user asks whether a game is fun, wants a game reviewed or polished, reports a game feeling wrong or too hard, or before publishing a mini game. Works on any HTML5 game file or URL.
category: development
license: MIT
---

# Game Feel QA

Judge a game by playing it, not by reading its code. Tests passing and
screenshots rendering prove it loads; they do not prove it is fun,
understandable, or fair. This skill is the checklist for the difference.

## Play it first (non-negotiable)

1. Play one full round yourself — start to fail/win to restart. If you
   cannot run it, say so and limit claims to what you inspected.
2. Play badly on purpose: mash inputs, hold instead of tap, tap outside the
   play area, do nothing for 10 seconds, resize/rotate mid-game, restart
   rapidly. Note every crash, soft-lock, and "wait, what happened?"
3. Play at phone width (390px) and desktop width. Screenshot both.

## The checks (score each pass / fix / fail, with evidence)

**First 10 seconds**
- Goal understandable at a glance, no instruction wall. First input does
  something visible + audible immediately. First win/reward within ~10s.
- Visible text on the first screen stays short; long explanations folded
  behind a "?" or shown after the first round.

**Feel**
- Input latency: action responds the same frame-ish; no mushy delay.
- Feedback: every hit/miss/score has sound + motion (squash, shake, flash)
  proportional to importance. Mute toggle exists; no autoplay audio.
- Difficulty curve: first round forgiving, pressure ramps; failing feels
  like your fault, not the game's. "Too hard" usually means the fail
  threshold or speed ramp is wrong — measure time-to-fail while idle and
  while playing well, report both numbers.
- Restart is one tap and instant. No menus between death and retry.

**Correctness (mechanism, not just movement)**
- Assert the rule, not the animation: e.g. if covering the screen should
  pause progress, measure progress while covered — do not just check the
  character moved. Write the assertion as a number before testing.
- Score/leaderboard/share actions actually fire (check network/console),
  and shared links carry the real score.
- Buttons are the shape they claim to be (measure width/height; a "round"
  button at 56×48 is an ellipse — check computed padding leaks from global
  button styles, and stale service-worker caches serving old CSS).
- Images: next level/stage preloaded; switching stages never shows the
  previous stage's image while loading (clear src + placeholder + token
  against out-of-order loads).

**Shareability**
- One screenshot-worthy moment within 30 seconds.
- Share/challenge link works from the results screen; copied text includes
  the real score.

## Report format

Lead with verdict (ship / fix-then-ship / not fun yet), then evidence:
what you played, idle vs skilled time-to-fail, screenshots, the top 3 fixes
ordered by player impact. Never claim "fun" from bot tests alone; if only
bots played, say "mechanically sound, fun unverified".

## Provenance

By Jumi Games (https://jumi-games.pages.dev/), from playtesting 114 shipped
browser mini-games and being caught by real players. MIT licensed.
