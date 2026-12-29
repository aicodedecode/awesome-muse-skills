---
name: porelab-inci-checker
description: Parse cosmetic INCI ingredient lists offline against 912 canonical rules with FDA/EU 1%-line weighting to screen comedogenic, Malassezia/fungal-acne, pregnancy, and barrier-irritant risks. Use when a user pastes skincare, SPF, makeup, or haircare ingredients.
---

# PoreLab INCI Checker

Deterministic, zero-dependency cosmetic INCI ingredient analyzer backed by **912 canonical INCI rules** (863 aliases) and FDA/EU **1%-line positional weighting**.

## When to Use

- User pastes a skincare, sunscreen, makeup, or haircare ingredient list and asks whether it clogs pores, feeds *Malassezia* (fungal acne), contains pregnancy cautions, or irritates sensitive skin.
- User wants to look up a single canonical INCI ingredient or compare two product formulas side-by-side.

## Setup (Offline, Zero API Key)

```bash
npx -y porelab-inci-mcp-server
```

Exposes three JSON-RPC 2.0 stdio tools: `check_inci_list`, `lookup_ingredient`, and `list_high_risk_triggers`.

## Weighting Model

- `1.25x` Top-5 core ingredients
- `0.70x` mid-formula ingredients
- `0.22x` trace ingredients at or below the estimated 1% marker (`Phenoxyethanol`, `Xanthan Gum`, `Carbomer`, `Sodium Hyaluronate`)
- `0.45x` rinse-off scaling; pregnancy flags intentionally bypass trace down-weighting

## Open References

- Web checker: https://noncomedogenicchecker.com/
- Fungal-acne checker: https://noncomedogenicchecker.com/fungal-acne-checker/
- Formula compare: https://noncomedogenicchecker.com/compare/
- Top 100 audit (2026): https://noncomedogenicchecker.com/research/top-100-skincare-comedogenic-audit-2026/
- npm package: https://www.npmjs.com/package/porelab-inci-mcp-server
- Go module: https://pkg.go.dev/github.com/victorjones2027/inci-comedogenic-parser@v1.3.0
- Dataset archive (MIT): https://zenodo.org/records/25742538
- Source repo: https://github.com/victorjones2027/inci-comedogenic-parser

*Disclaimer: Educational cosmetic-labeling heuristics, not medical, obstetric, or dermatological advice.*
