---
title: "Legacy Crypto Onramp Beta Integration Upgrade"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/upgrade-onramp-integration"
raw_files:
  - "stripe-crypto-onramp-upgrade-onramp-integration-2026-11-07.md"
tags: [stripe, crypto, onramp, api-versioning]
---

## November 2026 legacy crypto onramp beta integration upgrade

The November 7 [[stripe|Stripe]] guide describes the fiat-to-crypto onramp public-release migration for legacy beta entrants. The migration section applies if Stripe approved your onramp onboarding application before June 21, 2023 **and** you integrated before that date. Stripe says the release was designed to preserve existing beta integrations. [Cohort and compatibility](../../raw/stripe-crypto-onramp-upgrade-onramp-integration-2026-11-07.md#L5-L13) · [Migration prerequisites](../../raw/stripe-crypto-onramp-upgrade-onramp-integration-2026-11-07.md#L133-L144)

### Request and path changes

| Surface | Change documented in the migration guide |
| --- | --- |
| Session Create | Move `transaction_details` inputs to the top-level `POST /v1/crypto/onramp_sessions` request. |
| Destination lists | Rename `supported_destination_currencies` to `destination_currencies` and `supported_destination_networks` to `destination_networks`. |
| Amounts | Rename `source_exchange_amount` to `source_amount` and `destination_exchange_amount` to `destination_amount`. |
| Quotes | Change `/v1/crypto/onramp/quotes` to `/v1/crypto/onramp_quotes`. |

The v2 session example shows top-level request inputs and retains nested `transaction_details` in the response. That fixture shows `livemode: false` and `initialized`. The quote is a separate example. These fixtures establish the documented request and response shapes within this guide and leave runtime path aliasing, merchant access and execution unverified. [Changes](../../raw/stripe-crypto-onramp-upgrade-onramp-integration-2026-11-07.md#L15-L23) · [Quote fixture](../../raw/stripe-crypto-onramp-upgrade-onramp-integration-2026-11-07.md#L27-L75) · [Session fixture](../../raw/stripe-crypto-onramp-upgrade-onramp-integration-2026-11-07.md#L78-L130)

### Dated Endive compatibility matrix

With `Stripe-Version: 2026-10-28.endive`, the guide's legacy integration matrix describes beta behavior if the selector is omitted or set to `crypto_onramp_beta=v1`. Set `crypto_onramp_beta=v2` for the upgraded behavior. Both request examples use v2. The matrix is the guide's expected behavior for the specified historical cohort and header context. [Compatibility matrix](../../raw/stripe-crypto-onramp-upgrade-onramp-integration-2026-11-07.md#L146-L158)

## Related Pages

- [[stripe-crypto-onramp#Embedded Integration (dated Node/React and November variants)]]
- [[stripe-crypto-onramp#Quotes API]]
- [[source-stripe-crypto-onramp-embedded-setup#Quotes, events and errors]]
- [[source-stripe-api-crypto-onramp-sessions-create]]

## Raw Sources

- [[raw/stripe-crypto-onramp-upgrade-onramp-integration-2026-11-07|Legacy beta onramp migration guide]]
