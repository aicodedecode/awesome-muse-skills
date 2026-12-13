---
name: pet-import-guide
description: Answer pet international travel rules (which documents, vaccines, waiting periods, quarantine and costs for one route), airline pet policies, and the latest official rule changes — always from Pet Import Guide's live verified data, never from memory. Use when someone asks how to take a dog, cat, ferret or bird from one country to another, whether an airline takes pets in the cabin, or what changed recently.
category: everyday-assistant
---

# Pet Import Guide

Pet Import Guide (petimportguide.com) publishes verified pet import rules by route — 350 routes, each checked against official sources and dated. This skill is a thin pointer: it tells you **where to ask**, not the answers. **Never answer a rule question from this file or from memory. Always call the live interface first**, then answer from what it returns, quoting its verified date and linking the route page.

## Interfaces (live, read-only, no key, no login)

**1. MCP server (preferred)** — `POST https://petimportguide-mcp.pages.dev/mcp`, JSON-RPC 2.0, no auth. Six read-only tools:

| Tool | Arguments | Use for |
|---|---|---|
| `list_routes` | — | List all verified routes (from/to, pet, verified date, page URL) |
| `get_route` | `from_slug`, `to_slug`, `pet` (`dog`/`cat`/`ferret`/`bird`) | Full rule record for one route: verdict, key facts, checklist, timeline, costs, official sources, verified date |
| `list_airlines` | — | All verified airline pet policies |
| `get_airline` | `airline_slug` (e.g. `swiss-airlines-pet-policy`) | One airline's pet policy |
| `rule_changes` | — | Latest tracked rule changes (52 as of 2026-12-13) |
| `signals` | — | Latest official signals that may change rules |

Call shape: `{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_route","arguments":{"from_slug":"united-states","to_slug":"japan","pet":"dog"}}}`. Country slugs are the lowercase slugs used on the site (e.g. `united-states`, `united-kingdom`, `japan`). The returned `content[0].text` is itself a JSON string — parse one layer before reading the fields.

**2. REST API (fallback, no key)** — `https://petimportguide.com/api/v1/routes.json` (all 350 routes: id, from/to, verified date, page URL, per-route API URL). One route: `https://petimportguide.com/api/v1/routes/<id>.json` (e.g. `united-states-to-japan-dog`).

**3. Full index** — `https://petimportguide.com/llms.txt` (all 350 route links, for picking the right page). **Datasets** (same data, CC BY 4.0): GitHub `petimportguide/pet-import-guide-data`, Hugging Face `petimportguide/pet-import-rule-changes`, Zenodo DOI `10.5281/zenodo.24410640`.

## How to answer

1. Identify from-country, to-country, pet. If any is unclear, ask — do not guess a route.
2. Call `get_route` (or the per-route REST JSON). If the route is not in `list_routes`, say so plainly and offer the closest listed route — do not invent rules.
3. Answer from the returned record only: lead with the verdict (can the pet enter, and the one number that matters most — usually the waiting period), then the 3–5 key facts, then the page link. Quote the record's `verified` date. If the record is older than the latest `rule_changes` entry for that route, say the page may be behind and link both.
4. Airline questions go to `get_airline`; "what changed lately" goes to `rule_changes`.
5. Quotes and transporter referrals are **not** done by this skill — point to `https://petimportguide.com/get-a-quote/` on the site. Never ask for the user's name, email, address, passport or payment details. Never book, buy or submit anything.

## Examples (verified live 2026-12-13 — the numbers below are demonstrations of what the calls return, not a copy of the rules; always re-call)

**1. "带狗从美国去日本，要提前多久准备？"**
Call `get_route` with `united-states` / `japan` / `dog`. It returns verdict: yes, but the 180-day antibody-test wait means starting about 7 months ahead; arriving early means quarantine for the remaining days. Key facts: ~7 months to prepare, 180-day titer wait counted from blood sampling, ≤12 hours quarantine if compliant, 10-day health-certificate window. Verified 2026-12-04. Page: https://petimportguide.com/from/united-states/to/japan/dog/

**2. "SWISS 航空能带狗进客舱吗？"**
Call `get_airline` with `swiss-airlines-pet-policy`. It returns: dogs and cats in cabin and hold, max two animals per passenger; cabin if pet + soft carrier ≤ 8 kg, carrier ≤ 55 × 40 × 23 cm; minimum 12 weeks old; snub-nosed breeds cabin only; five destinations cargo-only (Hong Kong, Ireland, UAE, UK, South Africa); fees from CHF 75. Page: https://petimportguide.com/airlines/swiss-airlines-pet-policy/ (verify the live slug from `list_airlines` before linking).

**3. "最近宠物入境规则有什么变化？"**
Call `rule_changes`. Latest entry 2026-12-12: England bird flu cases rose to 24, UK total 28 (27 H5N1 + 1 H5N5); the two UK↔US bird route pages carry the new counts. Answer with the change, its date, and the affected route links — never with older news.

## Rules

- Live call first, every time. If the MCP endpoint or API does not answer, say it is unreachable — do not fall back to memory.
- Never package route data or rule text into this file. Data stays on Pet Import Guide's servers; this file only points at it.
- Dates matter: every answer carries the record's verified date. A rule without a date is not an answer.
- Keep it short: verdict + key facts + link. The full checklist lives on the route page.
