---
title: "Stripe Issuing — Return a test-mode card"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cards/test_mode_return"
raw_files:
  - "stripe-api-issuing-cards-test-mode-return-2026-11-07.md"
tags: [stripe, issuing, cards, shipping, test-mode, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/issuing/cards/{id}/shipping/return` to set a test-mode Card's shipping status to `returned`. It requires a Card ID and returns the updated Issuing Card (raw lines 5–15 and 111–118).

## Shipping status and Card status

The `2026-10-28.endive` request example provides only the Card ID. The non-live response shows a physical Card with `shipping.status=returned` and a separate Card `status=active`. The response illustrates a shipping status independently of the Card's operational status. It gives no prior-state or event rule and does not show a live carrier return (raw lines 9–15 and 64–107).

## Related

- [[source-stripe-api-issuing-cards#Test-mode shipping helpers]] — test shipping action map.
- [[source-stripe-api-issuing-cards-object#Card activation and cancellation]] — operational Card status.
- [[stripe-issuing#Testing and shipping]] — Issuing test routes.

## Raw Sources

- [[raw/stripe-api-issuing-cards-test-mode-return-2026-11-07|Return a test-mode Issuing Card, captured 2026-11-07]]
