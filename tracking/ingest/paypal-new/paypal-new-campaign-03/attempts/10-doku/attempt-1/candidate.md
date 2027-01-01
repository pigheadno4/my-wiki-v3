---
title: "PayPal developer portal · Accept DOKU payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/doku"
raw_files:
  - "paypal-new/doku-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

DOKU is a push wallet for ecommerce buyers in Indonesia. Buyers authorize each payment with their DOKU login. Sellers can’t pull funds. Lines 25–36 list eligible seller countries and required buyer details. DOKU uses `CAPTURE` intent, with presentment and processing in IDR and settlement in USD at T+3. Refunds, disputes and vaulting are unsupported.

The seller’s server creates a PayPal order using Orders v2. The buyer authenticates and approves in DOKU, then PayPal captures automatically. The server must wait for `PAYMENT.CAPTURE.COMPLETED` before fulfillment. The buyer’s return does not confirm payment (lines 40–47).

## Integration detail

The JavaScript SDK option checks eligibility, renders the DOKU button and starts the payment flow. The guide specifies no SDK version (lines 57–59).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/doku-2026-12-26|December 26, 2026 website snapshot]]
