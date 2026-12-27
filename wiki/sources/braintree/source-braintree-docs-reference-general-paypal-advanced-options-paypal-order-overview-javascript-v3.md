---
title: "Braintree PayPal Order overview (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/javascript/v3"
raw_files:
  - "braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/javascript/v3-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, javascript]
---

## Overview

The December 26, 2026 overview describes PayPal Order, introduced in the JavaScript v3 client SDK, as a limited release for select merchants using Checkout. Merchants can request access. The client-side Vault flow is excluded (lines 15–16 and 69–73). This restriction concerns flow selection. The December 26 [[source-braintree-docs-reference-general-paypal-advanced-options-paypal-order-additional-options-node]] separately shows how a server can associate the Order payment method with a new or existing Vault customer (lines 29–42 and 97–108).

Authorize defaults to authorization at checkout with separate settlement. Sale authorizes and captures simultaneously. Order validates the customer's ability to pay without holding funds. Merchants must submit authorization and settlement separately (lines 21–35).

Merchants can authorize and capture for up to 90 days after order placement, with capture capped at the customer-approved amount plus a tolerance. Uncaptured funds are then forfeited. The split-shipment example shows separate authorizations and captures and explains when a new order needs customer approval (lines 39 and 51–59).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/overview/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
