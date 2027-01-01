---
title: "PayPal developer portal · Bizum"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/bizum"
raw_files:
  - "paypal-new/bizum-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Bizum supports EUR ecommerce push payments by payers in Spain to sellers in 29 listed countries. Sellers must complete onboarding before accepting payments. Progressive onboarding and vaulting are unsupported. The guide lists Orders v2 and the JavaScript SDK without specifying an SDK version (lines 25–37, 64–67).

The seller’s server creates a `CAPTURE` order. The payer approves each payment in their banking app, and PayPal captures automatically. Approval can occur after checkout closes. Rely on `PAYMENT.CAPTURE.COMPLETED` for success or `PAYMENT.CAPTURE.DECLINED` for failure, not the payer’s return (lines 47–56). Settlement is T+3 (line 30). Full, partial and multiple refunds are supported within 12 months of capture (line 60).

## Integration detail

The create order response returns `PAYER_ACTION_REQUIRED` and a `payer-action` link while the payer has yet to approve the Bizum payment (line 47).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/bizum-2026-12-26|December 26, 2026 website snapshot]]
