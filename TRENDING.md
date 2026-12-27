# Trending board

Updated 2026-12-27. Demand-led ranking: skills.sh-derived install snapshots and category demand, checked 2026-12-27, matched to skills that exist in this catalog.

**Original** = written in this repo, docs-only, MIT. **Curated import** =
pinned snapshot from the ecosystem, attributed, not ours — check the licence
in its folder before reuse. Install originals with
`npx skills add aicodedecode/awesome-muse-skills --skill <name>`, or paste any
`SKILL.md` into Muse.

| Rank | Skill | Label | Demand signal | Why it is here |
|---|---|---|---|---|
| 1 | [`skill-first-router`](skills/skill-first-router/SKILL.md) | Original | Find/install-skills is the most-installed category (~4.93M) | Routes every task to a matching skill first, with safety vetting before anything runs. |
| 2 | [`frontend-design`](skills-imported/frontend-design/SKILL.md) | Curated import | Highest-demand design skill (~1.30M installs) | Distinctive UI direction, typography and anti-template choices instead of generic AI layouts. |
| 3 | [`web-design-guidelines`](skills-imported/web-design-guidelines/SKILL.md) | Curated import | Design/accessibility review demand above 1M installs | Audits UI against web interface guidelines: accessibility, focus states, forms, motion. |
| 4 | [`react-best-practices`](skills/react-best-practices/SKILL.md) | Original | React/Next.js quality category at ~1M installs | Our take on the proven category: component, data-fetching and performance rules that hold up in production. |
| 5 | [`planning`](skills/planning/SKILL.md) | Original | Planning-before-coding class at ~1.77M installs | Settle decisions and surface unknowns before building, instead of discovering them mid-diff. |
| 6 | [`tdd-pro`](skills/tdd-pro/SKILL.md) | Original | Test-driven development, a ~1.3M-install workflow | Red, green, refactor with behaviour tests that describe what the code should do. |
| 7 | [`remotion-best-practices`](skills-imported/remotion-best-practices/SKILL.md) | Curated import | Video-with-code is one of the hottest categories (~1.17M) | Remotion rules for building video in React: composition, timing, rendering. Also in the Creator Video Stack bundle. |
| 8 | [`seo-site-auditor`](skills/seo-site-auditor/SKILL.md) | Original | Steady commercial demand for SEO audits | Full-site SEO audit aligned with museaicodes.com practice: indexation, metadata, internal links. |
| 9 | [`copywriter`](skills/copywriter/SKILL.md) | Original | Leading marketing-skill demand | One clear promise and testable headlines, hooks and calls to action. Also in the Creator Video Stack bundle. |
| 10 | [`skill-creator`](skills/skill-creator/SKILL.md) | Original | Meta-skill demand grows with every catalog | Draft, test and package your own SKILL.md so it triggers reliably. |
| 11 | [`supabase-pro`](skills/supabase-pro/SKILL.md) | Original | Substantial database/backend demand | Supabase auth, row-level security and migrations done safely. |
| 12 | [`threejs`](skills-imported/threejs/SKILL.md) | Curated import | 3D-on-the-web demand keeps climbing | Interactive Three.js scenes: renderer, materials, GLTF loading, controls, performance. For a broader original take, see threejs-for-the-web in skills/. |

## Honest caveat

Install counts measure reach, not quality. Bundle installs inflate some figures, a skill installed once may be used daily or never, and copy-paste use in Muse is not counted anywhere. This repo has no install telemetry of its own, so this board ranks by ecosystem demand for the workflow, not by measured use of these exact files. Treat it as a starting point, then read the skill before installing it.

## Refreshing this board

Edit [`scripts/trending.json`](scripts/trending.json), then run
`python3 scripts/build-trending.py` — it regenerates this file and the README
trending block, and fails if any entry points at a skill that does not exist.
The scheduled stats workflow also regenerates it, so the board never drifts
from the data file.

♥ [Sponsor the project](https://github.com/sponsors/aicodedecode) · Built by
[Abhit Tomar](https://www.museaicodes.com) · Live catalog counts:
[`stats.json`](stats.json).
