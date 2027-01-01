---
title: "PayPal · Klarna · Refund a completed capture"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/manage-refunds"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/manage-refunds-2027-01-01.md"
tags: [paypal, apm, klarna, payments-api, refunds]
---

## Overview

The limited-release refund procedure uses Payments v2. Read `purchase_units[].payments.captures[].id` on the completed order to select the capture being refunded (lines 16–22 and 40–42).

## Key takeaways

- Call `POST /v2/payments/captures/{capture_id}/refund` with an access token and `{}` for a full refund (lines 20–36).
- For a partial refund include `amount.value` and `amount.currency_code`. Sum all partial refunds for the same capture and keep them within the original captured amount (lines 40–61).

## Details

Both examples send `PayPal-Request-Id` and show platform headers. The partner note describes `PayPal-Partner-Attribution-Id` for the platform’s BN code and `PayPal-Auth-Assertion` for the merchant in the context of Orders API calls. The examples alone do not establish that every direct merchant must send those headers on Payments v2 calls (lines 26–34 and 46–66).

Successful processing returns refund details (lines 36 and 61). The 365-day window comes from the [[source-paypal-portal-klarna-overview|Klarna overview]].

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-capture-payment|Complete and partial capture]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/manage-refunds-2027-01-01|Klarna · Refund a completed capture · January 1, 2027]] — PayPal Developer, limited release
