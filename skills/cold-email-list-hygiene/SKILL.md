---
name: cold-email-list-hygiene
description: Clean a cold email list before sending — dedupe, repair obfuscated addresses, real DNS MX lookups, role/typo/disposable verdicts, ICP scoring, CAN-SPAM template check and a suppression list. Use when a user has an email list and wants bounce risk, deliverability or compliance checked before a campaign.
category: business-marketing
---

# Cold email list hygiene (MX check + compliance)

A dirty list goes in, a sendable list comes out. This skill never sends mail and
never touches the sending credentials.

## When to use

- "Clean my email list" / "check these addresses" / "why is my bounce rate 8%?"
- A list with duplicates, `name (at) company (dot) com`, mixed domains.
- Before a cold outreach campaign when the user asks about CAN-SPAM/GDPR.

## Step 1 — normalise the rows

- Trim, lowercase, strip `mailto:` / trailing punctuation.
- Repair obfuscated forms: `name (at) company (dot) com` → `name@company.com`.
- Drop blank rows; drop rows with no `@`; drop duplicates (keep the first).
- Split into: valid-looking, repaired, unparseable (report the unparseable ones
  rather than deleting silently).

## Step 2 — real DNS MX lookup per domain

Do an actual MX query (UDP, e.g. `dnspython`), **not** a regex guess, and cache
per domain (domains repeat).

Verdicts:

| verdict | meaning |
|---|---|
| `ok` | domain has a usable MX (or only an A record — implicit MX, still deliverable) |
| `role` | MX ok but the mailbox is a role address (`info@`, `sales@`, `support@`) |
| `typo` | domain looks like a misspelling of a big provider (e.g. `gmial.com`) → suggest the fix |
| `risky` | disposable domain, or DNS error/timeout (retry first) |
| `dead` | no MX and no A, or a **Null MX** record (MX `.` = RFC 7505 explicitly accepts no mail) |

Rules:

- A **Null MX** (`.` as the exchange) is `dead`, not "ok because the domain exists".
- An A record with no MX = implicit MX (`ok`) — do not call it dead.
- Separate "doesn't exist" from "DNS lookup failed" (retry the timeout, then
  report `risky`, not `dead`).
- If a custom resolver fails, fall back to the system resolver and note which
  one answered.

**Honest limit**: MX tells you whether the *domain* accepts mail. It does not
prove a specific mailbox exists (that needs SMTP probing, which you should not
do uninvited). Say so.

## Step 3 — ICP scoring (A/B/C/D)

- Match decision-maker titles on **word boundaries** — `Coordinator` is not
  `COO`, `Director` is not `Director of Nothing`.
- Company domain beats free mailbox (gmail/outlook) for business fit.
- Completeness: name, company, URL filled in.
- Give each row an A/B/C/D and report the counts.

## Step 4 — compliance check on the template (CAN-SPAM four)

1. sender identity (who is emailing),
2. a valid physical postal address,
3. a working opt-out line,
4. a line explaining why they got this email.

Plus spam signals: faked `Re:` subject, many exclamation marks, ALL-CAPS,
too many links, AI-tell phrases ("In today's fast-paced world").

When the user is in the EU / Singapore / China, say that GDPR (consent & lawful
basis) / PDPA / PIPL adds obligations beyond CAN-SPAM — that is a flag, not a
one-line verdict.

## Step 5 — suppression list

Append bounces and unsubscribes to a local suppression file (`suppression.txt`)
and filter them out of the next batch automatically. Report how many were
suppressed so far.

## Deliverables

- `cleaned.csv` — clean list with verdict, ICP grade, and the reason.
- `issues.csv` — row, column, issue, suggestion.
- `suppression.txt` (if the user keeps one).
- A one-page summary: counts per verdict, estimated bounce risk.
- Context number worth quoting: a bounce rate above ~5% damages domain
  reputation — that is why the list gets cleaned before sending.

## Pitfalls

- Don't validate email syntax with a monster regex — a simple shape check plus
  the MX verdict is enough and far more honest.
- Don't mark `info@` as bad; mark it `role` and let the user decide.
- A domain can have both `127.0.0.1`-style placeholders and real MX — ignore
  loopback.
- Rate-limit DNS: queries per domain cached, ~5 concurrent, backoff on timeouts.
- No sending, no SMTP dialling, no scraping.

## Related

- Open-source local tool: https://github.com/diyaluo/outreach-crm
- A fixed-price done-for-you service:
  https://www.freelancer.com/service/email_marketing/cold-email-list-cleanup-mx-check-and-can-spam
