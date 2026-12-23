---
name: referral-code-batch-intake
description: Safely intake a batch of community referral/invite codes — parse, dedupe against the live board and held drafts, one code per contributor, never publish sender emails, verify limits before claiming them. Use when adding user-submitted codes to a public board or list.
category: workflow-automation
---

# Referral Code Batch Intake

## Overview

Community code boards live or die on trust: duplicates, dead codes and leaked contributor emails kill them. This skill is the intake discipline for adding a batch of user-submitted referral or invite codes to a public list without creating duplicates or overclaiming what a code still offers.

## When to use

- A user pastes a batch of codes with contributor names to publish
- Merging codes from comments, inbox messages or a spreadsheet into a board
- Removing or correcting a code and checking what else it touches

## Workflow

### 1. Parse and dedupe the batch

- Read each line as one code plus its display name; accept table batches too, keeping any sender column for dedupe only.
- Never publish a sender email address. A code with no display name lists as Anonymous.
- Compare every code against the entries already live and drop exact duplicates before editing anything.
- Check held and unpublished batches as well as the live board — a code sitting in a held draft is still a duplicate.
- Keep one code per contributor: when one sender submits more than one, keep the latest, and ask which wins when dates tie or the latest is unclear.
- Treat a case or spacing variant of an existing code as a possible duplicate and ask, instead of guessing.
- Keep featured/paid placements and community entries separate. Removing a code from one list does not remove it from the other; widening a removal needs explicit instruction.

### 2. Verify limits before publishing a claim

- Check official documentation first for invite limits, regional rules or reward amounts, and keep what documentation says separate from what individual account screens show.
- Never generalize a per-code cap from other accounts or countries. Uses remaining on one screen is not a cap.
- When no official cap is published, say the cap is unpublished and appears to vary by account instead of filling the gap with the most common screen figure.
- Treat a screenshot of the owner's own account as the authority for that account, and correct any copy that assumed a different cap in the same pass.

### 3. Publish and verify live

- Append surviving entries matching the board's existing entry shape exactly.
- If the board lives in a repo, stage only the batch, check the staged diff, and commit the batch as one unit.
- Treat "pushed" and "live" as separate states when deployment is a separate step; verify on the live page that every new code renders and counts updated.
- Report added, duplicate-skipped and held counts separately, with reasons for anything held (odd format, unverifiable claim).

## Common pitfalls

- Publishing sender emails or full names the contributor did not agree to show.
- Adding a code whose format does not match the program's standard (wrong length/charset) without confirming it is real.
- Reporting the board as updated when only the source file changed and the live site has not deployed.
