---
title: "Stripe Issuing — Transaction object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/transactions/object"
raw_files:
  - "stripe-api-issuing-transactions-object-2026-11-07.md"
tags: [stripe, issuing, transactions, api, reconciliation, refunds]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `issuing.transaction`. Its `amount` is reflected in the issuer's balance and uses the issuer's currency and smallest unit. `merchant_amount` uses the merchant currency and its smallest unit. The reference says the amounts differ when the merchant takes payment in a different currency (raw lines 43–55 and 81–85).

## Capture, refund and reversal signs

| Transaction | Issuer-side amount |
| --- | --- |
| Capture | Negative because funds leave the issuer balance. Some captures have no associated Authorization, such as certain force captures. |
| Refund | Positive. A refund can lack a link to the original capture. |
| Refund reversal | Negative. The reference gives duplicate refunds as a typical reason for a reversal. |

The non-live example is a capture with a negative amount and linked Authorization and Balance Transaction. It does not establish individual settlement or a complete force-capture or refund workflow (raw lines 9–41 and 102–109).

## Links and optional fields

The `authorization`, `balance_transaction` and `dispute` references are nullable and expandable. See [[source-stripe-api-balance-transactions-object]] for the separate Balance Transaction ledger object. The network Token reference is null when no network token was used. The nullable `purchase_details` field is omitted by default and can be requested with `expand` for merchant-provided details (raw lines 57–67, 75–76 and 93–100).

## Related

- [[source-stripe-api-issuing-transactions]] — operations and transaction events.
- [[source-stripe-api-issuing-authorizations-object]] and [[stripe-issuing#Authorizations and transactions]] — authorization and transaction lifecycle.

## Raw Sources

- [[raw/stripe-api-issuing-transactions-object-2026-11-07|Issuing Transaction object, captured 2026-11-07]]
