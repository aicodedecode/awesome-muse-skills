---
name: ai-search-readiness
description: Audit and fix website readiness for AI search engines (ChatGPT Search, Perplexity, Claude, Google AI Overviews) covering robots.txt crawler rules, WAF/CDN blocks, server-rendered JSON-LD, /llms.txt, and /pricing.md. Use when the user asks about AI search visibility, GEO/AEO audits, OAI-SearchBot/PerplexityBot/Google-Extended robots.txt rules, or Product/Offer JSON-LD validation.
---

# AI Search Readiness Audit (GEO / AEO)

A read-only diagnostic and remediation checklist for making public websites crawlable, accurately quoted, and citable by AI search engines and shopping agents.

## When to Use This Skill

Trigger this skill when a developer, SEO, or founder asks to:

- Audit why ChatGPT Search, Perplexity, Claude, or Google AI Overviews skips their site or quotes outdated pricing
- Split AI search indexing from AI model training in `robots.txt` (`OAI-SearchBot` vs `GPTBot`, `Googlebot` vs `Google-Extended`)
- Validate server-rendered `Product`, `Offer`, or `SoftwareApplication` JSON-LD for AI shopping and citation parsers
- Draft a clean `/llms.txt` or `/pricing.md` file without returning HTML soft-404s

## 5-Step Audit Checklist

### 1. Separate Search Indexing from Model Training in `robots.txt`

Do not block core search fetchers when opting out of model training:

| Crawler Token | Purpose | Recommended Policy for AI Search Visibility |
| :--- | :--- | :--- |
| `Googlebot` | Google Search and Google AI Overviews | `Allow: /` (blocking drops Search + AI Overviews) |
| `Google-Extended` | Gemini model training opt-out | `Disallow: /` if opting out of training only |
| `OAI-SearchBot` | ChatGPT Search indexing | `Allow: /` |
| `GPTBot` | OpenAI model training | `Disallow: /` if opting out of training only |
| `PerplexityBot` | Perplexity search indexing | `Allow: /` |
| `ClaudeBot` | Anthropic crawling | Configure per policy |

Note: Under RFC 9309, naming a specific `User-agent:` group overrides `User-agent: *`. Repeat any private `Disallow:` paths (such as `/admin/` or `/checkout/`) inside each named crawler group.

### 2. Verify Live HTTP Status Beyond `robots.txt`

A permissive `robots.txt` does not prevent CDN or WAF challenges (such as Cloudflare Bot Fight Mode) from returning HTTP `403` or `429` to search crawlers. Check live responses against public pages:

```bash
curl -I -A "Googlebot" https://example.com/pricing
curl -I -A "OAI-SearchBot" https://example.com/pricing
curl -I -A "PerplexityBot" https://example.com/pricing
```

Confirm each returns HTTP `200` (not `403`, `429`, or an HTML challenge interstitial).

### 3. Emit Server-Rendered JSON-LD Without Price Drift

Many AI crawlers do not execute client-side JavaScript bundles reliably. Emit `application/ld+json` directly in server HTML (`Organization`, `SoftwareApplication`, `Product`, `Offer`):

- Use plain numeric strings for `Offer.price` (for example `"99.00"`, never `"$99/mo"`).
- Use 3-letter ISO 4217 currency codes for `priceCurrency` (`"USD"`, `"INR"`, `"EUR"`).
- Use full Schema.org URLs for `availability` (`"https://schema.org/InStock"`).
- Keep JSON-LD prices synchronized with visible HTML and `/pricing.md`.
- Never include fabricated ratings, fake review counts, or hidden FAQ text.

### 4. Serve Clean `/llms.txt` and `/pricing.md` (No Soft-404s)

- Serve `/llms.txt` and `/pricing.md` with `Content-Type: text/markdown` or `text/plain` (never an SPA HTML fallback with HTTP `200`).
- Include direct canonical links to homepage, pricing, documentation, and dated comparison pages.
- Note that `/llms.txt` is an agent convenience index and does not replace `robots.txt` or influence Google Search rankings.

### 5. Re-Verify After Shipping

After updating `robots.txt`, WAF rules, or JSON-LD templates, re-check live HTML and crawler headers against production.

## Optional Free Browser Diagnostics (No Login)

- 42 AI Bots & WAF Checker: https://verpeak.com/tools/ai-bots-checker
- Browser-Local JSON-LD Schema Checker: https://verpeak.com/tools/json-ld-checker
- `/llms.txt` Generator: https://verpeak.com/tools/llms-txt-generator
- MIT Starter Templates & Benchmarks: https://github.com/verpeak/ai-search-json-ld-templates

## Attribution & License

Original skill authored by Verpeak under the MIT License.
