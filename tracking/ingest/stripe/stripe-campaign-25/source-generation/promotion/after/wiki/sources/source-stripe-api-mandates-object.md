---
title: "Stripe — Mandate object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/mandates/object"
raw_files:
  - "stripe-changelog-basil-2025-08-27-mandates-listing-support-2026-11-07.md"
  - "stripe-api-mandates-object-2026-11-07.md"
tags: [stripe, mandates, payments, api, bank-debits]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes the `mandate` object for payment permission. It records customer acceptance, an expandable PaymentMethod, payment-method-specific details and a nullable `on_behalf_of` account for which the mandate is intended. See raw lines 36–63 for type-specific and nested field links.

## Payment permission and status

- `multi_use` grants permission for multiple payments. `single_use` grants permission for one payment.
- `active` permits initiating a payment. `pending` means the mandate is newly created and has yet to become active or inactive. `inactive` prevents future initiation and can reflect a rejected, revoked or already used mandate.

The capture describes authorization to initiate payment. Settlement and method-specific acceptance or revocation have separate rules (raw lines 65–84).

### August 2025 preview Mandates List and latest active mandate

The August 27, 2025 preview changelog adds the Mandates List operation for all mandates attached to a payment method. It separately adds `latest_active_mandate` to the [[source-stripe-api-payment-methods-object#Overview|PaymentMethod object]] for the single latest active mandate. The direct REST upgrade header is `Stripe-Version: 2025-08-27.preview`. The note gives no list filter or pagination schema, definition of ordering or ties, property type or nullability, or stable availability. (Changelog raw lines 9–28 and 102–109.)

The SDK tables record language-specific list and property names, including the PHP `all` method. (Changelog raw lines 30–98.)

## Example and method guides

The non-live example shows an active, multi-use SEPA Direct Debit mandate with online acceptance. It illustrates one payment method and acceptance mode (raw lines 9–34).

- [[stripe-sepa-debit#Mandates]] and [[source-stripe-sepa-debit#Activation and mandate]] — SEPA acceptance and revocation.
- [[source-stripe-bank-debits]] — bank debit methods and consent.
- [[source-stripe-payment-intents]] — future payment setup and permission.

## Raw Sources

- [[raw/stripe-changelog-basil-2025-08-27-mandates-listing-support-2026-11-07|August 27, 2025 preview Mandates List and latest active mandate changelog]]
- [[raw/stripe-api-mandates-object-2026-11-07|Mandate object, captured 2026-11-07]]
