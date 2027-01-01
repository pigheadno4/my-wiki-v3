---
title: "Stripe — Retrieve Onramp Transaction Limits"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/crypto/onramp_transaction_limits/retrieve"
raw_files:
  - "stripe-api-crypto-onramp-transaction-limits-retrieve-2026-11-07.md"
tags: [stripe, crypto, onramp, transaction-limits, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] reference documents `GET /v1/crypto/onramp_transaction_limits` for a crypto customer's remaining limit. Its optional query fields are `customer_ip_address` (IPv4 or IPv6), `destination_network` for limit calculations, `wallet_address` for destination-specific calculations, and `destination_tag` when applicable to the wallet network. It returns an `OnrampTransactionLimits` object (raw lines 5–18, 50–102).

## Request and response boundaries

- The `2026-10-28.endive` example sends an Ethereum network, wallet address and loopback IPv4 address using secret-key authentication. The response includes `crypto_customer_id`, but neither the fixture nor the parameter list shows a Customer ID input. This capture does not explain how the endpoint resolves customer identity or what happens when optional fields are absent (raw lines 9–25, 50–98).
- The example shows `livemode: true` and remaining values under `usd.fiat` for card instant and bank-account standard and instant. The example values do not establish a customer's permitted amount or a successful purchase. See the separate object reference for currency coverage and grouping (raw lines 20–48).

## Related

- [[stripe-crypto-onramp#Embedded Components (Headless) Mode]] — checkout and failure context
- [[source-stripe-api-crypto-onramp-transaction-limits-object]] — response attributes and currency coverage
- [[source-stripe-crypto-onramp-kyc-integration]] — separate identity tier and verification requirements
- [[source-stripe-crypto-onramp-embedded-components-integration]] — dated checkout and error handling guide

## Raw Sources

- [[raw/stripe-api-crypto-onramp-transaction-limits-retrieve-2026-11-07|2026-11-07 Retrieve Onramp Transaction Limits API reference]]
