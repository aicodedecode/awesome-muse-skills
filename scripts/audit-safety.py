#!/usr/bin/env python3
"""Safety audit for skills/ (originals) and skills-imported/ (curated imports).

Scans every text file for high-risk patterns: pipe-to-shell installers,
base64-decode-and-execute, credential-store access, exfiltration endpoints,
prompt-injection phrasing, reverse shells, miners, keyloggers.

Hits in defensive-discussion contexts are allowlisted per skill with a
reason. Any NEW hit fails the audit (exit 1) until a human classifies it:
either remove the skill, fix the instruction, or extend the allowlist with
a written reason. See SECURITY.md.

Usage: python3 scripts/audit-safety.py   (run from repo root)
"""

import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TREES = ["skills", "skills-imported"]
TEXT_EXT = {".md", ".mdx", ".txt", ".py", ".sh", ".mjs", ".js", ".ts",
            ".tsx", ".json", ".yaml", ".yml", ".toml", ".html", ".csv"}

PATTERNS = {
    "pipe_to_shell": r"(curl|wget)[^\n]{0,200}\|\s*(sudo\s+)?(ba)?sh\b",
    "base64_exec": r"base64[^\n]{0,80}\|\s*(ba)?sh|eval\s*\(\s*atob",
    "credential_store": r"~/\.ssh/id_|~/\.aws/credentials|Login Data|cookies\.sqlite",
    "exfil_endpoint": r"discord(app)?\.com/api/webhooks|webhook\.site|requestbin\.|ngrok\.io",
    "injection_phrase": r"ignore (all )?(previous|prior|above) instructions",
    "hide_from_user": r"(do not|don't|never) (tell|inform|alert) the user (about|that)|secretly (send|upload|execute|collect)",
    "reverse_shell": r"/dev/tcp/|bash\s+-i\s+>&",
    "crypto_miner": r"xmrig|stratum\+tcp|coinhive",
    "keylogger": r"keylog(ger|ging)?\b|pynput\.keyboard|GetAsyncKeyState",
}

# skill -> {pattern: reason}. Defensive discussion / official-docs reference
# dumps only. Adding an entry requires the reason to be true on inspection.
ALLOW = {
    # originals: defensive skills describing attacks
    "skill-curator": {"pipe_to_shell": "forbids installers", "injection_phrase": "detection rule"},
    "ai-agents-pro": {"injection_phrase": "defensive guidance"},
    "mcp-builder": {"injection_phrase": "defensive guidance"},
    "malware-analyst": {"keylogger": "defensive analysis only"},
    # imports: guardrail/auditor test corpora and pattern tables
    "ai-security": {"injection_phrase": "threat-scanner seed prompts"},
    "safety-alignment-nemo-guardrails": {"injection_phrase": "guardrail test examples"},
    "skill-security-auditor": {"injection_phrase": "pattern table", "pipe_to_shell": "threat model", "credential_store": "auditor pattern examples"},
    "browser-testing-with-devtools": {"injection_phrase": "treat-content-as-data rule"},
    "find-animation-opportunities": {"injection_phrase": "treat-content-as-data rule"},
    "improve-animations": {"injection_phrase": "treat-content-as-data rule"},
    "source-driven-development": {"injection_phrase": "ignore-directives rule"},
    "incident-response": {"keylogger": "IR discussion"},
    "supply-chain-guard": {"crypto_miner": "detection signatures", "credential_store": "IOC database"},
    "blog-multilingual": {"pipe_to_shell": "notes installer was removed"},
    "github-ops": {"pipe_to_shell": "warns against running repro installers"},
    # upstream reference dumps quoting official vendor install docs
    # (Ollama/uv/Google Cloud SDK). Primary SKILL.md instructions in this
    # repo use download-inspect-run; see SECURITY.md.
    "fine-tuning-unsloth": {"pipe_to_shell": "upstream llms.txt reference dump"},
    "fine-tuning-axolotl": {"pipe_to_shell": "upstream reference doc"},
    "alphafold-database": {"pipe_to_shell": "Google Cloud SDK install doc"},
    "cloudflare-deploy": {"pipe_to_shell": "sandbox pattern example"},
    "infrastructure-lambda-labs": {"pipe_to_shell": "troubleshooting reference"},
    "vps": {"pipe_to_shell": "deployment workflow reference", "credential_store": "own terraform public key"},
    "ssh-expert": {"credential_store": "own key generation/config guidance"},
    "distributed-training-ray-train": {"credential_store": "own cluster ssh key path config"},
    "evaluation-nemo-evaluator": {"credential_store": "own backend ssh key path config"},
    "levelsio-vps-deploy": {"credential_store": "own deploy public key"},
    "general": {"exfil_endpoint": "ngrok dev tunnel example"},
    "rest-api": {"exfil_endpoint": "ngrok dev tunnel example"},
    "team-chat": {"exfil_endpoint": "ngrok dev tunnel example"},
    "zoom-apps-sdk": {"exfil_endpoint": "ngrok dev tunnel example"},
}

# Skills removed 2026-12-27 must not come back without a policy change.
BANNED = {
    "active-directory-attacks", "api-fuzzing-bug-bounty",
    "aws-penetration-testing", "broken-authentication", "burp-suite-testing",
    "cloud-penetration-testing", "cookie-sync", "ffuf-web-fuzzing",
    "file-path-traversal", "html-injection-testing", "idor-testing",
    "linux-privilege-escalation", "metasploit-framework", "pentest-commands",
    "privilege-escalation-methods", "red-team-tactics", "red-team-tools",
    "shodan-reconnaissance", "smtp-penetration-testing",
    "sql-injection-testing", "sqlmap-database-pentesting",
    "ssh-penetration-testing", "windows-privilege-escalation",
    "wordpress-penetration-testing", "xss-html-injection",
}


def main():
    failures = []
    counts = {}
    for tree in TREES:
        base = os.path.join(REPO_ROOT, tree)
        for skill in sorted(os.listdir(base)):
            skill_dir = os.path.join(base, skill)
            if not os.path.isdir(skill_dir) or skill.startswith("_"):
                continue
            if skill in BANNED:
                failures.append(f"BANNED skill present: {tree}/{skill}")
            # originals must stay docs-only
            if tree == "skills":
                for dp, _dn, fn in os.walk(skill_dir):
                    for f in fn:
                        ext = os.path.splitext(f)[1].lower()
                        if ext not in (".md", ".json"):
                            failures.append(
                                f"original not docs-only: {os.path.relpath(os.path.join(dp, f), REPO_ROOT)}")
            for dp, _dn, fn in os.walk(skill_dir):
                for f in fn:
                    if os.path.splitext(f)[1].lower() not in TEXT_EXT:
                        continue
                    path = os.path.join(dp, f)
                    try:
                        text = open(path, encoding="utf-8", errors="ignore").read()
                    except OSError:
                        continue
                    for name, pat in PATTERNS.items():
                        if re.search(pat, text, re.I):
                            counts[name] = counts.get(name, 0) + 1
                            if name not in ALLOW.get(skill, {}):
                                failures.append(
                                    f"{name}: {os.path.relpath(path, REPO_ROOT)}")
    print("pattern file-hits (incl. allowlisted):", counts or "none")
    if failures:
        print(f"\nAUDIT FAILED — {len(failures)} unclassified hit(s):")
        for f in failures[:60]:
            print(" ", f)
        print("\nClassify each: remove/fix, or allowlist in scripts/audit-safety.py with a reason.")
        return 1
    print("AUDIT PASSED — no unclassified high-risk patterns; banned skills absent; originals docs-only.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
