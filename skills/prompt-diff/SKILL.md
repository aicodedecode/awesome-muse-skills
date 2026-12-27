---
name: prompt-diff
description: Run deterministic prompt regression tests, compare baseline vs candidate prompt token counts and projected monthly USD cost deltas across major LLMs, and enforce must-contain or forbid assertions in CI. Use when editing system prompts, reducing prompt token bloat, or gating prompt changes in pull requests.
category: ai-research
license: MIT
---

# Prompt Diff

Deterministic local diffing, token-cost impact modeling, and assertion testing for system prompts and agent instructions. Prevents silent prompt regressions and unexpected token-bloat bills before shipping.

## When to use

- Before merging edits to production system prompts, agent personas, or tool-routing instructions.
- When optimizing a verbose prompt to cut per-call token cost and wanting exact before/after metrics.
- When setting up lightweight CI regression checks (`must_contain`, `forbid`, `max_token_increase_pct`) without needing live LLM API calls.

## Practical workflow

1. **Compare baseline vs candidate prompt** (pure Python stdlib CLI from `https://github.com/chaladshop/prompt-diff`):
   ```bash
   python3 prompt_diff.py compare prompts/v1.txt prompts/v2.txt \
     --model gpt-4o-mini --monthly-calls 500000 --max-token-increase-pct 15
   ```
2. **Run a deterministic regression suite** against JSON test assertions (`must_contain`, `forbid`, token ceiling):
   ```bash
   python3 prompt_diff.py suite regression_suite.json
   ```
3. **Review the diff report**: Verify required policy clauses remain intact, forbidden strings stay absent, and monthly cost delta stays within budget.
4. **Gate CI**: Treat non-zero exit codes as blocking regressions until the prompt is revised or the budget threshold is explicitly updated.

## Safety & privacy

- Runs 100% offline on local prompt files with zero external API calls and zero telemetry.
- Source & MIT license: https://github.com/chaladshop/prompt-diff
