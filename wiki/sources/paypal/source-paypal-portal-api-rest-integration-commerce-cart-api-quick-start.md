---
title: "PayPal developer portal · Build your first cart and payment with the Commerce Cart API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/rest/integration/commerce-cart-api/quick-start"
raw_files:
  - "paypal-new/api/rest/integration/commerce-cart-api/quick-start-2026-12-26.md"
tags: [paypal, commerce-cart]
---

## Overview

The December 26, 2026 Commerce Cart API quick start shows partners how to create a cart and complete a sandbox test payment using REST v1. Partners need Commerce Cart API access, OAuth 2.0 client credentials, a connected sandbox seller storefront and an HTTP client. Availability is limited to supported regions (lines 26–33, 270).

Exchange client credentials for a bearer token, create the cart with PayPal item IDs from the seller’s catalog and save the cart ID (lines 39–88, 124–126). For `PAYER_ACTION_REQUIRED`, redirect the customer to the `payer-action` URL and wait for authentication and approval. If customer approval is required, verify `APPROVED` before calling `POST /v1/commerce/carts/{CART-ID}/complete` (lines 128–144, 195).

Completion may take time. Verify `COMPLETED`, the seller’s order number in `payment_confirmation` and the thank-you and tracking links (lines 177–189). The guide says status can be retrieved by `GET` at any time (line 185), yet says no further operations are possible after `COMPLETED` (line 197).

## Integration detail

Use a unique `PayPal-Request-Id` for each new cart. The [[source-paypal-portal-api-rest-integration-commerce-cart-api-reference|API reference]] specifies that reusing this ID within 72 hours returns the existing cart with HTTP `200`. A new cart returns HTTP `201` (line 88).

## Related

- Company [[paypal]]
- Topic [[paypal-commerce-cart]]

## Raw Sources

- [[raw/paypal-new/api/rest/integration/commerce-cart-api/quick-start-2026-12-26|December 26, 2026 website snapshot]]
