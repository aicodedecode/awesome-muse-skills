#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md in this repo.

Checks:
  - SKILL.md exists and starts with YAML frontmatter
  - frontmatter has non-empty `name:` and `description:`
  - `name` is lowercase-hyphens and matches its directory name
  - `description` is at most 1024 characters (Agent Skills spec limit)
  - `category`, when present, is lowercase-hyphens
  - SKILL.md stays within the ~500-line guide in CONTRIBUTING.md

Usage: python3 scripts/validate.py  (run from repo root)
Exit code 0 = all valid; non-zero with clear errors otherwise.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _frontmatter import parse_frontmatter_file

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(REPO_ROOT, "skills")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_DESCRIPTION_CHARS = 1024
MAX_LINES = 500


def main():
    errors = []
    checked = 0
    if not os.path.isdir(SKILLS_DIR):
        print("ERROR: skills/ directory not found", file=sys.stderr)
        return 1
    for dirname in sorted(os.listdir(SKILLS_DIR)):
        skill_dir = os.path.join(SKILLS_DIR, dirname)
        if not os.path.isdir(skill_dir) or dirname.startswith("."):
            continue
        checked += 1
        skill_md = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isfile(skill_md):
            errors.append(f"{dirname}: missing SKILL.md")
            continue
        fm, _body, err = parse_frontmatter_file(skill_md)
        if err:
            errors.append(f"{dirname}: {err}")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        category = fm.get("category", "")
        if not name:
            errors.append(f"{dirname}: frontmatter missing 'name:'")
        elif not NAME_RE.match(name):
            errors.append(f"{dirname}: name '{name}' must be lowercase-hyphens")
        elif name != dirname:
            errors.append(f"{dirname}: name '{name}' does not match directory")
        if not desc:
            errors.append(f"{dirname}: frontmatter missing/empty 'description:'")
        elif len(desc) > MAX_DESCRIPTION_CHARS:
            errors.append(
                f"{dirname}: description is {len(desc)} chars "
                f"(max {MAX_DESCRIPTION_CHARS})"
            )
        if category and not NAME_RE.match(category):
            errors.append(f"{dirname}: category '{category}' must be lowercase-hyphens")
        with open(skill_md, "r", encoding="utf-8", errors="replace") as f:
            line_count = sum(1 for _ in f)
        if line_count > MAX_LINES:
            errors.append(
                f"{dirname}: SKILL.md is {line_count} lines "
                f"(guide is ~{MAX_LINES}; move detail to references/)"
            )
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s), {checked} skill(s) checked):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {checked} skill(s) validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
