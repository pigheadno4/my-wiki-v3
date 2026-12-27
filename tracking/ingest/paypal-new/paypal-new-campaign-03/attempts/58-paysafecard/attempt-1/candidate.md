---
title: "PayPal developer portal · PaysafeCard"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/paysafecard"
raw_files:
  - "paypal-new/paysafecard-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

PaysafeCard is a prepaid PIN redirect for ecommerce sellers in Australia, Canada, Mexico and the United States. Lines 26–40 list 37 payer countries and ten currencies. Each payment requires payer approval. Vaulting and later collection are unavailable.

Sellers can use Orders v2 or the JavaScript SDK. The seller’s server creates a `CAPTURE` order. PayPal redirects the payer to PaysafeCard and captures on approval without separate authorization. Approval can occur after checkout closes. Fulfill only after `PAYMENT.CAPTURE.COMPLETED`, never on return alone. `PAYMENT.CAPTURE.DECLINED` signals failure (lines 49–66).

Settlement takes three days after the transaction. Full, partial and multiple refunds are supported within 45 days of capture (lines 32–33).

## Integration detail

The create order response provides a `payer-action` link with `PAYER_ACTION_REQUIRED` while payer approval is outstanding (line 59).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/paysafecard-2026-12-26|December 26, 2026 website snapshot]]
