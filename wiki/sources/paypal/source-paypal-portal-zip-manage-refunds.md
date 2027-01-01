---
title: "PayPal · Zip · Issue and reconcile Zip refunds"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/zip/manage-refunds"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/zip/manage-refunds-2027-01-01.md"
tags: [paypal, apm, zip, payments-api, refunds, webhooks]
---

## Overview

The limited-release Zip guide covers full, partial and multiple partial refunds on captured payments. The page states that there is no refund time limit (line 16).

## Key takeaways

- Take the `capture_id` from the webhook after order completion. Submit `POST /v2/payments/captures/{capture_id}/refund` for both full and partial refunds (lines 18–22 and 39).
- PayPal tracks the cumulative amount. Each successful refund triggers `PAYMENT.CAPTURE.REFUNDED` (line 55).

## Details

For a full refund include the full transaction amount. For a partial refund supply the desired portion. The requests both show `amount.value`, `amount.currency_code`, bearer authorization and `PayPal-Request-Id`. Several partial refunds can be issued against one capture provided their sum stays within its original amount (lines 22–53).

The USD 26.10 full-refund example illustrates the body format. It does not establish a US purchase minimum. The [[source-paypal-portal-zip-supported-countries-payment-options|US Pay in 4 table]] sets the purchase minimum at USD 35.

> [!warning] Contradiction · Refund comparisons, January 1, 2027
> Older summaries ranked [[source-paypal-apm-swish|Swish]] and [[source-paypal-apm-trustly|Trustly]] as having the longest refund window. Their limits apply to those methods. This Zip guide explicitly allows refunds at any time after capture (line 16).

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-zip]], [[paypal-apm]]
- [[source-paypal-portal-zip-track-payment-status|Zip event reconciliation]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/zip/manage-refunds-2027-01-01|Zip · Issue and reconcile Zip refunds · January 1, 2027]] — PayPal Developer, limited release
