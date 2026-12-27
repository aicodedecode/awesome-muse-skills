#!/usr/bin/env python3
"""Export the full catalog to catalog.csv.

Columns: name,description,category,source,path
  - originals: source is "original"
  - imports:   source is the upstream repo from skills-imported.json,
               or "curated-import" when the upstream source is unknown

Rows: originals first, then imports, each sorted by name.

Usage: python3 scripts/export-csv.py   (run from repo root)
"""

import csv
import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    with open(os.path.join(REPO_ROOT, name), encoding="utf-8") as f:
        return json.load(f)


def rows():
    for e in sorted(load("skills.json"), key=lambda x: x["name"]):
        yield [e["name"], e.get("description") or "", e.get("category") or "",
               "original", e["path"]]
    for e in sorted(load("skills-imported.json"), key=lambda x: x["name"]):
        yield [e["name"], e.get("description") or "", e.get("category") or "",
               e.get("source") or "curated-import", e["path"]]


def main():
    out = os.path.join(REPO_ROOT, "catalog.csv")
    count = 0
    with open(out, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["name", "description", "category", "source", "path"])
        for row in rows():
            writer.writerow(row)
            count += 1
    print(f"catalog.csv: {count} rows written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
