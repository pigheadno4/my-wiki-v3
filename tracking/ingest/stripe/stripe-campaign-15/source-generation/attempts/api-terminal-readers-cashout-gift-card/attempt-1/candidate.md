---
title: "November 2026 Cash Out Gift Card on a Terminal Reader API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/readers/cashout_gift_card"
raw_files:
  - "stripe-api-terminal-readers-cashout-gift-card-2026-11-07.md"
tags: [stripe, stripe-terminal, gift-cards, api]
---

## Cash out a gift card

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/terminal/readers/{id}/cashout_gift_card`. It initiates a cashout, which sets the gift-card balance to zero. The Reader ID and brand are required. The listed brand is `svs`. Optional `enable_customer_cancellation` enables the on-screen cancel button, and optional `on_behalf_of` identifies the Stripe account for the operation (raw lines 5–7 and 54–69).

The `2026-10-28.endive` example uses a simulated Reader. The updated non-live Reader shows `action.type=cashout_gift_card` and `status=in_progress`. The sample does not show a final zero balance or establish the payout mechanism (raw lines 9–52 and 71–73).

## Related Pages

- [[stripe-terminal-gift-cards#Reader actions]] — separate gift-card operations.
- [[source-stripe-api-terminal-readers-object]] — Reader actions and result fields.
- [[source-stripe-terminal-collect-data]] — separate track-data collection.
- [[source-stripe-terminal-regional]] — separate Australian eftpos cash out context.

## Raw Sources

- [[raw/stripe-api-terminal-readers-cashout-gift-card-2026-11-07|Cash Out Gift Card API, captured 2026-11-07]]
