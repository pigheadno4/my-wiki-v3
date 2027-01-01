---
title: "PayPal · Zip · Handle Zip declines and capture failures"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/zip/accept-zip-payments/handle-errors"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/zip/accept-zip-payments/handle-errors-2027-01-01.md"
tags: [paypal, apm, zip, errors, webhooks]
---

## Overview

This limited-release guide distinguishes a Zip order decline from a capture failure. It also explains what happens when a buyer runs out of time to approve the payment (lines 16–25).

## Key takeaways

- `PAYMENT.CAPTURE.DENIED` indicates a capture failure after approval. `CHECKOUT.ORDER.DECLINED` indicates a decline during order processing (lines 19–20).
- Read the reason in the webhook payload, explain it in the buyer’s language and offer a retry with Zip or another payment method (lines 21–23).

## Details

An incomplete US session expires after 10 minutes. The Australian window is 168 hours (7 days). Expiry sends the buyer to `cancel_url` (line 25). This section supplies no dedicated timeout webhook, so a browser cancellation alone cannot identify the failure reason.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-zip]], [[paypal-apm]]
- [[source-paypal-portal-zip-track-payment-status|Zip payment status]] and [[source-paypal-portal-zip-redirect-buyer|buyer returns]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/zip/accept-zip-payments/handle-errors-2027-01-01|Zip · Handle Zip declines and capture failures · January 1, 2027]] — PayPal Developer, limited release
