---
title: "Braintree Discount response (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/response/discount/node"
raw_files:
  - "braintree/docs/reference/response/discount/node-2026-12-26.md"
tags: [braintree, recurring-billing, node]
---

## Overview

The Node.js reference describes the server-side `Discount` response returned directly or within a successful result object for `Discount: All` (lines 7–9).

`currentBillingCycle` increments each time the discount is successfully applied. Both `currentBillingCycle` and `quantity` are always null when the discount is not attached to a subscription (lines 21–23 and 49–51). For discounts attached to a subscription, `description` and `kind` are always null (lines 25–27 and 33–35).

Gateway-generated ID lengths and formats may change at any time (line 31).

## Related

- Company [[braintree]]
- Topic [[braintree-recurring-billing]]

## Raw Sources

- [[raw/braintree/docs/reference/response/discount/node-2026-12-26|December 26, 2026 website snapshot]]
