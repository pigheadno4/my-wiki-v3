---
title: "Stripe Issuing — Network token management"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/token-management"
raw_files:
  - "stripe-issuing-controls-token-management-2026-11-07.md"
tags: [stripe, issuing, tokens, wallets, card-lifecycle]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide covers network tokens for issued cards, including tokens provisioned to digital wallets and tokens created when a business saves a payment method. Program operators can inspect origin, network risk or recommendation, device, and cardholder-match attributes, and can manage tokens after creation. Use [[stripe-issuing#Wallet tokens]] for the operation and resource references (raw lines 5–36).

## Provisioning and lifecycle

- Stripe can approve provisioning and emit `issuing_token.created`, require further wallet verification and emit created with the token in `requested`, or reject without a created event. After successful additional verification, the guide describes activation and `issuing_token.updated`. A wallet provider or card network can stop the flow independently, and Stripe may receive no notice. The guide places program-side Tokens API suspend or deactivate action after token creation (raw lines 38–66).
- The guide uses `requested` for an outstanding inactive token, `active` for a usable token, `suspended` for a temporary restriction, and `deleted` for an irreversible state. The actor diagram allows a cardholder to undo their own suspension and requires the issuer-side path when the issuer initiated it. The adjacent prose uses “suspended cards” in this token subsection. See [[source-stripe-api-issuing-tokens-update#Target states|Token Update target states]] for the separate update operation (raw lines 83–102).
- The guide says token status synchronizes when Card and Cardholder states change, and tokens migrate to replacements if the original Card was not canceled first. List tokens to check their association with a specific Card (raw line 104).
- A merchant token stays with its originating business and has no top-level `wallet_provider` in the guide. Mastercard can provide a readable token requestor name in network data. Authorization and Transaction objects can carry an expandable `token` reference when used. Read wallet and wallet-provider data to identify a digital wallet token (raw lines 106–116).

## Restricted network data

`network_data` requires explicit expansion, an appropriately restricted key, and Retrieve or Update. The guide describes the first 24 hours by the token’s `created` timestamp. It distinguishes token read access for Retrieve and List, write access for Update, and separate network-data read permission. The [[source-stripe-api-issuing-tokens-object#Network data and field names|Token object reference]] documents the first-24-hour scope and excludes List. The product guide points longer access needs to restricted-key access policies, with no example verifying access after that window (product guide raw lines 118–128).

## Testing and examples

The test Authorization helper can set a wallet and returns a token reference, but the simulated Token has incomplete fields, including omitted `network_data`, and is not reused on later test authorizations. The product guide also illustrates manual wallet verification, suspicious merchant token review, and device monitoring. The suspicious merchant example uses different token IDs in the event and retrieval request, leaving it illustrative (raw lines 130–134, 140–233 and 235–306).

## Raw Sources

- [[raw/stripe-issuing-controls-token-management-2026-11-07|November 7, 2026 capture]]
