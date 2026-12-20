---
title: "Stripe — Crypto Onramp Transaction Limit object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/crypto/onramp_transaction_limits/object"
raw_files:
  - "stripe-api-crypto-onramp-transaction-limits-object-2026-11-07.md"
tags: [stripe, crypto, onramp, transaction-limits, settlement, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference describes `crypto.onramp_transaction_limits`, a CryptoCustomer's remaining onramp limits grouped by **currency, payment method, and settlement speed**. When a customer has already transacted, the map shows currencies corresponding to regions where they previously transacted. For a customer with no prior transactions, it returns limits for all supported currencies (raw lines 37–51). An omitted currency does not by itself establish a zero remaining limit or an eligibility decision.

## Response example

The example shows `livemode: true` and a `usd.fiat` entry, with a card row for `instant` and US bank account rows for `standard` and `instant`. Its values illustrate separate limits by payment method and speed. The capture gives no general limit values, monetary unit, or reset schedule (raw lines 9–35, 45–48).

## Related

- [[stripe-crypto-onramp#Embedded Components (Headless) Mode]] — checkout and limit-related error context
- [[source-stripe-api-crypto-onramp-transaction-limits-retrieve]] — retrieval inputs and versioned request example
- [[source-stripe-crypto-onramp-kyc-integration]] — separate identity tiers and step-up requirements

## Raw Sources

- [[raw/stripe-api-crypto-onramp-transaction-limits-object-2026-11-07|2026-11-07 Crypto Onramp Transaction Limit object API reference]]
