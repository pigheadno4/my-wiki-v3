---
title: "PayPal developer portal · Webhooks"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payment-links-buttons/webhooks"
raw_files:
  - "paypal-new/payment-links-buttons/webhooks-2026-12-26.md"
tags: [paypal, payment-links]
---

## Overview

Sellers and partners can subscribe through the PayPal Developer Dashboard or Webhooks Management API to track successful v1 resource creation, updates and deletion, plus completed or held buyer payments (lines 19–35). The webhook guide describes both links and buttons, although the separate [[source-paypal-portal-api-payment-links-buttons|December v1 API guide]] limits creation to payment links and returns no button code.

PayPal excludes resources created in the PayPal dashboard or before the webhook release. Refunds, reversals and disputes require separate standard webhook subscriptions (lines 37–41).

Use `payment_resource_id` to identify the link or button and `transaction_id` to look up the payment (line 208). A held payment has `PENDING` status and a `hold_reason` (line 275). When the hold is released, PayPal sends no subsequent `CHECKOUT.PAYMENT-RESOURCE.PAYMENT-COMPLETED` event for that transaction. Poll Show captured payment details using `transaction_id` as the capture ID to confirm completion (line 370).

## Integration detail

A payment-on-hold event omits `paypal_fee` and `net_amount` because the transaction has not completed. The guide lists possible `hold_reason` values on lines 337–366 (line 275).

## Related

- Company [[paypal]]
- Topic [[paypal-payment-links]]

## Raw Sources

- [[raw/paypal-new/payment-links-buttons/webhooks-2026-12-26|December 26, 2026 website snapshot]]
