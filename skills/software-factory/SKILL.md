---
name: software-factory
description: "Use when the user wants to design or run a software factory: a coordinated system of agents with a foreman, specialist workers, blueprints, human approval gates, automations, and scoring loops that ships software or content on a schedule. Covers roles, workflow stages, gate placement, evals, and a factory definition template."
category: workflow-automation
---

# Software Factory

## Overview

A software factory is not one clever agent. It is a small production
system: work arrives on a trigger, a coordinating agent routes it,
specialist workers do bounded jobs, a human approves the steps that
carry risk, and every run leaves evidence that can be scored. One
agent with a long prompt can demo well and still fail as a factory,
because nobody can tell where a bad output entered, which step to
fix, or whether last week's change helped.

This skill is docs only. It describes how to design and operate the
system; it ships no code, installs nothing, and asks for no accounts
or keys. Build it with the agent runtime, scheduler, and repository
already in use. The structure matters more than the tooling: named
roles, explicit stages, gates before irreversible steps, and a
scoreboard. A factory you cannot inspect is just automation with
better marketing.

## When to use

- The user runs the same agent workflow repeatedly: daily content,
  code review, support triage, research sweeps, release notes
- Several agents or subagents already cooperate and handoffs keep
  losing context, duplicating work, or skipping verification
- The user asks for agents "working like a team", an assembly line,
  a pipeline, or factories-as-code style definitions
- Output quality varies run to run and nobody can say which step
  drifted
- When not to use: a one-off task, a single conversation, or work
  where a human makes every decision anyway. A factory earns its
  overhead only when work repeats.

## Core rules

- **One foreman, many workers.** Exactly one agent owns intake,
  routing, and the final report. Workers receive bounded tasks and
  return results; they do not reassign themselves, message the user
  directly, or widen their own scope. If two agents can both decide
  what happens next, neither is accountable when it goes wrong.
- **Every stage has an input, an output, and a done condition.**
  "Research the topic" is not a stage. "Input: topic and date range.
  Output: source list with one-line claims. Done when every claim
  names its source" is a stage. Write stages so a new worker could
  run one from the definition alone.
- **Gates sit before irreversible steps, not after.** Publishing,
  sending, paying, deleting, merging, and deploying each get a human
  gate unless the user has explicitly pre-approved that exact step.
  Approval for one step never silently covers the next: "merge" is
  not "push", "build" is not "post", "draft" is not "send".
- **Workers get the least access that completes the stage.** A
  research worker reads; it does not publish. A drafting worker
  writes files; it does not hold deploy credentials. Scope access
  per stage, and pass secrets through the platform's credential
  store, never through prompts, files, or chat.
- **Evidence over claims.** A stage is done when its output can be
  checked: a live URL returning the new content, a test run with an
  exit code, a count read back from the file, a sent/failed tally
  from the sending system. "Should be live" and "triggered
  successfully" are not done conditions.
- **Counts come from files, not memory.** Any number the factory
  publishes — items, subscribers, stories, skills — is recounted
  from its source at run time and swept across every surface that
  shows it in the same pass. Stale numbers are the most common
  factory defect and the easiest to prevent.
- **Silence is a valid output.** Scheduled runs that find nothing
  new report nothing. A factory that messages on every run trains
  its owner to ignore it, including the run that matters.
- **Change one variable, then measure.** Prompt edits, model swaps,
  and stage reordering all land one at a time, with before/after
  scores on the same sample. Bundled changes make regressions
  unattributable.

## Roles

### Foreman

Owns the queue and the truth. Receives triggers, checks whether the
work is already done, splits it into stages, assigns workers,
collects evidence, and writes the one report the user reads. The
foreman does not do specialist work itself when a worker exists for
it; its job is routing and verification. Keep the foreman's context
small: it holds state and decisions, not every worker's raw output.

### Workers

Specialists with a narrow brief: researcher, drafter, builder,
reviewer, publisher, auditor. Each worker definition states its
inputs, outputs, tools, forbidden actions, and the exact format of
its result. A worker that returns "done, looks good" has failed its
contract; it returns artifacts and evidence — file paths, counts,
URLs, scores, and anything it could not verify, said plainly.

### Reviewer

A worker whose only job is to distrust the previous stage: re-read
the source, recount, re-run the check, compare against the brief.
Review must be independent — a different agent, or at minimum a
fresh context with the original inputs, not the author's summary.
Self-review catches typos; independent review catches wrong numbers,
skipped steps, and confident fabrications.

### Human

Not a rubber stamp. The human sets policy (what may run unattended,
what always waits), approves gated steps, and judges quality where
taste matters. Design gates so the human sees a decision, not a
data dump: what will happen, what it costs, what evidence supports
it, and the one-tap options.

## Workflow: designing a factory

1. **List the repeating work.** Write every recurring job with its
   trigger (schedule, event, manual), its output, and who consumes
   it. Jobs that ran once do not belong in the factory yet.
2. **Draw the blueprint per job.** Stages in order, each with
   input, output, worker, and done condition. Mark transitions:
   what result sends work forward, what sends it back, what stops
   it entirely. Natural-language transition rules are fine; vague
   ones are not.
3. **Place the gates.** Walk the blueprint and mark every
   irreversible or public step. Each gets a human gate or an
   explicit standing pre-approval with narrow scope. Everything
   before the first gate may run unattended; that is where the
   factory saves time.
4. **Define workers from stages, not job titles.** If two stages
   need the same skills and access, one worker runs both. If a
   stage needs different access, it is a different worker even if
   the prompt looks similar.
5. **Attach skills to stages.** Reusable procedures live in skill
   files shared across workers, so a fix lands once. A procedure
   pasted into three worker prompts will drift in three directions.
6. **Decide the evidence per stage.** For each output, name how the
   foreman verifies it without trusting the worker: fetch the URL,
   recount the file, run the checker, read the tally. No evidence
   plan, no automation.
7. **Add scoring.** Pick a small rubric per job — correctness,
   completeness, freshness, format — and score a sample of runs,
   by a judge model, a script, or the human. Track the trend, not
   single scores.
8. **Pilot one job end to end.** Run it supervised, fix the stage
   definitions where workers improvise, then remove supervision
   stage by stage. Automating five jobs at once multiplies every
   design error by five.

## Automations and triggers

- **Schedules** suit work with a natural cadence: morning briefs,
  nightly sweeps, weekly reports. Stagger them; five jobs firing
  at 09:00 compete for the same run budget and the same human.
- **Event triggers** (new issue, new email, webhook) suit intake,
  but every event source needs a dedupe rule and a "already
  handled" check, or retries become duplicate publishes.
- **Manual triggers** stay first-class. The owner must always be
  able to run one job now, skip one run, or pause the factory
  without editing definitions.
- **Budget the runs.** Frequent jobs consume the daily allowance
  first and starve important ones. A ten-minute sync and a
  fifteen-minute alert can crowd out everything else; slow the
  sync before touching the alert. Count runs per day across all
  jobs before adding another schedule.
- **Failures surface, successes whisper.** A failed run reports
  what failed, what did not change, and what decision unblocks it.
  A successful routine run is one line or silence, per the owner's
  stated preference.

## Scoring and improvement loops

- **Rubrics before judges.** Write what good means in checkable
  terms: every number sourced, zero broken links, counts matching
  across surfaces, length within range. A judge model applying a
  written rubric beats a judge model improvising taste.
- **Deterministic checks first.** Exit codes, link checks, count
  comparisons, schema validation, and duplicate detection are
  cheaper and stricter than any model. Reserve model judgment for
  quality a script cannot see.
- **Benchmark on your own past work.** Keep a small set of real
  past tasks with known-good outputs. Replay them after prompt,
  model, or stage changes and compare scores before the change
  reaches production runs.
- **Log decisions, not just outputs.** When the factory drops an
  item, skips a run, or overrides a default, the log says why.
  Future debugging reads reasons; output-only logs force
  archaeology.
- **Retire stages that never fire.** A review stage that has never
  caught anything in fifty runs is either perfect or decorative.
  Test it with a deliberately flawed input before trusting it.

## Template: factory definition

A factory definition is a file, versioned with the project, that a
new operator could read to run the whole system. Adapt this shape;
keep it declarative and free of secret values.

```yaml
factory:
  name: daily-content
  owner: human-approves-publish
  defaults:
    report: one summary per run, silence when nothing new
    evidence: live URL + recount before claiming done

workers:
  foreman:
    role: intake, routing, verification, final report
    forbidden: [publishing, sending, spending]
  researcher:
    role: source gathering and claim extraction
    access: read-only web and files
  drafter:
    role: writes the piece from researched claims
    access: workspace files only
  reviewer:
    role: independent recount and source check
    access: read-only, fresh context
  publisher:
    role: ships approved output and verifies it live
    access: deploy route, only after gate

blueprints:
  morning-brief:
    trigger: schedule 06:07 daily
    stages:
      - research: {worker: researcher, done: every claim sourced}
      - draft: {worker: drafter, done: length and format met}
      - review: {worker: reviewer, done: counts match sources}
      - gate: human approves merge and publish separately
      - publish: {worker: publisher, done: live URL verified}
      - notify: {done: sent and failed counts reported}

scoring:
  rubric: [sourced claims, count accuracy, freshness, format]
  sample: every run for counts, weekly sample for quality
  benchmark: replay last 10 briefs after any definition change
```

## Worked example: a real multi-pipeline factory

One operator runs several public products with a single foreman and
shared workers. The pipelines differ; the factory shape repeats.

- **News sweep.** A scheduled researcher collects the day's items,
  a drafter writes them in chronological order, a reviewer checks
  dates and duplicates against previous days. Gate: the human
  approves the batch before anything publishes. Publisher ships,
  verifies each item live, and only then posts the digest to the
  channel. Nothing new that day means no message at all.
- **Daily brief with a second source.** One pipeline drafts the
  brief; a separate scheduled check reads an external edition and
  reports overlap. The foreman proposes a merge with exact counts;
  repeats are dropped before the count is promised, not after.
  Merge and publish are two separate approvals. The newsletter
  stage sends in small chunks and reports real sent and failed
  tallies — a triggered send is never reported as delivered.
- **Catalog board.** Intake arrives as comments and emails. A
  worker posts each entry to the board first, dedupes by sender,
  then replies. Featured slots are scarce inventory: paid
  placements carry expiry dates, a scheduled check fires before
  expiry, and demotion sweeps every count on every surface in the
  same pass.
- **Social content.** A builder worker produces the asset, a
  reviewer verifies every slide or frame at full size, and the
  gate is explicit: build approval is never post approval. The
  caption, keyword, and call to action are part of the stage
  definition, not improvised at posting time.

What makes it a factory rather than a pile of automations: one
foreman holding state across pipelines, shared skills so a fix
lands everywhere, gates named per pipeline, evidence read back
after every publish, and counts recounted from files before any
number is repeated in public.

## Common pitfalls

- **The mega-prompt.** One agent doing intake, research, drafting,
  review, and publishing in a single context. It works until it
  silently skips verification, and then nobody can tell which part
  failed. Split by stage and access, not by enthusiasm.
- **Gates after the fact.** Asking approval to publish something
  already live, or reporting a send as done on a trigger response.
  If the human cannot still say no, it was not a gate.
- **Approval creep.** Treating "build it" as permission to post,
  "merge" as permission to push, or yesterday's yes as a standing
  yes. Each irreversible step keeps its own approval unless the
  owner grants a narrow standing exception in writing.
- **Self-review.** The author agent grading its own output in the
  same context. It will pass itself. Review needs fresh eyes and
  the original sources.
- **Stale counts.** Publishing numbers from memory or from last
  week's run. Recount from the source file, then sweep every
  surface that displays the number — page, footer, index, bot
  answers — in the same change.
- **Schedule pile-up.** Adding frequent jobs without counting
  total daily runs, until the platform starts skipping runs and
  the important job loses to the chatty one.
- **Silent partial failure.** A batch where most items shipped and
  the report says "done". Report per-item results with real
  tallies: shipped, failed, skipped, and why.
- **Secret sprawl.** Keys pasted into prompts, definitions, or
  chat so a worker can "just use it". Credentials belong in the
  platform store, scoped per worker, referenced by name only.
- **Copying a spec instead of running a system.** Adopting a
  fashionable factory format wholesale, including a hosted runtime
  the team does not need. Borrow the vocabulary — foreman,
  blueprint, gate, scorer — and keep the definition as small as
  the work allows.

## Checklist

- [ ] Every repeating job listed with trigger, output, consumer
- [ ] One foreman owns intake, routing, and the final report
- [ ] Each stage: input, output, worker, done condition
- [ ] Gates before every publish, send, merge, deploy, delete
- [ ] Worker access scoped per stage; no secrets in definitions
- [ ] Evidence named per stage; claims verified, not trusted
- [ ] Counts recounted from files and swept across surfaces
- [ ] Deterministic checks first, rubric scoring for quality
- [ ] Daily run budget counted across all schedules
- [ ] Silence on no-news runs; failures report what did not change
- [ ] Definition versioned; changes measured one at a time
