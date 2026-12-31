---
name: ecommerce-seller
description: "Run and grow an online store as a seller: product research, unit economics (margin, CAC, LTV, AOV), listing optimization, pricing, PPC and ads planning, email retention flows, competitor analysis, and platform playbooks for Amazon, Shopify, Etsy, TikTok Shop and Walmart, ending in a 90-day growth roadmap. Use when the user sells (or wants to sell) products online and asks about choosing products, margins, listings, ads, pricing, or growing sales. Not for building storefront code — that is ecommerce-pro."
category: marketing
---

# Ecommerce Seller

A seller-side operating system for online stores: decide what to sell, prove the
numbers work before spending, write listings that convert, buy traffic only where
the margin allows it, and keep buyers coming back. Built for marketplace and
DTC sellers who want a plan they can execute this week, not theory.

One rule runs through everything below: **margin first, growth second.** A store
that loses money per order does not have a traffic problem; it has an arithmetic
problem, and more traffic makes it worse faster.

## When to use

- Choosing or validating a product to sell (research, demand, competition).
- Checking whether a product can make money (fees, shipping, ads, returns).
- Writing or fixing a listing: title, bullets, images, A+ / enhanced content.
- Setting or changing prices, bundles, discounts.
- Planning PPC / paid ads with a budget and a break-even target.
- Building email flows: welcome, abandoned cart, post-purchase, win-back.
- Analysing competitors: price, reviews, listing quality, gaps.
- A growth plan for the next 90 days on Amazon, Shopify, Etsy, TikTok Shop,
  or Walmart Marketplace.

Not for: building the storefront itself (catalog/cart/checkout code), tax or
legal advice, or anything that breaks marketplace policy (see Guardrails).

## Inputs to ask before advising

Ask only what the current task needs; never block on the full list.

1. Platform(s) and market/country (fees and rules differ by both).
2. Product: what it is, landed cost (unit + freight + duty), dimensions/weight.
3. Current price, monthly orders, average order value (AOV), return rate.
4. Ad spend and where; email list size; review count and rating.
5. Goal and constraint: launch, fix margin, scale, clear stock; budget; timeline.

If the user cannot supply a number, state the assumption you are using and mark
it clearly in the output so they can correct it. Never invent marketplace fees:
fee schedules change often, so tell the user to verify the current fee for their
category/platform, or look it up live if browsing is available.

## The margin-first method (unit economics)

Run this before any growth advice. Work per order, then per month.

**Contribution per order** =
price
− product landed cost
− marketplace referral/commission fee
− fulfilment fee (FBA / WFS / 3PL pick-pack) or your own shipping cost
− payment processing (DTC)
− packaging
− expected returns cost (return rate × cost per return)
− ad cost per order (if ads drive the sale)

Then derive the three numbers that govern every later decision:

- **Break-even ACOS / ad ceiling** = contribution before ads ÷ price.
  Ads above this percentage lose money on every order they win.
- **CAC ceiling** = contribution per order × expected orders per customer
  over the payback window the user can afford (state the window).
- **LTV (contribution, not revenue)** = contribution per order × orders per
  customer per year × expected years retained. Compare LTV:CAC; below ~3:1 on
  contribution, paid acquisition is fragile — fix retention or margin first.

Sanity checks to run out loud:

- If contribution is negative before ads, stop: reprice, renegotiate cost,
  bundle, or drop the product. Do not "make it up on volume."
- If returns exceed ~15% in a non-apparel category, the listing is promising
  something the product does not deliver — fix the listing before ads.
- Recompute with fees verified live; a stale fee table quietly flips verdicts.

### Margin worksheet (output template)

| Line | Per order |
|---|---|
| Price | |
| Landed cost | |
| Marketplace fee (verified date: ___) | |
| Fulfilment / shipping | |
| Packaging + payment fees | |
| Expected returns cost | |
| Contribution before ads | |
| Break-even ad % | |
| Contribution after target ad % | |

## Product research workflow

Score candidates; do not fall in love with the first idea.

1. **Demand proof.** Search volume for the core keyword, seasonality shape,
   and whether demand is growing, flat, or a fading spike. A spike you cannot
   stock in time is not an opportunity.
2. **Competition shape.** How many serious sellers, their review counts and
   ratings, and whether the top listings are actually good. Beating weak
   listings is a strategy; beating 5,000-review incumbents on price is not.
3. **Margin screen.** Run the worksheet at the price the market already pays.
   If it only works at a price nobody charges, it does not work.
4. **Differentiation you can ship.** One concrete improvement a buyer can see
   in the first image or first bullet: bundle, size, material, instructions,
   warranty, design. "Better quality" with no visible proof is not a wedge.
5. **Operational risk.** Fragility, sizing returns, compliance/certification,
   seasonality of stock, supplier lead time and MOQ vs your cash.

Score each 1–5, weight margin and differentiation double, and present the
table with a clear pursue / park / drop verdict per candidate.

## Listing optimization workflow

The listing has two jobs: get found (search terms) and get chosen (proof).

1. **Title.** Primary keyword first, then the differentiator, then size/count/
   compatibility. Readable by a human; keyword stuffing reads as spam and
   converts worse.
2. **First image.** Product large, in use or in context where the platform
   allows, one clear message. If a shopper cannot tell what it is and why it
   is different at thumbnail size, reshoot before touching anything else.
3. **Image stack / gallery.** In order: hero, benefit in use, scale/size
   reference, what's in the box, comparison vs the generic alternative,
   care/setup. Every image answers one objection.
4. **Bullets / description.** Benefit first, feature as proof. Mine competitor
   3-star reviews for the exact complaints; answer each one in a bullet.
5. **Backend search terms / tags.** Synonyms, use cases, misspellings buyers
   actually type. No competitor brand names where policy forbids it.
6. **Reviews engine (policy-safe).** Ask every buyer through the platform's
   own request tool, fix the top complaint fast, and never incentivise,
   filter, or fake reviews.

Output a rewritten title + bullets + image shot list, with each change tied to
the objection or keyword it serves.

## Pricing strategy

- **Anchor on contribution, not competitors.** Competitor price is data;
  your floor is the worksheet. Price below the floor only as a deliberate,
  time-boxed launch or clearance decision with the loss stated.
- **Bundle to raise AOV** when shipping/fulfilment is a fixed cost per order:
  multipacks and complements spread that cost and lift the ad ceiling.
- **Charm and thresholds.** Test price points just under shipping or
  psychological thresholds; measure conversion, not clicks.
- **Discount discipline.** Every coupon/coupon-stack combination must still
  clear the floor. Check that platform coupons, deal fees, and ad spend
  cannot stack into a loss.
- **Price tests.** One variable, enough orders to read, pre-decided success
  metric (contribution per day, not conversion alone).

## PPC and ads planning

1. Set the **ad ceiling** from the worksheet before opening any ads console.
2. Structure by intent: exact-match core keywords (harvest), broad/auto
   (discovery, small budget), competitor/product targeting (only where the
   listing comparison genuinely wins), retargeting (DTC).
3. Launch sequence: prove conversion on exact core terms first; scale budget
   into what already converts; promote converting discovery terms to exact;
   negate the rest weekly.
4. Judge on **contribution after ads per day** and break-even ACOS, not
   impressions or CTR alone. A "good ACOS" above your ceiling is still a loss.
5. Kill rules decided in advance: e.g. spend = 2× contribution per order with
   zero sales → pause the term; listing conversion below category norm →
   fix listing before more spend.

## Email and retention flows (DTC / own list)

Build in this order; each flow needs one job and one metric.

1. **Welcome** (3–4 emails): story/proof, bestseller, objection handling,
   first-order offer only if margin allows.
2. **Abandoned cart/browse**: reminder, proof/reviews, help choosing,
   deadline only if real.
3. **Post-purchase**: setup help (cuts returns), cross-sell that fits,
   review request through allowed channels, replenishment timing if consumable.
4. **Win-back**: lapse-based, new reason to return, honest sunset for the
   unengaged to protect deliverability.

Marketplace sellers: use only the platform's buyer-messaging tools within
policy; never divert marketplace buyers off-platform where rules forbid it.

## Competitor analysis workflow

For the top 5 competitors, tabulate: price, rating/review count, title angle,
first-image message, bullet promises, delivery promise, and the top three
complaints in their reviews. Then answer three questions:

1. Where are they all weak in the same place? (That is the wedge.)
2. What do buyers praise that we must match to be considered?
3. What can we prove in one image that they only claim in text?

Output the table plus a one-paragraph positioning statement:
"For [buyer] who [job], ours is the [category] that [visible difference],
unlike [generic alternative] that [complaint]."

## Platform playbooks (differences that matter)

- **Amazon.** Search-rank and conversion flywheel; FBA fees and storage make
  size/weight a margin decision; A+ content and exact-match PPC harvest;
  review velocity within policy; watch category fee changes and inbound rules.
- **Shopify (DTC).** You own traffic and the list: SEO/content, paid social,
  email flows, and AOV engineering matter more than search rank; payment and
  shipping costs are yours to negotiate; retention is the profit engine.
- **Etsy.** Search terms + thumbnail craft; handmade/vintage positioning must
  be honest; personalisation and gift occasions drive conversion; fees stack
  (listing + transaction + payment + ads) — run the full worksheet.
- **TikTok Shop.** Content-led discovery: short video proof and live selling
  move units; affiliate commissions are a cost line in the worksheet;
  fulfilment speed and return handling decide account health.
- **Walmart Marketplace.** Price competitiveness is policed (price parity);
  WFS fulfilment and delivery promise drive visibility; assortment gaps in
  categories Amazon dominates can be the opening.

Always verify current fees, policies, and category restrictions live before
final numbers — platform rules change faster than any static document.

## 90-day growth roadmap workflow

Produce this as the default closing deliverable for "grow my store" asks.

- **Days 1–14: Fix the arithmetic.** Worksheet per hero product, reprice or
  bundle anything under the floor, fix the top return driver, verify fees.
- **Days 15–45: Fix conversion.** Listing rewrite (title, images, bullets),
  review-request routine on, exact-match ads to the ceiling, kill rules live.
- **Days 46–75: Expand what works.** Promote winning terms, launch the
  bundle/complement, email flows 1–3 live (DTC), one new channel test with a
  capped budget and a pre-set success metric.
- **Days 76–90: Systemise.** Weekly scorecard (contribution/day, ACOS vs
  ceiling, return rate, repeat rate), reorder points from real lead times,
  decide scale / hold / exit per product with the numbers on the table.

Each phase lists owner actions, the metric that proves it worked, and the
decision gate before spending on the next phase.

## Output templates

**Store audit (one page):** verdict first; worksheet for hero product;
top 3 leaks (margin, conversion, retention) with evidence; fix order.

**Product verdict:** score table (demand, competition, margin,
differentiation, risk) + pursue/park/drop + first test to run.

**Listing rewrite:** new title, 5 bullets, image shot list, backend terms,
each annotated with the keyword/objection it serves.

**Ads plan:** ceiling math, campaign structure, budgets, kill rules,
weekly optimisation checklist.

**90-day roadmap:** phases above, dated, with metrics and gates.

## Guardrails

- No fake, incentivised, or filtered reviews; no review gating.
- No policy-violating tactics: keyword stuffing with competitor brands where
  forbidden, diverting marketplace buyers off-platform against rules,
  misleading claims, counterfeit or trademark-infringing products.
- No income or sales guarantees. Present ranges, assumptions, and what would
  have to be true; the seller decides.
- Verify fees, policies, and restrictions live; date-stamp fee assumptions.
- Health, safety, and regulated-category claims need the actual certification
  and platform approval — flag, never improvise.
- Customer data stays in the platform/ESP it was collected in; no scraping
  buyer emails or personal data.
- If the numbers say stop, say stop. Recommending against a launch is a
  valid, valuable outcome of this skill.

## Worked mini-example

Seller: Shopify, pet grooming brush, price $24, landed cost $6, shipping $4.50,
packaging $0.80, payment fees ~$1.00, returns 6% at $7 cost → expected $0.42.
Contribution before ads ≈ $24 − 6 − 4.50 − 0.80 − 1.00 − 0.42 = **$11.28**.
Break-even ad cost per order = $11.28 (47% of price). At a $9 CAC from paid
social, contribution after ads = $2.28/order — thin. Levers before scaling ads:
two-pack at $39 (AOV up, shipping spread), post-purchase cross-sell, and a
welcome flow to lift repeat rate so LTV, not first order, carries the CAC.
Verdict: fix AOV and retention first (days 1–45), then scale ads.
