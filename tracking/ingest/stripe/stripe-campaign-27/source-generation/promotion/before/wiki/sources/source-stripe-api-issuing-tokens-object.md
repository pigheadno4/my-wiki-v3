---
title: "Stripe Issuing — Token object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/tokens/object"
raw_files:
  - "stripe-api-issuing-tokens-object-2026-11-07.md"
tags: [stripe, issuing, tokens, wallets, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `issuing.token`, with an expandable associated Issuing Card, creation and network-update timestamps, and nullable wallet and device fields. `device_fingerprint` is a hashed device identifier from the network (raw lines 25–46 and 60–61).

## Network data and field names

`network_data` is available only in the first 24 hours after creation, measured from `created`. Explicitly expand it on Retrieve or [[source-stripe-api-issuing-tokens-update|Update token status]]. It is omitted by default and unavailable from List according to the object reference (raw lines 57–61). See [[source-stripe-api-issuing-tokens]] for the Retrieve route and [[source-stripe-api-expanding-objects]] for v1 expansion.

The documented provider field is `network`, with `mastercard` and `visa` listed. The non-live example instead shows `token_service_provider=visa` and `wallet_provider=apple_pay`. The capture does not explain the two names or establish that they are interchangeable (raw lines 9–23, 48–55 and 78–88).

## Usage status

| Status | Meaning |
| --- | --- |
| `requested` | Provisioning was requested and activation has yet to complete. |
| `active` | Provisioned and usable for payments. |
| `suspended` | Temporarily unusable for payments. |
| `deleted` | Terminal and unusable for payments. |

The status table describes token usage, with allowed target values scoped to the separate Update reference. See raw lines 63–76 and [[stripe-issuing#Wallet tokens]].

## Raw Sources

- [[raw/stripe-api-issuing-tokens-object-2026-11-07|Issuing Token object, captured 2026-11-07]]
