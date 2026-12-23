---
name: scheduled-approval-gate
description: Handle scheduled publishing that parks on per-post approval — detect approval-gated slots, report pending approval instead of silent failure, and refire only after checking the first attempt did not already publish. Use for scheduled social posts, newsletters or any background publish job.
category: workflow-automation
---

# Scheduled Approval Gate

## Overview

Many "auto-posting" setups are not automatic: a background run reaches a per-post approval prompt, parks, times out, and the slot silently never publishes — or worse, publishes twice when someone refires blindly. This skill keeps scheduled publishing honest.

## When to use

- Setting up scheduled posts, newsletters or digests that run unattended
- A scheduled slot did not appear and nobody knows why
- Deciding whether to refire a timed-out publish

## Workflow

### 1. Detect approval-gated schedules

- Before calling any schedule auto-posting, check whether the publishing mechanism can complete without a per-post approval prompt.
- If a background run can park on approval, time out, or need the user present, label it approval-gated rather than auto-posting.
- Record which slots are approval-gated in the schedule notes so later runs do not inherit the wrong label.

### 2. Report pending approval instead of failing silently

- When a background run stops at an approval prompt, report the exact slot as pending approval: name the post, the scheduled time, and the approval blocking it.
- Do not mark the slot published, scheduled successfully, or failed without saying approval is the blocker.
- Report sent/failed counts from real results, never from the fact that a job was triggered.

### 3. Offer a safe refire path

- Never silently refire a timed-out or approval-blocked publish.
- First check whether the first attempt already published, or saved a draft or scheduled post.
- Then offer one explicit refire option for the same exact post, or cancellation.
- If refire is approved, publish only the exact approved post — no edits riding along.

## Alternatives for better results

- Prefer the platform's own scheduling when it can complete without per-post approval.
- Batch approvals before a background window so fewer slots park on prompts.
- Keep one schedule owner for approval-gated slots so refire decisions do not split across workers.

## Common pitfalls

- Calling a job "sent" because it was triggered, when delivery died at an approval or timeout.
- Refiring a whole list to fix a partial failure and double-sending to everyone who already received it — resend only the failed chunk, with counts.
