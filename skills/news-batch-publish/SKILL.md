---
name: news-batch-publish
description: Publish a daily news batch cleanly — chronological timeline ordering you re-sort yourself, entry schema checks, site-wide fact sweeps, build exit-code honesty, and pushed-vs-live verification. Use when shipping dated news/timeline updates to a website.
category: workflow-automation
---

# News Batch Publish

## Overview

Daily news batches fail in boring ways: items out of chronological order, a missing field breaking the build, a changed fact updated on the obvious pages but stale in FAQs and tables, and "published" claimed when only a push happened. This skill is the checklist that prevents each one.

## When to use

- Publishing a day's news stories plus a timeline/digest page
- A batch changes a site-wide fact (availability, pricing, dates, counts)
- Verifying a batch is actually live, not just committed

## Workflow

### 1. Draft in chronological order

- Draft only after the stories for the day are approved.
- Sort timeline items Morning, then Afternoon, then Evening — and re-sort the draft file yourself before publishing. Never trust a claim that a draft is chronological.
- Verify each time label against the story itself; a label can sit in the right order and still name the wrong part of the day.

### 2. Check each entry and the build

- Give every entry its full schema (date, slug, title, summary, source name, source URL, tags). Know which missing field breaks your build — usually tags — and check it before building.
- When a batch changes a site-wide fact, grep the whole repo for the old value and its older forms, including FAQ answers, tooltips and quiz content, before committing.
- Reconcile structured surfaces against the headline claim: table rows, checker lists and guide tables must add up to the headline count. A grep cannot catch a row that contradicts it.
- Also search for claims the new fact makes incomplete, not only claims that contradict it. A line can stay literally true and still mislead once the surrounding fact changes. Update it in the same pass or flag it as a named open item.
- Run the full build and capture the exit code from the build command itself, not from a pipe — `build | tail` reports tail's success, not the build's.
- Never push a batch that has not built cleanly.

### 3. Publish and verify live

- Commit the batch and its timeline as one unit.
- Treat push, deploy and live as three separate states when the host is not git-connected. A push starts no deployment on its own.
- Fetch the live news page and timeline after deployment and confirm every story renders. Fetch again before calling a page stale — a first fetch can hit a stale CDN edge.
- Hold any announcement (newsletter, social digest) until the page is verified live; a local data entry is not proof of publication.
- Report pushed, deploying and live-verified separately, with commit, live URLs and item count.
- Hold unapproved batches as held and name them held, instead of reporting them as published. Publish older approved batches before newer ones so pages stay in date order.

## Common pitfalls

- Trusting a worker's or draft's "chronological" claim without reading top to bottom.
- Updating the headline fact but not the table that must sum to it.
- Announcing to subscribers before the live page serves the batch.
