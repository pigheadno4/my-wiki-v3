---
title: "PayPal · Zip · Redirect buyers and handle session expiry"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/zip/accept-zip-payments/redirect-buyer"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/zip/accept-zip-payments/redirect-buyer-2027-01-01.md"
tags: [paypal, apm, zip, redirect, checkout, webhooks]
---

## Overview

The Zip redirect guide starts with the `links` array in the create-order response. Open the `payer-action` URL on a button click so the buyer can sign in to Zip and review their payment schedule (lines 16–18).

## Key takeaways

- Approval triggers immediate full capture. The buyer returns to `return_url` and `PAYMENT.CAPTURE.COMPLETED` confirms capture (lines 20–26).
- On cancellation or error the buyer goes to `cancel_url` and the order remains `PAYER_ACTION_REQUIRED` (lines 28–32).

## Details

The approval window depends on the market. A US session expires after 10 minutes. An Australian session lasts 168 hours (7 days). If the buyer does not approve in time, Zip redirects them to `cancel_url`. Line 34 specifies the destination but gives no separate order status for expiry.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-zip]], [[paypal-apm]]
- [[source-paypal-portal-zip-create-order|Zip order creation]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/zip/accept-zip-payments/redirect-buyer-2027-01-01|Zip · Redirect buyers and handle session expiry · January 1, 2027]] — PayPal Developer, limited release
