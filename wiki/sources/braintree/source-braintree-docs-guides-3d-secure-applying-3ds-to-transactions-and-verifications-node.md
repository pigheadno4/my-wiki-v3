---
title: "Braintree Applying 3DS to transactions and verifications (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/3d-secure/applying-3ds-to-transactions-and-verifications/node"
raw_files:
  - "braintree/docs/guides/3d-secure/applying-3ds-to-transactions-and-verifications/node-2026-12-26.md"
tags: [braintree, 3d-secure, node]
---

## Overview

The Node.js guide applies client-side 3DS results to server-side sales and verifications using an enriched nonce or authentication ID. A CVV-only nonce requires the ID for a 3DS sale. Customer or payment method creation without `verify_card` loses the nonce’s 3DS information (lines 20–111).

`options.threeDSecure.required` defaults to true with an enriched nonce and false absent 3DS. The guide warns that explicit true causes gateway rejection for transactions submitted without 3DS. Its table contradicts blanket rejection of unsuccessful authentication, marking `lookup_bypassed`, `skipped_due_to_rule` and `lookup_error` as non-rejecting even when 3DS is required (lines 114–156). Brazil excludes zero-amount 3DS for every brand (line 142).

Lines 159–198 cover subscription creation and SCA renewal, initial mandates, subsequent `recurring` versus `unscheduled` transactions and the September 14, 2019 prior-charge exception. Both `TransactionSource` links reference Ruby.

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/applying-3ds-to-transactions-and-verifications/node-2026-12-26|December 26, 2026 website snapshot]]
