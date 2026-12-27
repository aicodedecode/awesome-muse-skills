# X Growth Stack

One job, one pick, for growing on X (Twitter) **without scraping**: research
what your niche is talking about, break down posts that worked, write hooks
and posts in your own voice, design the visuals, publish on a calendar, and
measure with your own numbers. Scout → Breakdown → Writer → approve before
publishing.

The honest constraint first: Muse does not have live X search. This stack
never pretends otherwise. Safe data routes only — your own X archive export,
the official X API if you have access, RSS/news sources you choose, and posts
you paste in yourself. No scraping tools, no cookie/session exporters, no
auto-engagement, no invented metrics. If a number cannot be seen in data you
supplied, the stack does not claim it.

Every pick below was verified against the catalog on 2026-12-27.

## The stack

| Job | Pick | Where it lives | Label |
|---|---|---|---|
| Signal without the timeline: RSS/news triage | `rss-reader-pro` | [`skills/rss-reader-pro`](../../skills/rss-reader-pro/SKILL.md) | Original |
| Niche & competitor research | `market-researcher` | [`skills/market-researcher`](../../skills/market-researcher/SKILL.md) | Original |
| Pillars, calendar, measurement framework | `content-strategist` | [`skills/content-strategist`](../../skills/content-strategist/SKILL.md) | Original |
| Hooks, posts, threads, CTAs | `copywriter` | [`skills/copywriter`](../../skills/copywriter/SKILL.md) | Original |
| De-AI the draft before posting | `humanizer` | [`skills-imported/humanizer`](../../skills-imported/humanizer/SKILL.md) | Curated import |
| Visuals: cards, carousels, covers | `social-media-designer` | [`skills/social-media-designer`](../../skills/social-media-designer/SKILL.md) | Original |
| Video posts | Creator Video Stack | [`bundles/creator-video-stack`](../creator-video-stack/README.md) | Bundle (originals + imports, labelled there) |
| Calendar, posting, performance routine | `social-media-manager` | [`skills/social-media-manager`](../../skills/social-media-manager/SKILL.md) | Original |
| Analytics from your own export | `marketing-analyst` | [`skills/marketing-analyst`](../../skills/marketing-analyst/SKILL.md) | Original |

### External resources (not imported, not ours)

These are apps and upstream projects, listed as resources with honest labels.
Install from their authors, read before running, check their licences.

| Resource | What it is | Label |
|---|---|---|
| [last30days-skill](https://github.com/mvanhorn/last30days-skill) | Research recent discussion across platforms — proven demand; use only through routes its author supports and platform terms allow | Upstream resource · not imported |
| [changedetection.io](https://github.com/dgtlmoon/changedetection.io) | Watch public pages you choose for changes (pricing, launches, docs) | Upstream resource · not imported |
| [Postiz](https://github.com/gitroomhq/postiz-app) | Schedule your own approved drafts; scheduling your own posts is the safe end of automation | Upstream resource · not imported |

Deliberately **not** in this stack: X/TikTok/Instagram scrapers, viral
trackers that estimate metrics they cannot see, cookie exporters, and
auto-like/auto-reply tools. They breach platform terms, risk your account,
and produce numbers you cannot trust.

## Workflow

1. **Scout with sources you control.** `rss-reader-pro` turns feeds you
   chose into a daily signal brief; `market-researcher` maps the niche and
   competitors from public pages and material you supply. Paste in posts you
   want studied — the stack analyzes what you bring, it does not go and
   scrape it.
2. **Break down before you imitate.** For a post that worked, ask what job
   the hook did, what proof it carried, and what structure held it — then
   write your own angle on your own material. Structure is learnable;
   wording is theirs.
3. **Write the hook first.** `copywriter` for the first line and the
   promise; `content-strategist` keeps posts inside pillars so a viral
   outlier does not drag the account off-topic. Run drafts through
   `humanizer` so they sound like you, not like a model.
4. **Package it.** `social-media-designer` for the card or carousel;
   video posts go through the Creator Video Stack. Text-only is fine when
   the idea is the visual.
5. **Approve, then schedule your own drafts.** Nothing auto-posts and
   nothing auto-engages. You approve every post; a scheduler (your own
   drafts only) is optional convenience, not a growth hack.
6. **Measure with your own numbers.** Export your X analytics/archive and
   let `marketing-analyst` find which pillars, hooks and formats actually
   earned saves, replies and follows. Feed that back into step 1. Never
   report reach or saves you cannot see in your own data.
7. **Read before you install.** Imports here are pinned snapshots with
   attribution; scripts in any skill should be read before running — see
   [`SECURITY.md`](../../SECURITY.md).

## Honest labels

- **Original** = written in this repo, docs-only markdown, MIT (see
  [`LICENSE`](../../LICENSE)).
- **Curated import** = pinned snapshot in this repo, attributed, not ours;
  it keeps its upstream licence — check the attribution in its folder and in
  [`skills-imported.json`](../../skills-imported.json) before reuse.
- **Upstream resource** = external project, linked only, nothing vendored;
  its licence and terms are its author's. No payment was received for any
  listing here, and no pick was placed commercially.

Guide version with the full workflow:
[museaicodes.com/agent-skills/x-growth-stack](https://www.museaicodes.com/agent-skills/x-growth-stack)

♥ [Sponsor the project](https://github.com/sponsors/aicodedecode) · Built by
[Abhit Tomar](https://www.museaicodes.com) · Live catalog counts:
[`stats.json`](../../stats.json).
