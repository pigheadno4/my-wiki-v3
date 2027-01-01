---
title: "PayPal developer portal · Create buy button"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payment-links-buttons/create-buy-button"
raw_files:
  - "paypal-new/payment-links-buttons/create-buy-button-2026-12-26.md"
  - "paypal-new/payment-links-buttons/create-buy-button-2026-07-15.md"
tags: [paypal, payment-links]
---

## Overview

Merchants need a PayPal Business account and website HTML access to create and embed a buy button for a specific product or service. A sandbox account is optional for testing (lines 19–25). Choose a fixed or customer-set price (lines 29–38).

- Lines 51–82 cover stacked buttons in HTML or React and a single button with one snippet. The stacked checkout button gives customers access to more payment methods on a PayPal-hosted page.
- Lines 84–91 cover making a test purchase, verifying it in PayPal and refunding it.
- Most saved changes take effect through configuration stored on PayPal servers. **Replace the embedded button code if the product’s currency code changes** (line 97).

## Changes since July 15, 2026

July line 45 listed cards among the stacked payment examples. December line 53 substitutes Venmo and adds that the checkout button gives customers access to more payment methods on a PayPal-hosted checkout page.

## Related

- Company [[paypal]]
- Topic [[paypal-payment-links]]

## Raw Sources

- [[raw/paypal-new/payment-links-buttons/create-buy-button-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payment-links-buttons/create-buy-button-2026-07-15|July 15, 2026 comparison snapshot]]
