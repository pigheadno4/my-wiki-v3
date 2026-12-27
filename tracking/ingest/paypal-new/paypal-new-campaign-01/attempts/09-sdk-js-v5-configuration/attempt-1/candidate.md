---
title: "PayPal developer portal · JavaScript SDK v5 script configuration"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/js/v5/configuration"
raw_files:
  - "paypal-new/sdk/js/v5/configuration-2026-12-26.md"
  - "paypal-new/sdk/js/v5/configuration-2026-07-15.md"
tags: [paypal, web-sdk]
---

## Overview

Configure PayPal JavaScript SDK v5 with `CardFields` through script URL parameters and script attributes. Load the SDK directly from PayPal without bundling or self-hosting (lines 18–43).

- Use `buyer-country` only in sandbox. Pair `funding-eligibility` with `buttons` for individual eligible buttons (lines 115–119, 157).
- Match `commit` and `intent` to API calls. `commit` excludes subscriptions. Use `intent=subscription` with `vault=true`. Some payment methods cannot be saved (lines 130–141, 335–346, 603–618).
- Lines 583–601 distinguish merchant and platform IDs. Email addresses are invalid. Carts using merchants’ client IDs omit `merchant-id` and pass `integration-date`.

The example uses `card-fields`, but the table lists `hosted-fields` and omits `card-fields`. The Pay Later example ends its component list with `messages=` (lines 85, 148–164).

## Changes since July 15, 2026

July line 148 described choosing individual payment buttons. December line 157 explicitly pairs `funding-eligibility` with `buttons` to render individual eligible buttons. July lines 108–110 and December lines 117–119 both restrict `buyer-country` to sandbox testing.

## Related

- Company [[paypal]]
- Topic [[paypal-web-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/js/v5/configuration-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/js/v5/configuration-2026-07-15|July 15, 2026 comparison snapshot]]
