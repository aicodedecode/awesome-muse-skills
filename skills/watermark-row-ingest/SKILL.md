---
name: watermark-row-ingest
description: Ingest rows into an idempotent store without corrupting the watermark — generate payloads from query output instead of retyping identifiers, treat idempotency as insert-only, reconcile counts before advancing the watermark. Use for incremental syncs, ETL jobs and append-only ingest pipelines.
category: development
---

# Watermark Row Ingest

## Overview

Incremental ingest has two silent failure modes: an identifier mistyped while copying rows by hand, and a watermark advanced past a row that landed wrong, hiding it from every later run. This skill prevents both.

## When to use

- Syncing rows from a source into a store keyed by row id, advancing a timestamp watermark
- Backfilling or correcting rows in an insert-only/idempotent ingest
- Reporting whether a sync run actually landed what it sent

## Workflow

### 1. Build the payload without retyping identifiers

- Generate the ingest payload from query output with a script or saved file, and copy each identifier into the tool call as one whole string from that generated payload.
- Never type an identifier (message id, agent id, UUID) from memory, from a summary, or character by character from a screen read earlier in the run.
- Print row count and count per grouping field from the source rows before sending, and compare with the payload about to be sent.
- Split large batches into smaller calls when a copied identifier could drift, and reconcile each call before sending the next.
- Best case: move the transform into a helper script the job runs end to end, so no identifier passes through a hand-copied argument at all.

### 2. Treat idempotency as insert-only

- Assume an idempotent ingest keyed on row id inserts or skips, and never updates other fields of a row that already landed.
- Read an inserted count of 0 on a corrected resend as proof the wrong row is still stored, not as proof the correction applied.
- Fix a wrong row by removing it through the store's own remove action when one exists, then re-ingesting and confirming it inserts.
- When no remove action exists, report the row id and wrong field plainly instead of resending and calling the sync done. Consider adding a replace/upsert action when corrections recur.

### 3. Advance the watermark last

- Reconcile sent rows, inserted count and expected boundary duplicates before writing the new watermark.
- Read back stored grouping counts when the store allows it and compare with source counts for the same window.
- Leave the watermark unchanged when any row is known or suspected stored wrong. Overlapping the boundary again is safe; advancing past a bad row hides it forever.
- Write the watermark only after counts reconcile, set to the largest timestamp actually verified stored correctly.

### 4. Report the run

- Clean run: one line naming rows ingested and the new watermark.
- Wrong or unverified row: report failure naming what is stored wrong and whether the watermark moved, even when totals look right.

## Common pitfalls

- Advancing the watermark because the job "ran", without reconciling inserted vs sent.
- Trusting a summary's copy of an identifier over the generated payload.
