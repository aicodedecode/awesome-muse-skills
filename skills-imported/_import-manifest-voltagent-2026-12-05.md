# VoltAgent/awesome-agent-skills import — 2026-12-05

Cross-check of VoltAgent/awesome-agent-skills against this catalog added **825 new curated imports** to `skills-imported/` (catalog now: 901 originals + 2,560 imports).

Every import was individually safety-screened (no credential harvesting, no exfiltration endpoints, no installers, no prompt-injection payloads, no destructive commands) and is attributed per skill in `skills-imported.json` via the build script, with collision renames (`source-name-skill`) where a name was taken.

Sources: 281 GitHub repos contributed (largest: `microsoft/skills` (111), `phuryn/pm-skills` (65), `deanpeters/Product-Manager-Skills` (46), `LambdaTest/agent-skills` (39), `openai/skills` (33), `coreyhaines31/marketingskills` (31), `google/skills` (19), `dreammis/social-auto-upload` (18), `anthropics/skills` (17), `trailofbits/skills` (14)).

Not imported: no-match 238, safety 165, fetch-fail 78, already-in-catalog 1.
- `safety`: failed the screening rules above.
- `no-match`: the referenced skill path could not be located in its source repo after a recovery pass (renamed repo, moved file, or path drift).
- `fetch-fail`: source repo not resolvable (listed under a name that does not exist on GitHub).
