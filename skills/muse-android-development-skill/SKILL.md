---
name: muse-android-development-skill
description: Muse-native combo skill for native Android (Kotlin/Compose) apps with best-UX discipline. Use for ANY Android app, feature, bug fix, or UI/UX work. Interview, SPEC, one task at a time, test-first, then MANDATORY script tool-calls — ux_check.py (HARDCORE strict, score>=90, warnings=fail) and gate.py (build+test) — in a fix loop until both pass. Never skip the scripts, never claim done from a screenshot alone.
---

# Muse Android Development Skill

Combo of **android-app-builder** (workflow + `gate.py`, user-supplied, must
follow) and the **UX research report** (`references/ux-principles.md`, 10
repos, focus Awesome Material Apps), rewritten so Muse calls its own tools
and the bundled scripts correctly, every time, without being reminded.

`SKILL_DIR` = folder holding this file
(`~/workspace/custom-skills/muse-android-development-skill` when installed).
Run every command from the app's project root. JDK/Gradle/Android SDK are
already installed — do not install or upgrade them.


> **Catalog note:** this docs-only submission embeds `ux_check.py` and `gate.py` verbatim in `references/bundled-scripts.md`. On install, recreate them exactly at `scripts/` before first use.

## Why their apps feel perfect (report summary)

One design system (MD3/Material You tokens) · one clear job, scope cut ·
every state designed (loading/empty/error/offline/permission) · feedback
everywhere (animation/progress/undo/search) · years of iteration + tests.
We fail by: all features at once, no tokens, missing states, phone-test bug
hunting, "done" from a screenshot. Full detail: `references/ux-principles.md`.
Reference apps: chat → MonoGram, AI chat → RikkaHub, IDE → Cosmic IDE,
customization → Lawnchair, minimal → Auxio, complex tool → Inure/Image Toolbox.

## Muse tool-calling contract (how YOU must work)

You are Muse. These are not suggestions; they are the call sequence.

| Step | Tool call | Never |
|---|---|---|
| Read skill refs, SPEC, LESSONS, code before editing | `muse.read` | guess an API/import/version from memory |
| Search codebase for existing tokens/patterns/deps | `muse.exec` (`grep -rn`, `ls`) | invent a new token system beside an existing one |
| Write/edit code, SPEC, tasks | `muse.write` / `muse.edit` | paste whole files into chat instead of writing them |
| Run scripts, builds, tests | `muse.exec` with the exact commands below | describe a check you did not run |
| Long build / research / audit in parallel | `subagent.spawn` (see Subagents) | block the main chat, or spawn for a 1-line fix |
| Verify UI visually | screenshot via `muse.exec` (emulator/`adb screencap`) then `muse.read` the PNG | claim "looks good" without opening the image |
| Report progress | total-first ("12 theke 9 hoise, 3 baki"), milestone only | per-file spam, fake percentages |

Hard rules:
- **Never skip a script gate.** If `ux_check.py` or `gate.py check` did not
  run in this task, the task is not done — say so plainly.
- **Never edit `scripts/gate.py` or `scripts/ux_check.py` to pass**, weaken a
  test, use `--lenient` to ship, lower `--min-score` below 90, merge, publish,
  or delete user data without the user's permission.
- English UI labels (professional), real icons (no emoji/symbol icons), no
  purple-neon AI slop. Same signing key on every APK; verify fingerprint.
- Batch every permission/approval ask at job start, never drip mid-work.

## Script tool-calls (exact commands)

Set once per session, then reuse verbatim:

```bash
SKILL_DIR=~/workspace/custom-skills/muse-android-development-skill
cd <project-root>
```

### 1. `ux_check.py` — UX gate (static, fast, no build)

```bash
python3 "$SKILL_DIR/scripts/ux_check.py" . --json
```

- Exit `0` = pass, `1` = fail, `2` = usage/no project. **Trust the exit code
  and the JSON, not your impression of the code.**
- Parse the JSON output; do not eyeball the text form when fixing:

```json
{"root": "...", "strict": true, "score": 0, "min_score": 90,
 "fails":    [{"level": "fail", "rule": "...", "file": "...", "line": 0, "msg": "..."}],
 "warnings": [{"level": "warn", "rule": "...", "file": "...", "line": 0, "msg": "..."}],
 "gate_status_rc": null, "pass": false}
```

- Fix order: group `fails` by `rule`, fix the most repeated rule first, one
  rule per edit batch, then re-run. Warnings are fails in strict mode.
- Other modes (diagnosis only, never to ship):
  `python3 "$SKILL_DIR/scripts/ux_check.py" checklist` ·
  `--lenient` (warn-only) · `--min-score 95` (raise the bar, never lower) ·
  `--with-gate` (also runs `gate.py status`) ·
  `python3 "$SKILL_DIR/scripts/ux_check.py" gate <args>` (delegates to gate.py).

HARDCORE rules it enforces: hardcoded `Color(0x..)`/`.dp`/`.sp`/`fontSize=`
outside token files, padding off the 4dp grid, no Spacing tokens /
`Typography()` scale, touch target <48dp, missing
Loading/Empty/Error(+retry)/Offline/PermissionDenied states, no sealed
`UiState`+`StateFlow`, `collectAsState` instead of lifecycle, no animation
or infinite animation without reduced-motion guard, `Icon`/`Image` without
`stringResource` contentDescription, clickable without role/semantics,
hardcoded `Text("..")`/route strings, emoji icons, no type-safe
navigation/back handling, empty catch / `catch (Exception)` without
`CancellationException` rethrow / `Log.d` / `http://`, screen without
`@Preview`, lazy `items()` without `key=`, composable >150 lines, no unit
tests, SPEC without promise + will-not-do list, `!!`, `GlobalScope`,
double-tap (Button without `enabled=` guard while Loading exists).

### 2. `gate.py` — build + test gate (commits on pass)

```bash
python3 "$SKILL_DIR/scripts/gate.py" init     # once, after SPEC/tasks approved
python3 "$SKILL_DIR/scripts/gate.py" next     # get the current task
python3 "$SKILL_DIR/scripts/gate.py" check    # build + test + secret/!!/GlobalScope scan; commits on pass
python3 "$SKILL_DIR/scripts/gate.py" status   # where am I
python3 "$SKILL_DIR/scripts/gate.py" merge    # ONLY after user says yes
```

`gate.py check` also fails on: possible secrets, new `!!`/`TODO(`/`GlobalScope`,
removed or `@Ignore`d tests, ViewModel/Repository/UseCase changed without a
test change. On FAIL follow `references/debugging.md`; on STOP, report and wait.

### 3. The fix loop (mandatory, until both pass)

```
loop:
  ux = exec: python3 "$SKILL_DIR/scripts/ux_check.py" . --json
  if ux.pass == false:
      fix highest-count rule in ux.fails (+ warnings)   # targeted edits only
      continue loop                                     # re-run, do not guess
  gate = exec: python3 "$SKILL_DIR/scripts/gate.py" check
  if gate exit != 0:
      fix first error only (references/debugging.md)    # one cause, evidence
      continue loop                                     # ux_check again after fix
  break  # both green: score >= 90 AND build+tests pass
```

- Max 3 fix attempts per rule/error. After 3, stop, report what is ruled out
  with the script output attached, and ask — do not loop forever, do not
  silently lower the bar.
- Report the real numbers every time: `ux score X/100, N fail, M warning`,
  gate pass/fail. A green claim without those numbers is not a report.

## Workflow

1. **Interview:** `muse.read references/interview.md` (max 4 questions/message,
   recommended answer each). Also lock: one-line promise, will-not-do list,
   design system (MD3 Expressive or own tokens), reference app. Save answers
   to `ANSWERS.md` as they arrive (`muse.write`). No code yet.
2. **Plan:** `references/planning.md`. Write `SPEC.md` + `tasks.txt` from
   `templates/`. Wait for the user's "ok" before any code.
3. **Start:** `gate.py init` (exact command above).
4. **Build,** one task at a time until ALL DONE:
   1. `gate.py next`
   2. Before the task: `muse.read` SPEC.md, LESSONS.md,
      `references/kotlin.md`, `references/ux-checklist.md`.
   3. Write 3 lines: files to change, approach, proof it works.
   4. Test first, then code, this task only. Every screen ships
      loading/empty/error states.
   5. Review your own diff (`muse.exec git diff`) against
      `references/review.md` + `references/ux-checklist.md`.
   6. **Run the fix loop** (ux_check → gate check) until both pass.
   7. Screenshot-verify (below) any screen you touched.
5. **Finish:** debug APK path (`.apk` file itself, same signing, version
   bumped), screenshot/emulator seen by you first or plainly say untested,
   short phone checklist, honest changelog (changed/fixed/still missing).
   Ask before `gate.py merge`.

## Screenshot verify (never skip for UI work)

1. Build/install or preview the screen; capture with emulator/`adb screencap`
   via `muse.exec` (or the project's screenshot-test task if it has one).
2. `muse.read` the PNG yourself. Check: text overflow/clipping, headline
   occlusion, touch targets, contrast, empty/loading/error states, dark mode.
3. Compare against the reference app / approved mockup. Demo must match what
   was built; if it does not, fix or disclose the ceiling — never substitute.
4. No emulator available → say "phone-untested" plainly, include in-app crash
   handler + stage/error log so one user screenshot shows the failure.
   Never make the user repeat the same test cycle.

## Subagents (when to spawn)

- Spawn (`subagent.spawn`) for: repo/reference research, a parallel audit of
  untouched screens, long builds, screenshot batches — work that is
  self-contained and would block the main chat.
- Give each subagent: this skill's path, the exact script commands above, the
  90+ strict rule, and "report score/fail/warning numbers, never claim pass
  without running the scripts". Subagents do not inherit your context.
- Do NOT spawn for: a single targeted fix, anything needing the user's
  approval first, or the final gate run — the parent runs both gates itself
  and owns the verdict. Never relay a subagent's "pass" unchecked; re-run
  `ux_check.py --json` in the parent before reporting.

## Existing app / bug

Read code first (`muse.read`/`grep`), skip questions the code answers, add
the work to `tasks.txt`, commit it, then the Build loop. A bug gets a failing
test first + a `LESSONS.md` line. UX fix = targeted only, no A-Z rewrite:
"vhul hoile just vhul ta fix korbe".

## Credits

Patterns only, no code copied — see `CREDITS.md` (android-app-builder
user-supplied; Awesome Material Apps + the 10 researched repos).
