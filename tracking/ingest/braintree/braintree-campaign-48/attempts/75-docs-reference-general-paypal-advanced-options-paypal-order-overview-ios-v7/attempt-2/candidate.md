---
title: "Braintree PayPal Order overview (iOS v7)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/ios/v7"
raw_files:
  - "braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/ios/v7-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, ios]
---

## Overview

The December 26, 2026 iOS v7 overview describes PayPal Order as a limited release for select merchants. Merchants can contact Braintree to request access. The feature debuted in iOS v4 (line 14).

Authorize, the default, authorizes at checkout and requires separate settlement. Sale authorizes and captures together. Order validates the customer’s ability to pay without holding funds. Merchants must submit authorization and settlement separately (lines 19–33).

Merchants have 90 days from order placement to authorize and capture funds. They can capture up to the customer-approved amount plus a tolerance limit. Uncaptured funds are then forfeited and require customer approval on a new order (lines 37 and 57). Lines 49–54 illustrate separate authorizations and captures for staggered shipments.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/ios/v7-2026-12-26|December 26, 2026 website snapshot]]
