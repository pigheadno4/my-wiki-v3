---
title: "PayPal developer portal · Accept GrabPay payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/grabpay"
raw_files:
  - "paypal-new/grabpay-2026-12-26.md"
  - "paypal-new/grabpay-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

This beta Orders v2 guide covers GrabPay wallet redirects for Singapore buyers, with a maximum of SGD 5,000 and refunds within 365 days (lines 7–23). The December [[source-paypal-portal-payment-methods|payment method comparison]] lists Singapore for both buyers and sellers.

- Collect the buyer’s full name. Create the order with `payment_source.grabpay`, country code `SG`, `CAPTURE` intent and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Both redirect URLs are required for this integration. Handle errors and cancellations at `cancel_url` (lines 61–65, 85–97, 118–130).
- Use `payer-action` for wallet approval. The generic flow says the merchant initiates completion, but GrabPay instructions specify automatic PayPal capture without a merchant capture call (lines 43, 57, 173).
- Subscribe to `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DENIED`. Setup directs an order lookup after each webhook, while step 4 calls it optional. Polling is rate-limited (lines 49–55, 191–199, 367–369).

## Changes since July 15, 2026

December adds a BETA badge and explicitly names Orders v2 where July referred to the Orders REST API (July lines 5–10, 36 and December lines 5–14, 47). Both versions retain generic merchant-initiated completion wording alongside GrabPay-specific automatic capture instructions, with December explicitly naming PayPal as the capturing party (July lines 32, 46, 162 and December lines 43, 57, 173).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/grabpay-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/grabpay-2026-07-15|July 15, 2026 comparison snapshot]]
