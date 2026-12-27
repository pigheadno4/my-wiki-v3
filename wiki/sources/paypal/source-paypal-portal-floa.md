---
title: "PayPal developer portal · Floa"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/floa"
raw_files:
  - "paypal-new/floa-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Floa lets payers split purchases into 3, 4, 10 or 12 installments. Sellers receive payment through PayPal. EUR ecommerce payments require `CAPTURE` intent. Payers must be in Belgium, France, Germany, Italy, the Netherlands, Portugal or Spain. Lines 23–38 list the 33 eligible seller countries and specify settlement three days after the transaction, no refunds and no vaulting. Each payment requires payer approval.

The seller’s server creates the order with PayPal. PayPal captures on approval with Floa, even if the payer has closed checkout. Fulfill on `PAYMENT.CAPTURE.COMPLETED`. `PAYMENT.CAPTURE.DECLINED` signals failure. The payer’s return does not confirm payment. Lines 48–57 map capture states to webhooks.

## Integration detail

The Floa Orders v2 API route covers server-side order creation, redirection and payment confirmation. The JavaScript SDK route covers rendering the Floa button and payment field at checkout (lines 59–67).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/floa-2026-12-26|December 26, 2026 website snapshot]]
