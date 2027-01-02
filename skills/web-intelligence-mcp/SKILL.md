---
name: web-intelligence-mcp
description: "Query live public web intelligence without launching a headless browser: run technical SEO and AI-visibility audits, fetch US SEC EDGAR Form D operating startup raises, search salary-disclosed ATS and remote tech jobs, extract YouTube transcripts, and analyze Google News or App Store reviews over zero-auth Streamable HTTP MCP or public JSON endpoints. Use when researching companies, auditing domains for AI crawler readiness, benchmarking tech salaries, or gathering public market signals."
category: ai-research
author: kestreldatadev-lgtm
license: MIT
---

# Web Intelligence MCP (Zero-Browser Public Data)

Use structured public JSON endpoints and a zero-auth Streamable HTTP Model Context Protocol (MCP) server instead of launching a heavy headless browser when gathering public web data.

## When to Use This Skill

- Auditing a public domain for technical SEO, SSR word count, `robots.txt` AI crawler rules (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `OAI-SearchBot`, `Google-Extended`), `/llms.txt` soft-404 traps, and Schema.org JSON-LD.
- Researching recently funded US operating startups from SEC EDGAR Form D filings with pooled investment funds filtered out.
- Querying salary-disclosed tech jobs directly from official public ATS JSON APIs (Greenhouse, Ashby, Lever) or multi-board remote job feeds.
- Pulling structured public Google News RSS signals, App Store review rating-gap metrics, or YouTube transcript metadata without browser automation.

## Zero-Auth Remote MCP Endpoint

Connect any MCP-compatible client over Streamable HTTP (protocol `2025-03-26` or `2024-11-05`) with no API key required for live edge calls:

```json
{
  "mcpServers": {
    "kestrel-data-remote": {
      "type": "http",
      "url": "https://kestreldata.pages.dev/api/mcp"
    }
  }
}
```

## Available Read-Only Tools

| Tool Name | Purpose | Required Input |
|---|---|---|
| `audit_website_seo_ai` | SSR text, 5 AI bots in `robots.txt`, `/llms.txt` soft-404 check, JSON-LD, 42+ tech signatures | `url` (public `https://` URL) |
| `get_sec_form_d_funding` | Live US SEC EDGAR Form D operating company raises (excludes pooled funds by default) | `days` (1-30), optional `query` |
| `search_ats_jobs` | Official Greenhouse, Ashby, and Lever jobs with deterministic USD annual salary parsing | `keyword`, optional `workplace`, `salaryOnly` |
| `search_remote_jobs` | Remote tech jobs with USD salary normalization and tech-stack tags | `keyword`, optional `salaryOnly` |
| `search_google_news` | Zero-CAPTCHA Google News RSS headlines, publisher domains, and 8 market signal tags | `query`, optional `limit` |
| `analyze_app_reviews` | App Store recent review rating gap, 1-star share, and pain-point classification | `appId` (numeric iOS ID), optional `country` |
| `get_youtube_transcript` | Video metadata and caption preview (batch extraction available via external Apify Actors) | `videoUrl` or `videoId` |

## Direct Public Read-Only REST Endpoints

When MCP transport is unavailable, call the public read-only JSON endpoints directly:

1. **Domain SEO and AI-Visibility Audit**
   - `GET https://kestreldata.pages.dev/api/audit?url=https://example.com`
   - Returns `overallScore`, `seoScore`, `aiVisibilityScore`, `performanceScore`, `aiVisibility.ssrWordCount`, `aiVisibility.aiCrawlers`, and prioritized `issues`.
2. **SEC Form D Operating Startup Raises**
   - `GET https://kestreldata.pages.dev/api/funding?days=10&limit=20`
   - Returns `filings[]` with `companyName`, `industryGroup`, `totalAmountSoldUsd`, `city`, `state`, `executives`, and official `sec.gov` `filingUrl`.
3. **Salary-Disclosed ATS Tech Jobs**
   - `GET https://kestreldata.pages.dev/api/jobs?keyword=engineer&salaryOnly=true&limit=20`
   - Returns `jobs[]` with `companyName`, `title`, `salaryMinUsdAnnual`, `salaryMaxUsdAnnual`, `workplaceType`, and `applyUrl`.

## Workflow Pattern

1. **Start with zero-browser structured feeds**: Check whether the target data already exists in public JSON, RSS, or EDGAR XML before reaching for headless Chromium (typical memory footprint drops from 450+ MB to ~65 MB).
2. **Validate public inputs only**: Never pass private localhost, RFC1918 LAN IPs, or cloud metadata addresses to audit endpoints; only query public `https://` URLs.
3. **Cross-check quantitative claims**: Always cite exact returned numbers (`ssrWordCount`, `totalAmountSoldUsd`, `salaryMinUsdAnnual`, `oneStarSharePct`) rather than estimating.
4. **Scale batch jobs cleanly**: For large scheduled batches (hundreds of URLs, multi-board job sweeps, or full caption sets), import one of the MIT-licensed `n8n` JSON templates or the zero-browser cron worker from the open-source references below.

## References

- Source repository (MIT): `https://github.com/kestreldatadev-lgtm/kestrel-data-mcp`
- Zero-browser worker + 5 `n8n` JSON workflows (MIT): `https://github.com/kestreldatadev-lgtm/kestrel-ai-briefing-worker`
- Live MCP & API documentation: `https://kestreldata.pages.dev/tools/mcp-server/`
