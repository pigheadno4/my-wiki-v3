---
title: "PayPal developer portal · Accept LinkAja payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/linkaja"
raw_files:
  - "paypal-new/linkaja-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

LinkAja is a push wallet for Indonesian buyers and ecommerce sellers in the countries listed on line 26. Buyers authorize each payment. Sellers cannot pull funds. Presentment and processing use IDR, with USD settlement at T+5. Lines 28–37 cover `CAPTURE` intent, required buyer information and limits. Disputes and vaulting are unsupported. Sellers cannot initiate refunds. PayPal refunds buyers only when an approved order is not captured in time.

The merchant server creates an Orders v2 order. Checkout redirects the buyer through `payer-action` to approve in LinkAja. PayPal captures automatically. Fulfill only after the server receives `PAYMENT.CAPTURE.COMPLETED`. The buyer's return does not confirm payment (lines 43–50).

## Integration detail

The LinkAja JavaScript SDK option checks eligibility, renders the button and starts the payment flow. The guide specifies no SDK version (lines 60–62).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/linkaja-2026-12-26|December 26, 2026 website snapshot]]
