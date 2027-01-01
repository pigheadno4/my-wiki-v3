---
title: "PayPal developer portal · How the Commerce Cart API supports AI-powered shopping carts"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/rest/integration/commerce-cart-api"
raw_files:
  - "paypal-new/api/rest/integration/commerce-cart-api-2026-12-26.md"
tags: [paypal, commerce-cart]
---

## Overview

The December 26, 2026 guide describes how an AI agent calls PayPal’s Commerce Cart REST API server to server to manage a cart on a seller’s storefront for a customer. Store Sync instead sends cart data from your system to PayPal. Access requires an approved scope. Contact your PayPal account representative to request access and confirm regional availability (lines 15–25, 97).

The agent must check `status` after every response and handle all five states (lines 41–63). Resolve missing information or validation issues for `INCOMPLETE`. For `PAYER_ACTION_REQUIRED`, present the `payer-action` link to the customer for authentication and payment approval. Some flows require customer approval. With all required information supplied, the agent calls Complete a cart payment from `CREATED` or `APPROVED` using the customer’s PayPal wallet or a card through guest checkout. Only `COMPLETED` confirms payment processing and order finalization. The cart cannot be modified after completion. This overview rules out further operations, while the [[source-paypal-portal-api-rest-integration-commerce-cart-api-quick-start|quick start]] describes using `GET` to check status at any time.

## Integration detail

The agent can request a saved payment method alongside a purchase. The overview describes vault creation on request (lines 34 and 47). The [[source-paypal-portal-api-rest-integration-commerce-cart-api-integrate|integration guide]] explains that a successful purchase can still leave vaulting in `FAILED`. Check `payment_method.paypal.vault.status` for `VAULTED` before relying on the token.

## Related

- Company [[paypal]]
- Topic [[paypal-commerce-cart]]

## Raw Sources

- [[raw/paypal-new/api/rest/integration/commerce-cart-api-2026-12-26|December 26, 2026 website snapshot]]
