#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md in this repo.

Checks:
  - SKILL.md exists and starts with YAML frontmatter
  - frontmatter has non-empty `name:` and `description:`
  - `name` is lowercase-hyphens and matches its directory name

Usage:
  python3 scripts/validate.py                 validate every original in skills/
  python3 scripts/validate.py --skill <path>  validate one skill (folder or SKILL.md)

Single-skill mode works for originals and imports alike: missing/invalid
frontmatter fails, but a `name` that differs from its folder is only a
warning (some curated imports keep their upstream name in a prefixed folder).
Exit code 0 = valid; non-zero with clear errors otherwise.
"""

import argparse
import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(REPO_ROOT, "skills")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if not text.startswith("---"):
        return None, "missing frontmatter (file must start with '---')"
    end = text.find("\n---", 3)
    if end == -1:
        return None, "unterminated frontmatter (no closing '---')"
    fm = {}
    for line in text[3:end].strip().splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fm[key.strip()] = value.strip().strip("'\"")
    return fm, None


def validate_one(path):
    """Validate a single skill folder or SKILL.md file. Returns exit code."""
    if os.path.isdir(path):
        skill_dir, skill_md = path, os.path.join(path, "SKILL.md")
    else:
        skill_md = path
        skill_dir = os.path.dirname(os.path.abspath(path))
    if not os.path.isfile(skill_md):
        print(f"ERROR: no SKILL.md found at {path}", file=sys.stderr)
        return 1
    fm, err = parse_frontmatter(skill_md)
    if err:
        print(f"INVALID {skill_md}: {err}", file=sys.stderr)
        return 1
    errors, warnings = [], []
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        errors.append("frontmatter missing 'name:'")
    elif not NAME_RE.match(name):
        errors.append(f"name '{name}' must be lowercase-hyphens")
    elif name != os.path.basename(os.path.abspath(skill_dir)):
        warnings.append(
            f"name '{name}' does not match folder "
            f"'{os.path.basename(os.path.abspath(skill_dir))}'")
    if not desc:
        errors.append("frontmatter missing/empty 'description:'")
    for w in warnings:
        print(f"WARNING {skill_md}: {w}")
    if errors:
        print(f"INVALID {skill_md}:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {skill_md} (name: {name})")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--skill", metavar="PATH",
                        help="validate one skill folder or SKILL.md file")
    args = parser.parse_args()
    if args.skill:
        return validate_one(args.skill)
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
        fm, err = parse_frontmatter(skill_md)
        if err:
            errors.append(f"{dirname}: {err}")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            errors.append(f"{dirname}: frontmatter missing 'name:'")
        elif not NAME_RE.match(name):
            errors.append(f"{dirname}: name '{name}' must be lowercase-hyphens")
        elif name != dirname:
            errors.append(f"{dirname}: name '{name}' does not match directory")
        if not desc:
            errors.append(f"{dirname}: frontmatter missing/empty 'description:'")
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s), {checked} skill(s) checked):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {checked} skill(s) validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
