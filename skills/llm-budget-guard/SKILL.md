---
name: llm-budget-guard
description: Estimate LLM token and USD costs across major models plus free-tier or local alternatives, track spend in a local SQLite ledger, and enforce a fail-closed daily USD cap before running expensive agent tasks. Use before large batch agent runs, when comparing cheaper or local models, or when a user sets a strict daily budget.
category: development
license: MIT
---

# LLM Budget Guard

Local-first cost estimation and fail-closed daily spend enforcement for AI agent workflows. Uses pure Python standard library + local SQLite with zero telemetry and zero cloud uploads.

## When to use

- Before starting a long multi-step or batch agent run that could consume significant input/output tokens.
- When deciding between frontier APIs, low-cost models, free tiers, or local Ollama models.
- When a user sets a hard daily USD limit and wants execution to stop rather than silently overspend.

## Recommended agent workflow

1. **Estimate before calling**: Calculate projected token/USD cost across candidate models, ordered cheapest-first, including local/free-tier options.
   ```bash
   python3 llm_budget_guard.py estimate --file prompt.txt --output-tokens 2000
   python3 llm_budget_guard.py estimate --input-tokens 50000 --output-tokens 10000 --json
   ```
2. **Pre-flight fail-closed check (`--check-only`)**: Verify the planned call fits within the user's daily cap without recording spend yet.
   ```bash
   python3 llm_budget_guard.py guard --cap 5.00 --model claude-sonnet-4-5 \
     --input-tokens 200000 --output-tokens 20000 --check-only
   ```
3. **Record actual spend**: After completing a paid call, record actual token usage in the local SQLite ledger.
   ```bash
   python3 llm_budget_guard.py guard --cap 5.00 --model gpt-4o-mini \
     --input-tokens 12000 --output-tokens 3000 --label "batch-run"
   ```
4. **Stop immediately on exit code 2**: Exit code 2 means the daily cap would be exceeded or the ledger could not be verified. Stop, report `spent / cap / remaining` to the user, and wait for explicit instruction.
5. **Audit spend history**:
   ```bash
   python3 llm_budget_guard.py report --days 7 --format markdown
   ```

## Guardrails

- Never print, log, or ask the user to paste API keys into chat.
- Label model pricing estimates clearly as list-price snapshots; advise verifying current provider rates for billing-critical decisions.
- Never work around a blocked cap by splitting calls, switching ledgers, or raising limits without explicit user approval.
- Source & MIT license: https://github.com/chaladshop/llm-budget-guard
