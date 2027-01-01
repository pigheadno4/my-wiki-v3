---
title: "Stripe — Confirmation Tokens"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/api/confirmation_tokens"
raw_files:
  - "stripe-api-confirmation-tokens-2026-12-29.md"
  - "stripe-api-confirmation-tokens-2026-11-07.md"
---

## December 29, 2026 · Confirmation Tokens

An unused `ConfirmationToken` expires 12 hours after creation. It carries data collected by Stripe.js to your server for confirmation of a `PaymentIntent` or `SetupIntent`.

Successful confirmation writes the values present on the `ConfirmationToken` onto the Intent. The REST overview lists `GET /v1/confirmation_tokens/:id` for retrieval and `POST /v1/test_helpers/confirmation_tokens` for test token creation.

The November 7, 2026 overview described the server handoff and successful confirmation without specifying an unused token lifetime (lines 17–22). The December 29, 2026 overview retains that behavior and adds a 12-hour expiration period from creation for unused tokens (lines 17–24). The edit does not establish when Stripe began enforcing this limit.

Evidence — [[raw/stripe-api-confirmation-tokens-2026-12-29|Confirmation Tokens, December 29]] · December 29, 2026 raw lines 7–15 for endpoints, 17–19 for confirmation and expiration, and 21–24 for related guides.

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-api-confirmation-tokens-2026-12-29|December 29, 2026 · Confirmation Tokens]]

- [[raw/stripe-api-confirmation-tokens-2026-11-07|Previous November 7 capture for comparison]]

