---
title: "PayPal developer portal · Platforms · Accept multiseller payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/standard/customize/multiseller-payments"
raw_files:
  - "paypal-new/platforms/checkout/standard/customize/multiseller-payments-2026-12-26.md"
  - "paypal-new/platforms/checkout/standard/customize/multiseller-payments-2026-07-15.md"
tags: [paypal, platforms]
---

## Overview

A platform lets buyers check out once across sellers. Each seller receives a separate transaction that the buyer sees on their payment method (lines 15–17).

- Create an order with `CAPTURE` intent and up to 10 purchase units. Multiple units require `reference_id`. An omitted payee defaults to the API caller. JavaScript SDK users must pass `merchant-id` and `data-merchant-id` (lines 142–153, 573).
- Capture only after buyer checkout sets `APPROVED`. The cURL capture example uses live PayPal, while Node uses sandbox (lines 162–199).
- HTTP 201 means all units succeeded, 207 means partial capture (`PARTIALLY_COMPLETED`), and 422 means none succeeded. Check individual capture statuses. After a 20-second timeout (504), retrieve the latest order with GET (lines 210–211, 380–392, 537, 573–580).

## Changes since July 15, 2026

December uses “multiseller” in place of July’s “multi-merchant” and retains the JavaScript SDK parameters and partial capture rule (July lines 9, 147, 381–387, December lines 15, 153, 387–392). December adds the missing closing brace to the HTTP 422 JSON example (July lines 553–562, December lines 559–569).

## Related

- Company [[paypal]]
- Topic [[paypal-platforms]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/standard/customize/multiseller-payments-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/checkout/standard/customize/multiseller-payments-2026-07-15|July 15, 2026 comparison snapshot]]
