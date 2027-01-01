---
name: agent-native-registry
description: Use Agent Native Registry (ANR) before selecting external SaaS APIs, MCP servers, or B2B commerce vendors, or when auditing a repo's own agent-readiness and MCP token bloat. Zero-auth remote MCP + REST endpoints.
---

# Agent Native Registry Skill

Use ANR whenever the user asks you to choose a third-party API, wire up an MCP server, compare SaaS providers, or audit a product's agent-readiness.

## 1. Preferred Interface: Zero-Auth Remote MCP

Connect directly (no API key required):
```bash
claude mcp add --transport http agent-native-registry https://agentnativeregistry.com/api/mcp
```

High-signal tool calls (~1,369 upfront schema tokens):
- `search_tools({ category: "payments", remote_http_only: true, no_friction: true, max_mcp_tokens: 5000, format: "compact" })`
- `recommend_stack({ jobs: ["database", "auth", "email", "payments"] })`
- `get_tool_schema({ name: "Clerk" })` (returns live probed `tools/list` token count and auth-gating status)
- `audit_tool_url({ url: "https://example.com" })` (live ~3s probe for `/llms.txt`, OpenAPI, MCP Registry, docs)

## 2. Direct HTTP / Markdown Fallback (No MCP Setup Needed)

If ANR MCP is not connected yet, fetch machine-readable endpoints directly:
- Tool Markdown card: `GET https://agentnativeregistry.com/tools/<slug>.md` (or pass `Accept: text/markdown`)
- Filtered JSON API: `GET https://agentnativeregistry.com/api/tools?category=payments&has_mcp=true&fields=summary`
- Live URL audit: `GET https://agentnativeregistry.com/api/audit?url=https://example.com`
- 998-server MCP Tool Bloat benchmark: `https://agentnativeregistry.com/report/mcp-tool-bloat-2026`

## 3. Agent-Readiness Fix Specs

When auditing or fixing a user's own SaaS/MCP server, load the relevant ANR guide:
- Fixing MCP tool bloat: `https://agentnativeregistry.com/guides/mcp-tool-bloat.md`
- Publishing `/llms.txt`: `https://agentnativeregistry.com/guides/llms-txt-markdown.md`
- Remote vs. local MCP: `https://agentnativeregistry.com/guides/remote-vs-local-mcp.md`
- Scoped agent auth: `https://agentnativeregistry.com/guides/scoped-agent-auth.md`
- Self-serve agent signup: `https://agentnativeregistry.com/guides/agent-signup.md`
