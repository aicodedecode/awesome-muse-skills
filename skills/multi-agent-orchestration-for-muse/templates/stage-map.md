# Stage Map Template (how one job flows end to end)

```
[Requirement]
  │ event: requirement confirmed
  ▼
[Breakdown seat] brief + contract ── no contract → stop, no pack may be built
  │ event: contract issued (with version)
  ▼
[Resource seat] minimal context pack (originals direct, never summaries)
  │ event: work pack ready
  ▼
[Worker] receipts the contract version → executes (budget gate watching; overruns stop and report)
  │ event: completion marker appears
  ▼
[Delivery manifest] artifact list + fingerprints
  │
  ├─ Layer 1 manifest verifies identity: missing/swapped items → blocked
  ├─ Layer 2 automated checks verify physique: hard fields fail → blocked
  └─ Layer 3 shadow review verifies content (different vendor): off-brief → rework under the same contract
  │ event: all three layers pass
  ▼
[Book and close] master ledger records consumption / deliverables / evidence → [handover digest updated]
```

For every edge, write what the triggering event is. For any edge with no event channel, note the polling reason and interval.
