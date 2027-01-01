---
title: "PayPal developer portal · Verkkopankki"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/verkkopankki"
raw_files:
  - "paypal-new/verkkopankki-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Verkkopankki is a bank redirect for EUR ecommerce payments by payers in Finland. Sellers in 33 listed countries can use Orders v2 or the JavaScript SDK with `CAPTURE` intent. Settlement is T+3. Vaulting and one-click checkout are unavailable (lines 22–39).

The seller’s server creates the order. PayPal captures automatically when the payer approves with their bank, even if the payer has closed checkout. Fulfill only after `PAYMENT.CAPTURE.COMPLETED` confirms capture. `PAYMENT.CAPTURE.DECLINED` signals failure. The payer’s return is only a hint (lines 47–65).

Full, partial and multiple refunds are supported within 14 days of capture through the capture’s `refund` link (line 69).

## Integration detail

Before bank approval, the create order response returns `PAYER_ACTION_REQUIRED` and a `payer-action` link (line 58).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/verkkopankki-2026-12-26|December 26, 2026 website snapshot]]
