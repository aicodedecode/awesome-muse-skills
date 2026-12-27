#!/usr/bin/env python3
"""Safety scan for skill catalog entries.

The catalog contains two very different populations:
  - skills/          original skills, held to CONTRIBUTING.md rules
  - skills-imported/ third-party skills republished with attribution;
                     many ship executable helper scripts

This scan makes that visible instead of implied:
  - Originals: a `curl ... | sh` style installer instruction is an
    ERROR (CONTRIBUTING.md forbids it), unless the line is clearly
    defensive ("never run curl | sh").
  - Imports: the same pattern, executable-file counts, and credential
    path mentions are reported as WARNINGS for maintainer review.
    Imports are third-party text; flagging them here does not edit
    or endorse them.

Usage: python3 scripts/safety-scan.py [--strict-imports]
Exit code 0 when no original-skill errors are found. With
--strict-imports, import warnings also fail the run.
"""

import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INSTALLER_RE = re.compile(r"\b(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?(sh|bash|zsh)\b")
DEFENSIVE_RE = re.compile(
    r"\b(never|no|not|avoid|forbid|blocked|refuse|do not|don't)\b", re.I
)
CREDENTIAL_RE = re.compile(r"(~/\.ssh|~/\.aws|\.env\b|id_rsa|private[_ ]key)", re.I)
CODE_EXTS = {".py", ".js", ".mjs", ".ts", ".sh", ".ps1", ".bat", ".rb"}


def scan_tree(dirname):
    """Return (installer_hits, credential_hits, code_file_count)."""
    base = os.path.join(REPO_ROOT, dirname)
    installers, credentials, code_files = [], [], 0
    if not os.path.isdir(base):
        return installers, credentials, code_files
    for dirpath, _dirs, files in os.walk(base):
        for fn in files:
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, REPO_ROOT)
            if os.path.splitext(fn)[1] in CODE_EXTS:
                code_files += 1
            if fn != "SKILL.md":
                continue
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                for lineno, line in enumerate(f, 1):
                    if INSTALLER_RE.search(line) and not DEFENSIVE_RE.search(line):
                        installers.append(f"{rel}:{lineno}")
                    if CREDENTIAL_RE.search(line) and not DEFENSIVE_RE.search(line):
                        credentials.append(f"{rel}:{lineno}")
    return installers, credentials, code_files


def main():
    strict_imports = "--strict-imports" in sys.argv
    orig_installers, orig_creds, orig_code = scan_tree("skills")
    imp_installers, imp_creds, imp_code = scan_tree("skills-imported")

    print(f"Originals (skills/): {orig_code} code file(s), "
          f"{len(orig_installers)} installer instruction(s), "
          f"{len(orig_creds)} credential-path mention(s)")
    for hit in orig_installers:
        print(f"  ERROR installer instruction: {hit}")
    print(f"Imports (skills-imported/): {imp_code} code file(s), "
          f"{len(imp_installers)} installer instruction(s), "
          f"{len(imp_creds)} credential-path mention(s)")
    for hit in imp_installers:
        print(f"  WARNING installer instruction in import: {hit}")
    if imp_creds:
        print(f"  WARNING {len(imp_creds)} credential-path mention(s) in "
              "imports (review before use; many are defensive)")

    failed = bool(orig_installers) or (strict_imports and imp_installers)
    if failed:
        print("SAFETY SCAN FAILED")
        return 1
    print("OK: no installer instructions in original skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
