---
title: "Stripe — Confirm a Payment Intent with an Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/js/deprecated/confirm_payment_intent_element"
raw_files:
  - "stripe-js-deprecated-confirm-payment-intent-element-2026-12-29.md"
  - "stripe-js-deprecated-confirm-payment-intent-element-2026-11-07.md"
---

## December 29, 2026 · Confirm a Payment Intent with an Element

Starting in Stripe.js `dahlia`, calling the deprecated `stripe.confirmPaymentIntent` with a positional Element throws an error. For client-side card confirmation where the integration handles next actions itself, Stripe directs developers to pass `{handleActions: false}` as the third argument to `confirmCardPayment`.

The historical form submission flow took the PaymentIntent’s client secret, an Element and optional request data. The Element supplied payment information for creating a payment method. Integrations handling next actions themselves were instructed to supply `data.return_url` for the return path if the next action was `redirect_to_url` (lines 7–13 and 19–29). The retained `handleCardPayment` suggestion on line 13 belongs to the historical instructions.

On November 7, 2026, Stripe marked `confirmPaymentIntent` deprecated but said it had no plans ever to remove support (line 9). On December 29, 2026, Stripe replaced that assurance with an explicit warning that calls throw starting in Stripe.js `dahlia` (line 9). Both captures direct integrations handling next actions themselves to pass `{handleActions: false}` as the third argument to `confirmCardPayment` (lines 9–13). The off-session payments link also changed destination without changing the reuse instructions (both dates, lines 38–49). The edit identifies the affected SDK version without establishing a December rollout date.

Evidence — [[raw/stripe-js-deprecated-confirm-payment-intent-element-2026-12-29|Confirm a Payment Intent with an Element, December 29]] · Lines 7–13 cover the Element signature, `dahlia` error and migration. Lines 15–17 cover waiting and error recovery, 19–37 cover inputs and redirect handling, and 38–49 cover future payment method use.

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-js-deprecated-confirm-payment-intent-element-2026-12-29|December 29, 2026 · Confirm a Payment Intent with an Element]]

- [[raw/stripe-js-deprecated-confirm-payment-intent-element-2026-11-07|Previous November 7 capture for comparison]]

