---
title: "Stripe API: Account Capabilities Overview"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/capabilities"
raw_files:
  - "stripe-changelog-dahlia-2026-04-22-app-distribution-capability-2026-11-07.md"
  - "stripe-changelog-2024-06-20-deprecates-bank-transfer-payments-capabilities-2026-11-07.md"
  - "stripe-api-capabilities-2026-11-07.md"
tags: [stripe, connect, accounts, capabilities, events]
---

## Overview

The November 7, 2026 [[stripe]] API overview describes a Capability as a resource representing a capability for a Stripe account. It lists account-scoped v1 routes to update, retrieve and list capabilities (raw lines 7–19). See the [[source-stripe-api-accounts|Accounts v1 overview]] and [[source-stripe-api-accounts-object|Account object reference]] for the parent Account and its capability status map.

### June 2024 bank transfer capability migration

The `2024-06-20` Capabilities API changelog deprecates `bank_transfer_payments` in favor of capabilities keyed to the buyer's location. The replacements apply to customer balance payments (Changelog raw lines 5–19 and 23–30).

| Bank transfer | Capability | Customer balance currency |
| --- | --- | --- |
| UK | `gb_bank_transfer_payments` | GBP |
| Japan | `jp_bank_transfer_payments` | JPY |
| Mexico | `mx_bank_transfer_payments` | MXN |
| SEPA | `sepa_bank_transfer_payments` | EUR |
| USD bank transfers | `us_bank_transfer_payments` | USD |

The release does not give a removal date, activation policy or existing-capability transition behavior. See [[source-stripe-bank-transfers#Key Details|Bank transfers guide]] for the separate integration and Connect scope.

### April 2026 Dahlia app distribution capability

The April 22, 2026 Dahlia changelog adds `app_distribution` for external Stripe App testing and publishing to the Stripe App Marketplace. App-only developers can skip payment-related onboarding requirements. The note leaves other required information, Marketplace review, capability activation, and failure behavior unspecified.

The REST table lists `app_distribution` under `capabilities` on Accounts v1 [[source-stripe-api-accounts-create|Create]] and [[source-stripe-api-accounts-update|Update]], and on the returned [[source-stripe-api-accounts-object#Summary|Account capability map]]. Go and .NET list the object and a shared capability binding linked to Update. The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. See [[source-stripe-api-apps-installs|Stripe App Installs]] for the separate operation and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Event

`capability.updated` occurs when a capability has new requirements or a new status (raw lines 21–26). The Accounts v1 overview covers the separate Account-level `account.updated` event.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-04-22-app-distribution-capability-2026-11-07|April 2026 Dahlia app distribution capability changelog]]
- [[raw/stripe-changelog-2024-06-20-deprecates-bank-transfer-payments-capabilities-2026-11-07|Bank transfer capability deprecation, API 2024-06-20]]
- [[raw/stripe-api-capabilities-2026-11-07|Account Capabilities API overview, 2026-11-07]]

## Related raw API references

- [[raw/stripe-api-capabilities-update-2026-11-07|Update an Account Capability]]
- [[raw/stripe-api-capabilities-retrieve-2026-11-07|Retrieve an Account Capability]]
- [[raw/stripe-api-capabilities-list-2026-11-07|List all account capabilities]]
- [[raw/stripe-api-capabilities-object-2026-11-07|Capability object reference]]
- [[raw/stripe-connect-account-capabilities-2026-11-07|Connect Account capabilities guide]]
