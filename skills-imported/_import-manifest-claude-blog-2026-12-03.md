# Skill import manifest — 2026-12-03

Refresh of **AgriciDaniel/claude-blog** (MIT, (c) AgriciDaniel) from v2.2.0
to **v2.3.2** (tag, commit `4f9c2cb8fd17f594e868d6c2ce0e8fb2c971f987`,
2026-11-03), docs-only port for Muse. Source:
https://github.com/AgriciDaniel/claude-blog

## What this is — an update, not a fresh install

The repo already held the full claude-blog v2.2.0 set (orchestrator +
31 skills, commit `806f3e1`). This refresh updates the **Tier-1 set only**
in place — 23 dirs, 0 new dirs:

- `blog/` (orchestrator: SKILL.md + 22 references + 12 templates)
- 22 Tier-1 skills: `blog-analyze`, `blog-audit`, `blog-brand`,
  `blog-brief`, `blog-calendar`, `blog-cannibalization`, `blog-cluster`,
  `blog-decay`, `blog-discourse`, `blog-factcheck`, `blog-flow`,
  `blog-geo`, `blog-outline`, `blog-persona`, `blog-repurpose`,
  `blog-rewrite`, `blog-schema`, `blog-seo-check`, `blog-strategy`,
  `blog-style`, `blog-taxonomy`, `blog-write`

Files: 95 .md ported (23 SKILL.md + shared refs/templates + skill
sub-references); 76 files changed in the ported dirs (75 modified +
1 new: `blog-write/references/drafting-reference.md`, new in v2.3.2).
No executables, no scripts, no configs: 0 non-.md files in the 23 dirs.

## Docs-only rules applied (same as the 2026-11-29 library import)

- Every SKILL.md carries a provenance HTML comment (after the frontmatter)
  with source repo, tag, pinned SHA, and the adaptations applied.
- No scripts (`analyze_blog.py`, `style_learn.py`, `content_decay.py`,
  `discourse_research.py`, `sync_flow.py`, delivery-command code blocks),
  no agents, no `/blog` slash-command routing — workflow and rubric only.
- Frontmatter: `name` == dirname, single-line `description` (fixes the
  folded-`>` descriptions that the catalog builder rendered as `">"`),
  `license: MIT`. Orchestrator metadata version bumped 2.2.0 -> 2.3.2;
  `compatibility: Requires Claude Code and Python ...` lines dropped
  (wrong for docs-only); orchestrator argument-hint trimmed to the
  22 Tier-1 subcommands.
- Paths rewritten `local-blog-` -> `blog-` (repo dir names); shared refs
  under `blog/references/`, templates under `blog/templates/`.
- `scripts/build-imports-json.py`: `AgriciDaniel/claude-blog` provenance
  detection (source + MIT) and category overrides (all 23 -> `writing`).
  This also fixes `blog-decay`, previously miscategorised as `mobile`
  (`expo` matching inside `exports`).

## Excluded — untouched, still v2.2.0 in the repo

`blog-image`, `blog-notebooklm`, `blog-google`, `blog-audio`,
`blog-chart`, `blog-multilingual`, `blog-translate`, `blog-localize`,
`blog-locale-audit`. (They were already in the repo from the v2.2.0
import; this refresh does not touch them.)

## Validation

- `scripts/build-imports-json.py`: 1,749 imports; all 23 Tier-1 entries
  attributed (`AgriciDaniel/claude-blog`, MIT, `writing`, full
  descriptions). Broken `">"` descriptions in the catalog: 95 -> 74
  (21 fixed here; 74 remain elsewhere — pre-existing frontmatter-parser
  issue, unrelated skills).
- `scripts/validate.py`: 901 original skills OK.
- Frontmatter check on the 23 dirs: name == dirname, non-empty
  description, provenance marker present — 23/23 pass.
- Cross-reference scan of the 23 dirs: 2 unresolved `.md` refs, both
  placeholders verbatim from the source (`filename.md` draft markers in
  `blog-cluster`, `pillar.md` example link) — benign, not broken links.
- `local-blog-`, `CLAUDE_SKILL_DIR`: 0 occurrences in the ported dirs.

## Counts (counted from the files)

- Originals: 901 (`skills.json`) — README/website said 899, stale since
  the two Oct 6 originals (`ai-video-prompts`, `viral-animation-prompting`)
  were never counted; corrected in this commit.
- Curated imports: 1,749 (unchanged — update in place, 0 new dirs).
- Catalog total: **2,650** (was shown as 2,648).

## Upstream note

Upstream has since released **v2.4.0** (commit
`cb1e6b6006a902424e72820e25b5a5b37ab25825`). This refresh deliberately
ports the vetted v2.3.2 copy, not the newer tag. A v2.4.0 refresh is a
separate decision.
