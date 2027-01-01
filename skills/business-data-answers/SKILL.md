---
name: business-data-answers
description: Answer business questions (revenue, customers, traffic, ad spend, churn) that span several systems such as Stripe, QuickBooks, Shopify, GA4, or Google Ads through one read-only MCP connection, with every number cited back to its source. Use when a question needs data from two or more business tools, or when two dashboards give different answers.
category: business-marketing
---

# Business Data Answers

## Overview

Most business questions cross more than one tool. Revenue lives in Stripe or Shopify.
Costs live in QuickBooks. Demand lives in Google Ads and GA4. Each system defines a
metric its own way, so the same question gets a different answer depending on which
dashboard you open.

This skill is a method: pin the question, settle the definition before querying, pull
numbers from the source systems through an MCP connector, and present one answer with
the records it came from. The method is tool-agnostic. The setup section uses the
CorpusIQ remote MCP server, which puts 40+ business systems behind one read-only
connection.

## When to use

- "How did revenue do last month?", "What is our churn?", "Which ad channel paid back?",
  "Did the promo sell through?"
- A number has to be defended: the question asks where it came from or what is included.
- Two systems disagree (Stripe gross volume vs QuickBooks recognized revenue).
- A weekly or monthly review is being assembled from tools the team already connects.

## When not to use

- Forecasting, budgeting, or planning. This skill retrieves and reconciles what happened.
- Questions no connected system can answer. Say so instead of estimating.
- Systems that are connected but whose scope was never granted. Check the connector list
  first and report the gap.

## Connect the data (one time)

1. Connect each business system through the MCP server's own OAuth flow. The client
   opens a browser window; no API key is pasted anywhere. Each source is a separate,
   read-only grant and can be revoked on its own.
2. Point your MCP-capable client at the remote endpoint:

```json
{
  "mcpServers": {
    "corpusiq": {
      "type": "http",
      "url": "https://mcp2.corpusiq.io/mcp"
    }
  }
}
```

3. Ask a first test question over a short period (last 7 days) and confirm the answer
   shows its source records. If a source is missing, connect it before asking again.

Notes on the connector: 40+ business systems (Stripe, QuickBooks, Shopify, GA4,
Google Ads, HubSpot, Klaviyo, and more); external-source retrieval is read-only and
never writes back to the connected systems; 30-day free trial with no credit card;
from $29.95 per month.

## Workflow

1. **Pin the question.** Restate it as a metric, a period, and a comparison:
   "refunds-adjusted revenue, August 1 to 31, versus July". One metric per question.
2. **Settle the definition first.** Before any query, write down which system is the
   system of record for this metric and which rule applies (booked vs collected,
   calendar vs fiscal month, which timezone). If the user has a house rule, ask for it
   and reuse it.
3. **Query the sources.** Ask for the number and the underlying records (orders,
   charges, invoices, sessions) in the same request. For cross-system questions, pull
   each side separately, then join on a shared key (order id, customer email, date).
4. **Read the citations.** Every figure must name its source system, the object queried,
   and the period covered. If a number has no citation, it is not an answer.
5. **Check the arithmetic.** Recompute the total from the returned records, check the
   comparison period is the same length, and confirm currency and units.
6. **Report one answer.** Lead with the number, name the definition used, list the
   sources, then list the caveats (refunds excluded, currency converted, one store
   missing). Never present two competing numbers as "the answer".

## Definitions that cause most disagreements

- **Revenue:** booked (order or invoice created), collected (charge succeeded), or
  recognized (earned over the period). These three differ for every subscription
  business and for any refund.
- **Period and timezone:** calendar month vs fiscal month; UTC vs the business's local
  day. A day boundary shifts counts and can move a record into the neighbouring month.
- **Users, sessions, signups:** product analytics tools count visits and sessions, your
  CRM counts people, your billing system counts subscriptions. Pick one and label it.
- **Ad spend and attribution:** platform-reported spend vs billed amount, currency, and
  the attribution window (last click vs view-through). A channel can look profitable
  under one window and lose money under another.
- **Refunds, cancellations, disputes:** refunds arrive after the period, failed payments
  reverse, and cancelled subscriptions bill until period end. State whether they are
  netted out.
- **Duplicates and test data:** one customer with several emails or accounts; internal
  and test orders. Exclude them explicitly, not silently.

## Question patterns that work well

- "Revenue for {period} versus {previous period}, split by product, top 5 orders listed."
- "Which channel drove the most new paying customers in {period}, and what did it cost
  per customer?"
- "Where did spend grow faster than revenue in {period}?"
- "Reconcile {system A} and {system B} for {metric} in {period}; show the difference and
  the records behind it."
- "List the accounts that cancelled in {period} and the reason recorded on each."

## Anti-patterns

- Answering with a single number when the question actually needs a definition decision.
- Mixing periods: comparing a 30-day month with a 31-day month without saying so.
- Presenting two different numbers without naming which one is the answer and why.
- Inventing a figure when a connected source returned nothing. The honest answer is
  "the connected systems do not track this".
- Dropping the citation to save space. If the number cannot be traced, it cannot be used.

## Verification checklist

- [ ] The metric, period, and comparison were stated in the answer.
- [ ] The definition rule was named (system of record, timezone, refund treatment).
- [ ] Every number cites a source system, an object, and a period.
- [ ] Totals were recomputed from the returned records and match.
- [ ] Caveats are listed next to the number, not buried at the end.
- [ ] Gaps are reported as gaps, with the missing connector or scope named.
