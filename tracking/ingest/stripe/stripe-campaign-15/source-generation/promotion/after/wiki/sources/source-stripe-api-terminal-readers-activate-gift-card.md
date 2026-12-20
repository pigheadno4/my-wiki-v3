---
title: "November 2026 Activate Gift Card on a Terminal Reader API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/readers/activate_gift_card"
raw_files:
  - "stripe-api-terminal-readers-activate-gift-card-2026-11-07.md"
tags: [stripe, stripe-terminal, gift-cards, api]
---

## Activate a card

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/terminal/readers/{id}/activate_gift_card`. It initiates activation and can set an initial balance. The Reader ID and `brand` are required. The listed brand is `svs`. The optional `balance` sets the initial balance (raw lines 5–7 and 56–68).

Optional `enable_customer_cancellation` enables the cancel button on the gift-card operation screen. Optional `on_behalf_of` identifies the Stripe account for the operation (raw lines 70–74).

## Returned action

The reference returns an updated Reader. The `2026-10-28.endive` example uses a simulated Reader and a USD balance example. Its non-live response shows `action.type=activate_gift_card` and `action.status=in_progress`. The example illustrates initiation, with completed activation and the final balance outside its scope (raw lines 9–54 and 76–78).

## Related Pages

- [[stripe-terminal-gift-cards#Reader actions]] — Terminal gift card operations.
- [[source-stripe-api-terminal-readers-reload-gift-card]] — the separate reload operation.
- [[source-stripe-api-terminal-readers-object]] — Reader action and results.
- [[source-stripe-terminal-collect-data]] — separate track-data collection.

## Raw Sources

- [[raw/stripe-api-terminal-readers-activate-gift-card-2026-11-07|Activate Gift Card API, captured 2026-11-07]]
