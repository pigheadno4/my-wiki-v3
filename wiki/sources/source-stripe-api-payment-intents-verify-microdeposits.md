---
title: "Stripe — Verify microdeposits on a PaymentIntent"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_intents/verify_microdeposits"
raw_files:
  - "stripe-api-payment-intents-verify-microdeposits-2026-11-07.md"
tags: [stripe, api-v1, payment-intents, bank-debits, verification]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/payment_intents/{id}/verify_microdeposits` for a [[stripe-payment-intents|PaymentIntent]]. The call requires the intent ID and returns a PaymentIntent. A publishable-key call also requires its `client_secret` (raw lines 5–7, 18–24 and 84–100).

The reference lists two optional verification inputs. `amounts` contains two positive integers in cents matching the deposits. `descriptor_code` is six characters starting with `SM`. The capture does not define combined-input handling, a required starting state or error-specific results (raw lines 89–100).

The `2026-10-28.endive` request fixture sends the two amounts with a secret-key placeholder. The setup shows only an intent creation call. The response is a non-live ACSS Debit example with a different payment amount and `status=succeeded`. It does not establish a complete verification flow or an expected outcome for every bank debit (raw lines 9–82).

## Related

- [[source-stripe-payment-intents#Lifecycle and cancellation]] — PaymentIntent action and outcome states.
- [[source-stripe-ach-accept-payment]] and [[source-stripe-acss-accept-payment]] — Separate method-specific verification flows, timeouts and attempt limits.
- [[source-stripe-ach-set-up-payment]] and [[source-stripe-acss-set-up-payment]] — Separate future-use setup routes.

- [[source-stripe-api-setup-intents-verify-microdeposits]] — Separate SetupIntent microdeposit verification for future payment setup.

- [[source-stripe-api-changelog#October 2025 preview Core Vault US Bank Account microdeposits]] — 2025-10-29.preview reference. Dated Core Vault VerifyMicrodeposits and distinct verification scope.

## Raw Sources

- [[raw/stripe-api-payment-intents-verify-microdeposits-2026-11-07|Verify PaymentIntent microdeposits API, captured 2026-11-07]]
