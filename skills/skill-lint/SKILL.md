---
name: skill-lint
description: Validate SKILL.md YAML frontmatter, trigger descriptions, runnable examples, prompt-injection safety patterns, and multi-agent plugin manifests (Claude, Cursor, MCP). Use when authoring, reviewing, or auditing agent skills before publishing to a skill catalog or repository.
category: security
license: MIT
---

# Skill Lint

Deterministic static linter for `SKILL.md` files and multi-agent plugin manifests. Helps skill authors and catalog maintainers catch broken frontmatter, weak trigger descriptions, and unsafe prompt-injection patterns locally with zero external dependencies.

## When to use

- Before submitting a new `SKILL.md` to a community skill catalog or team repository.
- When reviewing third-party agent skills for hidden prompt-injection instructions, unsafe shell pipelines (curl-pipe-to-shell installers), or credential-harvesting patterns.
- When validating `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, and `mcp.json` across a skill repo.

## Checklist enforced

1. **Frontmatter validity**: `SKILL.md` opens and closes `---` cleanly; `name` is lowercase-hyphenated and matches its directory name; `description` is non-empty and states both capability and trigger condition.
2. **Safety screening**: Flags instructions attempting to override system prompts, send local files to unauthorized endpoints, read `~/.ssh` / `~/.aws` / `.env`, or execute remote piped shell installers.
3. **Actionability**: Checks for clear workflow steps, concise length (under ~500 lines), and verifiable usage examples.
4. **Plugin manifest schema**: Validates JSON syntax and required fields in Claude/Cursor/MCP descriptors when present.

## Practical workflow

1. Clone the open-source MIT reference CLI (`https://github.com/chaladshop/skill-lint`) — pure Python 3.10+ stdlib.
2. Lint a single skill file:
   ```bash
   python3 skill_lint.py check skills/my-skill/SKILL.md
   ```
3. Audit an entire repository of skills and plugin manifests:
   ```bash
   python3 skill_lint.py repo .
   ```
4. Resolve all warnings and errors before opening a PR or release.

## Safety & privacy

- Pure static local file analysis; performs zero network requests and executes zero untrusted code from inspected skills.
- Source & MIT license: https://github.com/chaladshop/skill-lint
