#!/usr/bin/env python3
"""Generate TRENDING.md and the README trending block from scripts/trending.json.

The data file is the source of truth: edit scripts/trending.json (rank, name,
path, label, demand, why), then run this script. Every entry's path must
exist in the repo with a SKILL.md, ranks must be sequential from 1, and
labels must be "original" or "curated-import" — otherwise the build fails
instead of publishing a board that points at nothing.

Usage: python3 scripts/build-trending.py   (run from repo root)
"""

import json
import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(REPO_ROOT, "scripts", "trending.json")
TRENDING_PATH = os.path.join(REPO_ROOT, "TRENDING.md")
README_PATH = os.path.join(REPO_ROOT, "README.md")
START = "<!-- TRENDING:START -->"
END = "<!-- TRENDING:END -->"
LABELS = {"original": "Original", "curated-import": "Curated import"}


def load_data():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    entries = sorted(data["entries"], key=lambda e: e["rank"])
    errors = []
    for i, e in enumerate(entries, start=1):
        if e["rank"] != i:
            errors.append(f"rank {e['rank']} out of sequence (expected {i})")
        if e["label"] not in LABELS:
            errors.append(f"{e['name']}: label must be one of {sorted(LABELS)}")
        skill_md = os.path.join(REPO_ROOT, e["path"], "SKILL.md")
        if not os.path.isfile(skill_md):
            errors.append(f"{e['name']}: no SKILL.md at {e['path']}")
        expected_prefix = "skills/" if e["label"] == "original" else "skills-imported/"
        if not e["path"].startswith(expected_prefix):
            errors.append(f"{e['name']}: label '{e['label']}' but path is {e['path']}")
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        sys.exit(1)
    data["entries"] = entries
    return data


def trending_md(data):
    lines = [
        "# Trending board",
        "",
        f"Updated {data['updated']}. {data['basis']}",
        "",
        "**Original** = written in this repo, docs-only, MIT. **Curated import** =",
        "pinned snapshot from the ecosystem, attributed, not ours — check the licence",
        "in its folder before reuse. Install originals with",
        "`npx skills add aicodedecode/awesome-muse-skills --skill <name>`, or paste any",
        "`SKILL.md` into Muse.",
        "",
        "| Rank | Skill | Label | Demand signal | Why it is here |",
        "|---|---|---|---|---|",
    ]
    for e in data["entries"]:
        lines.append(
            f"| {e['rank']} | [`{e['name']}`]({e['path']}/SKILL.md) | {LABELS[e['label']]} "
            f"| {e['demand']} | {e['why']} |"
        )
    lines += [
        "",
        "## Honest caveat",
        "",
        data["caveat"],
        "",
        "## Refreshing this board",
        "",
        "Edit [`scripts/trending.json`](scripts/trending.json), then run",
        "`python3 scripts/build-trending.py` — it regenerates this file and the README",
        "trending block, and fails if any entry points at a skill that does not exist.",
        "The scheduled stats workflow also regenerates it, so the board never drifts",
        "from the data file.",
        "",
        "♥ [Sponsor the project](https://github.com/sponsors/aicodedecode) · Built by",
        "[Abhit Tomar](https://www.museaicodes.com) · Live catalog counts:",
        "[`stats.json`](stats.json).",
        "",
    ]
    return "\n".join(lines)


def readme_block(data):
    lines = [START, ""]
    for e in data["entries"]:
        lines.append(
            f"{e['rank']}. [`{e['name']}`]({e['path']}/SKILL.md) — {LABELS[e['label']]}. {e['why']}"
        )
    lines += ["", END]
    return "\n".join(lines)


def main():
    data = load_data()
    with open(TRENDING_PATH, "w", encoding="utf-8") as f:
        f.write(trending_md(data))

    with open(README_PATH, encoding="utf-8") as f:
        readme = f.read()
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(readme):
        print(f"ERROR: README.md is missing the {START} ... {END} markers", file=sys.stderr)
        return 1
    readme = pattern.sub(lambda _: readme_block(data), readme, count=1)
    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(readme)

    print(f"TRENDING.md + README block: {len(data['entries'])} entries, updated {data['updated']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
