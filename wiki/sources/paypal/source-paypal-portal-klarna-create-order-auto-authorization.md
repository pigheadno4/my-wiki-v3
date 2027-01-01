---
title: "PayPal · Klarna · Create an order for automatic authorization"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-auto-authorization"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-auto-authorization-2027-01-01.md"
tags: [paypal, apm, klarna, orders-api, authorization]
---

## Overview

In this limited-release Klarna flow, approval triggers authorization. The order can reach `COMPLETED` while the merchant still needs to capture funds using the authorization ID (lines 16–31, 467–493).

## Key takeaways

- Send `POST /v2/checkout/orders` with `intent=AUTHORIZE`, a purchase amount and currency, and explicit `processing_instruction=ORDER_COMPLETE_ON_PAYMENT_APPROVAL` (lines 23, 260, 467–470).
- Use `POST /v2/payments/authorizations/{authorization_id}/capture` after authorization. The ID comes from the order details (lines 30, 270).

## Details

| When Klarna details are sent | Initial result | Buyer handoff |
|---|---|---|
| With the order | `PAYER_ACTION_REQUIRED` | Follow `payer-action` (lines 23–31) |
| After creation | `CREATED` | The guide describes an `approve` link and `POST /v2/checkout/orders/{order_id}/confirm-payment-source` to supply the Klarna object (lines 260–271) |

The multi-step guide also mentions supplying details at authorization without explaining how that option works when authorization is automatic. Verify this branch before relying on it.

The table marks buyer country, given name, surname, billing address, experience context and locale as required within Klarna details. The example uses `authorization_expiry` where the table names `authorization_context.expiration_time`. It puts redirects under Klarna’s `experience_context` while the table lists `application_context`. Confirm field paths before copying the sample (lines 35–147, 471–482).

> [!warning] Contradiction · Omitted processing instruction, January 1, 2027
> The [[source-paypal-portal-klarna-create-order|order guide]] assigns omission to manual authorization (lines 22–23). The automatic guide explicitly sets `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` in both procedures (lines 23 and 260), yet its parameter table also allows omission for automatic authorization (line 468). The [[source-paypal-portal-klarna-create-order-manual-authorization|manual guide]] permits omission for manual authorization (line 469). The default is unresolved. Use an explicit value for the intended flow.

> [!warning] Contradiction · Capture timing, January 1, 2027
> The [[source-paypal-portal-klarna-handle-errors|error guide]] describes reversal before “auto-capture” (line 21). The automatic authorization procedure and [[source-paypal-portal-klarna-capture-payment|capture guide]] still call for a separate capture by authorization ID. The error description alone cannot establish an automatic capture flow.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-create-order|Order configuration]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-auto-authorization-2027-01-01|Klarna · Create an order for automatic authorization · January 1, 2027]] — PayPal Developer, limited release
