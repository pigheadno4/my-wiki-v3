---
title: "PayPal developer portal · Low-code buy button"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/guides/low-code-buy-button"
raw_files:
  - "paypal-new/guides/low-code-buy-button-2026-12-26.md"
tags: [paypal, checkout]
---

## Overview

The December 26, 2026 guide shows merchants with a PayPal Business account how to set a product and price in the dashboard and embed a Buy Button for PayPal-hosted checkout without a merchant backend or API integration. Personal accounts are ineligible. Customers may see PayPal, Pay Later, Venmo, Apple Pay or major cards depending on their country and eligibility (lines 20–28, 235–239).

Despite the overview’s no-SDK claim, the guide carries a JavaScript SDK v5 badge. The recommended stacked buttons load the SDK with `components=hosted-buttons` once per page. Keep the generated query parameters unchanged and place each product’s rendering snippet on the same page. The single HTML button requires no script (lines 13, 20, 104–141, 149–151).

Use a unique `hostedButtonId` per product and one currency per page. Reusing an ID renders only the first button. Mixing currencies silently prevents all but the first from rendering (lines 210–219).

## Integration detail

PayPal automatically saves dashboard edits on the server. The guide tells merchants to copy the embed code again only after changing the currency (lines 229–233).

## Related

- Company [[paypal]]
- Topic [[paypal-checkout]]

## Raw Sources

- [[raw/paypal-new/guides/low-code-buy-button-2026-12-26|December 26, 2026 website snapshot]]
