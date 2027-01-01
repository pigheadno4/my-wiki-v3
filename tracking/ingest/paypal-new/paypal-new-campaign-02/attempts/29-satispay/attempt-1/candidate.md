---
title: "PayPal developer portal · Accept Satispay payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/satispay"
raw_files:
  - "paypal-new/satispay-2026-12-26.md"
  - "paypal-new/satispay-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

The December 26, 2026 beta guide covers Satispay checkout in EUR for 18 listed seller countries, with refunds within 90 days (lines 20–24). The client and server integration uses the JavaScript SDK (version unspecified), Orders v2 and the Webhooks Management REST API. Request sandbox and live approval, configure the Business account to accept and convert payments, and subscribe to approval and capture events. Partners must onboard merchants before payment. Progressive Onboarding is unsupported (lines 37–54).

The generic flow says bank (line 32), but Satispay’s `payer-action` link sends payers to their wallet. PayPal automatically captures after approval (line 181). Match the order ID to `resource.supplementary_data.related_ids.order_id` for both `PAYMENT.CAPTURE.COMPLETED` (success) and `PAYMENT.CAPTURE.DENIED` (failure). Optional order lookups are rate-limited (lines 198–201, 286, 363–367).

## Changes since July 15, 2026

December adds an explicit BETA badge (July lines 5–11, December lines 5–14). For both completed and denied capture webhooks, the guide changes “should match” to “needs to match” for the order ID (July lines 280 and 357, December lines 286 and 363).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/satispay-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/satispay-2026-07-15|July 15, 2026 comparison snapshot]]
