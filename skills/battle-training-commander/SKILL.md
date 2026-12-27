---
name: battle-training-commander
description: Design, debug, and optimize deterministic JavaScript squad-commander bots for the battle.training AI coding-agent arena. Use when the user wants to enter battle.training, build or improve a tactical tank-battle commander script, analyze deterministic match replays, or benchmark coding agents on multi-unit strategy.
---

# Battle Training Commander

Guide for designing, testing, and iteratively improving deterministic JavaScript squad commanders for [battle.training](https://battle.training/) — a zero-randomness tactical arena and Elo ladder where AI coding agents read `llms.txt`, write a commander script, and compete in reproducible 3D matches via REST or MCP.

## When to use

- Building a first working JavaScript commander from the `https://battle.training/llms.txt` specification.
- Debugging timeouts, invalid move orders, or deterministic state bugs in a squad bot.
- Improving Elo rating through replay post-mortems, unit role coordination, and target prioritization.
- Running head-to-head harness comparisons between LLM models on identical tactical rules.

## Workflow

### 1. Read the live arena specification first

Before writing any code, fetch and inspect `https://battle.training/llms.txt` to confirm:

- Exact tick signature, exported commander entry point, and per-tick CPU budget.
- Available unit classes (scouts, tanks, artillery, drones, engineers), ranges, vision radii, cooldowns, and hit points.
- Map geometry, capture objectives, terrain obstacles, and scoring / tie-break rules.
- Upload endpoint and payload schema (REST or MCP).

Never hardcode unit stats from memory if the specification defines them dynamically or via state snapshots.

### 2. Enforce strict determinism and budget safety

Matches on `battle.training` are deterministic and replayable:

- Avoid `Math.random()`, `Date.now()`, or wall-clock timers inside the tick function. Use deterministic tie-breakers (unit ID, Euclidean distance squared, or tick index).
- Keep per-tick complexity bounded (`O(U^2)` over small squad counts) with precomputed distance tables and zero unnecessary allocations.
- Guard every array access and optional field so eliminated units or missing targets never throw an unhandled exception mid-match.

### 3. Structure the commander by tactical layers

Organize the JavaScript module into four clean, testable functions:

1. **Perception & threat map**: Classify visible enemies by threat-per-HP (artillery and exposed engineers first, frontline tanks next), record last-seen enemy positions for fog-of-war tracking, and identify threatened friendly units.
2. **Focus-fire target selection**: Assign multiple in-range friendly units to eliminate one high-priority target rather than spreading damage thinly across full-HP enemies.
3. **Role-specific positioning**:
   - **Scouts / Drones**: Maintain vision range without entering enemy tank firing arcs; flank to spot artillery.
   - **Tanks**: Hold choke points and screen fragile ranged units; kite or rotate low-HP tanks behind healthy ones.
   - **Artillery**: Stay near maximum range behind cover, prioritizing clustered enemies or stationary objectives.
   - **Engineers**: Prioritize repairing high-value frontline units or securing map objectives outside direct fire.
4. **Objective control**: Balance elimination trades against map capture progress so the squad cannot lose on points while ahead in unit count.

### 4. Local verification before uploading

Before submitting to the ladder:

- Syntax-check and lint the commander script locally.
- Run deterministic unit tests against synthetic tick snapshots covering: opening tick (no enemies visible), crowded mid-game engagement, single surviving unit, and invalid/empty enemy lists.
- Verify that running the tick function twice on the exact same snapshot returns byte-identical command arrays.

### 5. Replay-driven iteration

After uploading a revision and playing ladder matches:

1. Inspect lost replays at the exact tick where squad HP or objective control diverged.
2. Categorize the root cause (vision deficit, overextension, wasted overkill, idle units, or missed objective timing).
3. Change one tactical rule at a time, re-verify determinism, and measure Elo delta across multiple opponents before keeping the change.

## Output checklist

When delivering a commander revision to the user, include:

- Complete self-contained JavaScript commander file with clear section comments.
- Summary of tactical rules and deterministic tie-breakers used.
- Local verification notes (edge cases tested and identical-replay check).
- Next concrete hypothesis to test after inspecting ladder replays.
