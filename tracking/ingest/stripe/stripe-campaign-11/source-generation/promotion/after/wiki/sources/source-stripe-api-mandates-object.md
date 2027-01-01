---
title: "Stripe — Mandate object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/mandates/object"
raw_files:
  - "stripe-api-mandates-object-2026-11-07.md"
tags: [stripe, mandates, payments, api, bank-debits]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes the `mandate` object for payment permission. It records customer acceptance, an expandable PaymentMethod, payment-method-specific details and a nullable `on_behalf_of` account for which the mandate is intended. See raw lines 36–63 for type-specific and nested field links.

## Payment permission and status

- `multi_use` grants permission for multiple payments. `single_use` grants permission for one payment.
- `active` permits initiating a payment. `pending` means the mandate is newly created and has yet to become active or inactive. `inactive` prevents future initiation and can reflect a rejected, revoked or already used mandate.

The capture describes authorization to initiate payment. Settlement and method-specific acceptance or revocation have separate rules (raw lines 65–84).

## Example and method guides

The non-live example shows an active, multi-use SEPA Direct Debit mandate with online acceptance. It illustrates one payment method and acceptance mode (raw lines 9–34).

- [[stripe-sepa-debit#Mandates]] and [[source-stripe-sepa-debit#Activation and mandate]] — SEPA acceptance and revocation.
- [[source-stripe-bank-debits]] — bank debit methods and consent.
- [[source-stripe-payment-intents]] — future payment setup and permission.

## Raw Sources

- [[raw/stripe-api-mandates-object-2026-11-07|Mandate object, captured 2026-11-07]]
