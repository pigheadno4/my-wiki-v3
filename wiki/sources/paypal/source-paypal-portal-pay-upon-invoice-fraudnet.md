---
title: "PayPal developer portal · Integrate FraudNet for Pay Upon Invoice"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/pay-upon-invoice/fraudnet"
raw_files:
  - "paypal-new/pay-upon-invoice/fraudnet-2026-12-26.md"
  - "paypal-new/ratepay/fraudnet-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

For Pay Upon Invoice, merchants embed FraudNet at checkout to send browser data to PayPal Risk Services for fraud assessment. Both JavaScript and `noscript` require a random, unique transaction or session ID (`f`) and a per-page ID (`s`), each limited to 32 characters. Send the same `f` in the `PAYPAL-CLIENT-METADATA-ID` header on the Orders v2 Create order request (lines 15–23, 40, 128–132).

- Set JavaScript `sandbox` to `true` in sandbox. For live payments, omit it or use `false` (line 63).
- Lines 44–48 associate `fncls` with the loader, but lines 71–80 require it on the JSON configuration script. Examples omit HTML spacing (lines 80, 96, 120).
- For CSP allowlists and the warning against static nonces, see lines 138–159.

## Related July 15, 2026 guide

The July `/ratepay/fraudnet` guide (lines 5, 122–124) and December `/pay-upon-invoice/fraudnet` guide (lines 11, 128–130) have different URLs. Both direct merchants to send `f` in the `PAYPAL-CLIENT-METADATA-ID` header when creating an order.

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/pay-upon-invoice/fraudnet-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/ratepay/fraudnet-2026-07-15|July 15, 2026 related guide, different URL]]
