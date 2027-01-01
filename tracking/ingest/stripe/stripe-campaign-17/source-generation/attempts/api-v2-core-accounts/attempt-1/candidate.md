---
title: "November 2026 Accounts v2 API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts"
raw_files:
  - "stripe-api-v2-core-accounts-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## Accounts and product configurations

An Accounts v2 Account represents a company, individual or other entity. It combines identifying information with configuration and settings for product capabilities. One Account can have multiple configurations, for example to act as a customer and a merchant. The November reference says Accounts v2 is broadly available to Connect platforms and available to other users in preview. It also describes Global Payouts preview support. These are dated product-level statements. (Raw line 29.)

## Account operations

| Operation | Accounts v2 endpoint |
| --- | --- |
| Create | `POST /v2/core/accounts` |
| Update | `POST /v2/core/accounts/{id}` |
| Retrieve | `GET /v2/core/accounts/{id}` |
| List | `GET /v2/core/accounts` |
| Close | `POST /v2/core/accounts/{id}/close` |

Use the individual references for request, visibility and failure details. (Raw lines 7–27.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Overview|Stripe Accounts v2]]
- [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]]
- [[source-stripe-api-v2-core-accounts-create|Create an Accounts v2 Account]]
- [[source-stripe-api-v2-core-accounts-close|Close an Accounts v2 Account]]
- [[source-stripe-api-accounts|Connect Accounts v1 API]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]

## Raw Sources

- [[raw/stripe-api-v2-core-accounts-2026-11-07|November 2026 Accounts v2 family reference]]
