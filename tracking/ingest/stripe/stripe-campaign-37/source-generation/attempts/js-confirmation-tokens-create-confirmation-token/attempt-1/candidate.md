---
title: "Stripe.js Create a ConfirmationToken with Elements"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/js/confirmation_tokens/create_confirmation_token"
raw_files:
  - "stripe-js-confirmation-tokens-create-confirmation-token-2026-11-07.md"
tags: [stripe, stripe-js, elements, confirmation-tokens, payment-intents]
---

## Method and input

`stripe.createConfirmationToken(options: object)` converts payment information collected by [[stripe-elements|Elements]] into a [[source-stripe-js-confirmation-tokens|ConfirmationToken]] for [[stripe|Stripe]]. Pass `options.elements` from the instance used to create the Payment Element or Express Checkout Element. The method pulls payment method, billing and shipping address data from that instance. Token creation is a distinct call before confirmation on the [[source-stripe-finalize-payments-server|server]] or a [[source-stripe-two-step-confirmation|subsequent page]] (2026-11-07 raw lines 5–17).

## Parameter precedence

- `params.payment_method_data` merges caller-supplied payment-method fields with Elements data. The method explicitly documents that caller-provided `allow_redisplay` overrides the Elements-derived value. See the linked PaymentMethod API for the broader parameter list (2026-11-07 raw lines 18–25).
- A shipping-mode Address Element supplies shipping address data. Explicit `params.shipping` fields merge with that data and override overlapping fields. Elements in `mode: 'setup'` cannot use `params.shipping` (2026-11-07 raw lines 26–29).
- `params.return_url` can be a site URL or application URI scheme after authentication or cancellation. The parameter applies only to cards and other redirect-based methods (2026-11-07 raw lines 30–33).

## Metadata visibility

`params.metadata` adds key-value fields to the ConfirmationToken. The token stores them, the frontend response omits them, and the linked [retrieve operation](https://docs.stripe.com/api/confirmation_tokens/retrieve.md) provides them on the server (2026-11-07 raw lines 34–37). See [[stripe-payment-intents#ConfirmationToken Metadata|ConfirmationToken metadata]] for the package declaration and [[source-stripe-two-step-confirmation#August 2026 Dahlia Confirmation Token metadata|the dated Dahlia metadata note]] for version scope. The method capture ends with an example title (2026-11-07 raw lines 39–43).

## Raw Sources

- [[raw/stripe-js-confirmation-tokens-create-confirmation-token-2026-11-07|Stripe.js Create a ConfirmationToken with Elements (2026-11-07)]]
