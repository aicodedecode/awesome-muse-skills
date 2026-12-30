---
name: anti-degradation-audit
description: Use when a long-lived personal agent (Muse) — same agent online for days, carrying memory, handing work across windows — starts degrading: forgotten instructions, repeated mistakes, "done" claims without evidence, handovers losing items. Audits by cross-checking, never by self-scoring. Not for per-task session agents.
---

# Anti-Degradation Audit

A governance skill for long-horizon agent work. Core principle:

**A degraded agent's self-assessment is the least reliable signal available. Never let the agent grade itself. Every judgement in this system comes from another checker, from original records, or from a verifiable ledger.**

> **Catalog edition:** this listing carries the SKILL.md and the templates. The longer method note and the source live at https://github.com/liufei141748-bfm/anti-degradation-audit-for-muse (MIT).

## Applies to / does not apply to

**Applies to:** long-lived personal agents — one agent that stays online over days and weeks, carries persistent memory, and hands work across multiple windows or sessions. Degradation is a slow drift that only exists because the same agent accumulates history, stale facts, and its own past mistakes.

**Does not apply to:**
- Task agents that open a fresh session per job and exit when the job ends (e.g. Codex, Claude Code). They start clean every time; there is nothing to drift.
- Single-turn Q&A or fresh windows — the overhead is not worth it there.

## When to use

- A conversation window has been running for days and starts forgetting instructions, repeating corrected mistakes, or claiming completion without deliverables.
- Several agents or windows split the work and information gets distorted or lost between them.
- Deliverables are reported through summaries and nobody checks the original files.

## The six mechanisms

### 1. Cross-audit, never self-audit

- Set up two checker roles: a primary auditor and a re-auditor. They audit each other and never themselves.
- Each audit checks exactly four things, each against original records (conversation history, files), never against the window's own summary:
  1. **Role restatement** — can the window restate its duties accurately?
  2. **Decisions** — does it remember the latest decisions that bind it?
  3. **Open items** — is its list of unfinished work complete?
  4. **Rule execution** — did it actually follow the standing rules, verified in files and records?
- Verdicts: 1 failed item = *observation*; 2 or more = *degraded*.
- A degraded window writes a full handover (duties, decisions, open items, key paths, known pitfalls), a fresh window takes over from the handover, and the old window is archived, not deleted.

Template: `templates/audit-checklist.md`

### 2. A correction ledger that follows through

- Every correction records four things: what was wrong, the correct practice, who corrected it and when, and which other records the error touches.
- A correction is not done when it is written down. It is done when every affected record — memory, ledgers, pending tasks — has been updated to match.
- Before repeating a task type, search the ledger for prior corrections on it.

### 3. The delivery gate: self-reports are not evidence

- Before any delivery, check the deliverables against an explicit file list, item by item: artifact, version, spec fields, evidence. One missing item blocks the delivery.
- "I finished it" is not evidence. File hashes, timestamps, and measured results are.
- Revised deliverables get a new file name (v1, v2, …). Never overwrite under the same name — the receiver may be looking at a cached old version.

Template: `templates/delivery-checklist.md`

### 4. Contracts and budgets before dispatch

- Every delegated task starts with a contract: goal, hard boundaries, budget (steps / rounds / cost), stop conditions, completion marker, delivery format.
- No contract, no dispatch. If the contract changes version, old task packages are void and re-issued; the worker confirms the contract version before starting.
- Enforce the budget with code or a checklist, not verbal agreement. At budget, stop and report.

### 5. Handover and rotation

- At a fixed daily time, silently compile a handover digest: current state, decisions, open items. Stay silent when everything is consistent; report only contradictions, omissions, and failures.
- A new window continuing long work reads the handover first, not the old window's raw history.
- If a non-decision topic runs more than about 5 rounds in the decision channel, move it to its own work channel; the decision channel keeps only conclusions.

Template: `templates/handover.md`

### 6. Status only from real readings

- For context usage, quotas, and balances: show the real reading when one is available; when it is not, label the number as an estimate or unverified.
- Snapshots go stale. When a snapshot conflicts with the platform's own live signal, the platform wins.
- Every number on a status panel carries its observation time. Render cached values instantly and refresh in the background instead of making the user wait.

## Worked example

A work window was audited by the cross-audit pair and judged degraded on two evidenced items: (1) a link the user shared in that window never got a reply, and a superior's confirmation receipt was never acknowledged — its open-items list was incomplete; (2) twice, it executed decisions on the user's in-window nod that by the standing rules belonged to the decision channel — a rule-execution failure. No part of the verdict used the window's self-evaluation; every item was checked against the original conversation record. Disposition followed mechanism 1: full handover, fresh window, old window archived.

## What this skill is not

- It does not promise an agent will never degrade. It makes degradation detectable, evidenced, and recoverable.
- It does not replace task-level verification (tests, reviews). It governs the collaboration layer around the work.
