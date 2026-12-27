---
title: "PayPal developer portal · Accept Fiuu Cash payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/fiuu-cash"
raw_files:
  - "paypal-new/fiuu-cash-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Fiuu Cash lets Malaysian buyers pay for ecommerce purchases in cash at participating 7-Eleven outlets. Each push payment requires a new code. Sellers must be in Australia, Canada, Mexico or the United States. Presentment and processing use `MYR`, with settlement in `USD` at T+4. `CAPTURE` intent, buyer country code and full name are required. Refunds, disputes and vaulting are unsupported (lines 25–41).

With Orders v2, the seller’s server creates the order and redirects the buyer for approval (lines 65–67). `PAYER_ACTION_REQUIRED` means approval is pending. PayPal captures automatically on approval. Use the authoritative `PAYMENT.CAPTURE.COMPLETED` webhook for fulfillment, since buyers can approve after leaving checkout. `PAYMENT.CAPTURE.DECLINED` or `CHECKOUT.ORDER.DECLINED` signals failure (lines 49–59).

## Integration detail

The JavaScript SDK option checks eligibility, renders the Fiuu Cash button and starts the payment flow. The guide specifies no SDK version (lines 69–71).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/fiuu-cash-2026-12-26|December 26, 2026 website snapshot]]
