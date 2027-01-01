---
title: "PayPal developer portal · Paysera"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/paysera"
raw_files:
  - "paypal-new/paysera-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 Paysera guide covers EUR ecommerce payments with `CAPTURE` intent for payers in Estonia, Latvia and Lithuania and sellers in 33 countries listed on line 39. Integration options are Orders v2 and the JavaScript SDK. Settlement is T+3. Vaulting, refunds and disputes are unsupported. Handle returns outside Paysera (lines 25–35).

The seller’s server creates the order, and checkout redirects the payer to Paysera. PayPal captures on approval without a separate authorization step. Base fulfillment on `PAYMENT.CAPTURE.COMPLETED`. `PAYMENT.CAPTURE.DECLINED` signals failure. The payer may approve after closing checkout, so a browser return cannot confirm payment (lines 43–58).

## Integration detail

While Paysera approval is pending, the create order response includes `PAYER_ACTION_REQUIRED` and a `payer-action` link (line 51).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/paysera-2026-12-26|December 26, 2026 website snapshot]]
