---
title: "Stripe — The Confirmation Token object"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/api/confirmation_tokens/object"
raw_files:
  - "stripe-api-confirmation-tokens-object-2026-12-29.md"
  - "stripe-api-confirmation-tokens-object-2026-11-07.md"
---

## December 29, 2026 · The Confirmation Token object

An unused `ConfirmationToken` expires 12 hours after creation. After expiry, an integration can no longer use it to confirm a `PaymentIntent` or `SetupIntent`.

- The nullable `payment_method_preview` contains details collected by the Payment Element to create a `PaymentMethod` at confirmation. The nullable `payment_intent` and `setup_intent` fields identify the Intent the token was used to confirm.
- With `setup_future_usage` set, the payment method attaches to the `PaymentIntent`’s Customer, if present, after confirmation and completion of any required user actions. Use `on_session` for customer-present reuse only and `off_session` when the customer might be absent.
- `livemode` is `true` only for live objects. Sandbox objects return `false`.

On November 7, 2026, `expires_at` described the loss of confirmation capability at expiry without specifying a lifetime. The example timestamps were 12 hours apart. On December 29, 2026, the same example remained and the field description explicitly stated that unused tokens expire 12 hours after creation (both captures, lines 13–14 and 89–90). November described `livemode` as `false` in test mode. December explicitly covers all non-live objects, including sandbox objects (both captures, lines 92–93). These edits clarify the documented deadline and environment flag without establishing a runtime rollout date.

Evidence — [[raw/stripe-api-confirmation-tokens-object-2026-12-29|The Confirmation Token object, December 29]] · December 29, 2026, `Attributes`, lines 86–93 for creation, expiry and live mode, 101–111 for the PaymentIntent reference and payment method preview, and 113–125 for future use and the SetupIntent reference.

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-api-confirmation-tokens-object-2026-12-29|December 29, 2026 · The Confirmation Token object]]

- [[raw/stripe-api-confirmation-tokens-object-2026-11-07|Previous November 7 capture for comparison]]

