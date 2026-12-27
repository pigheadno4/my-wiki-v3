---
title: "PayPal developer portal · Accept Boleto Bancário payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/boleto-bancario"
raw_files:
  - "paypal-new/boleto-bancario-2026-12-26.md"
  - "paypal-new/boleto-bancario-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

This beta guide covers Boleto voucher checkout for merchants and buyers in Brazil. JavaScript SDK v5 collects buyer details. The merchant’s server creates a one-time Orders v2 order in BRL, up to 35,000. Only capture is supported. Billing agreements, multiple sellers, shipping callbacks and chargebacks are unsupported. Refunds are listed as N/A (lines 20–48, 249–259).

Set the Business account to accept and convert payments and subscribe to all four webhooks (lines 52–64). On `CHECKOUT.ORDER.APPROVED`, retrieve `BARCODE_URL`. Pending means unpaid, denied means the voucher expired unpaid, and `PAYMENT.CAPTURE.COMPLETED` confirms credit and permits delivery (lines 275–278).

The SDK example has malformed `¤cy=BRL` (lines 74–84). The `onApprove` example requests capture (lines 191–196), although line 275 says PayPal captures automatically.

## Changes since July 15, 2026

December lines 5–13 explicitly label the guide BETA and JavaScript SDK v5 and name Orders v2 in the description. July lines 5–10, 36–37 and 50–53 lack those badges and link to Orders v2 under the broader Orders REST API label. Capture-only eligibility and the distinction between approval and completed payment remain unchanged (July lines 31–34 and 265–268, December lines 45–48 and 275–278).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/boleto-bancario-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/boleto-bancario-2026-07-15|July 15, 2026 comparison snapshot]]
