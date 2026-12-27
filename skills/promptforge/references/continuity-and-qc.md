# Continuity, snapshots and frame QC — reference

Load this file when the user is stitching several generated clips
into one longer video, or checking generated clips against a plan.

## The continuity contract

Every PromptForge storyboard carries three linked structures:

- **Assets** — `C01` character, `S01` scene, `P01` prop, numbered
  once per board; each shot lists the ids it uses (`asset_refs`).
  The character sheet locks the same id as `@C01`.
- **State chain** — each shot's `end_state` (posture, motion
  direction/speed, gaze, breath & fabric, cut progress) becomes
  the next shot's `start_state`, verbatim. Only the viewpoint
  changes. Shot 1 opens alive and breathing, never frozen.
- **Snapshot chain** — each boundary is named: shot *n* ends at
  `SNAP-{n:02d}`, shot *n+1* starts there; shot 1 starts at
  `SNAP-00`. The tail frame names the final snapshot. In batch
  mode the chain crosses segments as `<slug>/SNAP-NN`.

Action cut points sit on the same boundaries: non-final shots cut
their action at 50%, mid-movement, and the next shot completes it
from the answering viewpoint.

## Checking generated clips

1. Extract the first and last frame of every generated clip
   (ffmpeg `-vf "select='eq(n\,0)'"` style extraction, or any
   frame grabber). The contract lives at the boundaries.
2. Run `promptforge qc board.json` for the checklist: per shot,
   first frame vs start snapshot, last frame vs end snapshot +
   cut point, identity assets, continuity with the previous shot,
   guardrails (no readable text, hands, aspect), voiceover.
3. Judge each check `pass` / `fail` / `na` — by eye, or with a
   vision model reading the extracted frames. Write
   `{"shots": {"1": {"first_frame": "pass", ...}}}`; a value may
   carry a note — `{"verdict": "fail", "note": "what the frame
   actually shows"}` — so observation and expectation stay separate.
4. Run `promptforge qc board.json --observations obs.json`.
   Four verdicts: `ready` (all pass), `post_fix` (only guardrails/
   voiceover failed — repair in post, exit 0), `regenerate_segment`
   (identity/frame/continuity failed — exit 1), `reject` (the plan
   itself is structurally broken). Unfilled checks count as
   `unchecked` — the verdict stays `incomplete`, never a silent
   pass. Every report ends with what frame QC cannot verify
   (audio, lip-sync, motion smoothness): a human checks those.
5. File the experiment: add `--case-card references/cases/<date>-<topic>.md`.
   Failures especially — the card's lessons feed back into shot
   restrictions and lint, so the same failure is not re-learned.

## Reshoot rules

- Regenerate only the shots the report lists. A reshoot prompt is the same
  shot with its start/end snapshots restated: start from
  `SNAP-NN` exactly, end at `SNAP-{NN+1}` with the action cut at
  the stated progress.
- If `first_frame` fails on shot *n+1* but shot *n*'s
  `last_frame` passed, the generator restarted the motion:
  strengthen the start-state wording (same posture, same
  momentum, same breath) rather than changing the shot.
- If the report lists structural problems, fix the board first —
  frames cannot satisfy a broken contract.

## Cinematic prompts

`promptforge cinematic` beats carry the same snapshot ids
(SNAP-00 opening, SNAP-01/SNAP-02 cut points, SNAP-03 final
frame), and `--format json` exposes `start_snapshot_id` /
`end_snapshot_id` per timeline entry, so single-generation and
multi-shot workflows share one vocabulary.
