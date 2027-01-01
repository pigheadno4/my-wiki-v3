---
title: "PayPal developer portal · Accept Przelewy24 payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/przelewy24"
raw_files:
  - "paypal-new/przelewy24-2026-12-26.md"
  - "paypal-new/przelewy24-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

Przelewy24 lets buyers in Poland pay online by bank redirect in PLN or EUR. The table lists a 1 PLN minimum and refunds within 180 days (lines 17–19).

Merchant availability is global except in Russia, Japan and Brazil. Eligible merchants need a company tax ID or VAT number. Individuals operating without a separately registered company are ineligible. Billing agreements, multiple-seller payments, shipping callbacks, chargebacks and buying online to pay in-store are unsupported (lines 34–39).

The buyer authorizes payment at the bank and returns to the merchant’s site. The December overview describes merchant-initiated completion and capture-only orders without order authorization (lines 25–30, 37). The [[source-paypal-apm-przelewy24|2025 integration guides]] distinguish a JavaScript SDK example requesting capture in `onApprove` from the direct Orders API flow, where `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` triggers automatic capture after approval.

Integration options are PayPal-hosted JavaScript SDK payment fields or direct Orders REST API integration (lines 41–57).

## Changes since July 15, 2026

December line 35 adds a company tax ID or VAT number requirement and excludes individuals operating without a separately registered company. Neither condition appeared in July lines 28–32, while the merchant availability exclusions remain unchanged from July line 28 to December line 34.

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/przelewy24-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/przelewy24-2026-07-15|July 15, 2026 comparison snapshot]]
