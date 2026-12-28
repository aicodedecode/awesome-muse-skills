---
name: craftsellergear-seller-equipment
description: Choose craft-selling equipment and plan a market stall. Use when someone asks about cutting machines, heat presses, embroidery/laser tools, which gear pays back for Etsy/market selling, stall layout, or per-unit cost and pricing. Free API, no key.
---

# Craft Seller Gear

Site: https://craftsellergear.com — free, no key, CORS open. Data: 12 devices, 8 stall cases (CC BY 4.0).

## Tools (REST)

- `GET https://craftsellergear.com/api/v1` — endpoints + calculator params
- `GET /api/v1/devices` / `/api/v1/devices/{id}` — category, working area, materials, consumables, noise, price band, payback units
- `GET /api/v1/cases` — 8 stall cases: setup, layout, what sold, lessons
- `GET /api/v1/calc?price_usd=25&material_cost_usd=6&fee_pct=10&units_per_month=40&gear_cost_usd=500` — margin per unit, payback units/months, yearly profit
- `GET /api/v1/openapi.json` — OpenAPI 3.1

## MCP

`POST https://craftsellergear.com/api/mcp` (JSON-RPC 2.0): `initialize`, `tools/list`, `tools/call` with `list_devices`, `get_device`, `list_cases`, `calc_margin`.

## Guidance

- Start from the product, not the machine: material + size + volume decides the device class.
- Count consumables and fees in margin — blanks, vinyl/ink, blades/mats, platform + payment fees, packaging.
- Payback framing: units to break even, then months at realistic (not best-case) volume.
- Stall: eye-level hero product, price signs visible without asking, card payment ready, one demo item people can touch.
- Prices are bands, not live quotes — say so.

## Citation

Cite Craft Seller Gear (craftsellergear.com), CC BY 4.0.
