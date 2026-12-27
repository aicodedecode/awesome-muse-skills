"""Shared SKILL.md frontmatter parsing for the catalog scripts.

Handles the shapes that actually occur in this repo:
  - plain `key: value` and quoted values
  - YAML block scalars (`description: >` / `description: |`) with
    indented continuation lines
  - plain multi-line values continued on indented lines
  - a leading HTML provenance comment before the opening `---`
    (several curated imports carry one)
  - nested mappings such as `metadata:` (their indented keys are not
    top-level fields and are skipped)

This is deliberately not a full YAML parser; it covers the flat
string fields the catalog indexes (name, description, category,
license) without adding a dependency.
"""

import re

_LEADING_COMMENT_RE = re.compile(r"^\s*<!--.*?-->\s*", re.S)
_KEY_RE = re.compile(r"^([A-Za-z0-9_-]+):\s?(.*)$")
_BLOCK_SCALARS = {">", ">-", ">+", "|", "|-", "|+"}


def _unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


def split_frontmatter(text):
    """Return (frontmatter_dict, body, error)."""
    stripped = text
    while True:
        m = _LEADING_COMMENT_RE.match(stripped)
        if not m:
            break
        stripped = stripped[m.end():]
    if not stripped.startswith("---"):
        return {}, text, "missing frontmatter (file must start with '---')"
    end = stripped.find("\n---", 3)
    if end == -1:
        return {}, text, "unterminated frontmatter (no closing '---')"
    raw = stripped[3:end]
    body = stripped[end + 4:]
    fm = {}
    lines = raw.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip() or line[0] in " \t":
            continue
        m = _KEY_RE.match(line)
        if not m:
            continue
        key, value = m.group(1), m.group(2).strip()
        if value in _BLOCK_SCALARS:
            parts = []
            while i < len(lines) and (not lines[i].strip() or lines[i][0] in " \t"):
                parts.append(lines[i].strip())
                i += 1
            joiner = "\n" if value.startswith("|") else " "
            fm[key] = joiner.join(p for p in parts if p).strip()
        elif value == "":
            # Either a nested mapping (metadata:) or a plain value
            # continued on indented lines. Indented `subkey:` lines
            # mean nested mapping; anything else is continuation text.
            parts = []
            nested = False
            while i < len(lines) and (not lines[i].strip() or lines[i][0] in " \t"):
                sub = lines[i].strip()
                if sub and _KEY_RE.match(sub):
                    nested = True
                elif sub:
                    parts.append(sub)
                i += 1
            if not nested and parts:
                fm[key] = " ".join(parts).strip()
        else:
            # Plain value, possibly continued on indented lines.
            parts = [value]
            while i < len(lines) and lines[i].strip() and lines[i][0] in " \t":
                parts.append(lines[i].strip())
                i += 1
            fm[key] = _unquote(" ".join(parts))
    return fm, body, None


def parse_frontmatter_file(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return split_frontmatter(f.read())


def fallback_description(body, limit=300):
    """First real paragraph of the body, for skills with no frontmatter."""
    text = _LEADING_COMMENT_RE.sub("", body)
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if not block or block.startswith(("#", "```", "|", ">", "<!--")):
            continue
        plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", block)
        plain = re.sub(r"[*_`]+", "", plain)
        plain = " ".join(plain.split())
        if len(plain) < 20 or plain.startswith("Schema:"):
            continue
        if len(plain) > limit:
            plain = plain[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "..."
        return plain
    return ""
