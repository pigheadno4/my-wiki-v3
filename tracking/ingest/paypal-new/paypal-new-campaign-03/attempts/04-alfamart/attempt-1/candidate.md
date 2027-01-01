---
title: "PayPal developer portal · Accept Alfamart payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/alfamart"
raw_files:
  - "paypal-new/alfamart-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Alfamart is a push voucher for Indonesian buyers shopping with ecommerce sellers in Australia, Canada, Mexico or the United States. Buyers authorize each payment. Presentment and processing use IDR, with USD settlement at T+3. The guide lists `CAPTURE` intent and no refunds, disputes or vaulting (lines 15–36).

The seller’s server creates an Orders v2 order. Checkout follows PayPal’s `payer-action` link to send the buyer to Alfamart for a code. The buyer pays cash at an Alfamart store, then PayPal captures automatically. The seller’s server waits for the `PAYMENT.CAPTURE.COMPLETED` webhook before fulfillment. The buyer’s return does not confirm payment (lines 40–47).

## Integration detail

The JavaScript SDK integration checks eligibility, renders the Alfamart button and starts the payment flow. The guide specifies no SDK version (lines 57–59).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/alfamart-2026-12-26|December 26, 2026 website snapshot]]
