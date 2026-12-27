---
title: "PayPal developer portal · Checkout v5 uncaptured payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/checkout/uncaptured-payments"
raw_files:
  - "paypal-new/v5/checkout/uncaptured-payments-2026-12-26.md"
  - "paypal-new/v5/checkout/uncaptured-payments-2026-07-15.md"
tags: [paypal, checkout]
---

## Overview

If the merchant misses the capture window after buyer approval, PayPal sends `CHECKOUT.PAYMENT-APPROVAL.REVERSED`, cancels the order and refunds the buyer’s account. The merchant controls the window, which defaults to 3 hours (line 17).

For sandbox setup, obtain a client ID and access token. Subscribe to the event and configure a server-side handler to listen for it (lines 27–30 and 36). Notify the buyer of the cancellation and possible next steps. Update internal order records if needed (lines 36 and 74).

**Warning.** The sample is labeled Bash and lacks a comma before `event_version` (lines 44–70). Its iDEAL example establishes neither payment method availability nor SDK compatibility.

## Changes since July 15, 2026

July line 9 said PayPal “initiates a cancellation of the order.” December line 17 says PayPal “cancels the order” and retains the merchant-controlled 3-hour default, reversal webhook and buyer refund.

## Related

- Company [[paypal]]
- Topic [[paypal-checkout]]

## Raw Sources

- [[raw/paypal-new/v5/checkout/uncaptured-payments-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/checkout/uncaptured-payments-2026-07-15|July 15, 2026 comparison snapshot]]
