---
title: "PayPal developer portal · Integrate BLIK using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/blik/orders-api"
raw_files:
  - "paypal-new/blik/orders-api-2026-12-26.md"
  - "paypal-new/api/orders-v2/blik-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

The BLIK Orders v2 guide covers server-side checkout for payers in Poland using PLN. Onboard sellers before accepting payments. Progressive onboarding is unsupported. Sandbox setup requires credentials and an access token (lines 21–25).

Create a `CAPTURE` order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, the account holder’s full name and `PL`. Redirect the payer using the returned `payer-action` link (lines 29–33, 80–81, 87, 116).

PayPal captures on approval, which can occur after checkout closes. The payer’s return proves nothing about capture. Verify webhook signatures on the server and match the order ID. Fulfill once on `PAYMENT.CAPTURE.COMPLETED` and never on `PAYMENT.CAPTURE.DECLINED`. Reserve rate-limited order polling for missed or delayed webhooks (lines 118–129, 161–169).

## Related July 15, 2026 guide

The guides use different URLs. July names `PAYMENT.CAPTURE.DENIED` for failed captures (lines 139–145) and places return and cancel URLs under `application_context` (lines 66–70), while December names `PAYMENT.CAPTURE.DECLINED` (lines 122–129) and illustrates those URLs under `payment_source.blik.experience_context` (lines 45–52).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/blik/orders-api-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/orders-v2/blik-2026-07-15|July 15, 2026 related guide, different URL]]
