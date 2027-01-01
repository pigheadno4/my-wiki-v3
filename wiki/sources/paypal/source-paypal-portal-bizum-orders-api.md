---
title: "PayPal developer portal · Integrate Bizum using the Orders v2 API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/bizum/orders-api"
raw_files:
  - "paypal-new/bizum/orders-api-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

The Bizum Orders v2 guide covers server-controlled checkout for EUR payments by payers in Spain. Browser rendering has a separate JavaScript SDK guide. Refunds are outside this guide’s scope (lines 15–17). Contact your account manager first and onboard sellers before payment. Progressive onboarding is unsupported (lines 21–24).

Collect the payer’s full name, create a `CAPTURE` order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, and redirect to the returned `payer-action` URL (lines 29–37, 82–83, 120). PayPal captures on approval, which can occur after checkout closes. A browser return proves nothing about capture. Verify webhook signatures server-side, match the order ID and fulfill only once on `PAYMENT.CAPTURE.COMPLETED`. On `PAYMENT.CAPTURE.DECLINED`, withhold fulfillment and suggest retrying or switching methods (lines 122–133).

## Integration detail

If a webhook is delayed or missed, use rate-limited order polling only as a fallback (lines 165–173). Line 173 incorrectly points to step 1 for the order ID. Use the create-order response in step 3 (lines 89–94).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/bizum/orders-api-2026-12-26|December 26, 2026 website snapshot]]
