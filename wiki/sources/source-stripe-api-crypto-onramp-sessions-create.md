---
title: "Stripe — Create a Crypto Onramp Session"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/crypto/onramp_sessions/create"
raw_files:
  - "stripe-api-crypto-onramp-sessions-create-2026-11-07.md"
tags: [stripe, crypto, onramp, sessions, embedded, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `POST /v1/crypto/onramp_sessions`. It directs the integration to display the onramp modal using the returned `client_secret`. The `2026-10-28.endive` example sends no parameters and illustrates `initialized` with `livemode: true`, null `redirect_url`, and no transaction ID. It does not establish account access, a successful payment, or crypto delivery (raw lines 5–65, 286–288).

## Amounts, availability, and wallet selection

- **Geography.** Supplying optional `customer_ip_address` can return HTTP 400 for an unsupported region. The API supports IPv4 and IPv6 and says geographic support is checked again later in the onramp flow (raw lines 69–74).
- **Amounts.** A fixed `source_amount` and `destination_amount` are mutually exclusive. A fixed destination amount requires `destination_currency` and `destination_network`, and excess currency precision errors. A source amount with fractional minor units also errors. The customer can change the amount in the UI. Unset `source_currency` defaults by locale (raw lines 76–80, 258–278).
- **Defaults versus enforced selections.** Singular destination currency/network values are defaults the customer may change within the allowed choices. Provided `destination_currencies` and `destination_networks` arrays must be nonempty and valid, and cannot be overridden in the UI. When both forms are set, the default must occur in its matching array. A one-element array locks the choice. See exact rules and enums at raw lines 82–236.
- **Wallet and identity.** Providing `wallet_addresses` requires a destination network or network list and triggers address validation. The user can choose a different wallet unless blocked by `lock_wallet_address`, which also locks a destination tag when one is provided. Optional `kyc_details` pre-populates information already collected (raw lines 238–244, 280–284).

## Settlement speed

`instant` is the default and describes crypto delivery when payment is confirmed. `standard` describes delivery when payment settles. This setting is separate from the fixture's `initialized` status and does not indicate payment or delivery success (raw lines 21–65, 249–256).

## Related

- [[stripe-crypto-onramp#Embedded Integration (dated Node/React and November variants)]] — widget integration and credential context
- [[source-stripe-crypto-onramp-embedded-setup]] — widget setup, lifecycle and credential handling
- [[source-stripe-crypto-onramp-stripe-hosted]] — hosted redirect flow
- [[source-stripe-crypto-onramp-embedded-components-integration]] — separate headless flow
- [[source-stripe-api-crypto-onramp-quotes-retrieve]] — separate conversion estimate reference

## Raw Sources

- [[raw/stripe-api-crypto-onramp-sessions-create-2026-11-07|2026-11-07 Create a CryptoOnrampSession API reference]]
