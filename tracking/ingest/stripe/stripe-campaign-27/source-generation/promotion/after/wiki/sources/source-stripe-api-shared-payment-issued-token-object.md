---
title: "Stripe — Shared Payment Issued Token object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/shared-payment/issued-token/object"
raw_files:
  - "stripe-api-shared-payment-issued-token-object-2026-11-07.md"
tags: [stripe, api-v1, shared-payment-tokens, agentic-commerce]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference describes `shared_payment.issued_token`, the issuer-side [[stripe-shared-payment-tokens|Shared Payment Token]]. It carries an existing PaymentMethod ID and separate seller, risk, metadata and usage fields. `setup_future_usage=on_session` records intent to save the method for later reuse while the customer is present (raw lines 39–48 and 74–90).

- [[source-stripe-shared-payment-tokens#April 2026 preview Shared Payment Issued Token]] — 2026-04-22.preview reference. Dated Shared Payment Issued Token operations and actor scopes.

## Usability and deactivation

The nullable `status` can be `active`, `requires_action` or `deactivated`. An active token is usable. In `requires_action`, `next_action` describes the customer action needed before the token can be used. `use_stripe_sdk` covers handling next actions with Stripe.js, iOS or Android SDKs (raw lines 71–75 and 92–111).

`deactivated_at` records when deactivation occurred. The separate reason can be `consumed` at the allowed amount limit, `expired`, `resolved` by the seller or `revoked` by the issuer (raw lines 50–66). These describe the Issued Token object. See the separately dated [[source-stripe-shared-payment-tokens#Agent perspective — May 2026 guide|May agent guide]] for events and integration flow.

## Example and seller fields

The test-mode fixture shows an active token with zero captured amount and USD usage limits. The example uses `network_business_profile` within `seller_details` and shows `external_id=null`, while the field prose names `network_id` and `external_id`. This capture does not establish equivalence between `network_business_profile` and `network_id`, or show a completed payment (raw lines 9–37 and 80–81). The [seller details query](https://docs.stripe.com/api/shared-payment/issued-token/object.md?query=seller_details) points to the nested schema.

## Related Pages

- [[source-stripe-shared-payment-tokens#November 2026 Shared Payment Issued Token Create API]] — Issuer-side Create API.
- [[source-stripe-api-shared-payment-granted-token-object]] — Separate seller-side Granted Token object.

## Raw Sources

- [[raw/stripe-api-shared-payment-issued-token-object-2026-11-07|Shared Payment Issued Token object API, captured 2026-11-07]]
