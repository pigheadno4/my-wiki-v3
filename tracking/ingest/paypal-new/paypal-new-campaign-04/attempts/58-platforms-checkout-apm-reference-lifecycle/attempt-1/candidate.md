---
title: "PayPal developer portal · Payment Lifecycle"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/apm/reference/lifecycle"
raw_files:
  - "paypal-new/platforms/checkout/apm/reference/lifecycle-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

For Platforms alternative payment methods (APMs), track the Order and its individual Capture separately. Order `COMPLETED` starts the Capture lifecycle. Check the Capture status in the Order API response or a `PAYMENT.CAPTURE.*` webhook before fulfilling (lines 15–22, 73–80).

- At `PAYER_ACTION_REQUIRED`, the JavaScript SDK redirects the payer. Orders API-only integrations must redirect using the `payer-action` link. The guide specifies no SDK version (lines 45–52).
- At `PENDING_APPROVAL`, the payer has finished their action. Wait for `CHECKOUT.ORDER.APPROVED` before confirming approval to the payer. This can take several hours (lines 54–64).
- PayPal recommends setting `processing_instruction` to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` at order creation so PayPal attempts capture automatically on approval. Manual integrations call the Order Capture API. PayPal reverses approved orders left uncaptured for three hours (lines 66–84).
- For a `PENDING` capture, listen for `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DENIED`. Fulfill only on Capture `COMPLETED`. For `DECLINED`, update your records and notify the payer. PayPal automatically reverses funds if money already left the payer’s funding source (lines 97–123).

## Integration detail

Only `CHECKOUT.PAYMENT-APPROVAL.REVERSED` reports Order `REVERSED`. GET requests return HTTP 404. Clean up the order and notify the payer of cancellation and reversal. Reversal timing depends on the payment method (December lines 86–91).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/apm/reference/lifecycle-2026-12-26|December 26, 2026 website snapshot]]
