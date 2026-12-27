---
name: skill-catalog-health-check
description: "Audits a directory or repository of SKILL.md files together with generated indexes, manifests, and documentation to uncover drift, identity collisions, attribution gaps, safety-surface mismatches, and CI blind spots, then guides fixes in separate reviewable slices. Use when auditing or reconciling a skills catalog, regenerating an index, checking README counts, vetting imported skill packs, or adding catalog validation gates."
category: workflow-automation
---

# Skill Catalog Health Check

A catalog README records what someone once believed the repository held.
The filesystem, parser output, and executable content record what it actually holds.
Treating headline numbers, badges, or inherited review notes as fact hides silent drift and overstates safety.
This workflow inspects actual sources per population, reconciles every derived surface, and lands fixes in narrow slices a maintainer can review line by line.

## Audit Sequence

```text
Catalog audit requested
  -> 1. Inventory: count files and dirs by population (never trust docs)
  -> 2. Count drift: reconcile badges, headline totals, and table sums
  -> 3. Index drift: diff dirs vs index both ways + test parser shapes + idempotence
  -> 4. Identity: check duplicate names, name-vs-slug, non-unique keys, legacy URLs
  -> 5. Attribution: tally missing source, provenance, and license (mark unknown honestly)
  -> 6. Safety surface: scan behaviors, triage defensive text, verify doc claims
  -> 7. Validation & CI gaps: map unchecked invariants + PR trigger + freshness gate
  -> 8. Emit structured findings with counts, paths, and before/after baseline
  -> 9. Fix in separate reviewable slices (preserving curated categories)
  -> 10. Re-run checks after each slice + turn recurring drift into CI gates
```

## Scope and Non-Authority

Run the full sequence before editing any catalog file, regenerating an index, or endorsing a catalog claim. Skip only checks whose artifact genuinely does not exist (for example, index parity on a folder that maintains no generated index), and state that explicit reason in the report.

This workflow is read-only during phases 1 through 8. It inspects, counts, compares, and reports; it never self-approves a release, fabricates missing provenance, commits changes, pushes branches, or edits upstream imported files in place. If a check cannot run because a local tool or runtime is unavailable, record that check as `unverified` with the missing prerequisite rather than implying it passed.

## 1. Inventory First

Count the repository directly before opening summary prose. Separate distinct populations because rules, ownership, and safety expectations differ sharply across them.

| Population | What belongs here | Why separate it |
| --- | --- | --- |
| Authored originals | Canonical `SKILL.md` directories maintained inside this repo | Full bar for frontmatter, license, safety, and tests |
| Imported packs | Vendored, mirrored, or community-contributed skills from outside | Needs provenance, license clarity, and independent safety vetting |
| Mirrors and aliases | Symlinks, generated copies, or thin redirect stubs | Exclude from unique counts to prevent inflated totals |
| Support code | Scripts, validators, generators, templates, and fixtures | Not skill entries; track separately for audit and test scope |
| Index and registry entries | Machine-readable catalogs, manifests, and generated listings | Derived state; verify against canonical directories, never vice versa |

Check each inventory step against observable output:

1. List real directory paths containing `SKILL.md`, resolving aliases so one file never counts twice.
2. Separate authored originals from imported packs using repository policy or directory layout; if ownership is ambiguous, put those paths in an `unclassified` bucket instead of guessing.
3. Count support files by type (validation scripts, generator code, data schemas, test fixtures).
4. Record the raw row count of every index, manifest, and registry file alongside the exact file path and line or entry format.
5. Check arithmetic: `originals + imports + unclassified = total unique skill directories`. Any gap means a nested file, hidden folder, or non-standard filename escaped the scan.

## 2. Count Drift

Derived numbers rot whenever a pull request adds, renames, or removes a directory without updating every hand-maintained summary. Compare every numeric claim against the inventory from Section 1.

| Surface | Failure mode | Verification check |
| --- | --- | --- |
| Top badges and shields | Static badge frozen at an earlier release count | Match badge integer to total unique directories (or named population) |
| README headline prose | Sentence quotes last quarter's total or mixes skills with scripts | Extract every count phrase and pair it with its actual denominator |
| Category table rows | Individual rows sum to a number different from the printed total | Recompute column sum manually or via script; compare to footer and badge |
| Per-population summaries | Claims "X original, Y community" with inverted or stale split | Compare each figure to Section 1 population buckets |
| Manifest or package metadata | Declared skill count or entry array lags the folder tree | Diff declared entries against canonical directory list |

Record mismatches as exact tuples: `(surface path, stated value, observed value, delta)`. When a single table omits an `unclassified` or `deprecated` row, explain the delta instead of silently folding it into another category.

Check: if the printed total happens to match the directory count while two category rows are off in opposite directions (`+2` and `-2`), flag both rows. Matching totals can still mask compensating errors.

## 3. Index Drift and Frontmatter Parser Traps

### Bidirectional parity

Compare canonical directories and generated index entries in both directions; a one-way check misses half the bugs.

- **Directories missing from index (omissions):** skills users cannot discover through tooling or listings.
- **Index entries missing from disk (dangling records):** dead links, broken lookups, and stale removals.
- **Field-level drift:** inspect every indexed entry for blank descriptions, truncated sentences (hard character cuts mid-word), collapsed newlines, lost quotes or colons, wrong category labels, stale relative paths, or unexpected encoding artifacts.

### Frontmatter parser failure shapes

Naive line-splitting parsers drop fields silently without throwing errors. Audit both the parser code and its generated output for these recurring input shapes:

| Frontmatter shape | How naive parsers break | Expected behavior |
| --- | --- | --- |
| Block scalars (`\|`, `>`, `\|-`, `>-`) | Store the literal indicator symbol or only the first indented line | Unfold or preserve full scalar text cleanly |
| Multi-line quoted values | Truncate at the first newline or leave stray quotes | Join continuation lines per YAML rules |
| Leading comments or blank lines | Fail to detect opening fence and emit empty metadata | Skip permissible leading whitespace/comments or raise clear parse error |
| Missing or unclosed frontmatter | Crash, skip silently, or swallow the entire markdown body | Emit explicit validation error naming file and line |
| Unquoted colons or hashes | Split on wrong delimiter and lose trailing text | Parse with a real YAML library, not ad-hoc regex |
| UTF-8 BOM or CRLF endings | Miss opening fence due to invisible prefix or trailing carriage return | Normalize line endings and reject or strip BOM consistently |
| Duplicate YAML keys | Silently overwrite earlier key with later key | Reject duplicate keys as a hard error |

Check: test the parser on a small synthetic fixture covering every shape above before trusting regenerated output across the full catalog.

### Regeneration idempotence

Run the generator once to a scratch output, record the result, then run it a second time with zero source edits. Compare outputs byte for byte. If two consecutive runs differ (due to current timestamps, unstable filesystem traversal order, nondeterministic tie-breaks, or unsorted sets), the generator is not idempotent. Fix sorting and remove volatile fields before enforcing CI freshness.

## 4. Identity Collisions and Legacy URLs

Catalogs break subtly when two entries share an identifier or when renaming a slug breaks outside links.

1. **Duplicate frontmatter `name`:** group every skill by normalized `name` (lowercased, trimmed). Any group with count > 1 is a collision, even if folders differ.
2. **`name` versus directory slug:** compare each directory basename against its frontmatter `name`. Flag case mismatches, underscore/hyphen splits, version suffixes, and renamed folders whose header stayed behind. Record whether repository policy mandates exact equality or allows scoped exceptions.
3. **Non-unique routing and list keys:** inspect generator, router, search, and UI code for maps or dictionaries keyed by a field that is not guaranteed unique (display title, short alias, category name, truncated slug, or basename without namespace). Silent overwrites make one skill vanish from routing without raising an error.
4. **Legacy URL and anchor preservation:** before renaming a folder, slug, or heading anchor to resolve a collision or naming violation, check internal links, index anchors, and known external paths. Record an explicit mapping table (`old path or anchor -> new canonical target`) so redirects, compatibility stubs, or release-note links keep historical bookmarks working.

| Collision type | Risk | Required fix |
| --- | --- | --- |
| Same `name` in two authored dirs | Ambiguous routing and overwritten lookup map entry | Rename one canonical `name` + folder; preserve old URL reference |
| Authored skill vs imported skill share `name` | Imported copy shadows local standard or vice versa | Namespace or qualify identity; enforce unique key in validator |
| Folder slug differs from `name` | Broken path derivation in loaders and docs | Align folder and `name`, or register explicit policy alias |
| Duplicate heading/index anchor | Deep links jump to wrong entry | Anchor by unique canonical ID/slug, keep legacy anchor alias |

Check: after resolving a collision, assert `unique(keys) == total entries` across every index, map, and route table, and confirm every legacy path in the mapping resolves to a valid destination.

## 5. Attribution and Provenance Gaps

Borrowed skills without origin metadata expose maintainers to licensing disputes, stale forks, and accidental claims of original authorship.

- Tally per population (originals vs imports): missing source/origin repository, missing author or maintainer reference, missing upstream revision/tag/date, missing license identifier, and missing modification indicator (unedited vs locally adapted).
- Distinguish repository-level default license from per-import licenses. A root LICENSE file covers authored originals only unless imported sources explicitly carry compatible terms and provenance.
- **Never invent a license, author, or upstream URL.** Do not infer "MIT" from repo context, neighbor files, or common ecosystem habits.
- Mark unresolved entries honestly with `unknown` (or `unverified`) and surface the exact count per missing field in the audit report. Leaving an honest `unknown` exposes real maintenance debt; guessing creates false compliance.

Check: every newly added attribution value in a fix slice must point to an observed license header, primary source file, or explicit owner confirmation.

## 6. Safety Surface and Claim Reconciliation

### What to inspect

Scan every `SKILL.md` and supporting file (never relying on badges or prior summaries) for six behavioral categories:

1. **Installer guidance:** instructions telling readers to fetch external packages, execute bootstrap helpers, or alter system tooling.
2. **Executable files:** scripts, binaries, or files with executable permission bits inside skill directories, especially where docs claim pure markdown.
3. **Credential-path mentions:** instructions or examples pointing at secret files, auth caches, token stores, or environment-variable exports holding secrets.
4. **Outbound transmission:** steps directing data, files, or diagnostics to external services or third-party endpoints.
5. **Destructive operations:** steps requesting file deletion, directory wipes, history rewrites, or forced overwrites of shared state.
6. **Instruction overrides:** text telling an assistant to suppress disclosure, bypass user approval, or rewrite host configuration.

### Separating real risk from defensive context

Raw keyword scans overcount wildly in security, audit, and guardrail catalogs because defensive skills name hazards to warn against them. Triage each hit manually using surrounding syntax:

- **Imperative action hit:** directs the agent or user to run a risky action, read a secret location, or transmit local data. Score as real surface requiring review or blocking.
- **Defensive-context mention:** forbids, audits, or describes a hazard class ("reject unapproved setup steps", "block secret exposure"). Annotate as `triaged: defensive-context` with the exact line reference; do not suppress it silently from the raw count, and do not inflate error counts by mislabeling warnings as threats.

### Error versus warning split by population

| Finding class | Authored original | Imported / legacy pack | Audit / guardrail skill |
| --- | --- | --- | --- |
| Prescriptive secret access or exfiltration | `error` (block merge) | `error` (block merge) | `error` if prescriptive; `info` if strictly prohibitory |
| Instruction override / hidden action | `error` (block merge) | `error` (block merge) | `error` if prescriptive; `info` if quoted counter-example |
| Unapproved installer instructions | `error` unless policy permits | `error` on new additions; `warning` during legacy triage | `info` if strictly warning against them |
| Unexpected executable file | `error` if undocumented | `warning` pending line-by-line review | `warning` pending review |
| Missing license or provenance | `error` (repo policy required) | `error` on new imports; tracked `warning` with `unknown` for legacy | Same as its population |
| Count or doc claim mismatch | `warning` (or `error` under strict CI) | `warning` | `warning` |

### Docs claims versus scan reality

Inspect every unqualified quality or safety promise in READMEs, headers, PR templates, and landing pages (for example: "safety-reviewed", "pure text", "zero external steps", "fully licensed", "validated"). Compare each claim against scan reality:

- If 12 of 40 imports have unreviewed scripts or `unknown` licenses, a banner saying "every skill is safety-reviewed and MIT licensed" is factually false.
- Fix by narrowing the claim to match observed coverage (naming exact counts and exceptions) or completing the missing reviews first.

## 7. Validation and CI Gaps

A one-time cleanup drifts again within weeks unless mechanical checks lock the invariants down. Audit the repository's automated checks against what can actually break:

| Invariant | Common gap | Deterministic gate to add |
| --- | --- | --- |
| Frontmatter syntax and fields | Validator checks file existence only, or parses with regex | Real YAML parse + required keys + duplicate-key rejection |
| Bidirectional index parity | No check compares directories against generated index | Fail if any dir is unindexed or any entry is dangling |
| Index freshness and idempotence | Generator run manually on author laptops; stale commits merge | Regenerate in temp path and diff against committed output |
| Identity uniqueness | Allows duplicate `name` or mismatched slug/folder silently | Assert unique normalized `name` and map keys across catalog |
| Doc counts and table sums | README badges and category sums never checked automatically | Parse declared counts and table rows; compare to directory inventory |
| Safety-surface baseline | Zero automated flagging of new executables or risky directives | Report new surface hits on changed files with explicit triage note |
| Pull-request trigger | Checks run only after merge on default branch or manually | Require validation job on pull requests touching skills, indexes, or docs |

Distinguish mechanical checks from judgment calls. Mechanical invariants (parity, uniqueness, sums, idempotence, required fields) belong in deterministic CI gates. Judgment calls (whether a hit is defensive context, whether a category name fits, whether an old URL needs a redirect) belong in written review guidelines checked by maintainers.

## 8. Fix Slicing and Category Preservation

Never bundle parser repairs, regenerated indexes, routing refactors, doc rewrites, attribution backfills, and CI configuration into one giant commit. Reviewers cannot verify generated diffs mixed with hand-edited logic, and one disputed choice stalls every safe fix.

Execute fixes in separate, reviewable slices in dependency order:

| Slice | Scope | Excluded from this slice | Review check |
| --- | --- | --- | --- |
| 1. Parser fix | Fix frontmatter extraction + add fixture tests for broken shapes | Index commit, docs edits, routing changes | Fixture inputs parse cleanly without truncation |
| 2. Index regeneration | Re-run fixed generator to refresh index outputs only | Hand edits to generated files, README rewrites | Zero hand edits; second run produces zero diff |
| 3. Identity and routing fix | Resolve collisions, fix non-unique map keys, add legacy URL aliases | Unrelated prose cleanup, CI changes | Unique keys asserted; legacy links still resolve |
| 4. Attribution cleanup | Add verified source/license data; mark unresolved entries `unknown` | Guessed licenses or invented provenance | Every new value cites an observed source |
| 5. Docs and claims fix | Reconcile badges, totals, table sums, and safety-claim wording | Changes to scripts or generated indexes | Every printed figure matches Section 1 inventory |
| 6. Validator and CI gate | Add missing invariant checks, PR trigger, and freshness diff | Unrelated catalog edits or backfills | Deliberate fault triggers red; clean tree passes |

### Preserving curated categories

Before running any generator that rewrites category groupings, section order, featured badges, or human notes:

1. Snapshot existing category assignments and ordering per canonical slug.
2. Confirm whether the generator preserves manual category metadata or overwrites it with defaults.
3. After regeneration, diff `old category per slug -> new category per slug`. Flag any unrequested reshuffle immediately and fix the generator config before proposing the slice.

### Context and phase boundaries

- Finish the read-only audit (Sections 1 through 7) in one continuous pass so cross-surface contradictions stay visible together.
- At the handoff from audit to each fix slice, prefer a fresh context or clean checkpoint seeded with the findings list and slice scope; keep independent slices isolated in their own diffs.
- If a check requires a maintainer decision (renaming a published slug, retiring an unmaintained import, approving a new CI policy), pause at that slice and present at most 3 options with trade-offs.

## 9. Evidence Rules and Output Contract

Every reported finding must use this five-field shape so reviewers can verify it independently:

```text
ID / Severity / Population: <id> | <error | warning | info> | <original | import | unclassified | infra>
Check: <exact invariant inspected>
Count: <exact integer affected>
Example: <repo-relative path (plus line/field or key)>
Observed: <verbatim mismatch, diff snippet, or tool output summary>
```

Close every audit (and every completed fix slice) with a compact before/after table:

| Metric | Before | After | Check status |
| --- | --- | --- | --- |
| Unique skill dirs (originals / imports) | `<n> (<o> / <i>)` | `<n> (<o> / <i>)` | `verified` / `unverified` |
| Count mismatches (badge / prose / table sum) | `<n>` | `<n>` | `verified` / `unverified` |
| Index omissions / dangling entries | `<o> / <d>` | `<o> / <d>` | `verified` / `unverified` |
| Parser truncation or blank descriptions | `<n>` | `<n>` | `verified` / `unverified` |
| Duplicate names / non-unique key collisions | `<n>` | `<n>` | `verified` / `unverified` |
| Missing provenance / `unknown` license | `<p> / <l>` | `<p> / <l>` | `verified` / `unverified` |
| Untriaged safety hits (imperative / defensive) | `<i> / <d>` | `<i> / <d>` | `verified` / `unverified` |
| Generator idempotent on repeat run | `yes` / `no` | `yes` / `no` | `verified` / `unverified` |

Evidence rules:

- Never write "clean", "zero issues", "idempotent", or "all licensed" without observed output from the current run.
- Mark skipped or blocked checks `unverified` and name the exact missing tool, file, or permission.
- Re-run every affected check after applying any slice; stale observations expire the moment a file changes.

### Worked Example: Reading a Drift Cluster

Illustrative excerpt from a single read-only pass across a small catalog:

| Surface | Stated value | Observed value | Follow-on slice |
| --- | --- | --- | --- |
| README badge | `48 skills` | `46 unique dirs (28 original, 18 import)` | Slice 5 (docs) |
| Category table sum | `46` (matches dirs!) | Rows sum to `46` only via `+2` unpruned / `-2` omitted | Slice 5 (docs) |
| Generated index | `46 entries` | `44` matched, `2` dangling, `2` missing, `3` truncated at `>-` | Slice 1 then Slice 2 |
| Import license banner | `"All skills MIT"` | `11` of `18` imports have `unknown` license metadata | Slice 4 + Slice 5 |
| Security banner | `"Safety-reviewed"` | `4` imports contain executable scripts not yet inspected | Slice 5 (narrow claim) |

Notice how the category total looked healthy on the surface while concealing four errors across rows, and how fixing the README alone before Slices 1 and 2 would have preserved a broken index.

## Situation Lookup

| Situation or request | Start here | Next move |
| --- | --- | --- |
| "Are our README numbers still accurate?" | Sections 1 and 2 | Emit count delta tuples; propose Slice 5 only |
| "The generated index dropped half a description" | Section 3 (parser shapes) | Build minimal fixture, do Slice 1 before Slice 2 |
| "Index differs every time I regenerate" | Section 3 (idempotence) | Fix unstable sort or volatile field before CI gate |
| "Two skills overwrite each other in search" | Section 4 (non-unique keys) | Key by canonical ID, preserve legacy URLs (Slice 3) |
| "We need to rename a colliding skill slug" | Section 4 (legacy URLs) | Record alias map before moving files |
| "Show how many imports lack a license" | Section 5 | Tally per population; mark missing as `unknown` |
| "Is it accurate to call this catalog safety-reviewed?" | Section 6 (doc claims vs scan) | Triage hits; narrow banner or finish reviews |
| "A security skill triggered 20 scanner warnings" | Section 6 (defensive context) | Separate imperative hits from prohibitory warnings |
| "Regenerating scrambled our curated sections" | Section 8 (category preservation) | Diff slug-to-category map; keep manual curation |
| "Stop drift from sneaking back in on PRs" | Section 7 | Add failing-first invariant check + PR freshness gate |

## Pressure Scenarios

### 1. Pre-release number patch
- **Pressure:** "Release goes out in ten minutes, just change the README count to match the badge."
- **Trap:** Copying an unverified badge into prose can lock in the wrong number and hide unindexed folders or table-sum errors.
- **Move:** Count actual directories per population first (seconds), check category sums, and report exact deltas before editing any line.

### 2. Giant omnibus cleanup
- **Pressure:** "Doing parser fix, index regen, docs, and CI in one PR saves review cycles."
- **Trap:** Mixing hand-edited logic with generated output buries regressions, obscures category reshuffles, and forces all-or-nothing approval.
- **Move:** Split into ordered slices from Section 8. Keep Slice 2 purely generated with zero manual edits.

### 3. Cosmetic green attribution
- **Pressure:** "Assume MIT for the 14 older imports without license headers so the audit turns green."
- **Trap:** Invented licenses fabricate legal clearance and conceal real maintenance debt from maintainers and downstream users.
- **Move:** Record `unknown` with exact counts and file paths. Only fill a license value backed by an observed primary source or owner sign-off.

### 4. Protecting the safety banner
- **Pressure:** "Our banner already says safety-reviewed, and those scanner hits are just noisy security docs anyway."
- **Trap:** Dismissing hits without line-level triage hides real imperative instructions next to defensive text, keeping an inaccurate repo-wide claim alive.
- **Move:** Triage every hit as imperative vs defensive with file and line evidence. Narrow the banner wherever gaps remain.

### 5. Manual patch on generated output
- **Pressure:** "Just hand-fix the two truncated lines in the index instead of repairing the parser."
- **Trap:** The next regeneration silently wipes the manual fix and leaves the underlying parser bug corrupting future entries.
- **Move:** Fix the parser (Slice 1) with a fixture reproducing the shape, then regenerate (Slice 2) and confirm idempotence.

## Rationalization Table

| Tempting excuse | Catalog reality |
| --- | --- |
| "The README badge was updated last week, so it is close enough." | Derived prose drifts on every merged folder; count actual directories first. |
| "Total matches the folder count, so the category table is fine." | Opposite errors cancel in totals; sum every row independently. |
| "One-way check from dirs to index is enough." | One-way scans miss dangling records pointing at deleted or renamed skills. |
| "The generator exited cleanly, so the output is trustworthy." | Naive parsers drop block scalars and multi-line values silently with exit code zero. |
| "We ran it once and got clean output, so it is idempotent." | Idempotence requires comparing two consecutive runs with zero edits between them. |
| "It is probably MIT like the rest of the repo." | Root license does not relicense third-party imports; mark missing items `unknown`. |
| "Scanner noise in audit docs means we can skip safety review." | Real prescriptive risks hide inside noisy reports; triage hits individually by syntax. |
| "A single big cleanup PR is faster for maintainers." | Mixed generated and manual diffs slow review and hide category reshuffles. |
| "We can skip legacy URLs because nobody linked the old slug." | Renamed slugs silently break external bookmarks and downstream configs; map aliases explicitly. |

## Red Flags

Treat any of the signs below as an immediate halt signal to fix your audit method:

1. Editing README counts or badges without first listing unique directories per population.
2. Hand-editing a generated index file to hide a parser defect.
3. Declaring a catalog "clean", "licensed", or "idempotent" without observed command/diff output from this session.
4. Assigning a license or upstream author without citing an observed source file or owner confirmation.
5. Suppressing raw safety-scan hits before triaging imperative vs defensive context line by line.
6. Combining parser code, generated output, routing refactors, docs rewrites, and CI wiring in one diff.
7. Regenerating an index without comparing old vs new category assignments per slug.
8. Adding a validator that omits pull-request triggers or freshness comparison against committed output.
9. Reporting findings without exact counts and at least one concrete example path.

## Anti-Patterns

| Anti-pattern | Before | After | Why |
| --- | --- | --- | --- |
| Doc-first counting | Quotes README total as baseline | Counts canonical dirs by population first | Docs lag behind merged directory changes |
| Regex frontmatter slicing | Splits lines on first colon and drops block text | Real YAML parser tested on fixture shapes | Prevents silent truncation and lost tags |
| One-shot regen trust | Regenerates once and commits immediately | Runs twice, diffs bytes, checks category map | Catches nondeterminism and reshuffled curation |
| Name-only lookup map | Keys search/routing table by display title or alias | Keys by unique canonical ID; preserves old URLs | Eliminates silent shadowing overwrites |
| Optimistic license backfill | Labels missing imports with root repo license | Marks `unknown` and reports exact backlog count | Prevents fabricated compliance claims |
| Blanket safety dismissal | Ignores all hits citing "security docs" | Triages imperative vs defensive per line | Keeps real hazards visible beside warnings |
| Unbounded mega-PR | Fixes parser, index, docs, routing, CI together | Six ordered, single-purpose slices | Keeps reviews crisp, reversible, and auditable |

## Done Checklist and Prevention Loop

### Done criteria

- [ ] Unique directories counted per population with aliases separated and support code tallied separately.
- [ ] Badges, headline totals, manifest entries, and category row sums reconciled with delta tuples.
- [ ] Bidirectional index parity checked (omissions and dangling entries) plus field truncation review.
- [ ] Parser tested on tricky frontmatter shapes and generator confirmed idempotent across two runs.
- [ ] Duplicate `name` values, `name`-vs-slug drift, non-unique map keys, and legacy URL aliases verified.
- [ ] Attribution and license gaps counted per population with honest `unknown` markers (zero invented values).
- [ ] Safety hits triaged (imperative vs defensive), split by population severity, and checked against doc claims.
- [ ] Validator blind spots, PR trigger status, and index freshness gate gaps listed clearly.
- [ ] Fixes split into separate reviewable slices with curated category preservation diffed before/after.
- [ ] Every finding cites count, example path, and observed output; unexecuted checks marked `unverified`.

### Prevention loop

After landing the slices, feed each recurring defect back into the repository environment: convert mechanical failures (parity, uniqueness, sums, parser fixtures, freshness) into automated PR gates, and record judgment rules (defensive-context triage format, import attribution bar, legacy URL alias policy) in contributor review docs so the next audit starts cleaner than the last.
