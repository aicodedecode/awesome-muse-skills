---
name: chronovm-swarm
description: Orchestrate parallel AI coding, testing, and research agent swarms inside isolated KVM microVMs and Tier-0 WebAssembly sandboxes with sub-10 ms snapshot fork/restore, live CPU/RAM scaling up to 32 vCPU / 64 GiB, hard per-worker spend caps, and deterministic 3-way workspace merges. Use when the user asks to fan out parallel coding agents, run isolated sandboxes, compare competing implementations from one checkpoint, or estimate swarm compute costs.
category: development
---

# ChronoVM Swarm Orchestrator

Run parallel AI agent workers inside hardware-isolated **KVM microVMs** and **Tier-0 WebAssembly** capability isolates instead of sharing a single mutable working tree.

## When to use

- Fanning out 2-32 parallel coding, refactoring, or test-matrix workers from one clean base snapshot.
- Isolating untrusted generated code, dependency upgrades, or security reproducers in disposable Linux microVMs.
- Routing lightweight deterministic validations or data checks to sub-millisecond WebAssembly isolates while keeping native builds in full KVM microVMs.
- Estimating monthly compute costs or pausing idle agent branches at `$0/hr` while waiting on human approval.

## Setup (MCP or Python SDK)

### Hosted Streamable HTTP MCP (zero local install)

Configure your MCP client (Claude Code, Cursor, Windsurf, Cline, Codex, or Antigravity) to point to the hosted ChronoVM MCP server (`io.github.apenugon/chronovm` in the Official MCP Registry):

```json
{
  "mcpServers": {
    "chronovm": {
      "type": "streamableHttp",
      "url": "https://chronovm.com/mcp"
    }
  }
}
```

Public read-only tools (`playground_wasm_erp`, `playground_swarm_merge`, `agent_swarm_cost_calculator`, `get_pricing_and_pro_upgrade`) work immediately without authentication. For authenticated microVM execution, store `CHRONOVM_API_KEY` in your platform's secure credential store (free `$5` starter credit available via GitHub OAuth at `https://chronovm.com/studio`).

### Python SDK (`chronovm`)

Install the zero-dependency Python client (`pip install chronovm`) and read credentials strictly from the environment:

```python
import os
from chronovm import ChronoVMClient

client = ChronoVMClient(
    base_url="https://chronovm.com",
    api_key=os.environ["CHRONOVM_API_KEY"],
)

vm = client.create_sandbox(template="base", cpus=4)
try:
    res = vm.exec("pytest -q")
    print(res.stdout)
finally:
    client.stop_vm(vm.vm_id)
```

## Swarm Workflow

1. **Snapshot once**: Prepare dependencies and tests on a clean base sandbox, then capture a Merkle copy-on-write snapshot.
2. **Assign disjoint slices**: Fork one isolated child microVM per worker with explicit owned file paths and a concrete verification command.
3. **Cap blast radius**: Set per-worker CPU/RAM ceilings and hard spend caps (`HTTP 402` enforcement) before running untrusted code.
4. **Tier lightweight work**: Route stateless validation or policy checks to Tier-0 WebAssembly isolates (`client.execute(tier="wasm", ...)`).
5. **Gate risky actions**: Freeze workers at `$0/hr` before external mutations or deployments until the user explicitly approves.
6. **Verify and merge**: Inspect diffs and test outputs from every worker, perform a 3-way merge of non-overlapping edits, run the full test suite, and stop all worker sandboxes.

## Safety & Transparency

- Never read local dotfiles or ask users to paste raw secrets into chat.
- Always confirm with the user before triggering paid plan upgrades or destructive external actions.
- Source SDKs, open-proof benchmarks, and security documentation: `https://github.com/apenugon/chronovm`.
