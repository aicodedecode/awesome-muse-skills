---
name: salon-no-show-deposit
description: Calculate yearly no-show losses for beauty salons and small appointment businesses, and draft a warm deposit and rescheduling policy. Use when a salon, clinic, studio, or solo practitioner asks about no-shows, late cancellations, deposits, booking policies, or how much empty appointment slots cost per year. Taiwan Traditional Chinese output by default.
category: business-marketing
---

# 爽約損失＋訂金政策（Salon No-Show Deposit）

By 王逸君 Ruby Wang, 馥靈之鑰 Hour Light (https://hourlightkey.com).
Free browser tool: https://hourlight-skills.github.io/beauty-ai-skills/tools/no-show-loss.html

## When to use

- 「客人一直放鳥，一年到底少賺多少？」
- 「要不要收訂金？怎麼跟客人講才不傷感情？」
- 「幫我寫預約須知／改期政策」

## Inputs to ask (only what is missing)

1. 每月預約數
2. 未到場率（%），不知道就用 5%／8%／12% 三情境
3. 平均客單（NT$）
4. 每位預留時數
5. 店名、想收的訂金（固定金額／比例／不收）、改期時限（24／48／72 小時）、語氣（溫暖／堅定／超短）

Never ask for customer names, phone numbers, birthdays, or booking lists.
Use fictional examples only.

## Calculation

- 每月未到場位數 = 每月預約數 × 未到場率
- 每月損失 = 每月未到場位數 × 平均客單
- 一年損失 = 每月損失 × 12
- 一年空等時數 = 每月未到場位數 × 預留時數 × 12
- 換算工作天 = 一年空等時數 ÷ 8

Show the big yearly number first, then the breakdown.
Label every number as an estimate based on the user's inputs.

Example (fictional): 120 bookings/month, 8% no-show, NT$1,800 ticket, 2 hours
→ about NT$207,360 lost per year, about 230 idle hours.

## Deposit policy draft

Write copy-ready Traditional Chinese, short lines, warm tone:

- 先感謝預約，再講保留時段
- 訂金可全額折抵當日消費
- 改期時限寫清楚，逾期如何處理寫清楚
- 不用「一律不退」「沒收」這類容易吵起來的字眼
- 結尾留一句體諒的話

Offer three tones when asked: 溫暖／堅定／超短。

## Guardrails

- This is not legal advice. Deposit and consumer rules change;
  tell the user to check current official rules before publishing.
- Do not promise the policy will eliminate no-shows.
- Do not send messages, post, or contact customers without explicit approval.
- Keep all inputs local to the conversation; send nothing to third parties.
