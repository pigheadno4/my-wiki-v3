---
title: "PayPal developer portal · Commerce Cart API reference"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/rest/integration/commerce-cart-api/reference"
raw_files:
  - "paypal-new/api/rest/integration/commerce-cart-api/reference-2026-12-26.md"
tags: [paypal, commerce-cart]
---

## Overview

The December 26, 2026 reference covers creating, retrieving, updating and completing PayPal Commerce Cart v1 carts for seller storefronts. Every request requires an OAuth 2.0 bearer token. Standard and first-party operations have distinct scopes (lines 17–31). Confirm regional availability with your PayPal account representative (line 1615).

- Send the complete item list when updating items. Omitted items are removed (lines 445–468). The shipping option object mentions selection during completion, but `/complete` explicitly excludes `selected_shipping_option`. Select shipping through `/update` (lines 483–484, 940 and 1331–1337).
- Resolve validation issues before checkout. For `PAYER_ACTION_REQUIRED`, redirect the customer to `payer-action` and wait for authentication and approval (lines 1153 and 1397–1401).
- To complete a `CREATED` cart, supply exactly one source, `paypal` or `paypal_guest`. Guest checkout requires a vaulted card token and applies only at completion. An `APPROVED` cart accepts `{}` to use the customer's established wallet. `COMPLETED` means payment processed and order finalized. Further modifications are prohibited (lines 897–940 and 1401).
- Partners can request wallet vaulting at creation or completion. Only `ON_COMPLETION` is supported. Vaulting can fail despite successful payment. The token `id` is available only when `VAULTED`. The billing agreement ID is limited to approved legacy partners (lines 1143 and 1300–1321).

Generic `PICKUP` is deprecated. Use `PICKUP_IN_STORE` or `PICKUP_FROM_PERSON` (lines 1427–1436).

## Integration detail

For payment completion, retrying with the same optional `PayPal-Request-Id` within 72 hours returns HTTP `200` with the original response without processing payment again. Use a new ID for each payment (line 921). The [[source-paypal-portal-api-rest-integration-commerce-cart-api-integrate|integration guide]] excludes `4xx` responses from replay. Correct the request and retry with a new key.

## Related

- Company [[paypal]]
- Topic [[paypal-commerce-cart]]

## Raw Sources

- [[raw/paypal-new/api/rest/integration/commerce-cart-api/reference-2026-12-26|December 26, 2026 website snapshot]]
