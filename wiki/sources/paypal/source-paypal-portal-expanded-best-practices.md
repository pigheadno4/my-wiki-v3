---
title: "PayPal developer portal · PayPal Expanded Checkout best practices"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/expanded/best-practices"
raw_files:
  - "paypal-new/expanded/best-practices-2026-12-26.md"
  - "paypal-new/expanded/best-practices-2026-07-15.md"
tags: [paypal, expanded-checkout]
---

## Overview

PayPal’s Expanded Checkout guide covers card authorization, fraud risk and liability for payments and backend engineers. It provides no SDK instructions or account eligibility criteria.

- Lines 39–49 instruct merchants to include CVV for customer-initiated transactions (CITs) and explicitly exempt merchant-initiated transactions (MITs). Line 49 refers to CITs outside a list already covering CITs. The general fraud checklist still says to always collect and verify AVS/CVV (line 301).
- When storing credentials, authenticate the first CIT with 3D Secure and retain its network transaction reference for subsequent automated charges without customer participation. For an initial CIT processed by PayPal, the guide gives priority to `previous_transaction_reference` and says PayPal retrieves it automatically. For an initial CIT processed outside PayPal, it gives second priority to `previous_network_transaction_reference` (lines 128–156). This qualifies the earlier blanket requirement in [[paypal-vault]].
- Retry recoverable soft declines, stop on hard declines and reuse the same idempotency key for technical retries. After 24 hours, reuse creates a new transaction. The subscription schedule is illustrative (lines 158–194 and 217–240).
- Production webhooks are mandatory because customers may never return and events can be asynchronous. Fulfill on `PAYMENT.CAPTURE.COMPLETED` (lines 346–364).

## Changes since July 15, 2026

July lines 19–36 listed CVV without distinguishing initiators. December lines 24–49 add explicit CIT guidance and an MIT exception while retaining the blanket verification instruction (July line 284, December line 301), and the PayPal Business report route and linked reference change from Reports > Decline Analysis (July line 327) to Reports > Attempts and Declines (December line 344).

## Related

- Company [[paypal]]
- Topic [[paypal-expanded-checkout]]

## Raw Sources

- [[raw/paypal-new/expanded/best-practices-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/expanded/best-practices-2026-07-15|July 15, 2026 comparison snapshot]]
