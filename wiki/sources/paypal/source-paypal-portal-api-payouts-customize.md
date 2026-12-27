---
title: "PayPal developer portal · Customize Payouts API integration"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/payouts/customize"
raw_files:
  - "paypal-new/api/payouts/customize-2026-12-26.md"
  - "paypal-new/api/payouts/standard/customize-2026-07-15.md"
tags: [paypal, payouts]
---

## Overview

The December customization guide describes automatic conversion with fees when senders set `items.amount.currency` to a supported currency, even without a balance in that currency (line 19). The December [[source-paypal-portal-payouts-use-payouts-overview|Payouts overview]] limits this option to certain currencies and describes transferring the balance for others. The [[source-paypal-portal-api-payouts|API guide]] advises checking country exclusions and restrictions before sending across currencies.

To review conversion details, use `GET /v1/payments/payouts/{ID}` with a valid access token and the `payout_batch_id` returned at batch creation (lines 27–29). The `fields=batch_header` summary example also returns an empty `items` array and links (lines 116–154).

- Give each new batch a unique `sender_batch_id`. Reuse within 30 days triggers rejection with a link to the original batch. For an HTTP `5xx` retry, reuse the original `sender_batch_id` to prevent duplicate processing (line 160).
- Generate a unique `PayPal-Request-Id` per payout request and reuse it after network issues or HTTP `5xx` errors. PayPal returns the current state if payout details already exist. For simultaneous requests with the same key, PayPal processes the first and rejects the second (lines 168–176).

## Related July 15, 2026 guide

The July Standard Payouts guide and December Payouts API guide have different URLs. July describes automatic conversion for certain currencies and flags country exclusions and restrictions (July lines 73–77, 95 and 115), while December describes automatic conversion with fees for any supported currency and points to country and feature information (December lines 19–25).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/api/payouts/customize-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/payouts/standard/customize-2026-07-15|July 15, 2026 related guide, different URL]]
