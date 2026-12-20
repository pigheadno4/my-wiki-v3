---
title: "Stripe — List SetupIntents"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/setup_intents/list"
raw_files:
  - "stripe-api-setup-intents-list-2026-11-07.md"
tags: [stripe, api-v1, setup-intents, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/setup_intents`. It lists [[stripe-setup-intents|SetupIntents]] with optional creation time, Customer, customer Account and PaymentMethod selectors. `ending_before` moves to the previous page and `starting_after` moves to the next. `limit` accepts 1–100 and defaults to 10. The response's `data` contains up to `limit` SetupIntents and is empty when no more are available (raw lines 5–16 and 69–92). The `created` link points to nested filter options, and its prose accepts a Unix timestamp or a dictionary.

## List parameter wording

The `customer_account` filter describes selecting an account, but the same sentence calls the value a “customer ID.” The capture provides no request using that selector. `attach_to_self` is listed as optional and carries setup language about attachment to the in-context Stripe Account for that account's own money movement, with `true` disallowed for Customer setup. The capture does not specify its filtering effect or show the GET attaching a payment method (raw lines 11–16 and 62–85).

The `2026-10-28.endive` secret-key request sets only `limit=3`. Its non-live fixture returns one `requires_payment_method` SetupIntent and `has_more=false` (raw lines 11–60).

## Related Pages

- [[source-stripe-payment-intents#Saving a payment method]] — SetupIntent and future-use guidance.
- [[source-stripe-api-setup-intents-object]] — SetupIntent attributes.

## Raw Sources

- [[raw/stripe-api-setup-intents-list-2026-11-07|List all SetupIntents API, captured 2026-11-07]]
