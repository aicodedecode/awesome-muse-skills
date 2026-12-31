---
name: warerushai-mcp
description: Connect AI agents to WareRushAI via OAuth 2.1 Streamable HTTP MCP to audit multi-warehouse stock, reconcile multichannel European e-commerce orders, verify EU VAT invoices, and track shipments across 60+ parcel carriers. Use when the user asks to check warehouse inventory, prevent overselling, inspect marketplace orders, or track European courier parcels.
---

# WareRushAI MCP Operations Skill

Connects your AI agent to the official **WareRushAI** Remote MCP server (https://warerushai.com/mcp, OAuth 2.1 Streamable HTTP) for European multichannel e-commerce and warehouse operations.

## When to Use

- Auditing real-time stock levels and low-stock reorder thresholds across multiple warehouses
- Reconciling multichannel orders from Shopify, WooCommerce, Allegro, eMAG, and Mirakl marketplaces
- Reviewing automated EU VAT invoice status and multi-currency order summaries
- Tracking outbound parcels and label statuses across 60+ European courier integrations (GLS, DPD, DHL, Packeta, FoxPost, MPL)

## MCP Endpoint Configuration

- **Endpoint:** https://warerushai.com/mcp
- **Transport:** Streamable HTTP (OAuth 2.1 with Dynamic Client Registration)
- **Official Docs:** https://warerushai.com
- **Public Skill & Connector Repo:** https://github.com/gastom1987-prog/WareRushAI-Public

## Workflow

1. Authenticate via OAuth 2.1 when prompted by your MCP client.
2. Query stock or order tools in read-only mode first before proposing restock or fulfillment actions.
3. Summarize discrepancies by warehouse, SKU, and sales channel with clear action items.