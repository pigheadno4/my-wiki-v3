---
title: "Stripe — Stripe.js — Verify with micro-deposits for setup"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/verify_microdeposits_for_setup"
raw_files:
  - "stripe-js-setup-intents-verify-microdeposits-for-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## Overview

The November 7, 2026 Stripe.js reference documents `stripe.verifyMicrodepositsForSetup` for verifying a customer's bank account when saving details for future Canadian pre-authorized debit or ACH Direct Debit payments. Call it only when the SetupIntent is in `requires_action` and `next_action.type` is `verify_with_microdeposits`.

## Key takeaways and detail locators

- **Call conditions and signature (L7–L11).** Pass the SetupIntent client secret to `stripe.verifyMicrodepositsForSetup(clientSecret: string, data?: object)`. The signature marks `data` as optional.
- **Verification data (L17–L25).** `amounts` is an array of two positive integers matching the micro-deposit values in cents. `descriptor_code` is a six-character code beginning with `SM` that appears in the microdeposit. The reference does not specify whether exactly one field is required.
- **Failure handling (L14–L15).** Verification can fail synchronously with a direct error response. The reference also names `payment_intent.payment_failed` for asynchronous failure, but its applicability to SetupIntent verification remains unresolved.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-verify-microdeposits-for-setup-2026-11-07|js/setup_intents/verify_microdeposits_for_setup · 2026-11-07]]
