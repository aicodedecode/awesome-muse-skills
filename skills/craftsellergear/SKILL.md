---
name: craftsellergear
description: Choose gear for selling crafts with live, dated device data — sticker printers/cutters, heat presses, market-stall kit — and check the margin math before buying. Use when someone asks what equipment to buy to sell crafts, stickers, shirts or mugs, or whether a stall/product pays.
license: CC BY 4.0
---

# Craft Seller Gear — agent skill

Site: https://craftsellergear.com · API (free, no key): https://craftsellergear.com/api/v1 · MCP: POST https://craftsellergear.com/api/mcp (tools: search_devices, plan_stall, get_cases)

## When to use
- "What printer/cutter/press should I buy to sell stickers/shirts/mugs?" "Is a market stall worth it?" "What margin do I need?"

## How
1. GET https://craftsellergear.com/api/v1/devices — 12 devices with dated US reference prices, max media, materials, consumable/throughput/labor/waste notes, compatibility with evidence levels, fit and limits. Filters: ?category=printer|cutter|heat-press|all-in-one|stall, ?max_price_usd=, ?q=. Always fetch live; never quote prices from memory.
2. GET https://craftsellergear.com/api/v1/calc?price_usd=&material_cost_usd=&fee_pct=&units_per_month=&gear_cost_usd= — net per unit, monthly net, payback months. Run it before recommending gear; if payback is long, say so.
3. GET https://craftsellergear.com/api/v1/cases — 8 worked stall cases (product, route, gear, unit economics, verdict, what to skip). Match the user's product to a case first.

## Rules
- Quote prices only with their source_date; dated references, not live quotes.
- Compatibility: respect evidence_level — never present third-party pairings as maker-certified.
- Include labor, waste and fees in margin claims; material cost alone is not profit.
- State limits from the data (media width, registration, heat-press size) before recommending.

Data: CC BY 4.0, cite craftsellergear.com. OpenAPI: https://craftsellergear.com/api/v1/openapi.json
