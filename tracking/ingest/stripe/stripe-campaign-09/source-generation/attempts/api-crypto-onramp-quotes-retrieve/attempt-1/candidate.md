---
title: "Stripe — Retrieve Crypto Onramp Quotes"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/crypto/onramp_quotes/retrieve"
raw_files:
  - "stripe-api-crypto-onramp-quotes-retrieve-2026-11-07.md"
tags: [stripe, crypto, onramp, quotes, fees, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] Retrieve REST reference shows `GET /v1/crypto/onramp_quotes` with `Stripe-Version: 2026-10-28.endive` and returns a `CryptoOnrampQuotes` object (raw lines 5–17, 300–302). The dated [embedded guide](https://docs.stripe.com/crypto/onramp/embedded) uses slash form `GET /v1/crypto/onramp/quotes` for its widget estimate flow. See [[source-stripe-crypto-onramp-embedded-setup#Quotes, events and errors]] for the guide wording and the path discrepancy. The captures leave aliasing and runtime behavior unverified.

## Inputs and documented limits

- **Fixed amounts.** `source_amount` and `destination_amount` are mutually exclusive. If setting a fixed destination amount, supply exactly one destination currency and one network. The separate optional `source_total_amount` represents the total fiat amount including fees (raw lines 191–197, 281–298).
- **Destination filters.** A null currency filter requests all currencies supported by the selected networks. A null network filter requests the selected currencies across all networks. The short prose lists in the reference are narrower than its possible-value enums. Use raw lines 196–270 for the exact representations. Neither list establishes availability of a particular pair or account.
- **Fiat availability.** The `source_currency` prose says only `usd` is supported, while the enum also lists `cad`, `cop`, `eur`, `gbp`, and `php`. The worked fixture uses USD in test mode. Keep prose and enum as separate evidence (raw lines 184–187, 284–295).
- **Settlement speed.** `instant`, the documented default, describes delivery when payment is confirmed. `standard` describes delivery when payment settles. A quote does not establish that a payment or delivery occurred (raw lines 272–279).

## Response locator

The versioned request example sends no query fields. Its test-mode response shows destination currency/network pairs, network and transaction fee fields, per-pair `source_total_amount`, and the top-level quote timestamp and source amount. The sample amounts do not establish defaults or guaranteed pricing (raw lines 11–17, 19–189).

## Related

- [[stripe-crypto-onramp#Quotes API]] — estimates and path scope
- [[source-stripe-api-crypto-onramp-quotes-object]] — response schema and network documentation qualifications

## Raw Sources

- [[raw/stripe-api-crypto-onramp-quotes-retrieve-2026-11-07|2026-11-07 Retrieve Crypto Onramp Quotes API reference]]
