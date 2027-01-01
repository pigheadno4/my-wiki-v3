---
title: "PayPal developer portal · Integrate Thailand Banks using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/thailand-banks/js-sdk"
raw_files:
  - "paypal-new/thailand-banks/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 guide covers SDK-rendered Thailand Banks one-time payments in THB. Request approval and onboard sellers before they accept payments. Progressive onboarding is unsupported. Use JavaScript SDK v6 to check seller and buyer-country eligibility before rendering checkout, validate the buyer’s hosted full-name field and start the popup directly from the button click handler (lines 22–23, 41–71, 87–112 and 143–168).

Your server creates the Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal completes it automatically on buyer approval. In `onApprove`, read the order by `data.orderId`. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 117–139 and 172–186). Verify webhook signatures server-side, ignore failed verification and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Buyer approval alone is insufficient (lines 206–214).

## Integration detail

If an approved order isn't captured in time, PayPal cancels the order and refunds the buyer. The guide identifies this event as `CHECKOUT.PAYMENT-APPROVAL.REVERSED` (December line 212).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/thailand-banks/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
