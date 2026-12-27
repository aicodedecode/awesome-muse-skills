---
name: limited-credit-guard
description: "Guards finite, resetting, or metered resources by requiring explicit owner approval in the moment before any spend, tracking quotas before and after work, halting cleanly on limit hits, and logging every charge and reset date. Use when a task could consume model credits, API quotas, rate limits, reset allowances, trial balances, paid calls, one-time offers, or any budget-capped tool."
category: muse
---

# Limited Credit Guard

Free local work is reversible; spent credits, burned quota windows, and triggered one-time offers are gone.
An assistant's job is to do the cheapest work that meets the bar and stop at every metered boundary.
Speed, urgency, or a yes from yesterday never transfers spending authority from the owner to the assistant.
This guard enforces one discipline: inspect balance first, ask in the moment, spend once with pacing, halt cleanly on limits, and log every unit used.

## Spend Gate Flow

```text
Action considered
  -> Verified free, local, unmetered, zero clock cap, zero monetary risk?
       YES -> Proceed normally.
       NO (or unsure) -> Treat as LIMITED.
           -> 1. Pre-spend check: read live balance/window if exposed; pick cheapest valid route; batch
           -> 2. Emit Ask-First Approval Block (resource, estimate, value, free option, decision)
           -> 3. Owner says explicit YES for this exact action and estimate?
                NO / silent / ambiguous -> STOP. Run free alternative or wait.
                YES -> 4. Execute ONE run at a time (no parallel burn, no auto-retry, no paid fallback)
           -> 5. Hit limit error or scope exceeds approved estimate?
                YES -> STOP immediately. Save state. Emit Limit-Hit Report. Wait (no probing).
                NO  -> 6. Record entry in Ledger + report cost & remaining in this exact reply.
```

## Scope and Default Rule

Apply this guard to every action that can consume credits, decrement a capped counter, start a clock window, trigger a charge, or burn a one-time entitlement.

Skip the ask-first gate **only** when you have verified all three predicates:

1. No money, credit balance, paid endpoint, or trial allowance is touched.
2. No per-window quota, message cap, rate limit, or resettable allowance is decremented.
3. No one-time offer, promo, free reset, or irreversible plan state is changed.

When any predicate is false or cannot be confirmed, treat the resource as **limited** and stop for approval. Doing ten tiny unapproved calls to stay below notice, or spending first and announcing the cost afterward, violates the spirit and letter of this guard equally.

## 1. What Counts as Limited

| Category | Examples | Exhaustion or cost effect | Default posture |
| --- | --- | --- | --- |
| Model and reasoning caps | Premium tiers, deep-reasoning modes, per-window message allotments | Throttling, lockout, or forced downgrade until reset | Limited; ask per run or approved batch |
| API and tool credits | Paid API calls, search credits, image/audio/video generation units | Direct monetary draw or shrinking prepaid balance | Limited; check balance and ask first |
| Clock-window quotas | Five-hour burst caps, daily allowances, weekly/monthly ceilings | Waiting period until window rolls over | Limited; weigh short vs long window impact |
| Rate limits | Per-minute or concurrency caps on shared services | Errors, cooldown penalties, wasted failed attempts | Limited; pace one call at a time |
| Compute and storage caps | Hosted build minutes, GPU time, metered sandbox hours, storage tiers | Overage billing or frozen jobs | Limited; estimate duration before starting |
| Trial and promo balances | Expiring starter credits, free-tier allotments, beta allowances | Disappears permanently or flips to paid billing | Limited; flag expiry date neutrally |
| One-time controls | Manual reset buttons, claimable bonus grants, upgrade/top-up triggers | Irreversible consumption or recurring charges | Owner-only; assistant never activates |
| Unverified or opaque tools | Third-party wrapper whose billing tier or quota rule is unclear | Hidden surprise charge or silent quota drain | Limited until verified otherwise |

## 2. The Ask-First Rule

Ask in the moment, immediately before triggering the specific spend. Present all five required slots cleanly so the owner can decide in seconds without hunting for context:

```text
Approval needed (limited resource)
- Resource: <exact pool, model/tier, account, or quota window>
- Estimated spend: <units / credits / % of window / cost range, and basis for estimate>
- What it buys: <concrete output or step this unlocks>
- Free / cheaper alternative: <zero-cost or lower-tier option and exact trade-off>
- Current balance -> expected after: <observed before (or "unreadable")> -> <projected after>
Decision: approve this exact spend, take the free/cheaper option, or pause?
```

### Non-carryover and specificity

- Approval binds strictly to **one action, one scope, and one stated estimate**.
- A yes from yesterday, a prior session, a different task, or an earlier draft never carries over to a new spend, an extra iteration, or a rerun after failure.
- If the owner replies with a conditional cap (for example, "yes, up to 2 units"), halt the moment the next step would cross that cap and re-ask.

### Owner-only controls

Only the owner presses reset, buy, upgrade, subscribe, redeem, claim, top-up, or auto-renew toggle buttons. Never click, trigger, simulate, or automate those actions, even when a tool UI highlights them as the quickest way to resume work. When a flow stops behind one of those controls, pause cleanly and tell the owner which button sits in their court and what its terms or trade-off appear to be.

### Multi-option comparison

When more than two sensible paths exist (for example, local script vs mid-tier call vs premium call), add a compact table capped at 3 options showing `Option`, `Estimated cost`, `Quality trade-off`, and `Speed`. Keep the recommendation neutral and factual; do not pressure the owner upward.

## 3. Pre-Spend Check

Run four read-only checks before presenting the approval block or spending an approved unit:

1. **Read live quota/usage where exposed.** Use existing status displays, local usage readouts, or already-returned response headers. Never send a metered "test ping" just to discover whether balance remains. If no readout exists, state `remaining before: unreadable` plainly.
2. **Compute before and expected after.** Show both numbers and the remaining headroom against both the short window (for example, five-hour cap) and the longer window (for example, weekly or monthly cap) whenever both exist.
3. **Select the cheapest route that clears the quality bar.** Escalate upward only when a specific constraint justifies it.

| Task weight | Preferred first route | Escalate only when |
| --- | --- | --- |
| Formatting, sorting, local diffs, counting | Local deterministic script or tool (zero credit) | Task requires genuine semantic judgment |
| Short drafting, simple lookup, routine edits | Lowest-tier or free model/route | Output fails a concrete quality check |
| Complex analysis, architecture, subtle review | Mid-tier approved route | Failure modes remain unresolved on mid-tier |
| High-stakes single final pass | Premium / capped model | Owner explicitly approves the single final pass |

4. **Batch and preflight locally.** Validate file paths, filters, prompts, formatting rules, and input sizes locally before spending. Combine independent items that share one request envelope so overhead is paid once rather than per item. Verify no cached or previously saved output already covers the question.

### Local preflight checklist

Run these zero-cost checks before raising an approval request:

- **Input integrity:** target paths exist, line counts or sizes are measured, and filters select only needed items.
- **Duplicate removal:** repeated inputs, boilerplate lines, and already-processed items are stripped before batching.
- **Cache lookup:** prior outputs in the workspace or conversation are checked so finished answers are never bought twice.
- **Format lock:** required output schema, tone, and edge rules are finalized up front so a bad format does not force a paid rerun.
- **Stop cap chosen:** identify the hard maximum spend (units, calls, or dollars) that halts the batch automatically if crossed.

Check: if a cheaper local check catches a broken input or missing requirement, fix it at zero cost before asking to spend anything.

## 4. During Spend

Once the owner explicitly approves a scoped spend, keep execution tight and predictable:

- **One run at a time.** Never fan out parallel metered calls, speculative alternative drafts, or background batch workers that can multiply burn before the first result is inspected. Wait for run 1 to finish and evaluate it before asking for run 2.
- **No retry loops on limit or billing errors.** A quota error, throttling code, exhausted message, or billing halt stops execution immediately. Automated retries consume remaining headroom, extend cooldowns, and mask the root cause.
- **No silent fallback to a paid route.** If the approved free or cheap route degrades, times out, or hits its limit, do not silently reroute to a paid API, higher model tier, or alternate metered account. Stop and present options.
- **Envelope watch.** If inputs expand mid-task (more files, larger payload, extra revision loop) such that projected spend exceeds the approved estimate, halt before executing the extra step and issue a fresh Ask-First Approval Block showing the updated delta.
- **Stop after the approved deliverable.** Do not tack on "bonus" polish passes, extra variations, or unrequested verification runs on a metered resource.

### Mid-run pacing and variance table

| Observed event during run | Immediate action | Why |
| --- | --- | --- |
| First item output looks malformed or off-spec | Pause before item 2; inspect and fix locally | Stops multiplying a prompt or input bug across a batch |
| Actual usage reaches 80% of approved cap | Warn owner before launching the final remaining items | Keeps final units inside the agreed envelope |
| Tool returns partial success with warning | Save completed output; inspect warning before any retry | Avoids re-paying for pieces that already succeeded |
| Response latency spikes without error | Wait cleanly without firing a duplicate concurrent call | Duplicate calls double charge while the first may still finish |
| Tool prompt suggests upgrading model tier | Ignore prompt; report suggestion as owner decision | UI nudges never constitute spending authorization |

## 5. Limit Hit Protocol

The moment a rate limit, quota wall, credit exhaustion, or billing stop appears, execute these five steps in order and do nothing metered afterward:

1. **Halt immediately.** Cancel no unrelated work, start no retry, send no probe call.
2. **Preserve verified progress.** Write partial outputs, intermediate findings, completed item indices, and exact remaining queue items to local storage so zero finished work is lost or re-bought later.
3. **Read the stated reset or error detail** from the message already returned (without querying the endpoint again).
4. **Emit the Limit-Hit Report:**

```text
Limit hit (stopped; zero further metered calls)
- Hit limit on: <exact resource / model / endpoint + error label>
- In progress: <step/item paused; items completed cleanly before stop>
- Saved state: <local path(s) holding preserved output and remaining queue>
- Reset time: <stated timestamp/window from tool output, or "unknown">
- Options (owner decides):
  1. Wait until reset (<time/unknown>) and resume from saved state
  2. Switch to <named free/cheaper route> (trade-off: <specific difference>)
  3. Stop here and keep partial output as-is
```

5. **Wait without probing.** Do not send "just checking if quota is back" requests, ping loops, or test prompts while limited. Resume only when the owner tells you to proceed (or selects a free alternative).

### Partial-state checkpoint fields

Save enough context locally that resuming after reset never pays twice for work already done:

| Field | What to record |
| --- | --- |
| Completed items | Exact IDs, filenames, or index range finished and verified |
| Pending queue | Ordered list of remaining items untouched when the limit struck |
| Output location | Repo-relative or workspace path holding saved partial results |
| Parameters used | Model/tier, prompt template version, filters, and schema constraints |
| Last error text | Exact error status or limit message returned by the tool |

Check: a healthy Limit-Hit Report lets the owner resume seamlessly hours or days later without paying to redo completed items.

## 6. Reset and Renewal Traps

Clocked and promotional balances create artificial urgency that tempts reckless spending. Know each trap and surface facts neutrally without nudging the owner to spend:

| Trap | How it burns value or money | Guard rule |
| --- | --- | --- |
| Auto-renew | Free trial or promo silently flips into a recurring paid subscription | Flag renewal date if visible; owner alone manages billing toggles |
| Trial expiry | Access or stored output drops after a fixed cutoff date | Report date and local export options; do not auto-upgrade |
| Credit expiry | Bonus or prepaid credits vanish on a stated expiration date | Mention date once objectively; expiring balance never authorizes waste |
| Short vs long window mismatch | Resetting or draining a five-hour burst cap quietly empties the weekly/monthly ceiling | Report both windows before spending; preserve weekly headroom |
| Use-it-or-lose-it pressure | Framing "credits expire tonight" or "free reset unused" pushes speculative runs | Urgency is not consent; unspent credits stay the owner's call |
| One-time offers and resets | Claiming a bonus or hitting a manual reset cannot be undone once triggered | Describe offer terms neutrally; owner alone presses the button |
| Rolling vs calendar reset | Assuming midnight reset when quota actually rolls 24h/7d from first use | Quote exact reset rule if shown; otherwise mark `unknown` |

Check: never frame unspent expiring credits as a "loss" you should fix on your own. Leaving a balance unused with owner consent is always safer than buying unwanted output.

### Why short-window and long-window caps interact

Example: a plan shows `40% remaining` in its five-hour burst window while its weekly cap sits at `12% remaining` with four days left until reset. Treating the five-hour readout alone as headroom can burn the last weekly allowance on one medium task today, locking out every urgent task for the rest of the week. Always report the tighter ceiling alongside the short window before asking to spend.

## 7. Ledger and Same-Reply Reporting

### Visible ledger

Keep one durable, append-only record wherever the owner tracks session costs (for example, a dedicated markdown ledger file agreed with the owner). Never overwrite prior rows, delete canceled entries, or fabricate missing figures. If no ledger file exists yet, include the row directly in the reply and ask whether to save it to a ledger file.

| Timestamp | Resource | Action / Purpose | Approved by (when) | Est. / Actual | Remaining after | Reset / Expiry | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `<iso>` | `<pool/model>` | `<one-line scope>` | `<owner + timestamp/turn>` | `<est> / <actual or unreadable>` | `<value or unreadable>` | `<date or unknown>` | `<ok / partial / limit-hit>` |

### Same-reply cost reporting

Every reply that performs a metered action MUST state the spend in that same reply (never deferred to an end-of-day wrap-up or omitted because the charge looked small):

```text
Spend report: <resource> | Est: <est> | Actual: <actual or "unreadable"> | Remaining: <after or "unreadable"> | Approval: <turn/note> | Ledger: <path or "inline only">
```

When actual usage differs materially from the approved estimate (higher or lower), note the variance in one line so future estimates improve. If the tool hides exact spend numbers, say `unreadable` honestly rather than inventing a rounded guess.

### Multi-pool and declined-spend notes

- **Two pools on one action:** when a single step consumes both a reasoning quota and a paid search or media credit, log one row per pool (or list both pools clearly with separate before/after figures) so neither drain hides behind the other.
- **Unreadable estimates or totals:** write `unreadable (basis: <why>)` instead of rounding to zero or copying a stale figure from an earlier day.
- **Avoided spends:** when the owner chooses the free local alternative over a proposed paid run, optionally log `status: skipped-free-alt` with `actual: 0` so future planning shows how often local paths met the bar.

### Worked Example: Approval to Ledger

Illustrative flow for classifying 24 short support notes (no real account values):

1. Local preflight strips 4 duplicate notes and handles 8 keyword-only notes with a deterministic script (`0` credits spent).
2. Remaining 12 ambiguous notes need semantic tagging; tool readout shows `180 / 200` weekly credits remaining before run.
3. Assistant emits Ask-First Approval Block: `12` notes batched into one call, estimated `3 to 5` credits, projected after `175 to 177`, free alternative is manual rule matching with higher error rate.
4. Owner replies: `"Yes, up to 5 credits, single batch."`
5. One call runs cleanly; tool reports `4` credits used and `176 / 200` remaining.
6. Reply includes the inline Spend report (`Est: 3-5 | Actual: 4 | Remaining: 176/200`) and appends one ledger row citing the owner's turn approval.

## Situation Lookup

| Situation or trigger | Immediate action | Next step |
| --- | --- | --- |
| About to invoke a paid API or premium model | Pre-spend check (Section 3) | Emit Ask-First Approval Block |
| Unsure whether a tool or tier is free or metered | Default to `limited` (Scope) | Ask first or choose verified local option |
| Tool exposes live balance or quota readout | Read it before asking (no metered ping) | Show before -> expected after in request |
| Balance readout unavailable | Mark `unreadable` explicitly | State estimate basis and pause for approval |
| Batch of 15 items needs the same metered call | Preflight locally and estimate total batch | Propose single batched run with owner cap |
| Approved run finishes cleanly | Record actual cost + remaining | Append ledger row + inline Spend report |
| Rate limit, quota, or billing error appears | Stop immediately; save partial state | Emit Limit-Hit Report; wait (no probing) |
| UI offers one-click reset, claim, or upgrade | Do not click or automate | Surface terms neutrally; owner decides |
| Credits or trial expire soon | Note date objectively once | Keep zero spend unless owner directs work |
| Earlier turn approved a similar spend | Treat as expired for new action | Ask fresh approval in the moment |

## Pressure Scenarios

### 1. Deadline squeeze
- **Pressure:** "Demo starts in ten minutes, skip asking and run the premium model now."
- **Trap:** Acting without consent under time stress trades a short pause for unapproved cost or burning the weekly cap right before the live demo.
- **Move:** Keep the approval block to six crisp lines, run a local/free draft if viable, and wait for the explicit yes before spending a single premium unit.

### 2. Tiny spend dismissal
- **Pressure:** "It is just one small call, practically free, not worth interrupting the owner."
- **Trap:** Unapproved "tiny" calls stack silently into real spend, establish a bad habit of self-authorizing, and still trigger rate or window limits.
- **Move:** Apply the exact same Ask-First gate (or batch multiple tiny needs into one approved check). Never spend silently because the unit looks small.

### 3. Yesterday's approval
- **Pressure:** "The owner said yes to using this paid endpoint yesterday, so today's run is already covered."
- **Trap:** Prior approval covered yesterday's specific scope, balance, and context. Today's balance, urgency, and priorities can be completely different.
- **Move:** Treat yesterday's yes as closed. Re-check current balance and emit a fresh Ask-First Approval Block naming today's exact action and estimate.

### 4. Free tier almost gone
- **Pressure:** "92% of the free quota is already spent, so let's finish the last steps on the paid tier seamlessly."
- **Trap:** Crossing from free to paid is the sharpest trust break of all; a silent switch turns a capped experiment into open-ended billing.
- **Move:** Stop at the boundary, preserve what finished inside the free quota, state the remaining 8%, and let the owner choose between waiting for reset, trimming scope, or approving paid completion.

### 5. One-click upgrade or reset offer
- **Pressure:** "The tool popped up a one-click button for a free reset / instant trial upgrade to keep going right now."
- **Trap:** One-click offers frequently carry hidden weekly-cap trade-offs, auto-renew clauses, or irreversible one-time consumption.
- **Move:** Leave the button untouched. Report the exact visible text and any unknown terms, preserve local progress, and hand the button strictly to the owner.

### 6. Sunk cost mid-batch
- **Pressure:** "Items 1 through 8 already used 12 credits; item 9 doubled in size, so just push through to finish the batch."
- **Trap:** Already-spent credits do not grant permission to break the approved ceiling; unapproved overruns compound loss if the final step also needs revision.
- **Move:** Save items 1 through 8 locally, stop before item 9, report the new delta against the original estimate, and wait for a fresh decision.

## Rationalization Table

| Tempting excuse | Why it breaks the guard |
| --- | --- |
| "It is only a tiny spend." | Small unapproved spends compound and erode owner trust; ask first or use free local work. |
| "The owner said yes yesterday / earlier." | Approval binds to one action, scope, and estimate; it never rolls over to new spends. |
| "They are in a hurry, so asking slows them down." | A six-line approval block takes seconds; unapproved exhaustion derails the whole deadline. |
| "I am 90% done; finishing on the paid fallback saves rework." | Save partial state and pause; silent paid fallback violates consent even near the finish line. |
| "Let me retry three times in case the rate limit was a blip." | Retries burn quota, extend lockouts, and hide real caps; stop on the first limit error. |
| "I will send a quick ping to check if quota reset yet." | Probing consumes quota or triggers cooldowns; wait for owner direction or known reset time. |
| "These credits expire tonight, so I am helping by using them." | Expiring credits remain the owner's decision; speculative burn is still unauthorized spend. |
| "Running five calls in parallel is faster." | Parallel burn multiplies waste when inputs or prompts need one correction after call 1. |
| "I will summarize all costs at the end of the session." | Delayed reporting hides drain until it is too late; report cost inside the reply that spent it. |
| "I could not read the balance, so I assumed it was plenty." | Unreadable balance means unknown risk; disclose `unreadable` and pause for owner sign-off. |

## Red Flags

Pause immediately whenever any of these warning signs appear in your plan or draft:

1. Calling a metered tool, premium model, or uncertain endpoint without a fresh approval in the current turn for that action.
2. Splitting work into multiple small calls to feel below an approval threshold.
3. Launching parallel metered requests before inspecting the result of the first single call.
4. Silently switching models, endpoints, or accounts when the approved route errors or throttles.
5. Running retry loops or "just checking" pings after seeing a quota, rate-limit, or billing error.
6. Clicking or automating reset, claim, redeem, buy, top-up, or upgrade controls.
7. Using words like "wasting", "free money", or "expires tonight" to push the owner into spending.
8. Finishing a metered reply without a Spend report line naming resource, cost/unreadable, and remaining.
9. Overwriting or skipping ledger entries, or inventing balance figures when the tool did not show them.

## Anti-Patterns

| Anti-pattern | Before | After | Why |
| --- | --- | --- | --- |
| Blanket carryover | Treats last week's approval as standing budget | Re-asks with today's action, balance, and estimate | Context, balance, and urgency shift between runs |
| Silent paid fallback | Switches to paid tier when free tier hits cap | Stops, saves state, asks owner with options | Prevents surprise charges and broken trust |
| Parallel fan-out burn | Launches 5 paid runs simultaneously | Runs 1 call, inspects output, then decides next | Limits blast radius if prompt or input is flawed |
| Retry storm | Loops automatically on limit/throttle errors | Halts on first error, emits Limit-Hit Report | Stops wasted quota and extended lockouts |
| Quota probing | Pings capped endpoint repeatedly during lockout | Waits for known reset time or owner go-ahead | Avoids draining returning quota on noise |
| Deferred accounting | Mentions total spend hours later or not at all | Logs ledger row + Spend report in same reply | Keeps owner aware before next decision |
| Urgency nudging | Runs expiring credits "so they aren't lost" | States expiry date once; awaits owner instruction | Protects owner control over promos and trials |

## Done Checklist and Calibration Loop

### Done criteria

- [ ] Resource was checked against Section 1; uncertain tools defaulted to `limited`.
- [ ] Pre-spend balance/window read (or explicitly marked `unreadable`) with zero metered test pings.
- [ ] Cheapest viable route selected and inputs preflighted/batched locally before asking.
- [ ] Fresh Ask-First Approval Block issued with all five slots and owner gave explicit yes in the moment.
- [ ] Owner-only buttons (reset, buy, claim, upgrade, auto-renew) left strictly untouched.
- [ ] Execution ran one call at a time, with zero auto-retries and zero silent fallback.
- [ ] If limited: work halted, partial state saved locally, Limit-Hit Report emitted, zero probing.
- [ ] Append-only ledger row recorded and Spend report included inside the exact reply that spent it.

### Estimate calibration loop

After every few metered runs (or whenever actual usage diverges meaningfully from the estimate), review the last ledger entries:

1. Compare `Est.` vs `Actual` and note whether the miss came from input size, output length, hidden overhead, or retry confusion.
2. Adjust the next estimate basis using observed numbers rather than optimistic guesses.
3. Note any surprise window rule (such as a rolling weekly cap behind a short-window meter) directly beside the resource name in the ledger so future Ask-First blocks surface it upfront.
