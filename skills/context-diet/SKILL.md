---
name: context-diet
description: Analyze repository token budgets, rank context-hog directories and files, compute context-window fill percentages, and generate clean .claudeignore or .cursorignore files. Use when an AI coding agent hits context limits, burns excessive tokens on build artifacts/lockfiles, or slows down on a large repo.
category: development
license: MIT
---

# Context Diet

Local-first repository token-budget profiler and ignore-file optimizer for AI coding assistants. Identifies which directories and files inflate prompt context windows and proposes safe ignore rules to cut wasted tokens.

## When to use

- When an agent session hits context-window limits early or incurs unexpectedly high input token counts.
- When onboarding an existing monorepo or legacy codebase into Claude Code, Cursor, or another agentic IDE.
- Before running automated repo-wide refactors where lockfiles, vendored assets, minified bundles, or build caches pollute retrieval.

## Practical workflow

1. **Profile the repository locally** (pure Python stdlib CLI from `https://github.com/chaladshop/context-diet`):
   ```bash
   python3 context_diet.py scan . --context-window 200000
   ```
2. **Inspect the top token hogs**: Look for generated directories (`dist/`, `build/`, `.next/`, `coverage/`), lockfiles, vendored binaries, SQL dumps, or large test fixtures that agents rarely need in full.
3. **Preview ignore suggestions before writing**:
   ```bash
   python3 context_diet.py suggest-ignore .
   ```
4. **Write `.claudeignore` / `.cursorignore` only after reviewing the proposed patterns** so critical source files or configs are never accidentally excluded:
   ```bash
   python3 context_diet.py suggest-ignore . --write .claudeignore
   ```
5. Re-run `scan` to verify the updated context-window percentage and token savings.

## Safety & privacy

- Reads file sizes and text locally; never uploads source code, filenames, or metrics anywhere.
- Never modifies or deletes source files — only writes ignore rules when explicitly requested.
- Source & MIT license: https://github.com/chaladshop/context-diet
