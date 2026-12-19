# Experiment case library

Dated cards of real generations: prompt points, what the frames
actually showed, the QC verdict, and the lesson. The library exists
so one generation's failure becomes every future generation's
guardrail — lessons feed back into shot `restrictions` and lint
rules instead of being re-learned per project.

Rules:

- File a card for every QC-scored generation:
  `promptforge qc board.json --observations obs.json --case-card references/cases/YYYY-MM-DD-<topic>.md`
- Keep negative cases. A card whose conclusion was later corrected
  stays, with the correction appended — a corrected card is worth
  more than a clean one.
- Observations and expectations are separate fields on every card:
  what the frame showed is evidence; what the plan wanted is not.
- Before repeating a setup, search this index for its failure mode.

| Date | Case | Verdict | Lesson (one line) |
|---|---|---|---|
| — | (first card lands with the next QC-scored generation) | — | — |

Card template: [TEMPLATE.md](TEMPLATE.md).
