---
title: "Braintree Transaction update details (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/request/transaction/update-details/node"
raw_files:
  - "braintree/docs/reference/request/transaction/update-details/node-2026-12-26.md"
tags: [braintree, server-sdk, node]
---

## Overview

The December 26, 2026 Braintree Node.js request reference describes how a merchant’s server can update transaction details. It requires a string `transactionId` and limits updates to transactions in `submitted_for_settlement` status (lines 9–11). The reference specifies no SDK version.

- An updated `amount` must be positive and match the merchant account’s currency format (lines 15–17).
- Dynamic descriptors are not enabled by default on all accounts. Braintree advises contacting support for error `92203` or unexpected descriptor display (line 21).
- `orderId` allows 255 characters, or 127 for PayPal transactions, where it maps to an invoice number that must be unique within the PayPal business account (lines 39–41).

## Related

- Company [[braintree]]
- Topic [[braintree-server-sdk]]

## Raw Sources

- [[raw/braintree/docs/reference/request/transaction/update-details/node-2026-12-26|December 26, 2026 website snapshot]]
