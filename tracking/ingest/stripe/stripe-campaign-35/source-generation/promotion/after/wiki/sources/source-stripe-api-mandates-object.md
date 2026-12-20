---
title: "Stripe — Mandate object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/mandates/object"
raw_files:
  - "stripe-changelog-endive-2026-09-30-india-specific-mandate-card-payments-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-surface-india-card-mandate-even-when-inactive-2026-11-07.md"
  - "stripe-changelog-clover-2026-02-25-display-name-and-service-user-number-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-mandates-listing-support-2026-11-07.md"
  - "stripe-api-mandates-object-2026-11-07.md"
tags: [stripe, mandates, payments, api, bank-debits]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes the `mandate` object for payment permission. It records customer acceptance, an expandable PaymentMethod, payment-method-specific details and a nullable `on_behalf_of` account for which the mandate is intended. See raw lines 36–63 for type-specific and nested field links.

- [[source-stripe-india-accept-international-payments#November 2026 Stripe India international payments]] — India export payment setup, transaction data and customer-model scope.

- [[source-stripe-india-recurring-payments#November 2026 Stripe India recurring payments]] — Dated India recurring payment and mandate workflows.

## Payment permission and status

- `multi_use` grants permission for multiple payments. `single_use` grants permission for one payment.
- `active` permits initiating a payment. `pending` means the mandate is newly created and has yet to become active or inactive. `inactive` prevents future initiation and can reflect a rejected, revoked or already used mandate.

The capture describes authorization to initiate payment. Settlement and method-specific acceptance or revocation have separate rules (raw lines 65–84).

- [[source-stripe-payment-intents#September 2026 Endive India pending mandate duplicate references]] — 2026-09-30.endive reference. Dated duplicate reference validation for pending India card mandates.

### August 2025 preview Mandates List and latest active mandate

The August 27, 2025 preview changelog adds the Mandates List operation for all mandates attached to a payment method. It separately adds `latest_active_mandate` to the [[source-stripe-api-payment-methods-object#Overview|PaymentMethod object]] for the single latest active mandate. The direct REST upgrade header is `Stripe-Version: 2025-08-27.preview`. The note gives no list filter or pagination schema, definition of ordering or ties, property type or nullability, or stable availability. (Changelog raw lines 9–28 and 102–109.)

The SDK tables record language-specific list and property names, including the PHP `all` method. (Changelog raw lines 30–98.)

### September 2026 Endive India card mandate details

The September 30, 2026 Endive changelog adds `payment_method_details.card.india` on the returned Mandate object. Its `inactive_reason` field explains why an India recurring card mandate became inactive. This can inform the integration’s response, such as whether it should prompt the customer to set up a new mandate (changelog raw lines 9–21).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 67–74). The note leaves reason values, field type and nullability, historical coverage and replacement behavior unspecified. See [[source-stripe-payment-intents#September 2026 Endive India pending mandate duplicate references|the separate pending duplicate-reference change]] and [[stripe-saved-payment-methods#Metronome Indian-card e-mandate flow|the separate Metronome integration]].

### September 2026 Endive inactive India card mandate readback

For India recurring card payments, the September 30, 2026 Endive changelog says [[source-stripe-api-charges-object#Detail locators|Charge]] `payment_method_details.card.mandate` and [[source-stripe-api-setup-intents-object#Ownership and payment method setup|SetupIntent]] `mandate` now return a mandate ID even after a failed registration with `inactive` status. The fields previously returned `null` after registration failure. A mandate created for a PaymentIntent can also start as `inactive` without passing through `pending` (changelog raw lines 9–16).

Before a subsequent off-session charge, retrieve the mandate and verify `status=active`. An off-session payment using an inactive mandate fails. Stripe advises against relying solely on `mandate.updated`; the returned ID can help identify and surface the registration failure. Direct REST uses `Stripe-Version: 2026-09-30.endive`. The release gives no webhook payload, timing or delivery guarantee, historical backfill rule, exact failure code, or payment approval result (changelog raw lines 18–37).

See the separate [[#September 2026 Endive India card mandate details|inactive reason field]] and [[source-stripe-payment-intents#September 2026 Endive India pending mandate duplicate references|pending mandate duplicate-reference validation]] for their own scopes.

## Example and method guides

The non-live example shows an active, multi-use SEPA Direct Debit mandate with online acceptance. It illustrates one payment method and acceptance mode (raw lines 9–34).

- [[stripe-sepa-debit#Mandates]] and [[source-stripe-sepa-debit#Activation and mandate]] — SEPA acceptance and revocation.
- [[source-stripe-bank-debits]] — bank debit methods and consent.
- [[source-stripe-payment-intents]] — future payment setup and permission.

### February 2026 Clover Bacs mandate display name and service user number

The February 25, 2026 Clover changelog adds `display_name` and `service_user_number` under `Mandate.payment_method_details.bacs_debit`. They identify the display name and service user number of the account on the Bacs Direct Debit mandate. Stripe describes uses for connected-account branding, customer support and reconciliation. The REST table lists these fields on the Mandate object, and the upgrade instructions specify `Stripe-Version: 2026-02-25.clover` (changelog raw lines 9–25 and 71–78).

The release describes returned details and leaves their nullability, historical coverage and actual statement descriptor rules unspecified. See [[source-stripe-bacs-direct-debit#Mandate and notification boundaries|Bacs mandate and notice rules]] and [[stripe-bacs-direct-debit#Mandates (DDI)|Bacs mandate routing]].

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-india-specific-mandate-card-payments-2026-11-07|September 2026 Endive India card mandate details]]
- [[raw/stripe-changelog-endive-2026-09-30-surface-india-card-mandate-even-when-inactive-2026-11-07|September 30, 2026 Endive inactive India card mandate readback changelog]]
- [[raw/stripe-changelog-clover-2026-02-25-display-name-and-service-user-number-2026-11-07|February 25, 2026 Clover Bacs Mandate display name and service user number changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-mandates-listing-support-2026-11-07|August 27, 2025 preview Mandates List and latest active mandate changelog]]
- [[raw/stripe-api-mandates-object-2026-11-07|Mandate object, captured 2026-11-07]]
