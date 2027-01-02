---
name: seal-gxp-regulatory
description: Query 40 free zero-auth FDA, openFDA, EU EudraGMDP, UK MHRA GMP, QMSR (ISO 13485:2016), 510(k)/PMA, CRL, CDMO audit dossier, and bioprocess/validation tools via Seal's public Remote MCP server. Use when performing life-sciences QA/RA research, CDMO due diligence, Form 483 response planning, QMSR clause crosswalks, or CPV/ELISA/bioreactor calculations.
---

# Seal GxP & FDA Regulatory Intelligence

Routes pharmaceutical, biotech, CDMO, 503B compounding, and medical device QA, regulatory affairs, MSAT, and CSV/CSA engineering requests to deterministic tools on Seal's free, public, read-only Remote Streamable HTTP MCP server (`https://seal.run/api/mcp`, MIT open-source bridge at `https://github.com/opvia/seal-gxp-mcp`, Official MCP Registry `io.github.opvia/seal-gxp`).

## When to Use

- Conducting supplier or CDMO FDA and EU/UK GMP regulatory due diligence across FEIs, Warning Letters, Form 483s, Complete Response Letters (CRLs), recalls, and active Drug Master Files (DMFs).
- Benchmarking FDA 510(k) or Class III PMA clearance timelines, mapping legacy 21 CFR Part 820 procedures to FDA QMSR (ISO 13485:2016), or classifying EU MDR (2017/745) devices including Rule 11 SaMD.
- Checking FDA Orange Book patents/exclusivities, Purple Book biologics/biosimilars, active drug shortages, Section 503B facilities, or FDA GxP guidances.
- Running deterministic bioprocess calculators (Shewhart I-MR CPV control charts, 4PL/5PL ELISA curve fits, bioreactor scale-up `P/V` and tip speed) or scoring AI systems under FDA's 7-Step AI Credibility Framework and Draft EU GMP Annex 22.

## Connection

No API key, account, or OAuth setup is required:

```json
{
  "mcpServers": {
    "seal-gxp": {
      "url": "https://seal.run/api/mcp"
    }
  }
}
```

Developer docs: `https://seal.run/developers/mcp` · OpenAPI 3.1: `https://seal.run/openapi.json`

## Core Tools

- **CDMO & Enforcement:** `lookup_fda_company_dossier`, `search_fda_crls`, `search_eu_uk_gmp_inspections`, `search_fda_warning_letters`, `search_fda_483_citations`, `lookup_openfda_recalls`, `search_fda_establishments`, `search_fda_dmfs`, `search_fda_503b_facilities`, `calculate_fda_483_response_deadline`.
- **Medical Devices & QMSR/MDR:** `qmsr_clause_crosswalk`, `search_fda_510k_clearances`, `search_fda_pma_approvals`, `search_fda_maude_events`, `lookup_fda_device_classification`, `classify_eu_mdr_device`.
- **Drugs, Biologics & Bioprocess:** `search_fda_orange_book`, `search_fda_purple_book`, `search_fda_drug_shortages`, `search_fda_guidance_documents`, `evaluate_cpv_control_chart`, `fit_elisa_4pl_curve`, `calculate_bioreactor_scale_up`, `assess_ai_gxp_credibility`, `check_eu_annex_11_22_readiness`, `evaluate_gxp_ai_architecture`.

## Example Calls

```json
{ "tool": "lookup_fda_company_dossier", "arguments": { "q": "Catalent" } }
```

```json
{ "tool": "search_fda_510k_clearances", "arguments": { "q": "Radiology" } }
```

```json
{ "tool": "qmsr_clause_crosswalk", "arguments": {} }
```

## Safety & Verification Rules

- Always cite the returned dataset snapshot date (`lastUpdated`) and primary agency authority (`fda.gov`, `openFDA`, `EudraGMDP`, `UK MHRA`, `eCFR`).
- Never fabricate citations, Warning Letters, or FEI numbers; state zero-match outcomes explicitly.
- Distinguish FDA's recommended 15-business-day written Form 483 response window from statutory FAR/BPDR/MDR deadlines.
- Never send patient PII/PHI, unpublished clinical records, or confidential batch records to any public remote MCP server.
