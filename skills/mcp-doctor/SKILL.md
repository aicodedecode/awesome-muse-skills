---
name: mcp-doctor
description: Audit local stdio MCP servers and agent skill repositories for JSON-RPC 2.0 handshake latency, tool inputSchema validity, plugin manifest completeness, and accidental secret leaks. Use when debugging an MCP server, benchmarking tool startup latency, or auditing an MCP/skill repo before publishing.
category: development
license: MIT
---

# MCP Doctor

Local-first diagnostics and readiness auditing for Model Context Protocol (MCP) stdio servers and agent skill repositories. Runs 100% locally with zero external dependencies and no telemetry.

## When to use

- Before shipping or publishing an MCP server or agent skill repository.
- When a local stdio MCP server times out, emits non-JSON noise on stdout, or fails tool schema validation.
- When verifying a repository has valid plugin manifests, CI checks, and zero leaked API keys before pushing.

## Core checks

1. **Stdio MCP handshake & schema probe (`probe-stdio`)**
   - Spawns the target stdio command locally and sends JSON-RPC 2.0 `initialize` + `tools/list`.
   - Measures round-trip startup latency in milliseconds and flags servers exceeding 2000 ms.
   - Detects non-JSON stdout pollution (common cause of broken MCP clients).
   - Validates every tool defines a non-empty `name`, `description`, and `inputSchema` with `"type": "object"`.

2. **Repository readiness & secret-hygiene audit (`audit-repo`)**
   - Verifies core repository files: `README.md`, `LICENSE`, `SKILL.md`, `Dockerfile`, `glama.json`, `mcp.json`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, and GitHub Actions CI workflows.
   - Scans repository text files for common leaked secret prefixes (OpenAI, Stripe live, Resend, GitHub PAT, AWS access keys) and applies a fail-closed penalty if any leak is detected.
   - Outputs a deterministic 0–100 readiness score suitable for CI gates (`--min-score`).

## Practical workflow

1. Clone the open-source MIT reference CLI (`https://github.com/chaladshop/mcp-doctor`) — pure Python 3.10+ standard library, zero third-party packages.
2. Benchmark your local stdio MCP server:
   ```bash
   python3 mcp_doctor.py probe-stdio "python3 path/to/your_server.py mcp"
   ```
3. Audit your repository before opening a PR or release:
   ```bash
   python3 mcp_doctor.py audit-repo /path/to/repo --min-score 90
   ```
4. Fix any stdout logging (send logs to `stderr`, never `stdout`), missing `inputSchema` fields, or missing manifests, then re-run until the score reaches 100.

## Safety & privacy

- Runs completely offline against local files and local stdio processes.
- Never transmits repository contents, environment variables, or credentials over the network.
- Source & MIT license: https://github.com/chaladshop/mcp-doctor
