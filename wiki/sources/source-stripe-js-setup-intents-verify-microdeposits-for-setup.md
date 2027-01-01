---
title: "Stripe — Stripe.js — Verify with micro-deposits for setup"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/verify_microdeposits_for_setup"
raw_files:
  - "stripe-js-setup-intents-verify-microdeposits-for-setup-2026-12-29.md"
  - "stripe-js-setup-intents-verify-microdeposits-for-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## December 29, 2026 · Verify with micro-deposits for setup

Use `stripe.verifyMicrodepositsForSetup` to verify a customer's bank account when saving details for future Canadian pre-authorized debit or ACH Direct Debit payments. Call it only when the SetupIntent is in `requires_action` and `next_action.type` is `verify_with_microdeposits`.

- Pass the SetupIntent client secret. The optional `data` object lists `amounts` as two positive integers matching the deposits in cents and `descriptor_code` as a six-character code starting with `SM`. The reference does not specify whether exactly one field is required.
- Verification can fail immediately with a direct error response or asynchronously through `setup_intent.setup_failed`.

On November 7, 2026 (L14–L15), the failure note named `payment_intent.payment_failed` and linked to the Canadian debit payment acceptance guide. On December 29, 2026 (L14–L15), it names `setup_intent.setup_failed` and links to the setup guide, resolving which webhook the reference identifies for asynchronous setup failure. The direct error path, call conditions and verification inputs are unchanged (both captures, L7–L11, L14, L17–L25).

Evidence — [[raw/stripe-js-setup-intents-verify-microdeposits-for-setup-2026-12-29|Verify with micro-deposits for setup, December 29]] · L7–L11 for the Stripe.js signature and call conditions, L14–L15 for failure handling, L17–L25 for the client secret and verification data.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-js-setup-intents-verify-microdeposits-for-setup-2026-12-29|December 29, 2026 · Verify with micro-deposits for setup]]

- [[raw/stripe-js-setup-intents-verify-microdeposits-for-setup-2026-11-07|js/setup_intents/verify_microdeposits_for_setup · 2026-11-07]]
