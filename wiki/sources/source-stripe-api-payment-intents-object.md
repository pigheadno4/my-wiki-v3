---
title: "Stripe — PaymentIntent object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_intents/object"
raw_files:
  - "stripe-api-payment-intents-object-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-payment-method-type-payment-failures-2026-11-07.md"
  - "stripe-changelog-2022-11-15-removes-charges-attribute-paymentintent-2026-11-07.md"
  - "stripe-api-payment-intents-object-2026-11-07.md"
tags: [stripe, api-v1, payment-intents, charges, payment-records]
---

## December 29, 2026 · The PaymentIntent object

Stripe’s December 29, 2026 PaymentIntent object reference lists `vipps` in `excluded_payment_method_types` and explicitly includes sandbox objects in `livemode=false`. It describes response attributes without defining a create or update request.

Read `payment_method_types` for compatible methods Stripe returns from nullable `allowed_payment_method_types` based on factors such as currency, amount and Customer. Check nullable `excluded_payment_method_types` separately. Treat `livemode=false` as non-live without assuming a specific testing environment.

On 2026-11-07, `vipps` appeared in the allowed enum but was absent from the exclusion enum (lines 365–366, 464–465 and 623–627). On 2026-12-29, both enums include it (lines 365–366, 464–465 and 623–630). The `livemode` description went from identifying test mode as false on 2026-11-07 (lines 644–645) to explicitly covering all non-live objects, including sandbox objects, on 2026-12-29 (lines 647–648). The `shopeepay` description changed from Shopeepay to ShopeePay / SPayLater while the identifier stayed the same (both dates, lines 323–324). The lifecycle link changed while all seven statuses and their meanings stayed the same (2026-11-07 lines 715–737 and 2026-12-29 lines 718–740).

Evidence — [[raw/stripe-api-payment-intents-object-2026-12-29|The PaymentIntent object, December 29]] · Attributes, lines 77–78, 323–324, 365–366, 464–465, 623–630, 647–648, 674–675 and 718–740.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the [[stripe-payment-intents|PaymentIntent]] fields. It separates the intended amount in smallest currency units, the amount that can be captured and the amount received. Stripe returns compatible methods from nullable `allowed_payment_method_types` in `payment_method_types`, based on factors such as currency, amount and Customer. The nullable exclusion list and automatic-method settings are separate fields (raw lines 69–78, 377–396, 464–465 and 671–675). See the [[stripe-payment-intents#Server SDK 23.0.0 Endive Boundary|exact-version request and response route]] for SDK and REST request differences.

- [[raw/stripe-changelog-2018-11-08-several-changes-payment-intents-private-beta-2026-11-07]] — 2018-11-08 archived Stripe API reference. PaymentIntent private beta migration restrictions.

- [[raw/stripe-changelog-2019-02-11-renames-allowed-source-types-payment-method-types-2026-11-07]] — 2019-02-11 archived Stripe API reference. Historical PaymentIntent name change beside the independently scoped Checkout payment methods.

- [[raw/stripe-changelog-2019-02-11-renames-authorize-with-url-redirect-to-url-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent redirect action naming.

- [[raw/stripe-changelog-2019-02-11-renames-next-source-action-next-action-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent next action naming.

- [[raw/stripe-changelog-2019-02-11-renames-save-source-to-customer-save-payment-method-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent payment-method saving fields.

- [[raw/stripe-changelog-2019-02-11-renames-several-statuses-payment-intents-2026-11-07]] — 2019-02-11 archived Stripe API reference. PaymentIntent state names.

- [[raw/stripe-changelog-acacia-2024-09-30-adds-girocard-paymentmethod-brand-network-2026-11-07]] — Acacia archived Girocard `card.network` option on specific operations and object responses.

- [[source-stripe-ach-direct-debit#February 2026 Clover ACH transaction purpose]] — 2026-02-25.clover reference. Dated PaymentIntent US bank account transaction purpose and bounded operation coverage.

## State and diagnostics

`last_payment_error` describes the previous confirmation error. Any later update clears it. Expand nullable `latest_charge` to read the linked Charge. It is null until a confirmation attempt. A linked Charge by itself does not establish success. The expandable, nullable `payment_record` points separately to a [[source-stripe-api-payment-record-object|Payment Record]]. Check `status`, and consult `next_action` and `processing` when present. In particular, `requires_capture` indicates a confirmed intent awaiting capture (raw lines 638–654, 674–681 and 715–737).

- [[source-stripe-api-payment-intents-object#September 2026 Endive payment method type on payment failures]] — September Endive documents additional PaymentIntent failure readback after capture and multicapture.

- [[source-stripe-automatic-payment-methods#August 16, 2023 automatic payment methods changelog]] — 2023-08-16 reference. August 2023 automatic payment methods, redirect and confirmation conditions.

- [[raw/stripe-changelog-2024-04-10-automatic-sync-default-paymentintents-2026-11-07]] — 2024-04-10 reference. Historical PaymentIntent automatic_async default.

- [[source-stripe-customer-balance-funding-instructions#November 2024 Acacia bank transfer beneficiary details]] — 2024-11-20.acacia reference. Four ABA and SWIFT beneficiary fields on two response surfaces.

- [[source-stripe-api-charges-object#December 2024 Acacia Amazon Pay and Revolut Pay funding details]] — 2024-12-18.acacia reference. Charge payment-method funding details and PaymentIntent latest_charge retrieval.

- [[source-stripe-web-elements-overview#September 2025 Clover Stripe.js Intent state validation]] — 2025-09-30.clover Stripe.js release. Dated browser client-secret validation before rendering Elements.

- [[source-stripe-swish-accept-payment#September 2026 Endive Swish QR expiry timestamp]] — 2026-09-30.endive reference. Dated Swish PaymentIntent QR display expiry and separate payment state.

- [[raw/stripe-changelog-endive-2026-09-30-payment-records-on-payment-intents-2026-11-07]] — 2026-09-30.endive reference. Dated PaymentIntent Payment Record response reference.

### November 2022 PaymentIntent charges field removal

The `2022-11-15` changelog removed the `charges` response property from the PaymentIntent object. For the most recent associated charge, it directs integrations to `latest_charge`. The note links to a `2024-06-20` schema view (Changelog raw lines 5–13 and 17–24). For a separate Charge lookup, see [[source-stripe-api-charges-object|Charge object]].

### September 2026 Endive payment method type on payment failures

The September 30, 2026 Endive release adds `last_payment_error.payment_method_type` on the PaymentIntent object. It identifies the method used in a failed attempt, including capture and multicapture failures. Stripe gives card, iDEAL and SEPA Direct Debit as examples. Use the field to identify the type without expanding the PaymentMethod or joining another data source. `payment_intent.payment_failed` carries the same information. The change covers new failures, with no backfill for existing records (changelog raw lines 9–13).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` and separately direct integrations to upgrade webhook endpoint versions (raw lines 17–24). The November object description above separately describes the previous confirmation error. The September note gives no full enum, field presence and nullability rules, webhook example, or event replay behavior. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Confirmation, capture and ownership

The response reference calls `automatic_async` the default capture method. Its non-live fixture instead shows `automatic`. Manual capture places a hold for later capture where supported. Automatic confirmation permits a publishable key, without a further confirmation after required actions. Manual confirmation requires a secret key and explicit server reconfirmation after actions return the intent to `requires_confirmation`. Use the client secret only with the intended customer on TLS pages and keep it out of storage and logs (raw lines 9–67 and 413–439).

`customer` and `customer_account` separately identify the Customer or customer-representing Account. Methods attached to other Customers or Accounts cannot be used in the respective branch. With `setup_future_usage`, methods other than `card_present` attach to the applicable Customer or Account after confirmation and required actions. For non-digital-wallet `card_present`, Stripe creates and attaches a `generated_card` instead. The documented branches leave the digital-wallet `card_present` attachment outcome unspecified (raw lines 447–459 and 689–702).

`statement_descriptor` is for non-card charges. Setting it for a card charge returns an error. Use `statement_descriptor_suffix` for card charges, where it joins the account prefix (raw lines 707–713).

- [[source-stripe-industry-metadata#November 2025 preview industry fields for cards and Klarna]] — 2025-11-17.preview reference. Dated industry metadata request and response scope for cards and Klarna.

- [[source-stripe-checkout-collect-taxes#November 2025 Clover automatic PaymentIntent tax commitment]] — 2025-11-17.clover reference. Dated integrated tax commitment at PaymentIntent capture and Tax Association announcement.

## Related

- [[source-stripe-payment-intents]] — Implementation, status monitoring and capture.
- [[source-stripe-fr-meal-vouchers-accept-payment]] — Separate branch SIRET lookup using an expanded latest Charge.

## Raw Sources

- [[raw/stripe-api-payment-intents-object-2026-12-29|December 29, 2026 · The PaymentIntent object]]

- [[raw/stripe-changelog-endive-2026-09-30-payment-method-type-payment-failures-2026-11-07|September 2026 Endive payment method type on payment failures]]
- [[raw/stripe-changelog-2022-11-15-removes-charges-attribute-paymentintent-2026-11-07|PaymentIntent charges field removal, API 2022-11-15]]
- [[raw/stripe-api-payment-intents-object-2026-11-07|PaymentIntent object API, captured 2026-11-07]]
