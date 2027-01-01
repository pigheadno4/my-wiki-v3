---
title: "PayPal developer portal · Integrate Indonesia Banks using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/indonesia-banks/orders-v2-api"
raw_files:
  - "paypal-new/indonesia-banks/orders-v2-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 Indonesia Banks Orders v2 guide covers merchant-controlled checkout without the JavaScript SDK. Request enablement approval. Partners must onboard sellers before payment. For payers in Indonesia, collect full name, email and phone. Create an IDR order server-side with `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for automatic capture (lines 21–37, 203). Redirect via `payer-action` for a code payable through internet banking or an ATM. A return does not prove payment (lines 130–136).

The guide warns merchants to await a verified `PAYMENT.CAPTURE.COMPLETED` webhook and fulfill only once (lines 29, 140–148). It also permits rate-limited fallback polling for missed or delayed events, requiring capture status `COMPLETED` before fulfillment (lines 180–190).

## Integration detail

For `PAYMENT.CAPTURE.DECLINED`, withhold fulfillment and ask the payer to start a new order. For `CHECKOUT.ORDER.DECLINED`, inspect `most_recent_errors` (lines 146–148).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/indonesia-banks/orders-v2-api-2026-12-26|December 26, 2026 website snapshot]]
