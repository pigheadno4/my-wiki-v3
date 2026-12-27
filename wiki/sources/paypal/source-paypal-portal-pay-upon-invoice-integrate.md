---
title: "PayPal developer portal · Integrate Pay Upon Invoice"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/pay-upon-invoice/integrate"
raw_files:
  - "paypal-new/pay-upon-invoice/integrate-2026-12-26.md"
  - "paypal-new/ratepay/integrate-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

PayPal’s JavaScript SDK v5 and Orders v2 guide covers Pay Upon Invoice with Ratepay. Merchants must request approval, accept currency conversion, collect birth dates, integrate FraudNet and display the prescribed legal text and error messages (lines 20–29, 40–65, 903–910).

- On the server, create orders with `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Only `PHYSICAL_GOODS` qualify. Misclassification risks reversal. Ratepay email instructions specify only `de-DE` despite `en-DE` in both examples (lines 150, 167–179, 853).
- `PENDING_APPROVAL` completes checkout. Await potentially delayed capture results. `PAYMENT.CAPTURE.COMPLETED` confirms success. `PAYMENT.CAPTURE.DENIED` and `CHECKOUT.PAYMENT-APPROVAL.REVERSED` indicate failure (lines 195, 235–240).
- After capture, retrieve each order’s bank details and transfer reference and invoice the buyer for payment to Ratepay (lines 606, 771).

## Related July 15, 2026 guide

The July guide at `/ratepay/integrate` (July lines 1–5) and December guide at `/pay-upon-invoice/integrate` (December lines 1–14) have different URLs. December explicitly labels the guide JavaScript SDK v5 (lines 9–11), while both guides specify `de-DE` despite showing `en-DE` in their request examples (July lines 141, 169, 844 and December lines 150, 178, 853).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/pay-upon-invoice/integrate-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/ratepay/integrate-2026-07-15|July 15, 2026 related guide, different URL]]
