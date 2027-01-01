---
title: "Stripe — List PaymentIntents"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_intents/list"
raw_files:
  - "stripe-api-payment-intents-list-2026-11-07.md"
tags: [stripe, api-v1, payment-intents, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/payment_intents` to list [[stripe-payment-intents|PaymentIntents]]. Optional `customer` limits results to a Customer ID. The separate `customer_account` takes the ID of an Account representing the customer. The reference specifies each filter separately and leaves simultaneous use unspecified (raw lines 5–16 and 92–96).

## Creation-time filter and pagination

The optional `created` filter applies to the object's creation time. The parameter heading labels it object or integer, while the description says a string with an integer Unix timestamp or a dictionary of query options. The linked query view supplies further parameter details (raw lines 87–90).

Use `ending_before` to request the previous page or `starting_after` to request the next page. `limit` accepts 1–100 and defaults to 10. `data` contains up to that many PaymentIntents and is empty when no more are available. See [[source-stripe-api-pagination|ordinary API v1 List pagination]] for general cursor rules (raw lines 98–109).

The `2026-10-28.endive` request example uses a secret-key placeholder and `limit=3`. The response fixture shows one non-live intent in `requires_payment_method` and `has_more=false` (raw lines 9–85).

## Related

- [[source-stripe-payment-intents]] — PaymentIntent implementation, lifecycle and capture.

## Raw Sources

- [[raw/stripe-api-payment-intents-list-2026-11-07|List PaymentIntents API, captured 2026-11-07]]
