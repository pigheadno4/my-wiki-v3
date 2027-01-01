---
title: "PayPal developer portal · Alternative payment method error codes"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payment-methods/error-codes"
raw_files:
  - "paypal-new/payment-methods/error-codes-2026-12-26.md"
  - "paypal-new/payment-methods/error-codes-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

PayPal returns an `errorcode` in the cancel URL when an alternative payment method checkout fails. The query parameters are case-insensitive (lines 15–17).

- Lines 25–26 distinguish two idempotency errors. For `processing_error`, the request ID and payload match an order that is no longer `PENDING`.
- Line 35 advises retrying the request for `order_completion_in_progress`. The order was created with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, the customer approved payment and PayPal is still capturing the order.
- For `not_enabled_for_payment_source`, allow two business days for setup after completing the authorization steps for the API caller or payee. If the error persists, contact your account manager or check the request status (line 37).

## Changes since July 15, 2026

December lines 6–8 and 11–15 explicitly identify alternative payment method checkout failures, while July lines 5–9 used a generic error-code heading and identified the merchant as the cancel URL recipient. December line 35 retains July line 29’s advice to retry when the customer has approved payment and PayPal is still capturing an order created with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/payment-methods/error-codes-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payment-methods/error-codes-2026-07-15|July 15, 2026 comparison snapshot]]
