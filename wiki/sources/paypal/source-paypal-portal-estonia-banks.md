---
title: "PayPal developer portal · Accept Estonia Banks payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/estonia-banks"
raw_files:
  - "paypal-new/estonia-banks-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Estonia Banks lets ecommerce sellers in the countries listed on line 26 accept EUR push bank transfers from buyers in Estonia. Buyers authorize each payment through a bank redirect. Sellers cannot pull funds. The payment intent is `CAPTURE`, and the buyer’s country code and full name are required. Settlement is in EUR at T+3. Refunds, disputes and vaulting are unsupported (lines 25–37).

The merchant server creates an Orders v2 order. After buyer approval, PayPal captures automatically. Fulfill only after the server receives `PAYMENT.CAPTURE.COMPLETED`. The buyer’s return does not confirm payment (lines 41–48).

## Integration detail

The JavaScript SDK integration checks eligibility, renders the Estonia Banks button and starts the payment flow. The guide specifies no SDK version (lines 58–60).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/estonia-banks-2026-12-26|December 26, 2026 website snapshot]]
