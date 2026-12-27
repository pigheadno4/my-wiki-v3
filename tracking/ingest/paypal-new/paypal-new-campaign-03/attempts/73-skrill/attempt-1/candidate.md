---
title: "PayPal developer portal · Accept Skrill payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/skrill"
raw_files:
  - "paypal-new/skrill-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Skrill is a push wallet for ecommerce buyers worldwide and sellers in the countries listed on line 26. Buyers authorize each payment. Sellers cannot pull funds or vault the wallet. Presentment, processing and settlement support EUR, GBP and USD. Settlement is T+3. Payments use `CAPTURE` and require the buyer’s country code and full name. Full, partial and multiple refunds are supported within 180 days (lines 15–35).

With Orders v2, the seller’s server creates the order and checkout redirects the buyer through `payer-action` to authenticate with Skrill. PayPal captures automatically after buyer approval. Fulfill only after the server receives `PAYMENT.CAPTURE.COMPLETED`. The buyer’s return does not confirm payment (lines 39–46).

## Integration detail

The JavaScript SDK option checks eligibility, renders the Skrill button and starts the payment flow. The guide specifies no SDK version (lines 56–58).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/skrill-2026-12-26|December 26, 2026 website snapshot]]
