---
title: "November 2026 Create CVC Update Token API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tokens/create_cvc_update"
raw_files:
  - "stripe-api-tokens-create-cvc-update-2026-11-07.md"
tags: [stripe, tokens, cvc, payment-intents, api]
---

## Re-collect CVC

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tokens` with required `cvc_update` to create a single-use token for CVC re-collection. The reference describes use when confirming a card payment or using a saved card on a PaymentIntent with `confirmation_method=manual`. Stripe recommends its JavaScript library for most cases and its payment integration without CVC tokenization for `confirmation_method=automatic` (raw lines 5–9 and 35–42).

The `2026-10-28.endive` example returns a non-live, unused token with `type=cvc_update`. The separate [Token object reference](https://docs.stripe.com/api/tokens/object) lists `account`, `bank_account`, `card`, and `pii` in its type description. The CVC Update fixture shows a separate type outside that list. It demonstrates neither CVC validation nor payment confirmation (CVC Update raw lines 11–33; Token object raw lines 69–73).

## Related Pages

- [[stripe-api-tokens#Token types and operations]] — token-type-specific workflows.
- [[stripe-saved-payment-methods#CVC Re-Collection]] — saved-method re-collection context.
- [[source-stripe-api-payment-intents-confirm#Automatic and manual confirmation]] — separate payment confirmation methods.
- [[source-stripe-legacy-apis#November 2026 Tokens API overview]] — tokenization overview.

## Raw Sources

- [[raw/stripe-api-tokens-create-cvc-update-2026-11-07|Create CVC Update Token API, captured 2026-11-07]]
