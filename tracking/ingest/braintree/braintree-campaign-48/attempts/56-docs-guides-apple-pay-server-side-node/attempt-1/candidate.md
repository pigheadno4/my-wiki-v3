---
title: "Braintree Apple Pay server integration (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/apple-pay/server-side/node"
raw_files:
  - "braintree/docs/guides/apple-pay/server-side/node-2026-12-26.md"
tags: [braintree, apple-pay, node]
---

## Overview

The December 26, 2026 Braintree Apple Pay Node.js guide directs merchants to send the payment method nonce received after user authorization to their server and include client device data when creating a transaction. Lines 25–53 show callback and Promise sale examples with settlement submission enabled.

The client request amount should match the amount authorized and submitted for settlement, though the guide says transactions still process if the amount changes during fulfillment (line 54). For certain account setups, Braintree recommends passing billing details when storing payment methods or creating transactions (line 60).

Vaulting is limited to specific use cases. Lines 65–72 refer readers to a support article for eligibility and list separate request and sale options.

## Related

- Company [[braintree]]
- Topic [[braintree-apple-pay]]

## Raw Sources

- [[raw/braintree/docs/guides/apple-pay/server-side/node-2026-12-26|December 26, 2026 website snapshot]]
