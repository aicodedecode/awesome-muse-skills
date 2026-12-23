---
name: gsc-performance-report
description: Turn a Google Search Console export into a prioritized fix plan — striking-distance queries, intent clusters with copy-paste regex, cannibalization, and CTR-vs-ranking diagnosis. Use when analysing GSC data or planning SEO fixes.
category: business-marketing
---

# Search Console Performance Report

## Overview

A Search Console export is not a report. This skill turns the raw export into a decision: which pages have a title/snippet problem, which have a ranking problem, which queries are one push from page one, and what to fix first. It works from an exported CSV/zip or from live Search Console views.

## When to use

- The user shares a Search Console export and asks what it means
- Planning SEO work for a site with real impressions but weak clicks
- Checking whether recent content or title changes moved anything

## Workflow

### 1. Read the whole export first

- Inventory every property and host in the export before analysing any one of them. Split hosts and subdomains can cannibalize each other, and a report on one host alone hides that.
- State the export date range and totals (impressions, clicks, CTR, average position) per property.
- Treat the export as a snapshot ending on its last date. Content published after that date is too fresh to judge, not a failure.

### 2. Cover every slice in the first report

- Top queries and top pages with impressions, clicks, CTR and position; separate brand from non-brand queries.
- Name pages with high impressions and near-zero clicks separately from pages that rank poorly. The first group is a title/snippet problem; the second is a ranking problem. They need different fixes.
- Break performance down by content type or section (articles, tools, hubs, guides) with page counts beside impressions and clicks. A section can hold most pages and almost no clicks while one tool carries the site.
- Devices and countries; call out irrelevant geography with impressions and no clicks so it is not mistaken for an audience.
- Striking-distance queries and pages at positions 4–10 with low CTR — title and meta work there pays back fastest.
- Map cannibalization wherever two URLs or two hosts chase the same query, with split impressions and clicks for each.

### 3. Cluster queries by intent with regex

- Group queries into intent clusters with regular expressions matched to the site: brand, question intent, pricing intent, country intent, and the site's money intent.
- Give each cluster clicks, impressions, CTR and position, ranked by value. The revenue-intent cluster can matter more than the biggest-impressions cluster.
- Include the copy-paste regex for each cluster so the user can reproduce the view in Search Console.
- Add a long-tail cluster (four or more words) when the export supports it.

### 4. Add demand context beyond the export

- Check Google Trends for priority clusters before recommending content or consolidation; seasonality shapes the order of work.
- Note where an AI Overview or rich result likely steals clicks from a well-ranked cluster instead of blaming the title alone.
- Keep Search Console facts, Trends signals and your inference labelled as different things.

### 5. Close with a fix plan the user can approve in one word

- End the first report with a prioritized fix list; do not wait to be asked.
- Group fixes into batches by scope, stating pages touched, expected gain and risk per batch.
- Name decisions that are the user's call (consolidating hosts, retiring a URL) separately from fixes that need only a go-ahead.
- Publish nothing from the report until the user picks a batch.

## Common pitfalls

- Reporting totals without the striking-distance list — that list is where the money is.
- Comparing a partial period against a full one and calling it growth or decline.
- Recommending new content for a query an existing page already ranks for (cannibalization you create yourself).
