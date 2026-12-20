---
title: "Stripe — Shared Payment Granted Token object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/shared-payment/granted-token/object"
raw_files:
  - "stripe-api-shared-payment-granted-token-object-2026-11-07.md"
tags: [stripe, api-v1, shared-payment-tokens, agentic-commerce]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference describes `shared_payment.granted_token`, the seller-side [[stripe-shared-payment-tokens|Shared Payment Token]] object. Its nullable attributes include issuing agent details, shared PaymentMethod details, risk details, shared metadata, usage already recorded and usage limits (raw lines 68–77 and 100–116). The non-live example shows a card, zero in `usage_details.amount_captured`, and USD currency, expiry and maximum amount in `usage_limits` (raw lines 9–66).

- [[raw/stripe-changelog-dahlia-2026-04-22-shared-payment-granted-token-2026-11-07]] — 2026-04-22.preview reference. Dated preview Shared Payment Granted Token API.

## Deactivation

`deactivated_at` is nullable. The reference describes it as the time when the token expires and can no longer confirm a PaymentIntent. The separate nullable `deactivated_reason` can be `consumed` when the allowed amount limit is reached, `expired` on expiry, `resolved` by a seller, or `revoked` by the issuer (raw lines 82–98). These values describe the returned object. The reference specifies no event trigger or payment outcome for an individual reason.

## Related Pages

- [[source-stripe-shared-payment-tokens#Seller perspective — May 2026 guide]] — Earlier seller integration and its separately scoped webhook description.
- [[source-stripe-api-shared-payment-issued-token-object]] — Separate issuer-side API object.

## Raw Sources

- [[raw/stripe-api-shared-payment-granted-token-object-2026-11-07|Shared Payment Granted Token object API, captured 2026-11-07]]
