---
title: "Stripe Issuing — Transaction object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/transactions/object"
raw_files:
  - "stripe-changelog-2024-06-20-renames-purchase-details-transaction-object-2026-11-07.md"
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

- [[source-stripe-issuing-purchases-transactions]] — November 2026 Stripe guide — Issuing transactions.

## Links and optional fields

The `authorization`, `balance_transaction` and `dispute` references are nullable and expandable. See [[source-stripe-api-balance-transactions-object]] for the separate Balance Transaction ledger object. The network Token reference is null when no network token was used. The nullable `purchase_details` field is omitted by default and can be requested with `expand` for merchant-provided details (raw lines 57–67, 75–76 and 93–100).

- [[raw/stripe-changelog-2024-06-20-removes-undocumented-fleet-fields-issuing-2026-11-07]] — 2024-06-20 reference. Issuing Transaction purchase-details fleet fields.

- [[raw/stripe-changelog-2024-06-20-adds-enum-fuel-units-issuing-2026-11-07]] — June 2024 archived Issuing fuel unit enum.

- [[raw/stripe-changelog-2024-06-20-removes-undocumented-fuel-fields-issuing-2026-11-07]] — June 2024 archived Issuing fuel-field removals. The prose points to `_decimal` replacements, while the REST table also lists `volume_decimal` as removed.

- [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing merchant tax ID]] — 2024-12-18.acacia reference. Issuing Authorization and Transaction merchant_data tax_id with French-seller population prose.

- [[source-stripe-issuing-credit-manage-account-obligations]] — November 2026 Stripe guide — Manage account obligations.

### June 2024 Issuing Transaction purchase details

The `2024-06-20` changelog renames `purchase_details.fuel.volume_decimal` to `purchase_details.fuel.quantity_decimal` on the Issuing Transaction resource and related test helper APIs. The new name describes the quantity purchased. The REST table marks the old path changed and the new field added; the SDK tables show each binding's name (Changelog raw lines 5–22, 24–64 and 68–75).

The changelog does not identify individual affected helpers or define the new field's unit or availability. See [[source-stripe-api-issuing-transactions#Test-mode transaction helpers|Issuing transaction test helpers]] for the separate November operation map.

- [[source-stripe-issuing-integration-guides-fleet]] — November 2026 Stripe guide — Fleet integration guide.

## Related

- [[source-stripe-api-issuing-transactions]] — operations and transaction events.
- [[source-stripe-api-issuing-authorizations-object]] and [[stripe-issuing#Authorizations and transactions]] — authorization and transaction lifecycle.

## Raw Sources

- [[raw/stripe-changelog-2024-06-20-renames-purchase-details-transaction-object-2026-11-07|Issuing Transaction fuel quantity field migration, API 2024-06-20]]
- [[raw/stripe-api-issuing-transactions-object-2026-11-07|Issuing Transaction object, captured 2026-11-07]]
