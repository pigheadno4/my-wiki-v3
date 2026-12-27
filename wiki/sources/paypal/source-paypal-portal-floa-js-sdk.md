---
title: "PayPal developer portal · Integrate Floa using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/floa/js-sdk"
raw_files:
  - "paypal-new/floa/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Floa JavaScript SDK v6 hosts the full name field and opens a pop-up for payer approval. Request Floa approval first. Partners must onboard sellers before payment. Check seller account and payer country eligibility before rendering. Orders require EUR and a payer in Belgium, France, Germany, Italy, the Netherlands, Portugal or Spain (lines 18–34, 49, 83).

The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for PayPal to capture automatically. In `onApprove`, read the order. Manual capture on this order returns `422 ORDER_COMPLETION_IN_PROGRESS`. Show success only when every capture in every purchase unit is `COMPLETED` (lines 132–157, 190–231).

Payers can approve after checkout closes. Webhooks determine the payment result. Verify signatures server-side and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. Do not fulfill declined captures. Notify the payer if PayPal reverses and refunds an uncaptured approval (lines 235–244).

## Integration detail

The server instructions specify the full name, date of birth and installment count in `payment_source.floa_pay` (line 132). The sample browser request sends the birth date and installment count but omits the hosted full name value (lines 139–145).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/floa/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
