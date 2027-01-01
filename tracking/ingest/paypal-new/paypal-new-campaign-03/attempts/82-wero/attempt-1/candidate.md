---
title: "PayPal developer portal · Accept Wero payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/wero"
raw_files:
  - "paypal-new/wero-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Wero is a push wallet for EU ecommerce sellers and buyers in Belgium, France, Germany, Luxembourg and the Netherlands. Buyers authorize each bank-funded payment in Wero. The guide lists EUR only, `CAPTURE` intent, required buyer country code and full name, no vaulting, and full, partial or multiple refunds within 12 months (lines 15–35).

With Orders v2, the merchant server creates an order and checkout redirects the buyer using `payer-action`. PayPal captures automatically after approval. Fulfill only after receiving `PAYMENT.CAPTURE.COMPLETED`. The buyer’s return does not confirm success (lines 39–46).

The guide describes near-real-time settlement but lists T+3 without reconciling the two (lines 15 and 29).

## Integration detail

The JavaScript SDK option checks eligibility, renders the Wero button and starts the payment flow. The guide specifies no SDK version (lines 56–58).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/wero-2026-12-26|December 26, 2026 website snapshot]]
