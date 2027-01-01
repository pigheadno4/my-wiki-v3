---
title: "Stripe API: Charge Object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/charges/object"
raw_files:
  - "stripe-changelog-acacia-2025-01-27-paypal-country-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-buyer-id-blik-2026-11-07.md"
  - "stripe-api-charges-object-2026-11-07.md"
tags: [stripe, charges, payment-intents, refunds, connect]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents the `charge` object. Its nullable `payment_intent` field identifies the associated PaymentIntent when one exists. Charge `status` can be `succeeded`, `pending` or `failed` (raw lines 95–104, 172–182 and 222–227). See [[stripe-payment-intents]] for the associated Intent and [[source-stripe-legacy-apis|Stripe Legacy APIs]] for the migration and Charge-reader routes.

## Authorization, capture, refunds and balance

- `paid: true` can mean successful authorization for later capture as well as a successful charge. For a Charge created without capture, `captured` shows whether it has since been captured. The intended `amount`, `amount_captured` and `amount_refunded` are separate minor-unit fields. Partial capture or refund can yield a smaller captured or refunded amount (raw lines 103–110, 130–131 and 172–173).
- `refunded` becomes true for a full refund and stays false for a partial refund. Request the refund list with `expand`. The nullable Charge `balance_transaction` describes the Charge's account-balance impact excluding refunds and disputes. `failure_balance_transaction` describes a reversal due to payment failure (raw lines 121–122, 148–149 and 199–203). See [[stripe-refunds]].

> [!warning] Contradiction
> The [November Charge object reference](../../raw/stripe-api-charges-object-2026-11-07.md#L202) describes `refunds` as an includable field omitted by default. The [November Refunds List description](../../raw/stripe-api-refunds-list-2026-11-07.md#L7) says the 10 most recent refunds are always available by default on a Charge. The captured descriptions conflict and leave default response behavior unresolved. See [[source-stripe-refunds#November 2026 List Refunds API]].

- Nullable `failure_code`, `failure_message` and `outcome` cover failure or acceptance diagnostics (raw lines 151–155 and 169–170). See [[stripe-declines]] for interpretation.

- [[source-stripe-api-refunds-object]] — Refund object semantics and the dedicated API routes for refund enumeration.

- [[raw/stripe-changelog-2013-02-13-disputes-tracked-stripe-fee-field-fee-total-2026-11-07]] — 2013-02-13 historical Stripe API change. Disputes on charges are now tracked through the stripe_fee field and included in the fee total.

- [[raw/stripe-changelog-2014-06-17-invoices-include-refunds-sublist-refunds-field-2026-11-07]] — 2014-06-17 historical Stripe API change. Charges now include a sublist of refunds through the refunds field.

- [[raw/stripe-changelog-2012-11-07-2026-11-07]] — Historical 2012-11-07 release navigator and linked change notes.

- [[raw/stripe-changelog-2014-06-17-2026-11-07]] — Historical 2014-06-17 release navigator and linked change notes.

- [[raw/stripe-changelog-2012-11-07-renames-disputed-field-charges-dispute-2026-11-07]] — The November Charge capture lists a `disputed` boolean (raw lines 145–146). This historical 2012 note names a `disputed` to `dispute` change (raw lines 9–13).

- [[source-stripe-disputes-api#Dispute object API reference]] — Separate November Dispute object reference.

- [[raw/stripe-changelog-2015-02-18-charges-have-source-field-accepts-source-card-2026-11-07]] — 2015-02-18 historical Stripe API note. Charges now have a source field that accepts a source or card.

- [[raw/stripe-changelog-2015-02-18-charges-succeed-have-succeeded-status-2026-11-07]] — 2015-02-18 historical Stripe API note. Charges that succeed now have a succeeded status.

- [[raw/stripe-changelog-2015-09-23-charges-support-offset-list-pagination-source-2026-11-07]] — September 2015 archived List Charges rule requiring a source-type filter when using the deprecated `offset` parameter.

- [[raw/stripe-changelog-2015-09-23-listing-charges-includes-payments-funding-sources-2026-11-07]] — 2015-09-23 historical Stripe API note. Listing all charges now includes payments from all funding sources.

- [[raw/stripe-changelog-2017-02-14-charges-specify-dispute-associated-transaction-2026-11-07]] — 2017-02-14 historical Stripe API note. Charges now specify the ID for the dispute associated with a transaction, which can be expanded.

- [[raw/stripe-changelog-2017-02-14-charges-specify-rule-blocking-transaction-2026-11-07]] — 2017-02-14 historical Stripe API note. Charges now specify the ID for the rule blocking a transaction, which can be expanded.

- [[raw/stripe-changelog-2019-02-19-changes-statement-descriptor-behaviors-charges-2026-11-07]] — 2019-02-19 archived Stripe API reference. Charge statement descriptor composition.

- [[raw/stripe-changelog-2020-08-27-updates-3d-scure-charge-object-2026-11-07]] — 2020-08-27 archived Stripe API reference. Historical removal of old Charge and SetupAttempt 3D Secure fields.

- [[raw/stripe-changelog-2022-08-01-adds-3d-secure-exemption-charges-2026-11-07]] — 2022-08-01 archived Stripe API reference. Charge 3D Secure exemption evidence.

- [[raw/stripe-changelog-2022-11-15-deprecates-charges-auto-expand-2026-11-07]] — 2022-11-15 reference. Historical Charge refund automatic expansion.

## Detail locators

- Connect application fees, behalf-of account, transfer references and grouping appear on raw lines 112–119, 166–167, 211–212 and 229–236.
- The test-mode card example shows a captured, successful Charge with no associated PaymentIntent (raw lines 9–93).

- [[raw/stripe-changelog-acacia-2024-09-30-card-interac-present-support-2026-11-07]] — 2024-09-30.acacia reference. Acacia card-present Interac branch.

- [[raw/stripe-changelog-acacia-2024-09-30-charges-klarna-payer-details-country-2026-11-07]] — 2024-09-30.acacia reference. Acacia Klarna payer country on Charge.

- [[raw/stripe-changelog-acacia-2024-09-30-displays-authorization-code-for-charges-2026-11-07]] — Acacia archived card-only Charge `payment_method_details.card.authorization_code` path.

- [[raw/stripe-changelog-acacia-2024-09-30-adds-offline-details-card-present-paymentmethods-2026-11-07]] — Acacia card_present wallet-detail note behind an offline-themed URL. The REST rows cover Charge, PaymentMethod, and ConfirmationToken.

### September 2024 Acacia BLIK buyer ID

The `2024-09-30.acacia` changelog adds `buyer_id` to `Charge.payment_method_details.blik` as a returned field for tracking or identifying the payer of a BLIK payment. The REST change points to the Charge object. The note gives no request parameter, identifier format or uniqueness scope across accounts or merchants (Changelog raw lines 5–17 and 59–66).

Python, Java, Node.js, Go and .NET list binding additions. Ruby and PHP list no binding change, with package upgrade instructions given separately (Changelog raw lines 19–55 and 70–143). See [[source-stripe-blik#Customer payment and eligibility|BLIK payment and eligibility]] for the separate payment flow.

### January 2025 Acacia PayPal buyer country

The `2025-01-27.acacia` changelog adds PayPal buyer country to the returned Charge `payment_method_details.paypal.country` and [[source-stripe-api-payment-methods-object#Overview|PaymentMethod]] `paypal.country`. PayPal supplies it where supported at authorization or settlement. The merchant cannot set or mutate it. Stripe describes reading it from a customer’s PayPal PaymentMethod or a transaction paid with PayPal. (Changelog raw lines 5–19 and 67–76.)

The REST change table additionally lists ConfirmationToken `payment_method_preview.paypal.country`; the overview’s retrieval examples are limited to PaymentMethod and Charge. The note gives no universal availability or guarantee of which lifecycle moment supplies the value. See the [[source-stripe-paypal-accept-payment|PayPal acceptance guide]] for the payment flow and the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 14–27.)

## Raw Sources

- [[raw/stripe-changelog-acacia-2025-01-27-paypal-country-2026-11-07|January 2025 Acacia PayPal buyer country changelog]]
- [[raw/stripe-changelog-acacia-2024-09-30-buyer-id-blik-2026-11-07|BLIK payer identifier on Charge, API 2024-09-30.acacia]]
- [[raw/stripe-api-charges-object-2026-11-07|Charge object reference, 2026-11-07]]
