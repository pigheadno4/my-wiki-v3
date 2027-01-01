---
title: "Stripe — Shared Payment Issued Tokens"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-shared-payment-tokens]
canonical_url: "https://docs.stripe.com/api/shared-payment/issued-token"
raw_files:
  - "stripe-api-shared-payment-issued-token-2026-12-29.md"
  - "stripe-api-shared-payment-issued-token-2026-11-07.md"
---

## December 29, 2026 · Shared Payment Issued Tokens

Sharing a `SharedPaymentIssuedToken` lets another Stripe account (the seller) process a payment on Stripe with the issuer’s `PaymentMethod` or forward a usable credential for off-Stripe processing. The issuer creates the limited-use reference on its server.

The issuer API lists Create, Retrieve and Revoke. For payments involving referral fees, consult the separate December 29, 2026 private preview guide, Collect referral fees with shared payment tokens.

November 7, 2026, line 21 said the token could be created with a secret key and described the forwarded credential as created against the original `PaymentMethod`. December 29, 2026, line 21 describes server-side token creation and shortens the credential description. Both captures retain limited use, both seller processing routes and the same three endpoints (lines 9–19 in each). The edit establishes no change to authentication, credential generation or endpoint behavior.

Evidence — [[raw/stripe-api-shared-payment-issued-token-2026-12-29|Shared Payment Issued Tokens, December 29]] · December 29, 2026, Endpoints, lines 9–19 and the closing description at line 21.

## Related

[[stripe]] · [[stripe-shared-payment-tokens]]

## Raw Sources

- [[raw/stripe-api-shared-payment-issued-token-2026-12-29|December 29, 2026 · Shared Payment Issued Tokens]]

- [[raw/stripe-api-shared-payment-issued-token-2026-11-07|Previous November 7 capture for comparison]]

