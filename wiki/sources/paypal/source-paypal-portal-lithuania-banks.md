---
title: "PayPal developer portal · Accept Lithuania Banks payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/lithuania-banks"
raw_files:
  - "paypal-new/lithuania-banks-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Lithuania Banks lets ecommerce merchants in the seller countries listed on line 26 accept EUR push transfers from buyers in Lithuania. Buyers authorize each payment through their bank. Merchants need the buyer’s country code and full name. The guide specifies `CAPTURE` intent, EUR presentment, processing and settlement, and T+3 settlement. Refunds, disputes and vaulting are unsupported (lines 25–36).

With Orders v2, the merchant’s server creates the order and checkout redirects the buyer using PayPal’s `payer-action` link. After bank approval, PayPal captures automatically. The merchant’s server waits for `PAYMENT.CAPTURE.COMPLETED` before fulfillment. The buyer’s return does not confirm payment (lines 40–47).

## Integration detail

The JavaScript SDK option covers checking eligibility, rendering the Lithuania Banks button and starting payment. The guide specifies no SDK version (lines 59–61).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/lithuania-banks-2026-12-26|December 26, 2026 website snapshot]]
