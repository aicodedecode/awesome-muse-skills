---
name: messy-csv-cleanup
description: Clean messy CSV/Excel exports (mixed dates, currency strings, duplicate rows, GBK/UTF-8 BOM, unquoted thousands commas) into an analysis-ready file plus an issues report. Use when a user hands over a dirty spreadsheet/CSV export and asks to clean, normalize, dedupe or validate it.
category: document-processing
---

# Messy CSV / Excel cleanup with an issues report

Input: a CSV or XLSX export someone made in Excel (or a POS, ERP, CRM, bank).
Output: a clean file, an `issues.csv` (row, column, issue, suggestion) and a
one-page summary. Never "fix" data silently.

## When to use

- "Can you clean this spreadsheet?" / "normalise these dates" /
  "remove duplicates" / "why did my columns shift?"
- A file that opens with `\ufeffid` as the first column name, or Chinese text
  that garbles in Excel.
- A CSV whose rows have *more* cells than the header (unquoted thousands
  comma is the usual cause).

## Step 1 — encoding and dialect

- Try in order: `utf-8-sig`, `utf-8`, `gb18030`, `cp1252`. Log the guess in
  the summary.
- Delimiter: sniff from the first ~50 lines (`csv.Sniffer`, or count `,` vs `;`
  vs tab); let the user override.
- **Export as UTF-8 with BOM** so Excel opens Chinese characters correctly.

## Step 2 — headers

- Trim, collapse inner whitespace, strip BOM from the first name.
- Duplicate header names → suffix `_2`, `_3`; report them (duplicate headers are
  usually a sign that a row was mistakenly used as a header).
- Keep a mapping old → new in the summary.

## Step 3 — rows

Order matters:

1. **Trim whitespace first, then dedupe.** Trailing spaces hide duplicates.
2. Drop rows where every cell is empty; drop columns that are entirely empty.
3. Dedupe on the full row (or the key columns the user names); keep the first
   occurrence by default and say which duplicate was kept.
4. If a "row" is a repeated header (appears again lower down) → drop + report.

## Step 4 — dates, amounts, booleans

- **Dates**: accept `2026-09-01`, `2026/9/1`, `2026年9月1日`, `09/04/2026`,
  dotted and slashed forms. Normalise to `YYYY-MM-DD`.
  **Ambiguous day/month (`09/04/2026`) → flag instead of guessing.** If the file
  is consistent, state the convention used (e.g. US MM/DD/YYYY).
- **Amounts**: `￥1,280.00`, `1,280元`, `$1,280`, `-(￥150)`, `(150)` → numeric
  `1280`, `-150`; `90%` → `0.9` if the user wants a ratio. Remove thousands
  separators and currency symbols.
- Booleans: normalise `Y/N`, `yes/no`, `是/否`, `1/0` to one convention.

## Step 5 — validate the structure (the check that catches real bugs)

- Every row's cell count must equal the header count. If not, the usual cause is
  an **unquoted `1,280.00`** splitting one value into two cells. Report
  (row, column, issue, suggestion) — do not shift the row's values.
- Overflow columns (data beyond the last header) → report the column index.
- Invalid JSON in a JSON-shaped column → report the row.
- Compare totals: sum of numeric columns before/after, row count before/after
  (dropped | deduped | flagged numbers) should be printed.

## Deliverables

1. `cleaned.xlsx` (or `.csv` with UTF-8 BOM).
2. `issues.csv` — `row,column,issue,suggestion`.
3. `summary.md` — one page: what was wrong, what was changed, counts.
4. The one-command or short script to re-run the same rules on next batch.

## Pitfalls

- Do not coerce an all-numeric column that is an *identifier* (employee no.,
  invoice no.) to a number — leading zeros vanish.
- `pandas.read_csv` with default `na_values` turns the text `NA`, `N/A`, `null`,
  `None` into blanks — set `keep_default_na=False` if those are data.
- Reading XLSX: `header=None` then pick your own header row — merged title rows
  confound `header=0`.
- Dates parsed by day-first vs month-first: report the choice; never silently
  flip `09/04/2026`.
- Don't drop rows with a "mostly empty but one field populated" shape without
  telling the user (that shape is often a subtotal line).

## Related

- Open-source MCP server (local): https://github.com/diyaluo/excel-toolkit-mcp
- A fixed-price done-for-you service:
  https://www.freelancer.com/service/excel/messy-csv-and-excel-data-cleaning-report
