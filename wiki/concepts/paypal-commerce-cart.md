---
title: "PayPal Commerce Cart API"
type: concept
category: technology
tags: [paypal, agentic-commerce, checkout]
---

## PayPal Commerce Cart API

An AI agent calls PayPal on the server to manage a cart on a seller’s storefront. Access requires an approved scope. The December guide distinguishes this flow from seller-side Store Sync and buyer-initiated Orders checkout. See [[source-paypal-portal-api-rest-integration-commerce-cart-api]] and [[agentic-commerce]].

## Reading cart status

Check the returned status after each call. A cart can move directly from `CREATED` to `COMPLETED`. For `INCOMPLETE`, resolve missing information or validation errors. For `PAYER_ACTION_REQUIRED`, show the customer the `payer-action` link. An `APPROVED` cart is ready for completion. The guide identifies `COMPLETED` as the terminal state with payment processed and the order finalized. See [[source-paypal-portal-api-rest-integration-commerce-cart-api]].

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-api-rest-integration-commerce-cart-api]] - 2026-12-26 · PayPal Commerce Cart REST API guide for agent-initiated server-to-server checkout, covering five cart states and conditional customer approval, with access limited to approved scopes and supported regions
- [[source-paypal-portal-api-rest-integration-commerce-cart-api-integrate]] - 2026-12-26 · PayPal Commerce Cart REST v1 integration for enabled partners in supported regions with seller-specific multi-item support, explicit wallet or guest card funding for `CREATED` carts and optional payment method omission for `APPROVED` wallet carts
- [[source-paypal-portal-api-rest-integration-commerce-cart-api-quick-start]] - 2026-12-26 · Commerce Cart API REST v1 sandbox quick start for partners with API access and a connected seller storefront in supported regions, including when to verify `APPROVED` before `/complete` and how to confirm payment
- [[source-paypal-portal-api-rest-integration-commerce-cart-api-reference]] - 2026-12-26 · PayPal Commerce Cart API v1 reference for supported regions covering wallet and vaulted-card guest checkout, payment source requirements by cart status, full item replacement and separate vault outcomes. Select shipping through `/update` and use the specific pickup types in place of deprecated `PICKUP`
