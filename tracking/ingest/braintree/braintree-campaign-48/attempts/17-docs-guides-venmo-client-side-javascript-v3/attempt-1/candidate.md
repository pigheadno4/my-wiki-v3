---
title: "Braintree Venmo client integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/venmo/client-side/javascript/v3"
raw_files:
  - "braintree/docs/guides/venmo/client-side/javascript/v3-2026-12-26.md"
tags: [braintree, payment-methods, javascript]
---

## Overview

Braintree’s JavaScript v3 guide covers custom Venmo checkout. Merchants must show order summaries before and after purchase or risk service interruption (lines 11–26). After customer authorization, send the nonce to the server. Collect device data before each transaction and pass it at server-side creation (lines 421–426, 540–581).

- Desktop requires web SDK 3.88.4+. Web Login overrides QR. Mobile web fallback requires a full-page redirect despite the popup description (lines 40–89).
- From 3.77.0, `single_use` prohibits vaulting and `multi_use` permits it (lines 462–482). From 3.96.1, purchases require `totalAmount`, which vaulting alone can omit (lines 684–760).

The capture contains malformed line-item names and callbacks checking `err` instead of `tokenizeErr` (lines 699–705, 729–735, 229–231, 824–826).

## Related

- Company [[braintree]]
- Topic [[braintree-payment-methods]]

## Raw Sources

- [[raw/braintree/docs/guides/venmo/client-side/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
