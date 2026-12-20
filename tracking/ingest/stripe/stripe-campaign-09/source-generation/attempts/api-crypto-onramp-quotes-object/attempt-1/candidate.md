---
title: "Stripe — Crypto Onramp Quote object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/crypto/onramp_quotes/object"
raw_files:
  - "stripe-api-crypto-onramp-quotes-object-2026-11-07.md"
tags: [stripe, crypto, onramp, quotes, fees, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST object reference describes `crypto.onramp.quotes`. Its `rate_fetched_at` is the quote creation time at which the prices apply. The object also describes the fiat `source_amount` and `source_currency`, the intended `payment_method`, and `livemode` (raw lines 9–13, 172–177, 179–231).

## Quote fields and display boundaries

- The fixture groups destination currency/network pairs in `destination_network_quotes`. Each shown pair has its own ID, destination amount, fees split into network and transaction components, and `source_total_amount`. These fields occur in a test-mode example (raw lines 9–177). The object does not specify a fixed quote lifetime or a guaranteed price.
- The attribute prose names Ethereum, Solana, Polygon and Bitcoin, referring to a `created` time. The same test fixture also has keys for Avalanche, Base (`base_network`), and Stellar, and timestamps the quote with `rate_fetched_at`. Preserve this documentation mismatch. The example and prose do not supply a complete account-specific coverage list (raw lines 13–62, 147–177, 187–188, 205–206).
- The nullable `payment_method` describes an intended purchase method: ACH, credit card or debit card. Nullable `settlement_speed` gives `instant` as the default and describes delivery on payment confirmation. `standard` is delivery when payment settles. The fixture omits both fields. These object fields do not establish any session or delivery outcome (raw lines 9–177, 193–215).

## Related

- [[stripe-crypto-onramp#Quotes API]] — quotes and onramp routing
- [[source-stripe-api-crypto-onramp-quotes-retrieve]] — separate quote request contract
- [[source-stripe-crypto-onramp-embedded-setup#Quotes, events and errors]] — embedded widget estimates and fee context

## Raw Sources

- [[raw/stripe-api-crypto-onramp-quotes-object-2026-11-07|2026-11-07 Crypto Onramp Quote object API reference]]
