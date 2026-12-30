---
name: daily-news-radar
description: "Run a daily news sweep with editorial profiles: per-beat rubrics, 0-10 scoring with thresholds and quotas, dedupe against published coverage, source watermarks, leads verified against named sources, and a human approval gate before anything publishes. Use when building or operating a daily digest, timeline, or news watch for a site or channel."
category: workflow-automation
---

# Daily News Radar

A daily sweep fails in two directions: noise crowds out the lead story, or
one loud beat fills the whole digest. The fix is editorial structure decided
before the sweep runs — profiles, scores, quotas — plus a human approval
gate at the end. This skill is that structure. It is a workflow, not a
scraper: sources are public feeds and search results you read, never
logged-in accounts, cookies, or paid scraping services.

## 1. Write an editorial profile per beat

Split coverage into beats (for an AI-news site: lead topic, AI labs, big
tech, apps, gadgets, policy and security). For each beat write a short
profile before you need it:

- **What belongs** — the story shapes this beat exists to catch.
- **What does not** — rumours without a named source, vendor benchmark
  claims presented as fact, celebrity angles on technical figures.
- **Primary sources** — the official channels checked first, every run.
- **Output shape** — headline, two-to-three-sentence summary, source name
  and URL, date, one tag.

Profiles are markdown you maintain. When a sweep makes a bad call, fix the
profile, not just that day's draft.

## 2. Score every candidate 0–10

Score against the beat profile, not gut feel:

- **Impact** (0–4): does it change what readers can do, pay, or access?
- **Novelty** (0–3): genuinely new, or an increment on yesterday's story?
- **Evidence** (0–3): primary source and named reporting score high;
  single-source or social-only claims score low and are labelled as such.

Set a threshold per beat (the lead beat lower, gadgets higher) and keep
only candidates at or above it. Record the score in the draft so the
approver can see why an item made the cut.

## 3. Quota-balance the digest

Cap each beat (for example: lead unlimited, labs 3, big tech 2, apps 2,
gadgets 1, policy 2) and aim for a total a reader finishes — roughly
three to eight items. Quotas stop one noisy beat from becoming the whole
day. If nothing clears the threshold, publish nothing; a quiet day stays
quiet rather than filling with filler.

## 4. Dedupe against published coverage

Before drafting, check candidates against what you already published
(search your archive or index). A follow-up is only new if it changes the
facts; when it corrects an earlier item, say so in the new item and link
the old one. Topic-level dedupe matters too: three outlets reporting the
same launch is one story with the strongest source cited.

## 5. Watermark every recurring source

For feeds and channels you check daily, store the last-seen item ID or
timestamp. Each run reads only newer items, then advances the watermark.
Keep a small source registry: name, URL, watermark, last successful check,
failure count. A source that fails three runs in a row gets flagged in the
report instead of silently going dark.

## 6. Leads are not sources

Social posts, aggregators, and trending pages are leads. Verify every
candidate against a named publication or the primary source before
drafting, and cite that source — never the lead. Label uncertainty in the
item itself: "reported by X, not yet confirmed by the company."

## 7. Approval gate before publishing

The sweep produces a draft digest with scores, sources, and a proposed
timeline. A human approves, edits, or holds it. Nothing auto-publishes.
Held batches stay held and are named as held in the next report, oldest
first, so the queue never silently grows.

## 8. Timeline output shape

When three or more items clear the bar, also draft a day timeline:
entries ordered Morning, Afternoon, Evening by when the story broke
(honest labels, never invented timestamps), each with headline, one-to-two
line summary, source, and tag. Re-sort the draft yourself and assert the
order before publishing — never trust a claim that it is chronological.

## Guardrails

- No scraping behind logins, no cookie reuse, no circumventing paywalls or
  regional availability. Public feeds, official channels, and search only.
- No invented stats, dates, quotes, or capabilities. Vendor claims are
  labelled as the vendor's own numbers.
- Summaries are written in your own words with a link to the source;
  never republish article bodies.
- Report pushed, deployed, and live-verified as separate states.
