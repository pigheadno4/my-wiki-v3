---
title: "November 2026 Check Gift Card Balance on a Terminal Reader API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/readers/check_gift_card_balance"
raw_files:
  - "stripe-api-terminal-readers-check-gift-card-balance-2026-11-07.md"
tags: [stripe, stripe-terminal, gift-cards, api]
---

## Initiate a balance check

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/terminal/readers/{id}/check_gift_card_balance`. The Reader ID and brand are required. The only listed brand is `svs`. Optional `enable_customer_cancellation` enables the cancel button on the gift-card operation screen. Optional `on_behalf_of` identifies the Stripe account for the operation (raw lines 5–7 and 54–69).

The `2026-10-28.endive` example uses a simulated Reader and returns an updated non-live Reader whose `check_gift_card_balance` action is `in_progress`. Its action-specific object is empty. Use the separate Reader object reference for result-field navigation. The sample supplies no completed balance result (raw lines 9–52 and 71–73).

## Related Pages

- [[stripe-terminal-gift-cards#Reader actions]] — gift-card operations.
- [[source-stripe-api-terminal-readers-object]] — Reader action and result fields.
- [[source-stripe-api-terminal-readers-reload-gift-card]] — separate balance mutation.

## Raw Sources

- [[raw/stripe-api-terminal-readers-check-gift-card-balance-2026-11-07|Check Gift Card Balance API, captured 2026-11-07]]
