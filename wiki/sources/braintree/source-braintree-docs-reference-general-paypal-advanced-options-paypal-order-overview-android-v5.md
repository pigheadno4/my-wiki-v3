---
title: "Braintree PayPal Order overview (Android v5)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/android/v5"
raw_files:
  - "braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/android/v5-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, android]
---

## Overview

The December 26, 2026 Android v5 overview describes PayPal Order as a limited release for select merchants. Merchants can contact Braintree to request access. This guide dates introduction to Android v2 (line 15). The December 26 [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-client-side-javascript-v3]] names Android v3 instead (line 19). The two guides disagree on the first Android version.

Unlike the default Authorize method, Order validates the customer’s ability to pay without holding funds. Merchants submit authorization and settlement separately (lines 20–34). They can authorize and capture funds up to 90 days after order placement, with capture capped at the customer-approved amount plus a tolerance limit (line 38).

Lines 50–59 illustrate separate authorizations and captures for staggered shipments. After 90 days, remaining funds are forfeited and the merchant needs customer approval on a new order for the balance.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/android/v5-2026-12-26|December 26, 2026 website snapshot]]
