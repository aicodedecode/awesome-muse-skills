---
name: pdf-table-extract-to-excel
description: Extract tables from digital PDFs (bank statements, invoices, statements of account) into a clean Excel/CSV workbook, with column-mismatch flags, merged-cell handling and optional PII masking. Use when the user has a PDF table (statement, invoice, bill, expense report) and wants it in a spreadsheet without retyping rows.
category: document-processing
---

# PDF table → Excel (statements, invoices, bills)

Turn a *digital* (text-layer) PDF table into an `.xlsx` where columns line up,
amounts are numeric, and every row whose column count does not match the header
is reported instead of silently shifted.

## When to use

- A bank statement, invoice, account statement, expense report or quote in PDF
  whose rows need to become a spreadsheet.
- The user complains that a previous extraction "put numbers in the wrong column"
  or "lost rows on page 2".
- Scanned PDFs only count when the user agrees to OCR quality limits — say so
  before promising anything (see "Scanned PDFs" below).

## Step 0 — is there a text layer?

```python
import pdfplumber
with pdfplumber.open("in.pdf") as pdf:
    t = pdf.pages[0].extract_text() or ""
print(len(t), t[:200])
```

If a page yields almost no text it is a scan (image). Do **not** pretend OCR is
lossless — either (a) say the page is a scan and quote it separately, or (b) OCR
it (tesseract) and send one sample page for approval first. Label scanned
output as best-effort.

## Step 1 — find the table: try three strategies in order

1. **Ruled tables** — `page.extract_table()` with the default line strategy.
2. **Borderless tables** (the common case for Western bank statements) — build
   vertical lines from the header row's own word positions, then
   `horizontal_strategy="text"`:

   ```python
   words = page.extract_words()
   hdr = [w for w in words if abs(w["top"] - header_top) < 2]      # header row
   xs   = sorted({round(w["x0"], 1) for w in hdr})
   ws   = {"vertical_strategy": "explicit", "explicit_vertical_lines": xs,
           "horizontal_strategy": "text"}
   rows = page.extract_table(ws)
   ```

3. **Text alignment fallback** — `page.extract_words()` grouped by `top`.

A worked reference implementation (pdfplumber based): `pdf-extract-mcp`
(https://github.com/diyaluo/pdf-extract-mcp).

## Step 2 — header, continuation pages, merged cells

- **Skip the statement title block.** Start the table at the first row that has
  at least 2 non-empty cells and spans the same column positions as the rows
  below it.
- **Crop from the header row down.** `page.crop((0, header_top, right, bottom))`
  — otherwise account identifiers sitting above the table get pulled into the
  first column and break the column count.
- **Right boundary:** use *rightmost text x1 + ~6pt*. Using `page.width - 1`
  makes the last column get dropped silently.
- **Continuation pages:** drop header rows repeated at the top of page 2..N and
  append the rows.
- **Multi-line headers:** fill down (or fill right) the header text so every
  leaf column has a unique name (`Opening balance`, not `Opening` twice).
- **Duplicate names:** suffix them `_2`, `_3`; never leave two columns with the
  same label.

## Step 3 — flag, don't shift

After extraction, every row's cell count must equal the header's.

```python
for i, r in enumerate(rows, start=2):
    if len(r) != len(header):
        issues.append((i, "*", "column count != header", "likely an unquoted thousands comma"))
```

This one check catches the most common bank-statement failure: `1,280.00`
written without quotes splits one value into two cells. Fix the split if you
can (merge the pieces) and record the fix; if you cannot, leave the row as is
and report it.

## Step 4 — numbers and dates

- **Amounts → numeric cells.** Strip currency symbols (`$`, `￥`, `£`, `€`),
  thousands separators; `-(150)` or `(150)` → `-150`; `90%` → `0.9` if asked.
- **Dates** — keep the document's original text in one column and add a
  normalised `ISO` column. For ambiguous `09/04/2026` do not guess silently:
  pick the convention the statement clearly uses; if unclear, flag it.
- Check the totals line: sum the extracted amount column and compare with the
  statement's printed total. If they differ, say so — do not hide it.

## Step 5 — PII masking (only if asked)

Offer four levels: `default` (first 4 + last 4 visible), `first4`, `full`, `off`.
Cover: card numbers 16–19 digits including spaced groups (`4111 1111 1111 1111`),
national ID (CN 18/15), phone, email, passport, USCC/unified social credit code,
organization names.

Two traps:

- **Bare numbers are ambiguous.** Mask an account/routing number only when it
  follows a label (`Account Number: ...`), otherwise reference numbers and
  amounts get masked by accident.
- **Boundary regex with CJK text**: `\b` does not behave as expected next to
  Chinese characters. Use digit lookarounds `(?<!\d)…(?!\d)` instead.
  Order matters too: match the 18-digit ID before the shorter USCC pattern.
- **Never mask amounts, dates or the description column.**

## Deliverables

1. `out.xlsx` (amounts as numbers, dates preserved plus ISO helper column).
2. `issues.csv` — row, column, issue, suggestion (may be empty but must exist).
3. A one-page summary: how many rows, pages, which approach worked
   (ruled / header-derived / text), what was flagged.
4. A 20-row preview to the user before saying "done".

## Pitfalls

- `page.extract_text()` on a 2-column statement interleaves columns — always
  work from `extract_words()`/`extract_table()`, not raw text.
- `extract_tables()` returns strings; `None` cells are normal — do not convert
  `None` straight to `"nan"` in the xlsx.
- Multi-page: `rows` per page, then concatenate; do not trust a single
  `extract_table()` call.
- If the file is password protected: it is out of scope — say so.
- Handwritten tables: out of scope.

## Related

- Open-source MCP server that does this locally:
  https://github.com/diyaluo/pdf-extract-mcp
- A fixed-price done-for-you version (if the user would rather not run code):
  https://www.freelancer.com/service/pdf/pdf-bank-statement-and-invoice-tables-to-excel
