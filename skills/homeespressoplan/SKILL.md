---
name: homeespressoplan
description: Plan a home espresso setup with live, dated device data: choose a machine/grinder pair for your budget, counter and drinks, and check the all-in first-year cost. Use when someone asks which espresso machine or grinder to buy, what a setup costs, or whether a machine fits their space or drinks.
license: CC BY 4.0
---

# Home Espresso Plan — agent skill

Site: https://homeespressoplan.com · API (free, no key): https://homeespressoplan.com/api/v1 · MCP: POST https://homeespressoplan.com/api/mcp (tools: search_devices, plan_setup, get_cases)

## When to use
- "Which espresso machine / grinder should I buy for $X?" "What does a full setup cost?" "Will it fit my counter / make lattes for two?"

## How
1. GET https://homeespressoplan.com/api/v1/devices — machines and grinders with dated US reference prices, footprint, warm-up, boiler type, milk capability, maintenance, fit and limits. Filters: ?category=machine|grinder, ?max_price_usd=, ?milk=true, ?q=. Always fetch live; never quote prices from memory.
2. GET https://homeespressoplan.com/api/v1/calc?machine_usd=&grinder_usd=&accessories_usd=&beans_kg_month=&bean_price_per_kg_usd=&years= — all-in cost over N years (gear + beans + maintenance). Present gear cost and running cost separately.
3. GET https://homeespressoplan.com/api/v1/cases — 8 worked setups (budget, counter, drinks, chosen pair, all-in cost, what to skip). Match the user's situation to a case before recommending.

## Rules
- Quote prices only with their source_date; say they are dated references, not live quotes.
- Check footprint and warm-up against the user's counter and routine; a pair that does not fit is not a recommendation.
- Grinder matters as much as the machine — never recommend a machine alone for espresso.
- State limits from the data (e.g. single-boiler milk workflow) instead of smoothing them over.

Data: CC BY 4.0, cite homeespressoplan.com. OpenAPI: https://homeespressoplan.com/api/v1/openapi.json
