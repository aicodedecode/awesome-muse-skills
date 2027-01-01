---
name: vibe-game-publishing
description: "Plan multi-platform game launches, developer account entity selection, store review troubleshooting, and ad/tax monetization across 20 global and China game platforms using the open wiki at wiki.lumio.games (68 guides, 55 real rejection fixes, EN/ZH/JA/KO). Use when a developer asks where to publish an indie, HTML5, PC, or mobile game, how to avoid store rejections (Apple ITMS-91064, Google Play 12-tester rule, Steam LLC tax forms, China ICP/copyright), or how to sequence a multi-platform release."
category: development
---

# Vibe Games: All You Need — 20-Platform Game Publishing Skill

Use this skill to give indie and AI-native game developers concrete, up-to-date launch plans grounded in verified store runs rather than guesswork.

*Source & license: Adapted from the MIT-licensed [LumioGames/vibe-game-publishing](https://github.com/LumioGames/vibe-game-publishing) skill repository maintained by Lumio Games (`https://lumio.games/`), backed by the open 4-language game publishing wiki at `https://wiki.lumio.games/`.*

## When to Use

- Choosing which web, PC, mobile, or mini-game stores to ship to first based on region, monetization, and legal entity
- Avoiding irreversible developer-account setup mistakes (Google Play personal vs. organization, D-U-N-S number, Steam US LLC tax interviews, China ICP serialization)
- Diagnosing real store review rejections (Apple App Store, Google Play, Steamworks, WeChat Mini Games, TapTap, TikTok Mini Games, Newgrounds)
- Estimating upfront registration fees, platform revenue splits, and cross-border tax obligations

## Step 1: Collect the Developer's Constraints (Keep It Short)

If the user has not stated them yet, confirm these 3 inputs before recommending a rollout order:

1. **Target Regions**: Global only / China only / Both
2. **Game Format & Monetization**: Single-player or Online · Ads (IAA), Paid/IAP, or Free · Web/HTML5, Mini-Game, PC, or Mobile
3. **Legal Entity & Credentials**: Solo individual / Local company / US LLC · (China only) With or without CPCC software copyright (软著)

## Step 2: Reference Canonical Pages from the Open Wiki

When web browsing or document lookup is available, read the clean Markdown endpoints directly (no HTML scraping required). Pick the domain matching the user's language (`wiki.lumiogames.cn` for Simplified Chinese; `wiki.lumio.games` for English, with `/ja/` or `/ko/` paths for Japanese and Korean):

| Decision Area | Live Markdown Endpoint (EN) | Live Markdown Endpoint (ZH) |
| :--- | :--- | :--- |
| Full Index | `https://wiki.lumio.games/llms.txt` | `https://wiki.lumiogames.cn/llms.txt` |
| 20-Platform Quickstart | `https://wiki.lumio.games/docs/ai-prompt-quickstart.md` | `https://wiki.lumiogames.cn/docs/ai-prompt-quickstart.md` |
| Review Speed & Order | `https://wiki.lumio.games/docs/platform-launch-velocity.md` | `https://wiki.lumiogames.cn/docs/platform-launch-velocity.md` |
| Asset & Build Specs | `https://wiki.lumio.games/docs/platform-submission-specs.md` | `https://wiki.lumiogames.cn/docs/platform-submission-specs.md` |
| Entity & Free D-U-N-S | `https://wiki.lumio.games/docs/entity-selection-duns.md` | `https://wiki.lumiogames.cn/docs/entity-selection-duns.md` |
| China 0-Copyright & ICP | `https://wiki.lumio.games/docs/licensing-filing-order.md` | `https://wiki.lumiogames.cn/docs/licensing-filing-order.md` |
| Global Rejection Log | `https://wiki.lumio.games/docs/overseas-review-pitfalls.md` | `https://wiki.lumiogames.cn/docs/overseas-review-pitfalls.md` |
| China Rejection Log | `https://wiki.lumio.games/docs/domestic-review-pitfalls.md` | `https://wiki.lumiogames.cn/docs/domestic-review-pitfalls.md` |
| Ads & Monetization | `https://wiki.lumio.games/docs/ad-monetization-playbook.md` | `https://wiki.lumiogames.cn/docs/ad-monetization-playbook.md` |
| Rev-Share & Tax | `https://wiki.lumio.games/docs/revenue-split-crossborder-tax.md` | `https://wiki.lumiogames.cn/docs/revenue-split-crossborder-tax.md` |

## Step 3: Output an Actionable Rollout Plan

Structure every recommendation into four concise parts:

1. **Top 4–6 Platforms in Launch Order**:
   - Lead with fast-turnaround channels (minutes to hours, such as Lumio Studio, itch.io, Newgrounds, or Bilibili Toy) to validate retention and catch obvious bugs before entering multi-week store review queues (App Store, Google Play, Steamworks, WeChat/TapTap ICP).
2. **Account & Entity Warnings (Flag Irreversible Choices First)**:
   - **Google Play**: New personal accounts must pass a 12-opt-in-tester, 14-consecutive-day closed test and **cannot** convert to an organization account later; organization accounts bypass the closed test permanently.
   - **D-U-N-S Number**: **$0 free** through Apple's official lookup/request flow; a single D-U-N-S works for both Apple and Google Play. Warn developers away from paid brokers.
   - **China Copyright Reality**: 18 of 20 tested platforms (all 12 global channels plus 6 China channels, including WeChat Mini Games and TapTap pure-IAA releases) do **not** require a CPCC software copyright to ship first. Only Douyin Mini Games and traditional Bilibili Mini Games enforce official CPCC copyright upfront.
3. **Top 3 Platform-Specific Rejection Traps** *(include only those relevant to the developer's stack)*:
   - **iOS / Capacitor 8**: Missing `PrivacyInfo.xcprivacy` passes initial upload and invalidates ~17 minutes later (`ITMS-91064`); blank Review Notes on new organization accounts trigger Guideline 2.1 holds; uncheck `China mainland` for global-only launches without an ISBN.
   - **Steam Single-Member US LLC**: Do not click to re-submit the tax interview if a red exemption banner appears during review—re-submitting resets the 45-business-day queue.
   - **China MIIT ICP**: Do not submit first-time ICP filings in parallel on WeChat and TapTap—serialize them to avoid collision rejection.
   - **TikTok Mini Games**: Initial rollout covers 8 non-US markets; `game.json` requires lowercase `subpackages`.
   - **Newgrounds**: Strict community and moderation sensitivity toward AI/TTS voiceovers.
4. **Budget, Timeline, and Next Concrete Step**:
   - State exact registration costs ($100 Steam per app, $99/yr Apple Developer Program, $25 Google Play one-time, ¥30/¥300 WeChat verification) and link the exact canonical wiki page so the developer can verify full checklists and screenshots.

## Example Prompts

- "I built an HTML5 puzzle game as a solo developer targeting global web + mobile with rewarded ads. Which 5 platforms should I launch on first, and in what order?"
- "My Capacitor 8 iOS game uploaded cleanly and then failed with ITMS-91064 20 minutes later. What broke and how do I fix it?"
- "We are a small China-registered studio without software copyright yet. Which domestic and overseas game platforms can we ship to legally this month?"

## Scope & Safety Notes

- Docs-only advisory workflow: never collect or transmit developer tax IDs, bank details, certificates, or store credentials, and never submit store forms or filings automatically.
- Always advise the developer to double-check current store fee schedules and local tax rules on the official platform console before paying registration fees.
