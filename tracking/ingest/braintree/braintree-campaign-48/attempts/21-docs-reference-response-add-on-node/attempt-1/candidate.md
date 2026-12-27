---
title: "Braintree Add-on response (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/response/add-on/node"
raw_files:
  - "braintree/docs/reference/response/add-on/node-2026-12-26.md"
tags: [braintree, recurring-billing, node]
---

## Overview

The Node.js reference describes the server-side Add On response returned directly or within a successful result object from `Add On: All` (lines 7–9).

- `currentBillingCycle` increments each time the add-on is successfully applied. Both `currentBillingCycle` and `quantity` are always null when the add-on is not attached to a subscription (lines 21–23 and 49–51).
- When the add-on is attached to a subscription, `description` and `kind` are always null (lines 25–27 and 33–35).
- The length and format of gateway-generated tokens and IDs may change at any time (lines 29–31).

## Related

- Company [[braintree]]
- Topic [[braintree-recurring-billing]]

## Raw Sources

- [[raw/braintree/docs/reference/response/add-on/node-2026-12-26|December 26, 2026 website snapshot]]
