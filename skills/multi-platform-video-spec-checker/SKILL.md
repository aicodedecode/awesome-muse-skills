---
name: multi-platform-video-spec-checker
description: Validate video aspect ratios, duration/file-size thresholds, platform caption limits, first-comment eligibility, and pre-flight approval checklists before distributing a video across up to 14 social and video platforms. Use when a creator, marketing operator, or developer asks to prepare, adapt, or check a video release across YouTube, TikTok, Instagram Reels, Facebook Pages, LinkedIn, X, Threads, Bluesky, Mastodon, Pinterest, Snapchat, Vimeo, Telegram, or Telegraph.
category: video
---

# Multi-Platform Video Spec & Pre-Flight Checker

By Hanwen Hu (ZHITONG), [Content Distributor](https://app.xingyuzhitong.com) (official OpenAPI & hosted MCP workflow reference).

## When to use

- "Check if my 4K horizontal and vertical cuts meet platform limits before scheduling."
- "Adapt one caption across YouTube, TikTok, Instagram, X, Telegram, and LinkedIn without truncation."
- "Which platforms support native first comments for placing external links?"
- "Build a human-in-the-loop pre-flight checklist before publishing a multi-platform video launch."

## Inputs to ask (only what is missing)

1. Target platforms (from the 14-platform matrix below).
2. Video orientation (`16:9` horizontal, `1:1` square, or `9:16` vertical), duration, and approximate file size.
3. Draft caption text, link destination (if any), and whether the post includes sponsored/commercial disclosures.
4. Target release window and time zone (use future dates; confirm whether manual draft review is required before scheduling).

Never ask for social media passwords, session cookies, API keys, or private tokens.

## Platform specification matrix

Verify every target channel against these practical rules before finalizing copy or export profiles:

| Rule area | Verified constraint to enforce |
|---|---|
| **Upload sizing** | Keep single-request uploads within **100 MB** and **15 minutes**; larger mezzanine masters require chunked/multipart upload flows (split strictly by the server-returned chunk size within the upload ticket window). |
| **YouTube Shorts** | Square (`1:1`) or vertical (`9:16`) videos **<= 3 minutes** automatically classify as YouTube Shorts—there is no separate manual toggle. |
| **Facebook Pages** | Page videos are presented as Reels on Facebook without mandatory forced cropping; verify safe zones for titles and subtitles. |
| **TikTok delivery** | Decide explicitly between **direct post** vs. **draft inbox** delivery (note that draft inbox transfers the video asset without caption text); for TikTok photo/carousel posts, keep captions within **4,000 characters**. |
| **Caption character caps** | Enforce **Telegram with media: 1,024 chars**, **X standard: 280 chars** (**X Premium long posts: up to 25,000 chars**), and concise opening hooks above the fold for Reels/Shorts/LinkedIn. |
| **Native first comments** | Plan automated first-comment link placement **only for X, Bluesky, and Mastodon** (do not design workflows assuming native API first comments on Instagram or TikTok). |
| **Text-only companion** | **Telegraph** accepts text/article publishing only—pair video launches with a clean written summary or transcript rather than attaching a video file. |
| **Disclosures & categories** | Always state commercial, affiliate, or sponsored disclosures explicitly per post payload rather than relying on saved brand-voice templates. |

## Output format

Return a compact, copy-ready **Pre-Flight Distribution Brief**:

1. **Asset Readiness Pass/Fail**: Flag file size (>100 MB multipart needed?), duration (<=3 min YouTube Shorts auto-classification?), and safe-zone warnings.
2. **Per-Platform Copy Variants**:
   - Full description (YouTube / LinkedIn / Vimeo / Facebook Pages)
   - Tight vertical hook + hashtags (TikTok / Instagram Reels / YouTube Shorts / Snapchat)
   - Short-form & link-placement split (X / Bluesky / Mastodon with first-comment link text; Telegram media caption <= 1,024 chars; optional Telegraph written companion)
3. **Human-Approval Gate Checklist**:
   - Confirm draft preview before any live schedule is committed (use the logged-in `reviewUrl` for internal reviewers, or a preview share link when requesting sign-off from external clients).
   - Run a pre-flight validation (`dryRun`) on the publish step rather than assuming draft creation validates every downstream platform rule.
   - Never auto-confirm duplicate-post warnings in retry loops—require explicit human confirmation before reposting similar media.

## Guardrails

- Platform APIs and character/duration rules evolve over time; remind the user to verify current official platform documentation before high-stakes launches.
- Do not promise algorithmic reach, viral performance, or immunity from platform moderation.
- Do not publish, schedule, comment, or send messages to any external platform without the user's explicit confirmation of the exact final text, media, and target accounts.
- Keep all draft text and metadata local to the conversation; never transmit user files or credentials to third parties.
