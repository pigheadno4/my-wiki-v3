---
title: "Braintree Decrypted Apple Pay server integration (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/apple-pay/decrypted-server-side/node"
raw_files:
  - "braintree/docs/guides/apple-pay/decrypted-server-side/node-2026-12-26.md"
tags: [braintree, apple-pay, node]
---

## Overview

The December 26, 2026 Node.js guide shows merchants how to call `transaction.sale` with Apple Pay data decrypted on their server (callback and Promise examples, lines 28–67). Braintree discourages server-side decryption because it increases risk and typically requires PCI SAQ D compliance (line 18).

- Include the ECI in the transaction whenever present (line 25). The vaulting field description calls it optional because some networks omit it (line 96).
- The client request amount should match the amount authorized and submitted for settlement. The guide says transactions still process if fulfillment changes the amount (line 68).
- Vaulting decrypted cards without tokenization was unavailable in Node.js. Only the Python SDK supported it through `Customer.create` and `Customer.update` (line 73).

## Related

- Company [[braintree]]
- Topic [[braintree-apple-pay]]

## Raw Sources

- [[raw/braintree/docs/guides/apple-pay/decrypted-server-side/node-2026-12-26|December 26, 2026 website snapshot]]
