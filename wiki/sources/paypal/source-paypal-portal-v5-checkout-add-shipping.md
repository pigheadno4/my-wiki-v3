---
title: "PayPal developer portal · Checkout v5 shipping module"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/checkout/add-shipping"
raw_files:
  - "paypal-new/v5/checkout/add-shipping-2026-12-26.md"
  - "paypal-new/v5/checkout/add-shipping-2026-07-15.md"
tags: [paypal, checkout]
---

## Overview

Merchants configure server-side shipping callbacks in Orders v2 Create Order for PayPal or Venmo. PayPal recommends server-side callbacks. JS SDK client-side shipping callbacks are incompatible with Venmo (lines 35, 58–64).

With `GET_FROM_FILE`, the recommended `SHIPPING_ADDRESS`-only subscription requires all options and amounts in the initial response. Subscribers to `SHIPPING_OPTIONS` must return updated totals when selections change (lines 66–79, 400). After buyer approval, the merchant may verify order details before capturing the order (lines 52–54).

**Warning:** The initial callback omits `shipping_option` despite the sample (lines 242–261). The response description uses `purchase_units[].shipping.options`, while the amount rules and success example use `purchase_units[].shipping_options` (lines 297, 311–314, 321–341).

## Changes since July 15, 2026

December lines 309–314 consolidate the fragmented amount consistency rules in July lines 302–331 without changing their meaning. The conflicting shipping option paths remain in July lines 290, 306 and 358 and December lines 297, 311 and 341.

## Related

- Company [[paypal]]
- Topic [[paypal-checkout]]

## Raw Sources

- [[raw/paypal-new/v5/checkout/add-shipping-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/checkout/add-shipping-2026-07-15|July 15, 2026 comparison snapshot]]
