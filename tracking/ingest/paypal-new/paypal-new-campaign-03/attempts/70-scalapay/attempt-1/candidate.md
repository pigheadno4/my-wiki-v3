---
title: "PayPal developer portal · Accept Scalapay payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/scalapay"
raw_files:
  - "paypal-new/scalapay-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Scalapay lets buyers pay in 3 or 4 equal monthly installments, starting at purchase. Buyers authorize each payment. Merchants cannot pull funds or vault Scalapay. Lines 25–34 list nine European buyer countries, a broader seller list including the UK and US, required buyer details, EUR-only presentment, processing and settlement, T+3 settlement and `CAPTURE` intent. Full, partial and multiple refunds are available within 90 days of capture for Pay in 3 and 120 days for Pay in 4.

The merchant server creates an Orders v2 order. Checkout redirects the buyer via `payer-action` to Scalapay for approval. PayPal captures automatically. Fulfill only after receiving `PAYMENT.CAPTURE.COMPLETED`. The buyer’s return does not confirm payment (lines 38–45).

## Integration detail

The JavaScript SDK checks eligibility, renders the Scalapay button and starts the payment flow. The guide specifies no SDK version (lines 55–57).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/scalapay-2026-12-26|December 26, 2026 website snapshot]]
