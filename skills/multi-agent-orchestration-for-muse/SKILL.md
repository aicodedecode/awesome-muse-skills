---
name: multi-agent-orchestration-for-muse
description: Run several AI agents as one governed team from a long-lived personal agent (Muse): role ring, contract binding, minimal context packs, three-layer verification, event-driven progression, externalized memory and budget gates. Use when Muse dispatches work to task agents from multiple vendors and must verify — not trust — what comes back.
---

# Multi-Agent Orchestration for Muse

> One-line positioning: launching a fleet of agents is just the mould. This framework governs the seams between them — who breaks the work down, under what contract it is done, why the returned work should be trusted, and who hits the brakes when the budget runs out. The orchestrator is a long-lived personal agent; the workers are task agents from multiple vendors. People can be swapped by capability; the seams do not change.

> **Catalog edition:** this listing carries the SKILL.md and the templates. The runnable checker tools (`tools/`), worked examples (`examples/`) and the 30-case adversarial test suite (`tests/`) live in the source repo — https://github.com/liufei141748-bfm/multi-agent-orchestration-for-muse (MIT) — because this catalog's originals are docs-only. File references below are to that source package.

## Applies to / does not apply to

**Applies to:** a long-lived personal agent acting as orchestrator, dispatching tasks to task agents from multiple vendors (each strongest at something different — code, prose, review, batch data) and remaining accountable for acceptance and bookkeeping.

**Does not apply to:** small tasks a single agent can finish alone; toy orchestration with no acceptance step; any expectation that installing this makes an orchestrator automatically competent — the framework provides seams and gates, judgement stays with the orchestrator and the user.

## The seven elements

### 1. The role ring: roles are fixed, people are swappable

The general role ring has five seats: **Plan → Execute → Review → Optimize → Re-review**. In front of the ring sit two pre-roles:

- **The breakdown seat**: turns a requirement into a task brief and generates the contract. Carries no resource library, never executes.
- **The resource seat**: selects the minimal resource subset for the brief and assembles the work pack. Never changes the task's goal.

Roles are posts, not models. Who currently fills each seat — which vendor, which model, what they are good at, their quota and cost profile — is recorded in the roster (`templates/role-roster.md`). Swapping a vendor or model changes only the roster, never the process. Assign by capability, not by brand: self-contained, independently re-checkable work goes to the cheap and fast; multi-file, long-chain hard work goes to the one with stamina; review always goes to a different vendor than the producer.

### Adapters: one protocol, every vendor behind a plug

Each vendor's product is driven differently — a CLI here, an API there, a local service somewhere else; different invocation, authentication, quota reading, and output format. The framework absorbs all of that difference in an **adapter layer** between the orchestrator and the workers:

- Every worker connects through its own adapter. The adapter translates the product's native way of being driven into the framework's one protocol, and back.
- The orchestration layer only ever sees the unified protocol: on one side, a task pack in one format (the contract, element 2); on the other side, a delivery receipt in one format (the manifest, element 4). Dispatch, supervision, and acceptance code never contains a vendor's name.
- Each adapter declares its own capabilities and its own way of reading quota, and carries a liveness probe: before dispatch, the orchestrator asks the adapter "are you alive, and how much room is left" — in the adapter's own terms, reported back in the protocol's terms.
- When a worker dies, is replaced, or a vendor changes its interface, only that worker's adapter changes. The dispatch chain, the contracts, and the verification layers do not move.

**Status, honestly:** this package ships no reference implementation for adapters, deliberately — an adapter is by nature bound to one product's real access method, so a generic skeleton would be theatre. In the author's own running system this layer is still being completed: three of four worker adapters are verified end-to-end, the fourth is waiting on access. Treat the adapter layer as a specified mechanism with a partial implementation, not a finished component.

### 2. Contract binding: no contract, no work

Every job gets a task contract before work starts, containing at least: the goal, hard metrics, the budget (element 7), stop conditions, the delivery format, and a contract version identifier.

- The worker's first step is a receipt confirming the contract version. Version mismatch, no start.
- If the contract is revised, all old work packs are void and re-issued. Nobody keeps working from an old pack.
- Acceptance checks against the same contract. The worker and the checker never keep separate books.

Template: `templates/task-contract.md`. Reference implementation: `tools/contract_check.py` validates a contract JSON for every required field; `examples/contract.json` passes it.

### 3. Minimal context packs: only what this job needs

- A worker receives only the minimal subset relevant to this job: the brief, the contract, the original references it hits, and this job's input data.
- Never dump full context, entire conversation history, or unrelated project material into a worker — the heavier the context, the more distortion and drift.
- References travel as originals, never as summaries: a summary is distortion. Dispatch passes only three coordinates — the storage address, a sha256 fingerprint, and a timestamp — and the worker fetches the original by those coordinates and verifies the fingerprint. Nothing passes through the orchestrator's retelling.

### 4. Three-layer verification: the layers never impersonate each other

| Layer | Verifies | How |
|---|---|---|
| Manifest | Identity: is everything here, and is it the right job | The delivery manifest lists every artifact with its fingerprint (hash); check item by item |
| Automated checks | Physique: format, spec, size, tests | Scripts/checkers run the hard fields; only passing work reaches the next layer |
| Shadow review | Content: is it on-brief, is it hollow | An agent from a different vendor than the producer reviews independently; the producer never reviews itself |

Numbers count only when recomputed or traced to original records. A worker's self-reported numbers, scores, and completion status are not evidence; key figures are independently recomputed by the orchestrator or checked against the original source. Reference implementation: `tools/numeric_claim_check.py` flags every number in a report that does not trace to the source data file.

Template: `templates/delivery-manifest.md`. Reference implementations: layer 1 — `tools/manifest_check.py` verifies that every artifact in a delivery exists and its sha256 matches the manifest; layer 3 — `templates/shadow-review.md` plus `tools/review_check.py`, which enforces the review's shape (cross-vendor only, binary verdict, evidence on every finding, no self-assessment scores). All tools ship with adversarial self-tests in `tests/`.

### 5. Event-driven progression: no polling for progress

- A finished step triggers the next one: delivery arrival, a review-gate state change, a quota refresh — all notify downstream as events.
- Polling is allowed only when an external system genuinely has no event channel, and the reason and interval must be written into the brief.
- For workers with no callback ability, set a watch at dispatch time: when the completion marker appears, verify, book it, and report. Never dispatch and then simply wait.

### 6. Externalized memory: windows are temporary workstations, files are home

- Rules, ledgers, handover digests, and project state all live as the user's own files — never inside one window's context.
- Windows can rotate and be archived without losing memory: a new window reads the handover digest and state files before starting work.
- Every closed job is entered into the master ledger: consumption, deliverables, evidence, first-pass or rework. The ledger accepts only verifiable evidence.

Reference implementations: `tools/dispatch_ledger.py` (the single registry for task state; a duplicate active registration is refused) and `tools/handover_digest.py` (renders a handover digest from a state file).

Template: `templates/handover-digest.md`

### 7. Budget gates: overruns stop automatically

- Every job carries a step/round budget and a cost ceiling, written into the contract and enforced by code or checklist — never by verbal agreement.
- At budget, stop. The stop report states: what is done, where it is stuck, what is still missing. Never overspend to push through.
- Outward actions, payments, deletions, and permission changes are never in automatic scope; they stop and wait for the user's decision.

Reference implementation: `tools/budget_guard.py` — a per-job step/cost ledger whose `check` refuses (exit code 3) before any step that would exceed the ceiling.

## How one job flows end to end (stage map)

Requirement → breakdown seat writes the brief + contract → resource seat assembles the minimal pack → worker receipts the contract version → execution (budget gate watching) → delivery manifest → three-layer verification → pass: book and close; fail: rework under the same contract → handover digest updated

Template: `templates/stage-map.md`

## The hard problems, mapped

Multi-window launchers get a fleet of agents running; the hard problems start after that. This framework answers five of them, each marked with its origin and status:

| Hard problem | Mechanism | Origin / status |
|---|---|---|
| Context explosion and pollution | Externalized memory + minimal context packs + handover rotation | In production. This is the governance content of the sister package, the anti-degradation audit (anti-degradation-audit-for-muse); the two packages reference each other — this one governs the dispatch seams, that one governs the health of long-running windows |
| Trust between agents | Contracts + checkers + cross-vendor shadow review; evidence only, never self-reports | In production (elements 2 and 4) |
| Transmission distortion | Originals only: dispatch passes storage address + sha256 fingerprint + timestamp coordinates, never summaries — a summary is distortion | In production (element 3, hardened wording) |
| Duplicate dispatch and conflicting state | One single authoritative source for task state (the ledger/state file); dispatch is registered the moment it happens; anyone taking work checks the ledger first | In production (element 6, ledger part) |
| Runaway cost | Budget gates (element 7) + quotas read from live probes, never snapshots: snapshots go stale, and when one conflicts with the platform's own live signal, the platform wins | In production |

## Research directions (in research, NOT landed — do not cite as implemented)

The following three are the framework's next stretch. They are written here to stake the ground and invite discussion. **None of them is implemented.**

1. **Verifiable receipt chains**: every tool call automatically leaves a receipt; a worker's report must cite receipts as evidence, and any step that cannot produce one is explicitly marked UNVERIFIED instead of being papered over with a self-report. Inspired by verifiable-execution designs. Our checker currently verifies at the delivery layer only, not receipt-by-receipt.
2. **Capability roster**: one level beyond the role roster — record verifiable, quantified track records for each "model + harness" combination per fine-grained capability (image generation, video, code, review, prose, research, and so on), so dispatch picks people from the table instead of from brand impressions. The current roster holds only qualitative strengths, no quantified records.
3. **Decoupling harness from model**: today each model is fixed to its harness and used for its strengths. The next layer is a self-built harness that mixes freely with models — first study what each combination is best at, then assign by capability. This is an architectural idea, not yet in implementation.

## Relation to similar tools

Multi-window launchers (the Orca class) solve the mould problem — getting a fleet of agents running at once. This framework solves the seam problem above the mould: contracts, verification, ledgers, externalized memory. The two stack: launch agents with any launcher, govern their collaboration with this framework.

## Provenance

Distilled from a working multi-vendor agent collaboration system: a personal agent as orchestrator, task agents from several vendors as workers, with the role ring, two pre-roles, contract binding, three-layer verification, and a master ledger. The shared edition strips out all personal business and internal details and keeps only the mechanisms.
