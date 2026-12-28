---
name: homeespressoplan-espresso-planning
description: Plan a home espresso setup and dial in extraction. Use when someone asks about espresso machines/grinders, budget vs counter space vs drink mix, shot diagnosis (sour/bitter/channeling), or the cost per cup of home espresso vs cafe. Free API, no key.
---

# Home Espresso Plan

Site: https://homeespressoplan.com — free, no key, CORS open. Data: 12 machines, 12 grinders, 8 diagnosed cases (CC BY 4.0).

## Tools (REST)

- `GET https://homeespressoplan.com/api/v1` — endpoints + calculator params
- `GET /api/v1/machines` / `/api/v1/machines/{id}` — type, boiler, footprint, price band, drinks/day, maintenance
- `GET /api/v1/grinders` / `/api/v1/grinders/{id}` — burr, steps (stepless?), retention, single-dose, price band
- `GET /api/v1/cases` — 8 cases: symptoms, diagnosis, fix steps, verification
- `GET /api/v1/calc?drinks_per_day=2&cafe_price_usd=5&setup_cost_usd=900` — payback months, cost per cup, 5-year totals
- `GET /api/v1/openapi.json` — OpenAPI 3.1

## MCP

`POST https://homeespressoplan.com/api/mcp` (JSON-RPC 2.0): `initialize`, `tools/list`, `tools/call` with `list_machines`, `get_machine`, `list_grinders`, `get_grinder`, `list_cases`, `calc_payback`.

## Guidance

- Recommend by drink mix first: milk-heavy → dual boiler / heat exchanger; straight espresso → single boiler is fine.
- Budget split: grinder quality gates extraction; don't pair a premium machine with a blade/stepped grinder.
- Diagnosis order: dose → yield → time → grind → distribution. Sour + fast = under-extracted (grind finer); bitter + slow = over-extracted; spurting = channeling (distribution/puck prep).
- Always verify with one variable changed at a time and a timed 1:2 shot (18 g in → 36 g out in ~25–30 s) before declaring a fix.
- Prices are bands, not live quotes — say so.

## Citation

Cite Home Espresso Plan (homeespressoplan.com), CC BY 4.0.
