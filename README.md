<div align="center">

# Awesome Muse Skills

**Built for Muse. Useful anywhere skills are supported.**

950 original agent skills + 2,535 curated imports = **3,485 skills**, Muse-first and
written in portable `SKILL.md` format for other compatible agents. Search the catalog,
open any `SKILL.md`, copy it into chat — free. **v1.0.0** · [Changelog](CHANGELOG.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Skills](https://img.shields.io/badge/skills-3485-blue.svg)](skills/)
[![Originals](https://img.shields.io/badge/originals-950-green.svg)](skills/)
[![Curated imports](https://img.shields.io/badge/curated_imports-2535-orange.svg)](skills-imported/)
[![Website](https://img.shields.io/badge/website-live-success.svg)](https://aicodedecode.github.io/awesome-muse-skills/)
[![GitHub stars](https://img.shields.io/github/stars/aicodedecode/awesome-muse-skills?style=social)](https://github.com/aicodedecode/awesome-muse-skills/stargazers)
[![Sponsor](https://img.shields.io/badge/%E2%99%A5-Sponsor-ea4aaa.svg)](https://github.com/sponsors/aicodedecode)

<p align="center">
  <a href="https://gittrend.io/repo/aicodedecode/awesome-muse-skills"><img src="https://gittrend.io/api/badge/global-rank/aicodedecode/awesome-muse-skills.svg" alt="GitTrend Global Rank" /> <img src="https://gittrend.io/api/badge/trending/aicodedecode/awesome-muse-skills.svg" alt="GitHub Trending Repository of the Day" /></a>
</p>

**[🌐 Browse the live catalog](https://aicodedecode.github.io/awesome-muse-skills/)** ·
**[⭐ Star this repo](https://github.com/aicodedecode/awesome-muse-skills)** ·
**[♥ Sponsor on GitHub](https://github.com/sponsors/aicodedecode)** ·
**[🤝 museaicodes.com](https://www.museaicodes.com?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills)**

> **♥ Support:** [Sponsor on GitHub](https://github.com/sponsors/aicodedecode) (goal $1,000/mo) · [Featured partner $150/mo](#support--sponsorship) · ⭐ star & share.
>
> **🛡️ Safety:** originals are docs-only markdown; imports are pinned, attributed snapshots — 25 attack-execution imports removed 2026-12-27. Read any skill before installing. [SECURITY.md](SECURITY.md)

![Awesome Muse Skills catalog demo — search, open a skill, copy the SKILL.md](assets/catalog-demo.gif)

*Search 3,485 skills → open a `SKILL.md` → copy with one tap → paste into Muse.*

</div>

## Founder

Built and maintained by **[Abhit Tomar](https://www.linkedin.com/in/abhit-tomar-146a23290)** —
founder & developer ([portfolio](https://aicodedecode.github.io/portfolio/)).

| Project | What it is |
|---|---|
| **[museaicodes.com](https://www.museaicodes.com?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills)** | Independent guide hub for Meta's Muse AI — guides, referral codes, jobs, specialist kits, daily news |
| **[ProfitAI.in](https://profitai.in)** | Practical AI tools for business and creators |
| **[EditPDF](https://editpdf.profitai.in)** | Free in-browser PDF editor — nothing uploaded |
| **[Dayfolio](https://play.google.com/store/apps/details?id=com.profitai.dayfolios)** | Offline-first daily planner / journal app for Android |
| **[FogClear (FogSight)](https://aicodedecode.github.io/fogclear/)** | Real-time on-device fog & low-light camera enhancement ([source](https://github.com/aicodedecode/fogclear)) |

Follow: [LinkedIn](https://www.linkedin.com/in/abhit-tomar-146a23290) ·
[GitHub @aicodedecode](https://github.com/aicodedecode) ·
[Telegram @museaicode](https://t.me/museaicode) ·
[Instagram @museaicodes](https://www.instagram.com/museaicodes)

> 🙏 **Thank you to our contributors** — 28 community PRs merged on 2026-12-27 after safety
> recheck, taking originals to 950. New here? A referral code toward a promotional token offer
> (up to 1 billion tokens; eligibility and amounts vary — confirm current terms in the app) is on
> the [museaicodes.com codes board](https://www.museaicodes.com/codes?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills).

## Contents

- [What are Muse skills?](#what-are-muse-skills) · [Compatibility](#compatibility--honest-labels)
- [Contributors](#contributors) · [Changelog](CHANGELOG.md) · [Cite this project](CITATION.cff)
- [Quickstart](#quickstart) · [Install with skills.sh](#install-with-skillssh)
- [Catalog — 950 originals, 36 categories](#catalog) · [Most used — start here](#most-used--start-here) · [New & community](#new--community)
- [Curated imports — 2,535](#curated-imports--2535-skills-from-the-ecosystem)
- [Safety](#safety--read-this-before-installing-anything)
- [Support & sponsorship](#support--sponsorship)
- [More from museaicodes.com](#more-from-museaicodescom)
- [Contributing](#contributing) · [Ecosystem links](#ecosystem-links) · [Roadmap](#roadmap)

## What are Muse skills?

A skill is a portable markdown file (`SKILL.md`) that teaches an AI assistant a reusable workflow: when to trigger it, what steps to follow, and what good output looks like. Skills use the open Agent Skills format — YAML frontmatter (`name` + `description`) followed by markdown instructions — so the same skill works across assistants that support the format, including Meta's Muse.

## Compatibility — honest labels

Muse-first, portable second. We only claim what we can support:

| Agent / tool | Status | How to use |
|---|---|---|
| Meta Muse | **Primary** | Paste `SKILL.md` into chat (see Quickstart) |
| Claude Code, Cursor, Codex, Gemini CLI, Antigravity | **Format-compatible** via skills.sh | `npx skills add aicodedecode/awesome-muse-skills --skill <name>` |
| Other SKILL.md agents | **Manual copy** | Copy the folder / file where your tool expects skills |
| Anything else | **Not yet tested** | Read first; adapt triggers and tool names |

"Format-compatible" means the open Agent Skills format installs there — it is not a
guarantee every skill's workflow fits every agent. Muse-specific skills say so in
their description.

## Quickstart

No installers, no packages. Meta's Muse doesn't have an official skill-install flow yet, so using a skill takes seconds right in chat:

1. **Open the skill** — on the [website catalog](https://aicodedecode.github.io/awesome-muse-skills/) or on GitHub at `skills/<name>/SKILL.md`.
2. **Paste the `SKILL.md` content into a chat with Muse**, and add: *"Please use this skill whenever I ask about \<topic\>. Remember it for our future conversations."*
3. **That's it.** A skill is just text instructions — Muse follows them for relevant tasks, and you approve anything it does.

New to skills? Start with [`getting-started-with-muse-skills`](skills/getting-started-with-muse-skills/SKILL.md), which explains the format and the workflow in full. When Meta ships native skill support, these `SKILL.md` files are already in the right format.


## Install with skills.sh

Every original skill in `skills/` follows the open Agent Skills format, so the catalog is installable with the [skills.sh](https://skills.sh) CLI into Claude Code, Cursor, Codex and other supported agents:

```bash
# Pick skills interactively
npx skills add aicodedecode/awesome-muse-skills

# Install one skill by name
npx skills add aicodedecode/awesome-muse-skills --skill gsc-performance-report
```

Featured originals: `getting-started-with-muse-skills`, `gsc-performance-report`, `referral-code-batch-intake`, `news-batch-publish`, `reusable-checkout-setup`, `scheduled-approval-gate`, `watermark-row-ingest`.

Browse the curated directory with copy-ready install commands at [museaicodes.com/agent-skills](https://www.museaicodes.com/agent-skills). Always read a skill before installing it — a skill is instructions your agent will follow.

## Catalog

**950 original skills across 36 categories.** Browse and search them all on the [website catalog](https://aicodedecode.github.io/awesome-muse-skills/) — the table below is a category-level summary.

### Most used — start here

Demand-led picks (December 2026): the workflows people search for and install most,
matched to this catalog. **Original** = written here, docs-only. **Curated import** =
pinned snapshot from the ecosystem, attributed — not ours; read its licence in its folder.
Install originals with `npx skills add aicodedecode/awesome-muse-skills --skill <name>`.

| Skill | Source | Why it is featured |
|---|---|---|
| [`skill-first-router`](skills/skill-first-router/SKILL.md) | Original | Find/install-skills is the most-installed category (4.93M) — routes every task to a matching skill first, with safety vetting |
| [`frontend-design`](skills-imported/frontend-design/SKILL.md) | Curated import (licence in folder) | Highest-demand design skill (~1.30M installs) — distinctive UI direction, typography, anti-template choices |
| [`web-design-guidelines`](skills-imported/web-design-guidelines/SKILL.md) | Curated import (author: Vercel) | Design/accessibility review demand above 1M installs — audit UI against web interface guidelines |
| [`react-best-practices`](skills/react-best-practices/SKILL.md) | Original | Our take on the proven 1M-install React/Next.js quality category |
| [`planning`](skills/planning/SKILL.md) | Original | Planning-before-coding (grill-me class, 1.77M) — settle decisions before building |
| [`tdd-pro`](skills/tdd-pro/SKILL.md) | Original | Test-driven development, a ~1.3M-install workflow — red, green, refactor with behaviour tests |
| [`remotion-best-practices`](skills-imported/remotion-best-practices/SKILL.md) | Curated import (author: remotion-dev) | Video-with-code is a hottest category (~1.17M) — Remotion rules for React video |
| [`seo-site-auditor`](skills/seo-site-auditor/SKILL.md) | Original | Commercially useful SEO audit, aligned with museaicodes.com practice |
| [`copywriter`](skills/copywriter/SKILL.md) | Original | Copywriting is the leading marketing-skill demand — one clear promise, testable headlines |
| [`skill-creator`](skills/skill-creator/SKILL.md) | Original | The meta-skill: draft, test and package your own `SKILL.md` |
| [`supabase-pro`](skills/supabase-pro/SKILL.md) | Original | Database demand is substantial — Supabase auth, RLS, migrations done safely (see also [`postgres-pro`](skills/postgres-pro/SKILL.md)) |
| [`threejs-for-the-web`](skills/threejs-for-the-web/SKILL.md) | Original ⭐ | Differentiated original — Three.js beyond games: heroes, product viewers, data viz, maps/globes, shaders, performance, accessibility |

Install counts are skills.sh-derived snapshots checked 2026-12-27; they measure reach,
not quality, and bundle installs inflate some figures.

### New & community

Newest additions and contributor highlights (December 2026), kept separate from the
demand-led list above:

| Skill | What it does |
|---|---|
| [`muse-memory`](skills/muse-memory/SKILL.md) | Search, cite, audit and lint Muse's native Markdown memories (`MEMORY.md`, daily notes, people pages) |
| [`skill-catalog-health-check`](skills/skill-catalog-health-check/SKILL.md) | Audits a `SKILL.md` catalog and its indexes for drift, identity collisions, attribution gaps and safety-surface mismatches |
| [`browser-game-prototype`](skills/browser-game-prototype/SKILL.md) | Turns a game idea into a playable single-file HTML5 prototype |
| [`github-profile-diy`](skills/github-profile-diy/SKILL.md) | DIY GitHub profile — animated avatar GIF, typing SVG, badges, stats cards, contribution snake |
| [`chess-analyzer`](skills/chess-analyzer/SKILL.md) | Photograph a handwritten chess scoresheet, get a Stockfish review with kid-friendly coaching |
| [`salon-no-show-deposit`](skills/salon-no-show-deposit/SKILL.md) | Calculates yearly no-show losses for salons/clinics and drafts a warm deposit policy |
| [`study-planner`](skills/study-planner/SKILL.md) | Weekly study plans with spaced repetition, revision plans and exam timetables |

### Bundle: Anti-Slop Design Stack

Say goodbye to AI slop — one job, one pick instead of ten overlapping design
skills: landing art direction (`design-taste-frontend`), self-review
(`impeccable`), UX rules (`ui-ux-pro-max`), motion polish (`emil-design-eng`),
always-on filter (`antislop`), official baseline (`frontend-design`), plus
evaluated upstream picks for brand pages, dashboards and moodboard-first work,
and one labelled vendor resource. Full map, honest labels and workflow:
[`bundles/anti-slop-design-stack/`](bundles/anti-slop-design-stack/README.md) ·
guide at [museaicodes.com](https://www.museaicodes.com/agent-skills/anti-slop-design-stack).

Plus 42 community skills merged from 28 contributor PRs in December 2026 — thank you to every contributor. ♥ [Sponsor the project](https://github.com/sponsors/aicodedecode) to keep the catalog reviewed and growing.

| Category | Skills | Scope |
|---|---|---|
| ai-maestro | 7 | Agent fleet management — planning, memory search, agent messaging, docs search, code-graph query |
| ai-research | 146 | LLM & agent R&D — frameworks, RAG, evals, alignment, model and inference-provider guides |
| analytics | 1 | Product analytics with Google Analytics 4 |
| audio | 1 | Audio cleanup and loudness |
| business-marketing | 51 | Marketing & business playbooks — SEO, content, growth, sales, PR, finance |
| career | 21 | Career tooling — resumes, interviews, negotiation, leadership |
| creative-design | 37 | Design practice — UI/UX, brand, typography, illustration, handoff |
| curviate | 9 | SaaS platform operations — onboarding, APIs, automations, analytics (vendor-neutral) |
| database | 13 | Databases — SQL/NoSQL modeling, tuning, ORMs, MCP access patterns |
| design | 2 | Design direction and visual craft |
| development | 213 | Software engineering — languages, frontend, backend, DevOps, data/AI, practices |
| document-processing | 18 | Document workflows — PDF, Office formats, OCR, parsing, translation |
| doordash | 5 | On-demand delivery & ordering platform patterns (vendor-neutral) |
| education | 1 | Study and learning systems |
| enterprise-communication | 34 | Team communication — chat, email, SMS, meetings, webinars, incident comms |
| everyday-assistant | 20 | Everyday life with a personal AI assistant — briefings, inbox, calendar, travel, meals, habits, reviews |
| genealogy | 1 | Genealogy research methodology |
| git | 3 | Git mastery — branching, commit messages, worktrees |
| marketing | 1 | Ethical social-media scraping patterns |
| media | 9 | Media processing — image, video, audio, FFmpeg, Pillow |
| muse | 5 | Muse-specific — getting started with skills on Meta's Muse assistant |
| open-banking-io | 1 | Open-banking concepts — AIS/PIS flows, consent, PSD2 |
| operations | 6 | SRE & operations — SLOs, incidents, on-call, runbooks, chaos engineering |
| pocketbase | 6 | PocketBase backend — auth, realtime, migrations, hooks, deploy |
| productivity | 56 | Productivity systems — notes, tasks, focus, OS tooling, workspaces |
| railway | 12 | PaaS deployment patterns — deploys, managed data, networking, cost control (vendor-neutral) |
| research | 1 | Research and proof workflows |
| scientific | 135 | Scientific computing — life sciences, physical sciences, research communication |
| security | 51 | App & infra security — AppSec, SOC, identity, network, GRC (defensive framing) |
| sentry | 6 | Application observability — error tracking, performance, alerts, releases (vendor-neutral) |
| sports | 2 | Statistical sports match-prediction methodology |
| utilities | 12 | Everyday utilities — QR, regex, JSON, UUID, cron, diff |
| video | 7 | Video workflows — editing, screen recording, subtitles, thumbnails |
| web-data | 5 | Web data extraction — scraping, browser automation, SERP APIs |
| web-development | 30 | Modern web development — frameworks, UI, auth, performance, accessibility |
| workflow-automation | 22 | Automation — n8n, GitHub Actions, GitOps, platform APIs, skill curation |

Every skill is an original work: `skills/<name>/SKILL.md` with `name`, `description`, and `category` frontmatter, validated by `scripts/validate.py`. The machine-readable index is [`skills.json`](skills.json).

## Curated imports — 2,535 skills from the ecosystem

Alongside the originals, this repo republishes **2,535 curated third-party skills** in [`skills-imported/`](skills-imported/), with per-skill attribution (source repo + license) in [`skills-imported.json`](skills-imported.json) and on every skill's page on the website. Imports are pinned snapshots (nothing auto-updates from upstream) and are scanned with `scripts/audit-safety.py` for exfiltration endpoints, pipe-to-shell installers, credential-store access, and prompt-injection phrasing; permissive licenses (MIT / Apache-2.0) are preserved per skill. Some imports ship upstream helper scripts — read before running, as with any third-party code.

Notable sources include [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (264 role-based skills — sales, finance, legal, marketing, data, engineering and more — adapted for Muse AI), [affaan-m/ECC](https://github.com/affaan-m/ECC) (design taste, video, content, research, build quality), [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (frontend design commands + craft floor), [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills) (AI media generation), [emilkowalski/skills](https://github.com/emilkowalski/skills) (animation & UI craft), [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills), [openai/skills](https://github.com/openai/skills), and hundreds more open-source collections. Where the original source couldn't be determined from the skill file, the entry is marked as a curated import — the full original text is preserved so you can trace it.

> **License note:** original skills in `skills/` are MIT (this repo). Imported skills in `skills-imported/` keep **their own original licenses** — check the attribution line on each skill before reuse.

## Safety — read this before installing anything

Skills are instructions your agent will follow, so **read any skill before
using it, wherever it comes from**. Originals in `skills/` are docs-only
(markdown, no scripts or installers). Imports are pinned snapshots — they
do not auto-update when upstream changes, and any refresh must pass
`python3 scripts/audit-safety.py` before it lands. On 2026-12-27 we
re-audited every file, removed 25 attack-execution / credential-export
imports, and rewrote pipe-to-shell installer instructions to
download-inspect-run. Full method, findings, removal list, and honest
limits: **[SECURITY.md](SECURITY.md)**.

## Ecosystem links

Collections worth knowing that are **not** copied here (linked for reference):

- **[anthropics/skills](https://github.com/anthropics/skills)** — Anthropic's official Agent Skills reference (document skills, creative tools, the Agent Skills spec).
- **[davila7/claude-code-templates](https://github.com/davila7/claude-code-templates)** — the 800+ skill catalog behind [aitmpl.com](https://www.aitmpl.com/skills/), installable via CLI.
- **[harshsinghmp/skills](https://github.com/harshsinghmp/skills)** — community aggregator hub syncing 170+ agent skills from multiple upstreams, installable via `npx skills add`.
- **[vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)** — Vercel's official skills for React and web-design best practices.
- **[google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills)** — Google's official Gemini skills.
- **[openai/skills](https://github.com/openai/skills)** — OpenAI's skills catalog for Codex agents.
- **[microsoft/skills](https://github.com/microsoft/skills)** — Microsoft's official skills (Azure, enterprise dev patterns).
- **[huggingface/skills](https://github.com/huggingface/skills)** — Hugging Face's official skills for models, datasets, and inference.

## Roadmap

- [x] Complete original catalog — 907 skills across 31 categories (done 2026-09-26)
- [x] Curated imports — third-party skills republished with attribution (1,485 done 2026-09-27; +264 from `anthropics/knowledge-work-plugins` done 2026-10-10; +825 from VoltAgent/awesome-agent-skills sources done 2026-12-05; 25 attack-execution imports removed in the 2026-12-27 safety audit, leaving 2,535)
- The [website catalog](https://aicodedecode.github.io/awesome-muse-skills/) — browse, search, and preview skills online (live)
- Community submissions — see [CONTRIBUTING.md](CONTRIBUTING.md)

## Contributors

Top contributors by commits on `main` (2026-12-27, merge commits included) — thank you:

| Contributor | Commits |
|---|---:|
| aicodedecode (maintainer) | 42 |
| 小羊 | 15 |
| wobuliangren | 13 |
| Muse | 8 |
| Jonathan Cruzate | 7 |
| lis022892-dot | 5 |
| Abhit tomar | 4 |
| oaze-aigc · foxxwaldo · Saganaki77 | 3 each |
| Velu Murugan | 2 |

Plus every author of the 28 community PRs merged 2026-12-27 (42 skills) and the
upstream authors of curated imports, credited per skill in `skills-imported.json`.
Full list: [GitHub contributors](https://github.com/aicodedecode/awesome-muse-skills/graphs/contributors).
New here? Start with a [good first issue](https://github.com/aicodedecode/awesome-muse-skills/labels/good%20first%20issue)
— see [CONTRIBUTING.md](CONTRIBUTING.md#good-first-issues).

## Contributing

We welcome new skills and improvements! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first — every submission must pass `scripts/validate.py` and the safety rules.

Ways to contribute:

- ✨ **Add a skill** — write an original `SKILL.md` following the format guide and open a PR.
- 🐛 **Fix or improve** an existing skill — corrections, clearer steps, better examples.
- 💡 **Suggest ideas** — open an issue describing a skill you'd like to see.
- ⭐ **Star the repo** — the simplest contribution of all; it helps others find the project.

Questions? Open an issue — every one gets an answer.

## Support & sponsorship

hey, i'm **Abhit Tomar** — i build this catalog (950 original skills, 3,485 total, just crossed 965 stars) and its sister site [museaicodes.com](https://www.museaicodes.com), plus [ProfitAI.in](https://profitai.in), [EditPDF](https://editpdf.profitai.in), Dayfolio and FogClear. Everything here is free to use, maintained independently and in the open.

**Why sponsor?** Keeping this catalog good is a lot of work: writing and reviewing skills, safety-auditing imports (25 attack-execution skills removed in the last audit — method in [SECURITY.md](SECURITY.md)), rechecking contributor PRs before merge, and testing every new Muse feature the day it drops. Hosting, domains and tokens add up too.

Sponsoring helps me:

- keep awesome-muse-skills maintained, safety-reviewed and free for everyone
- test new Muse features and models on launch day, and turn them into skills + guides
- review community PRs properly instead of letting them pile up
- keep museaicodes.com fast and updated daily — guides, codes, jobs, news
- cover hosting, domains, subscriptions and better hardware for demos

**Goal: $1,000/month** — that covers running costs and lets me spend real time on this. If a skill from here saved you time, a sponsor means a lot :)

Ways to support us financially:

- **Sponsor on GitHub** — [github.com/sponsors/aicodedecode](https://github.com/sponsors/aicodedecode) is live: monthly or one-time, straight through your GitHub account. Sponsors get credited here and on museaicodes.com.
- **Sponsor the project directly** — for featured placement or funding enquiries, email [aiprofit.in@gmail.com](mailto:aiprofit.in@gmail.com).
- **Buy a featured placement** — pin your Muse referral code at the top of the museaicodes.com codes board: [$5/week](https://rzp.io/rzp/JuTRXEl), [$15/month](https://rzp.io/rzp/Museaicode1month), or [$30 until 30 redemptions or 60 days](https://rzp.io/rzp/CkDs8gC). Details: [museaicodes.com/pricing](https://www.museaicodes.com/pricing).
- **Star and share** — free, and genuinely helps: stars are how new users discover the catalog.

**Sponsor tiers** (monthly, via [GitHub Sponsors](https://github.com/sponsors/aicodedecode) or email enquiry above):

| Tier | Price | What you get |
|---|---|---|
| Supporter | $10/mo | Name listed in this README |
| Sponsor | $50/mo | Logo/name in README + museaicodes.com footer mention |
| Featured partner | $150/mo | README + site placement, one featured code slot included |

Every contribution goes to hosting, review time, and new skills — thank you.

## More from museaicodes.com

Free resources from the sister site — no signup needed:

- 🎟️ **[Muse referral codes](https://www.museaicodes.com/codes?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills)** — community board of working invite codes, checked and deduped. Featured placement: [pricing](https://www.museaicodes.com/pricing?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills).
- 💼 **[Muse & AI jobs](https://www.museaicodes.com/jobs?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills)** — live roles from companies hiring for Muse and AI-agent skills.
- 🧰 **[15 specialist kits](https://www.museaicodes.com/prompts/specialist-kits?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills)** — ready-made Muse setups for founders, creators, developers, students and more.
- ▶️ **[80 task starters](https://www.museaicodes.com/prompts/task-starters?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills)** — copy-paste first tasks, by category.
- 🪝 **[50 Muse hooks](https://www.museaicodes.com/prompts/muse-hooks?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills)** — original first lines for reels, X, LinkedIn and website headings.
- 🎨 **[Image & video prompts](https://www.museaicodes.com/prompts/muse-image-video-prompts?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills)** — 40 original prompts with copy buttons.
- 📚 **[Guides](https://www.museaicodes.com/guides?utm_source=github&utm_medium=readme&utm_campaign=awesome-muse-skills)** — pricing, availability by country, setup and troubleshooting, kept current.

**Install any skill in this repo:**

```bash
npx skills add aicodedecode/awesome-muse-skills --skill threejs-for-the-web
```

⭐ **Star this repo** and follow [@aicodedecode](https://github.com/aicodedecode) so new skills reach you. Daily AI news: [Telegram @museaicode](https://t.me/museaicode) · [Instagram @museaicodes](https://www.instagram.com/museaicodes).

## Founder & follow

**[Abhit Tomar](https://www.linkedin.com/in/abhit-tomar-146a23290)** — founder & developer of
museaicodes.com, ProfitAI.in, EditPDF, Dayfolio and FogClear (full list at the top).
Follow: [LinkedIn](https://www.linkedin.com/in/abhit-tomar-146a23290) ·
[Telegram](https://t.me/museaicode) · [Instagram @museaicodes](https://www.instagram.com/museaicodes) ·
[GitHub @aicodedecode](https://github.com/aicodedecode) ·
[♥ Sponsor](https://github.com/sponsors/aicodedecode)

*Keywords: awesome list, awesome-list, claude skills, agent skills, ai skills, ai agents, llm skills, meta muse, meta ai, personal ai assistant, prompt engineering, productivity, skill.md, agent skills format*

## Disclaimer

This is an **unofficial community project**. It is not affiliated with, endorsed by, or sponsored by Meta. "Muse" is a trademark of Meta Platforms, Inc. Original skills in `skills/` are shared under the MIT license; imported skills in `skills-imported/` belong to their respective owners under their own licenses (see each skill's attribution line). Third-party collections linked above belong to their respective owners under their own licenses.
