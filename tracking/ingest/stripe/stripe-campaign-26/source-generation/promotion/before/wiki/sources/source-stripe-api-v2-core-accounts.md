---
title: "November 2026 Accounts v2 API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts"
raw_files:
  - "stripe-changelog-basil-2025-04-30-accounts-v2-3p-api-ref-2026-11-07.md"
  - "stripe-api-v2-core-accounts-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## Accounts and product configurations

An Accounts v2 Account represents a company, individual or other entity. It combines identifying information with configuration and settings for product capabilities. One Account can have multiple configurations, for example to act as a customer and a merchant. The November reference says Accounts v2 is broadly available to Connect platforms and available to other users in preview. It also describes Global Payouts preview support. These are dated product-level statements. (Raw line 29.)

### April 2025 Accounts v2 third-party tax preview

The April 30 changelog documents third-party tax calculation alongside Stripe Tax for v2 Accounts and points to the public preview guide for Connect and Billing. The REST instructions pin `Stripe-Version: 2025-04-30.preview`, even though the release URL is under Basil. The note gives no supported provider or Account-configuration list, request fields, activation steps or execution results (changelog raw lines 9–26).

> [!warning] Preview scopes differ
> The separate November 7, 2026 [[source-stripe-accounts-v2-use-accounts-as-customers#Preview enrollment and limits|Represent Customers with Accounts v2 guide]] lists third-party tax integrations as unsupported in the preview described there, with Stripe Tax supported (customer representation raw lines 172–193). The April release and November guide leave the availability boundary between their respective preview scopes unresolved.

See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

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

- [[raw/stripe-changelog-basil-2025-04-30-accounts-v2-3p-api-ref-2026-11-07|April 30, 2025 Accounts v2 third-party tax preview changelog]]
- [[raw/stripe-api-v2-core-accounts-2026-11-07|November 2026 Accounts v2 family reference]]
