---
title: "Stripe — Verify microdeposits on a SetupIntent"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/setup_intents/verify_microdeposits"
raw_files:
  - "stripe-api-setup-intents-verify-microdeposits-2026-11-07.md"
tags: [stripe, api-v1, setup-intents, bank-debits, verification]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference documents `POST /v1/setup_intents/{id}/verify_microdeposits`. Use the [[stripe-setup-intents|SetupIntent]] ID. The endpoint returns a SetupIntent, and a publishable-key call requires that intent's `client_secret` (raw lines 5–7, 18–24 and 67–83).

The reference lists two optional verification inputs. `amounts` contains two positive integers in cents matching the deposits. `descriptor_code` is six characters starting with `SM`. The endpoint description leaves the starting status, combined-input handling and error behavior unspecified (raw lines 67–83).

The `2026-10-28.endive` secret-key example sends the amounts 32 and 45. Its only stated prerequisite is a SetupIntent creation call enabling automatic payment methods. The test-mode ACSS Debit response illustrates `succeeded`, `next_action=null` and an associated mandate. Verification time and attempt limits belong to the separately scoped payment-method guides (raw lines 9–65).

## Related Pages

- [[source-stripe-payment-intents#Saving a payment method]] — Separate SetupIntent workflow and lifecycle.
- [[source-stripe-acss-set-up-payment]] — Dated method-specific ACSS Debit setup guidance.
- [[source-stripe-api-payment-intents-verify-microdeposits]] — Separate PaymentIntent verification operation.

- [[source-stripe-api-changelog#October 2025 preview Core Vault US Bank Account microdeposits]] — 2025-10-29.preview reference. Dated Core Vault VerifyMicrodeposits and distinct verification scope.

## Raw Sources

- [[raw/stripe-api-setup-intents-verify-microdeposits-2026-11-07|Verify SetupIntent microdeposits API, captured 2026-11-07]]
