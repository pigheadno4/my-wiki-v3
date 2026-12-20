---
title: "Stripe.js Confirmation Tokens"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/js/confirmation_tokens"
raw_files:
  - "stripe-js-confirmation-tokens-2026-11-07.md"
tags: [stripe, stripe-js, elements, confirmation-tokens, payment-intents, setup-intents]
---

## Browser-to-server handoff

This [[stripe|Stripe]] chapter describes ConfirmationTokens as the browser-to-server handoff for collecting with Stripe.js and confirming a [[stripe-payment-intents|PaymentIntent]] or [[stripe-setup-intents|SetupIntent]] on the server. The browser method is `stripe.createConfirmationToken`. It receives the Elements instance used to create the Payment Element or Express Checkout Element and collects the payment method, billing and shipping data available on that instance (2026-11-07 raw lines 5–19). See the separately archived [[source-stripe-js-confirmation-tokens-create-confirmation-token|Create a ConfirmationToken with Elements method]] for method-level lookup and the [[source-stripe-js#PaymentRequest and supporting browser APIs|Stripe.js browser reference]] for adjacent browser APIs.

Use the [[source-stripe-finalize-payments-server|server-finalization guide]] for the server-side confirmation workflow and the [[source-stripe-two-step-confirmation|two-step guide]] when confirmation follows on a later page. The chapter's own example contains a title without a returned payload (2026-11-07 raw lines 15 and 43–47).

## Data precedence and metadata

Additional `payment_method_data` merges with collected Elements data. An explicit `allow_redisplay` overrides the Elements-derived value. Explicit `shipping` fields override overlapping data obtained from a shipping-mode Address Element. The `shipping` parameter is unavailable with Elements `mode: 'setup'` (2026-11-07 raw lines 20–33). `return_url` is used for cards and other redirect-based methods and can be an application URI scheme (2026-11-07 raw lines 34–37).

Metadata is stored on the ConfirmationToken, omitted from the frontend response, and available from the linked [server retrieve request](https://docs.stripe.com/api/confirmation_tokens/retrieve.md) (2026-11-07 raw lines 38–41). See [[stripe-payment-intents#ConfirmationToken Metadata|ConfirmationToken metadata]] for the declaration context and [[stripe-setup-intents#Lifecycle and confirmation|SetupIntent lifecycle and confirmation]] for the related setup route.

## Raw Sources

- [[raw/stripe-js-confirmation-tokens-2026-11-07|Stripe.js Confirmation Tokens chapter (2026-11-07)]]
