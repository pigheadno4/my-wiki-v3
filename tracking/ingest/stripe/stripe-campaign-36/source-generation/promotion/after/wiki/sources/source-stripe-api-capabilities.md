---
title: "Stripe API: Account Capabilities Overview"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/capabilities"
raw_files:
  - "stripe-connect-account-capabilities-2026-11-07.md"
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

### November 2026 Connect guide to account capabilities

The separate November 7 Connect guide says applicable capabilities must be active, with a sandbox caveat that some capability checks might be unenforced. Requests drive business verification requirements. Permanent capabilities return an error on removal, and a platform cannot unrequest capabilities on connected accounts controlled by another platform (guide raw lines 7–21).

- **Transfers and cards:** The `transfers` charge paths described here have the platform process the charge and use its statement descriptor. The connected account processes payments and uses its statement descriptor in the `card_payments` example where it is merchant of record. For `card_payments`, the guide says to request both `card_payments` and `transfers`. With both present, an `inactive` status on either disables both. The guide limits the listed cross-border US, Canada, UK, EEA and Switzerland route to the payments balance, otherwise describes same-region requirements, and documents errors for unsupported borders or balances. It also names `platform_payments` before API `2019-08-14` (lines 27–57, 425–433).
- **Dashboard and method scope:** Direct charges or charges with `on_behalf_of` require requesting the relevant payment-method capability. Accounts with a full Dashboard can manage most method capabilities with many enabled by default. Express capabilities can be requested or automated in onboarding settings, while accounts without a Stripe-hosted Dashboard need explicit requests. The full Dashboard table (lines 85–214) and Express/other Dashboard table (216–320) separately cover method availability, business restrictions, verification, location and Accounts v2 support. The flat extraction has two unlabeled country lists (324–408). Their labels cannot be inferred from the lists alone. The India international onboarding subsection is separate (410–423), as are the US tax-reporting capability descriptions (59–75). See [[source-stripe-api-v2-core-accounts]] for separate Accounts v2 operations.
- **Request versus activate:** The examples use v1 Account Create/Update and the individual Capability operations. Retrieve a capability to preview its `requirements` before requesting or inspect them afterward. Requests trigger `account.updated` and can change Account requirements. A successful update returns `requested: true` or `false` for the applicable request and does not show that charges or payouts are enabled. Inspect capability status and the account-level `charges_enabled` or `payouts_enabled` as relevant (lines 435–554).
- **Legacy transition:** The guide says `legacy_payments` cannot be unrequested. During migration, check either the active legacy capability or the appropriate active replacement for the operation. Remove legacy references after all replacement capabilities are active. The example where Stripe automatically requests both replacements for legacy accounts is Canada-scoped, and the guide says some new requirements might appear past due while active legacy scope still allows charges, transfers and payouts (lines 556–604).

- [[source-stripe-issuing-credit-connect-credit-setup]] — November 2026 Stripe guide — Set up credit for connected accounts.

## Event

`capability.updated` occurs when a capability has new requirements or a new status (raw lines 21–26). The Accounts v1 overview covers the separate Account-level `account.updated` event.

- [[source-stripe-issuing-connect-inactive-accounts-management]] — November 2026 Stripe guide — Inactive connected accounts offboarding.

## Raw Sources

- [[raw/stripe-connect-account-capabilities-2026-11-07|Connect account capabilities and configurations guide, 2026-11-07]]
- [[raw/stripe-changelog-dahlia-2026-04-22-app-distribution-capability-2026-11-07|April 2026 Dahlia app distribution capability changelog]]
- [[raw/stripe-changelog-2024-06-20-deprecates-bank-transfer-payments-capabilities-2026-11-07|Bank transfer capability deprecation, API 2024-06-20]]
- [[raw/stripe-api-capabilities-2026-11-07|Account Capabilities API overview, 2026-11-07]]

## Related raw API references

- [[raw/stripe-api-capabilities-update-2026-11-07|Update an Account Capability]]
- [[raw/stripe-api-capabilities-retrieve-2026-11-07|Retrieve an Account Capability]]
- [[raw/stripe-api-capabilities-list-2026-11-07|List all account capabilities]]
- [[raw/stripe-api-capabilities-object-2026-11-07|Capability object reference]]
- [[raw/stripe-connect-account-capabilities-2026-11-07|Connect Account capabilities guide]]
