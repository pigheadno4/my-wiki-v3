---
title: "PayPal developer portal · Accept Thailand Banks payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/thailand-banks"
raw_files:
  - "paypal-new/thailand-banks-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Thailand Banks is a bank redirect for ecommerce buyers in Thailand and sellers in the countries listed on line 28. Presentment, processing and settlement use THB, with T+3 settlement. Each push payment requires a new `CAPTURE` order, the buyer’s country code and full name. Refunds and vaulting are unsupported. Ask your account manager about unconfirmed dispute support (lines 30–40).

With Orders v2, your server creates the order and redirects the buyer to their bank. The JavaScript SDK checks eligibility, renders the button and starts payment (lines 64–70). PayPal captures on buyer approval. Use `PAYMENT.CAPTURE.COMPLETED` for fulfillment. The webhook is authoritative even if the buyer closes checkout and approves later (lines 48–58).

## Integration detail

The create order response returns `PAYER_ACTION_REQUIRED` and a `payer-action` link before approval. `PAYMENT.CAPTURE.DECLINED` or `CHECKOUT.ORDER.DECLINED` signals failure (lines 48–50).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/thailand-banks-2026-12-26|December 26, 2026 website snapshot]]
