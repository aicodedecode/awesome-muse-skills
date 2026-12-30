# Shadow Review (verification layer 3 — content)

Rules: the reviewer must be a different vendor than the producer; the producer never reviews itself. Verdict is binary — no scores, no self-assessment numbers. Every finding must point at evidence (file, line, figure, or source), or it does not count.

- Task ID: ______  Contract version: ______
- Producer: ______ (vendor: ______)
- Reviewer: ______ (vendor: ______ — must differ from producer)

## Findings
| # | Finding | Evidence (where exactly) | Severity (blocker / note) |
|---|---|---|---|
| 1 | | | |

## Key figures
- Independently recomputed / traced to original source: yes / no (self-reported numbers do not count)

## Verdict (exactly one)
- [ ] PASS
- [ ] REWORK — because: ______

Machine-checkable form: the same content as JSON is validated by `tools/review_check.py` (see `examples/review.json`).
