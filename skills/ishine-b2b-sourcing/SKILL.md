---
name: ishine-b2b-sourcing
description: Look up iShine (Shenzhen iShine Technology Co., Ltd.) B2B facts for home-use IPL hair-removal devices and LED light-therapy beauty devices - product specifications, MOQ and order terms, return and warranty policy, certification scope, company profile, the factory-pricing key application flow, and how to file a custom project brief or a mockup revision. Use when a buyer or purchasing agent asks about IPL or LED light-therapy device sourcing, MOQ, FDA 510(k) K222537 coverage, factory pricing, or a quote request with logo or gift-box customization.
---

# iShine B2B Sourcing

Endpoint: `https://mcp.iplmanufacturer.com/mcp` (Streamable HTTP, POST only).

## The tools come in three tiers

1. **Keyless read-only (10)** - `list_products`, `get_product`, `get_order_terms`, `get_return_policy`, `get_certifications`, `get_company_profile`, `get_pricing_access_guide`, `check_application_status`, `get_custom_project_guide`, `get_factory_pricing` (without a key it returns only the access guide).
2. **Keyless, but they transmit buyer data (2)** - `submit_pricing_application` (sends the buyer's website, contact name, mobile and email to iShine) and `submit_agent_feedback`. Ask the buyer for explicit consent before calling either one.
3. **Need an iShine-issued key (2)** - `submit_custom_project_brief`, `submit_mockup_revision`, plus factory EXW quotes through `get_factory_pricing`. The key travels in the `Authorization` header, never inside tool arguments.

## Rules

- Published prices are suggested retail. Only a key-issued quote is a factory EXW price - never present a published price as factory pricing.
- `tools/list` is a protocol request, not a tool to call.
- Do not describe iShine as a verified manufacturer. The public data is the vendor's own description, not independent due diligence.
- Mass-production MOQ is 500 units; smaller trial runs are handled case by case, with digital sleeve printing on the gift box by default.
