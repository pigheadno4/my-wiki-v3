---
title: "Stripe — Confirm a Setup Intent"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-setup-intents]
canonical_url: "https://docs.stripe.com/js/deprecated/confirm_setup_intent"
raw_files:
  - "stripe-js-deprecated-confirm-setup-intent-2026-12-29.md"
  - "stripe-js-deprecated-confirm-setup-intent-2026-11-07.md"
---

## December 29, 2026 · Confirm a Setup Intent

Starting in Stripe.js `dahlia`, calling the deprecated `stripe.confirmSetupIntent` throws an error. For client-side card setup where the integration handles next actions itself, Stripe directs developers to pass `{handleActions: false}` as the third argument to `confirmCardSetup`.

The historical `stripe.confirmSetupIntent(clientSecret, data)` variation used the SetupIntent’s client secret without collecting payment information from an `Element`. The integration either had a payment method attached to the SetupIntent or wanted to attach an existing card, token or `PaymentMethod` (lines 7 and 13–16, 23–24). For manual next actions, the reference directs the integration to supply `return_url` for the return path if the action is `redirect_to_url`. It says only one of `payment_method_data` and `payment_method` is required (lines 26–40). The `handleCardSetup` alternative on line 17 belongs to the historical instructions.

On November 7, 2026, Stripe marked `confirmSetupIntent` deprecated but said it had no plans to remove support (lines 9–11). On December 29, 2026, Stripe replaced that assurance with an explicit warning that the call throws starting in Stripe.js `dahlia` (lines 9–11). Both captures give the same `confirmCardSetup` third-argument opt-out for integrations handling next actions themselves and retain the same non-Element usage conditions (lines 10 and 13–16 on both dates). The edit identifies the affected SDK version without establishing a December rollout date.

Evidence — [[raw/stripe-js-deprecated-confirm-setup-intent-2026-12-29|Confirm a Setup Intent, December 29]] · Confirm a Setup Intent, lines 7–17 for the signature, version warning, migration and legacy scope, lines 19–21 for form recovery and lines 23–40 for the client secret, redirects and payment method inputs.

## Related

[[stripe]] · [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-deprecated-confirm-setup-intent-2026-12-29|December 29, 2026 · Confirm a Setup Intent]]

- [[raw/stripe-js-deprecated-confirm-setup-intent-2026-11-07|Previous November 7 capture for comparison]]

