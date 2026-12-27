---
title: "PayPal developer portal · Pay Later reference"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/pay-later/reference"
raw_files:
  - "paypal-new/pay-later/reference-2026-12-26.md"
  - "paypal-new/pay-later/reference-2026-07-15.md"
tags: [paypal, pay-later]
---

## Overview

The Pay Later Messages SDK displays offers based on shopper location and cart value. Merchants initialize the SDK, create a PayPal Messages instance and fetch content from PayPal. With `auto-bootstrap` off by default, call `fetchContent` manually (lines 25–38).

- Choose either the recommended `clientId` or a server-generated `clientToken` (lines 109–116). `buyerCountry` applies only to merchants approved for cross-border presentment (line 77).
- An `or` prefix forces `INLINE` logo placement. For PayPal Debit Card and PayPal Cashback Mastercard, the SDK falls back to `LEFT`. `COMPACT` requests a shorter message (lines 40–45 and 87–94).
- PayPal automatically retains message interaction data for analytics and compliance. Do not store or duplicate it locally unless your business logic requires it (line 230).

## Changes since July 15, 2026

December adds prefix and compact-message options to the HTML and `fetchContent` tables and a styling example combining them (December lines 44–45, 93–94 and 169–185, compared with July lines 31–39, 77–86 and 122–159). Both captures retain the merchant approval restriction for `buyerCountry` and the warning against unnecessary local copies of interaction data (July lines 71 and 204, December lines 77 and 230).

## Related

- Company [[paypal]]
- Topic [[paypal-pay-later]]

## Raw Sources

- [[raw/paypal-new/pay-later/reference-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/pay-later/reference-2026-07-15|July 15, 2026 comparison snapshot]]
