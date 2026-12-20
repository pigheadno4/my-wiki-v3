---
title: "November 2026 Reload Gift Card on a Terminal Reader API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/readers/reload_gift_card"
raw_files:
  - "stripe-api-terminal-readers-reload-gift-card-2026-11-07.md"
tags: [stripe, stripe-terminal, gift-cards, api]
---

## Reload a gift card

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/terminal/readers/{id}/reload_gift_card` to initiate adding an amount to the card’s balance. The Reader ID, `amount` in the smallest currency unit, a supported lowercase ISO currency, and the brand are required. The listed brand is `svs` (raw lines 5–7 and 56–71).

Optional `enable_customer_cancellation` enables the cancel button on the gift-card operation screen. Optional `on_behalf_of` identifies the Stripe account for the operation (raw lines 73–77).

## Returned action

The `2026-10-28.endive` example sends `5000` in `usd` and returns an updated, simulated non-live Reader with an `in_progress` reload action. The response supplies no completed balance or funding outcome (raw lines 9–54 and 79–81).

## Related Pages

- [[stripe-terminal-gift-cards#Reader actions]] — Terminal gift card workflow.
- [[source-stripe-api-terminal-readers-activate-gift-card]] — activation and optional initial balance.
- [[source-stripe-api-terminal-readers-check-gift-card-balance]] — balance inquiry.
- [[source-stripe-api-terminal-readers-cashout-gift-card]] — cashout.
- [[source-stripe-api-terminal-readers-object]] — Reader action object.

## Raw Sources

- [[raw/stripe-api-terminal-readers-reload-gift-card-2026-11-07|Reload Gift Card API, captured 2026-11-07]]
