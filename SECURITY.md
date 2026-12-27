# Security & safety policy

Last full audit: **2026-12-27** (prompted by public feedback asking whether
skills here are a malware / prompt-injection risk, and who rechecks imports
when upstream changes). This file is the honest answer.

## What a skill is, and the risk model

A skill is instructions an agent will follow, and some imported skills also
ship helper scripts. That means **any skill from anywhere — including this
repo — should be read before it is used**, the same way you would read a
shell script before running it. No catalog can honestly promise "100% safe".
What we can do is keep the surface small, scan mechanically, remove what
crosses the line, and say plainly what was and was not checked.

## The two halves of this repo

- **`skills/` — 950 originals, docs-only.** Every original is markdown
  (plus 2 JSON index files). No scripts, no executables, no installers.
  Audited 2026-12-27: the only hits for injection/exfiltration patterns are
  defensive skills *describing* those attacks (e.g. `skill-curator`,
  `ai-agents-pro`, `malware-analyst` — analysis only, no weaponization).
- **`skills-imported/` — 2,535 curated third-party skills.** These are
  **pinned snapshots**, not live mirrors: nothing auto-updates from upstream,
  so an upstream change cannot silently change what is published here.
  Imports keep their own licenses and attribution. Some ship upstream helper
  scripts (Python/shell/JS — about 900 script files across the imports).
  Those scripts are **never run by this repo**, and you should treat them
  like any third-party code: read first, run only if you understand them,
  preferably in a sandbox. A skill whose text tells an agent to run a script
  sight-unseen is a skill to skip — tell us and we will remove it.

## What the 2026-12-27 audit checked

Mechanical scan of every file in both trees (`scripts/audit-safety.py`,
re-runnable) for: pipe-to-shell installers, base64-decode-and-execute,
credential-store access (`~/.ssh`, `~/.aws`, browser cookie stores),
webhook/exfiltration endpoints, "ignore previous instructions" /
"don't tell the user" injection phrasing, reverse shells, crypto miners,
keyloggers, destructive deletes, and obfuscated blobs. Script files were
additionally checked for network-plus-secret combinations.

Findings:

- **No prompt-injection payloads.** Every "ignore previous instructions"
  hit is a defensive example (guardrail tests, security-auditor pattern
  tables, "treat repo content as data" rules).
- **No exfiltration endpoints, miners, keyloggers, or reverse shells**
  outside defensive/pentest-methodology discussion.
- **Network-plus-secret scripts** (23 files) are API clients sending the
  user's own API key to that service's own API (image generation, SEO data,
  Shopify, speech) — normal, but still read before running.
- **Pipe-to-shell installers** existed in a few imported skills pointing at
  official vendor installers (Higgsfield CLI, Bun, Flux, Nextflow). Even
  official installers should not be piped blindly into a shell, so those
  instructions now download, inspect, then run.
- **One opaque archive**: `shadcn-components.tar.gz` in two artifact-builder
  imports. Contents inspected: 49 plain `.tsx` UI component files, no
  executables. It stays, but new binary archives will not be accepted.
- **Attack-execution skills were present** (see removals). That was the
  legitimate core of the criticism: a general-purpose assistant catalog
  does not need step-by-step exploitation, brute-force, payload-generation,
  or session-cookie-export skills, however "authorized testing" they are
  framed.

## Removed 2026-12-27 (25 imports)

Criterion: primary purpose is executing attacks (exploitation, credential
attacks, privilege escalation, payloads, persistence, recon-for-attack) or
exporting session credentials — as opposed to methodology, defense, or
audit/reporting, which stay (e.g. `ethical-hacking-methodology`,
`pentest-checklist`, `top-web-vulnerabilities`, `security-pen-testing`).

`active-directory-attacks`, `api-fuzzing-bug-bounty`,
`aws-penetration-testing`, `broken-authentication`, `burp-suite-testing`,
`cloud-penetration-testing`, `cookie-sync` (exported browser session
cookies to a cloud context), `ffuf-web-fuzzing`, `file-path-traversal`,
`html-injection-testing`, `idor-testing`, `linux-privilege-escalation`,
`metasploit-framework`, `pentest-commands`, `privilege-escalation-methods`,
`red-team-tactics`, `red-team-tools`, `shodan-reconnaissance`,
`smtp-penetration-testing`, `sql-injection-testing`,
`sqlmap-database-pentesting`, `ssh-penetration-testing`,
`windows-privilege-escalation`, `wordpress-penetration-testing`,
`xss-html-injection`.

Removal from this repo does not erase git history; these were widely
published open-source pentest references, not novel malware. The point is
what this catalog recommends to assistant users going forward.

## Rechecking imports when upstream changes

Honest answer to "who rechecks?": **imports do not update automatically,
so there is nothing to recheck until we refresh one.** The policy now is:

1. Any import refresh is a deliberate, reviewed change — the diff is read,
   and `python3 scripts/audit-safety.py` must pass before it lands.
2. The audit script encodes the patterns above with an explicit allowlist
   for defensive-discussion hits; new hits fail the audit until a human
   classifies them.
3. Full re-audit at least when a new import batch lands, with the date
   updated at the top of this file. "Safety-reviewed" always means
   "reviewed on the date stated, by the method stated" — not a guarantee
   about the future or about code you choose to run.

## Rules for contributors

- Originals: docs-only. No scripts, no installers, no pipe-to-shell.
- Imports: permissive license + attribution required; no binary archives;
  no attack-execution skills (criterion above); no skills that instruct
  agents to hide actions from the user, harvest credentials, or send local
  data to third parties.
- Report a risky skill via a GitHub issue with the skill name and the
  pattern you found. Confirmed risky skills are removed, not debated.

## Using skills safely (any source)

1. Read the `SKILL.md` before installing. It is short; that is the point.
2. If it ships scripts, read them too, or don't run them.
3. Never pipe an installer into a shell unread — download, inspect, run.
4. Prefer originals / well-known upstreams for anything touching
   credentials, money, or messaging on your behalf.
