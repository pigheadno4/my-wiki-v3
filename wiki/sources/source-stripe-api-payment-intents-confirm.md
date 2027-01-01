---
title: "Stripe — Confirm a PaymentIntent"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment_intents/confirm"
raw_files:
  - "stripe-api-payment-intents-confirm-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-04-22-amount-confirmation-parameter-to-paymentintent-2026-11-07.md"
  - "stripe-api-payment-intents-confirm-2026-11-07.md"
tags: [stripe, api-v1, payment-intents, confirmation, authentication]
---

## December 29, 2026 · Confirm a PaymentIntent

`POST /v1/payment_intents/{id}/confirm` attempts payment on an existing Stripe PaymentIntent using its current or supplied payment method. The December 29, 2026 reference lists `vipps` as an option in `excluded_payment_method_types` for this payment.

- With automatic confirmation, the client SDK can use the client secret and handle `next_action` without reconfirming. Manual confirmation requires a secret key for every attempt and explicit server reconfirmation when completed actions return the intent to `requires_confirmation`.
- Success yields `succeeded` or `requires_capture` with manual capture. Failure yields `requires_payment_method` or `canceled` if the confirmation limit is reached. Further confirmation calls after the variable limit cancel the intent.

On 2026-11-07, `vipps` appeared in `allowed_payment_method_types` but was absent from `excluded_payment_method_types` (lines 391–392, 432–601). On 2026-12-29, both lists included it (lines 391–392, 432–434, 594–595). The `shopeepay` description changed from Shopeepay to ShopeePay / SPayLater while the input stayed the same (both dates, lines 349–350). The cURL example added a trailing colon to the secret-key argument and changed its version from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 29–33). Confirmation transitions and the returned PaymentIntent remained unchanged (both dates, lines 7–17, 2026-11-07 line 664 and 2026-12-29 line 667).

Evidence — [[raw/stripe-api-payment-intents-confirm-2026-12-29|Confirm a PaymentIntent, December 29]] · 2026-12-29 lines 7–17, 29–33, 100–104, 349–350, 391–392, 421–422, 432–434, 594–595, 665–667

Related — [[stripe]] · [[stripe-payment-intents]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/payment_intents/{id}/confirm`. It attempts payment on an existing [[stripe-payment-intents|PaymentIntent]] with its current or supplied payment method. Required customer steps set `requires_action` and give `next_action`. Failure returns the intent to `requires_payment_method` or cancels it at a variable confirmation limit. Success yields `succeeded` or `requires_capture` with manual capture. The reference gives no fixed retry count (raw lines 5–17 and 98–101).

## Automatic and manual confirmation

- With automatic confirmation, the client SDK can attempt payment with the client secret. Once the client completes required actions, no additional confirmation is required.
- With manual confirmation, use a secret key for each attempt. After required actions complete, the intent returns to `requires_confirmation`. The server explicitly reconfirms it to initiate the next attempt.
- A publishable-key request requires the `client_secret`. Set `use_stripe_sdk=true` when confirming on the server and using a supported client SDK to handle next actions. `error_on_requires_action=true` fails an attempt that transitions to `requires_action` (raw lines 11–17, 421–430 and 659–660).

- [[source-stripe-api-tokens-create-cvc-update]] — Create a single-use CVC Update Token through the documented manual-confirmation route.

- [[source-stripe-js-payment-intents]] — November 2026 Stripe guide — Payment Intents.

## Request scope

`amount_to_confirm` defaults to `amount`. The parameter prose labels `capture_method=automatic_async` the default; manual capture is limited to supporting methods. Explicit request values take precedence over duplicate ConfirmationToken properties. `allowed_payment_method_types` defines the input allowlist, from which Stripe returns compatible response `payment_method_types` based on Intent parameters. `excluded_payment_method_types` is a separate input (raw lines 103–105 and 403–434).

A Customer-attached payment method must match the Intent Customer. For a supplied Customer, `setup_future_usage` supports attachment after confirmation and required actions. For non-wallet `card_present`, Stripe creates and attaches a `generated_card` instead. Once set, a publishable-key request can only change `setup_future_usage` from `on_session` to `off_session`. See the raw for off-session use, return URLs and Radar configuration (raw lines 612–660).

The `2026-10-28.endive` request fixture uses a card and return URL. The non-live response shows `succeeded` and `capture_method=automatic`. Those fixture values do not change the documented default or establish account eligibility (raw lines 19–96 and 409–419).

- [[source-stripe-wechat-pay-accept-payment#March 2025 Basil WeChat Pay client timing]] — 2025-03-31.basil reference. WeChat Pay client optionality before confirmation and separate confirmation prose.

- [[raw/stripe-changelog-clover-2025-09-30-exclude-payment-methods-checkout-sessions-2026-11-07]] — 2025-09-30.clover reference. Excluded payment method types on Checkout Session Create and object and PaymentIntent Update and Confirm.

- [[source-stripe-radar-sessions#July 2026 Dahlia Radar referrer input]] — 2026-07-29.dahlia reference. Dated Radar referrer input and request boundary.

### April 2026 preview PaymentIntent confirmation amount

The April 22, 2026 preview adds `amount_to_confirm` to PaymentIntent Confirm for secret-key callers. An explicit value selects the amount to confirm and can differ from the original amount. When omitted, it defaults to the PaymentIntent’s `amount`. The note gives adding a surcharge at confirmation as an example. See the separate [[source-stripe-surcharge#Amount, lifecycle, and capture|surcharge workflow]].

The direct REST upgrade uses `Stripe-Version: 2026-04-22.preview`. The changelog leaves permitted adjustments, validation, stored amount changes, and payment outcomes unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Related

- [[source-stripe-migrate-basic-card-integration]] — Dated migration and customer-action handling.
- [[source-stripe-secure-remote-commerce]] — Legacy Click to Pay payload comparison. This capture lists `amount_to_confirm` and omits top-level `amount` and `currency` from its parameter list. Acceptance of the legacy inputs remains unresolved.
- [[source-stripe-radar-multiprocessor]] — Separate Radar evaluation and processor-stage scope.

## Raw Sources

- [[raw/stripe-api-payment-intents-confirm-2026-12-29|December 29, 2026 · Confirm a PaymentIntent]]

- [[raw/stripe-changelog-dahlia-2026-04-22-amount-confirmation-parameter-to-paymentintent-2026-11-07|April 2026 preview PaymentIntent confirmation amount changelog]]
- [[raw/stripe-api-payment-intents-confirm-2026-11-07|Confirm a PaymentIntent API, captured 2026-11-07]]
