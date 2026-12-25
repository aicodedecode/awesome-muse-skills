---
name: muse-memory
description: "Search, cite, audit, and lint Meta Muse native Markdown memories (`MEMORY.md`, `memory/YYYY-MM-DD.md`, `memory/bank/`, `memory/people/`) using the read-only local `mboost` CLI or MCP tools. Use when recalling multilingual/Japanese facts, expanding line-range citations, checking memory health (`mboost doctor`), or linting stale open items."
category: productivity
---

# muse-memory — Read-Only Companion for Muse Native Memory

Use an already-installed `mboost` binary (`muse-memory`, MIT: https://github.com/ojungo69/muse-memory) alongside Muse's native Markdown memory. Keep ownership split cleanly:

- **Muse native memory owns writes and standing context**: keep using normal memory writes, `MEMORY.md` updates, and consolidation.
- **`muse-memory` owns high-precision recall, diagnostics, and auditing**: strictly read-only on source Markdown; all index and report state stays inside `.mboost/`.

## Prerequisites

Install `mboost` locally from the project repository before using this skill (https://github.com/ojungo69/muse-memory). This skill never downloads binaries or modifies source Markdown notes.

## Quick Setup

Bootstrap a workspace and preview local Muse integration files:

```bash
mboost init
mboost connect --target muse          # dry-run preview
mboost connect --target muse --apply  # write files under .mboost/integrations/muse/
```

## When to Use

1. **Multilingual, Japanese, or identifier recall** (short CJK terms, mixed-script tokens, code symbols, paraphrases, or cross-tier lookups across `MEMORY.md`, `memory/bank/`, `memory/people/`, and daily logs):
   - Run `mboost search "<query>" --json` (or MCP `memory_search`).
   - Narrow scope when known with `--tier entity`, `--tier bank`, `--since YYYY-MM-DD`, `--until YYYY-MM-DD`, `--path people/`, or `--max-per-file 2`.
   - Pass `--fts-only` for zero-model lexical lookups.

2. **Two-stage citation expansion** (read full context instead of guessing from snippets):
   - Pass the returned `citation` (`path#Lstart-Lend`) to `get`:
     ```bash
     mboost get "memory/people/alex-rivera.md#L7-L13" --section --json
     ```
   - Or call MCP `memory_get` with `target` and `section: true` (or `context: 8`).

3. **6-category memory health audit** (periodic review or before planning):
   ```bash
   mboost doctor --json
   ```
   Checks context budget & bloat, consolidation lag, safety leak / rule drift, secret exposure (masked previews only), broken relative links, and near-duplicate / dormant notes. Returns non-destructive fix hints only.

4. **Freshness & deadline linting**:
   ```bash
   mboost lint --only-action --json
   mboost status --json
   ```
   Silence or snooze a known item without editing Markdown:
   ```bash
   mboost lint-ack add memory/2026-11-25.md:5 --reason "Handled offline" --until 2026-12-31
   ```

## Safety & Operational Rules

- **Default-on secret redaction**: `search`, `get`, and MCP tools redact detected credentials (`[REDACTED:<kind>]`) by default. Opt out (`--no-redact` / `redact: false`) only when the user explicitly requests raw text.
- **Strictly read-only**: Never overwrite `MEMORY.md` or write `--out` reports inside `memory/`; keep reports under `.mboost/` or stdout.
- **Cite exact lines**: Include returned `citation` values (`path#Lstart-Lend`) when reporting recalled facts.
- **No destructive actions or network uploads**: All indexing and querying runs locally.
