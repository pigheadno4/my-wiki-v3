---
title: "PayPal developer portal · BLIK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/blik"
raw_files:
  - "paypal-new/blik-2026-12-26.md"
  - "paypal-new/blik-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

BLIK is a mobile push payment for ecommerce payers in Poland. Sellers must be onboarded in advance in one of 33 listed countries. Payments require PLN and `CAPTURE`. BLIK cannot be vaulted. This guide allows full, partial and multiple refunds within 13 months of capture (lines 21–38). The [[source-paypal-portal-payment-methods|December 26 comparison table]] lists 180 days for BLIK (line 97). The two December guides disagree.

The seller’s server creates an Orders v2 order. Checkout redirects the payer to BLIK, where they approve using a six-digit banking app code. PayPal captures on approval, which can occur after checkout closes. Fulfillment must rely on `PAYMENT.CAPTURE.COMPLETED`. `PAYMENT.CAPTURE.DECLINED` signals failure. The payer’s return is only a hint (lines 15–17, 42–57). Lines 61–62 distinguish server integration from JavaScript SDK checkout rendering without specifying an SDK version.

## Changes since July 15, 2026

July described global merchant eligibility excluding Russia, Japan and Brazil and a 180-day refund window (July lines 13, 28). December lists 33 seller countries, requires advance onboarding and allows full, partial and multiple refunds within 13 months of capture (December lines 26–32, 38).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/blik-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/blik-2026-07-15|July 15, 2026 earlier version]]
