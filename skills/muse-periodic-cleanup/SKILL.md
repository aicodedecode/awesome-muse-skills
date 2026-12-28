---
name: muse-periodic-cleanup
description: Read-only periodic cleanup review for agent memory, skills, tools, temporary files and schedules; classifies findings and only fixes approved items.
category: productivity
tags: [cleanup, memory, skills, read-only, maintenance, privacy]
version: 0.1.0
author: nomadee1980-ai
license: MIT
---

# Muse Periodic Cleanup

Source and full documentation: https://github.com/nomadee1980-ai/muse-periodic-cleanup

## When to Use

Use for a periodic, read-only review of agent memory, installed skills, heavy tools, temporary files and schedules before deciding what to keep or remove.

## Instructions

1. Inventory only what the owner authorizes you to inspect. Do not edit, move or delete anything during the review.
2. Classify each finding as keep, review, quarantine or delete, with a short reason and the evidence behind it.
3. Present the report and stop. Wait for the owner to approve specific items.
4. For approved fixes only, make a dated backup first, apply the smallest change, and verify the result.
5. Require a second explicit confirmation before any permanent deletion.
6. Never print secret values; report only that a credential-like item exists and where it was found.

## Output Format

A dated report grouped by keep, review, quarantine and delete, with counts, reasons and the exact items awaiting approval. No change is reported as done unless it was approved and verified.
