---
title: "Stripe — Confirm a Payment Intent"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/js/deprecated/confirm_payment_intent"
raw_files:
  - "stripe-js-deprecated-confirm-payment-intent-2026-12-29.md"
  - "stripe-js-deprecated-confirm-payment-intent-2026-11-07.md"
---

## December 29, 2026 · Confirm a Payment Intent

Starting in Stripe.js `dahlia`, calling the deprecated `stripe.confirmPaymentIntent` throws an error. For client-side card confirmation where the integration handles next actions itself, Stripe directs developers to pass `{handleActions: false}` as the third argument to `stripe.confirmCardPayment`.

The historical `stripe.confirmPaymentIntent(clientSecret, data)` variant used the PaymentIntent’s client secret without collecting payment information from an Element. The integration either had a payment method attached to the Intent or wanted to attach an existing card, token or `PaymentMethod` (lines 7–16 and 23–27). The legacy reference directs integrations handling next actions themselves to supply `return_url`. If the subsequent action is `redirect_to_url`, Stripe uses that URL for the return path (lines 28–30).

On November 7, 2026, Stripe marked `confirmPaymentIntent` deprecated but said it had no plans to remove support (lines 9–11). On December 29, 2026, the reference replaces that assurance with an explicit warning that calls throw starting in Stripe.js `dahlia` (lines 9–11). Both captures recommend the third-argument `{handleActions: false}` opt-out on `confirmCardPayment` for integrations handling next actions themselves (line 10). The edit clarifies the version boundary without establishing a December rollout. The off-session payment link now points to the advanced saving guide, with the same reuse instructions (both dates, lines 45–56).

Evidence — [[raw/stripe-js-deprecated-confirm-payment-intent-2026-12-29|Confirm a Payment Intent, December 29]] · Confirm a Payment Intent, lines 7–17 for the Stripe.js version warning, migration and historical variant, 19–21 for waiting and error handling, 23–44 for confirmation inputs and redirect handling, and 45–56 for future reuse.

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-js-deprecated-confirm-payment-intent-2026-12-29|December 29, 2026 · Confirm a Payment Intent]]

- [[raw/stripe-js-deprecated-confirm-payment-intent-2026-11-07|Previous November 7 capture for comparison]]

