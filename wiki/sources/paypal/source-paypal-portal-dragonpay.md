---
title: "PayPal developer portal · Accept Dragonpay payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/dragonpay"
raw_files:
  - "paypal-new/dragonpay-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 guide describes Dragonpay bank redirects for ecommerce buyers in the Philippines paying by bank transfer or cash. Eligible seller countries exclude the Philippines. Payments use PHP for presentment and processing, with USD settlement at T+3. Lines 29–42 list seller countries, required buyer details and `CAPTURE` intent. Refunds, disputes and vaulting are unsupported.

With Orders v2, the merchant server creates a new order for each payment and redirects the buyer to Dragonpay. The JavaScript SDK (version unspecified) checks eligibility, renders the button and starts payment. PayPal captures on buyer approval. Fulfill on `PAYMENT.CAPTURE.COMPLETED`, without relying on buyer return. Lines 52–60 distinguish pending approval, completed capture and decline webhooks.

## Integration detail

December line 52 specifies that the create order response returns `PAYER_ACTION_REQUIRED` and a `payer-action` link while buyer approval is outstanding.

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/dragonpay-2026-12-26|December 26, 2026 website snapshot]]
