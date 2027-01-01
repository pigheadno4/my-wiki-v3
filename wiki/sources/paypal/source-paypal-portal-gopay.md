---
title: "PayPal developer portal · GoPay"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/gopay"
raw_files:
  - "paypal-new/gopay-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

GoPay is a redirect wallet for Indonesian payers making IDR ecommerce purchases from sellers in the countries listed on line 26. Sellers need the payer’s country code and full name. The guide lists Orders v2 and the JavaScript SDK without specifying an SDK version. Settlement is in USD at T+3 (lines 25–33).

Each payment requires payer approval. PayPal captures automatically with `CAPTURE` intent. Vaulting, one-click checkout and subscriptions are unavailable. Although the guide calls approved payments final and excludes disputes and chargebacks, capture can fail. Rely on `PAYMENT.CAPTURE.COMPLETED` or `PAYMENT.CAPTURE.DECLINED`, not the payer’s return (lines 38–54, 62). Full, partial and multiple refunds are available within 30 days of capture (line 58).

## Integration detail

The Orders v2 create response returns `PAYER_ACTION_REQUIRED` and a `payer-action` link while GoPay approval is pending. The guide directs sellers to confirm payment from their server (lines 46 and 66).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/gopay-2026-12-26|December 26, 2026 website snapshot]]
