---
title: "PayPal developer portal · Integrate OxxoPay using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/oxxopay/orders-api"
raw_files:
  - "paypal-new/oxxopay/orders-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The OxxoPay Orders v2 guide covers server-controlled checkout for payers in Mexico. Contact your account manager first and onboard sellers before payment. Collect the payer’s full name and email. Use one purchase unit for MXN 1.00–10,000.00 (lines 15–30).

Create an auto-capture order with `payment_source.oxxo`, `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` (lines 40 and 192). Explain payment before redirecting to the returned `payer-action` voucher link. Payers do not return and can pay cash at OXXO up to five days later (lines 32 and 120–126).

Fulfill once on verified `PAYMENT.CAPTURE.COMPLETED`. A declined capture requires a new order. Poll only for missed or delayed webhooks. A `COMPLETED` order can have a `PENDING` capture (lines 130–138 and 170–178).

## Integration detail

Generate a unique `PayPal-Request-Id` per order. Retrying with the same ID returns `200 OK` and the original order instead of creating a duplicate (lines 76 and 89).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/oxxopay/orders-api-2026-12-26|December 26, 2026 website snapshot]]
