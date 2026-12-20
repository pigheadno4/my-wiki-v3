---
title: "Stripe stablecoin-backed Issuing authorization holds for reserves and fees"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/bridge-stablecoin-cards/hold-details"
raw_files:
  - "stripe-issuing-bridge-stablecoin-cards-hold-details-2026-11-07.md"
tags: [stripe, issuing, stablecoins, holds, fees]
---

## Overview

[[stripe|Stripe]] describes wallet withdrawals at authorization for stablecoin-backed cards, before final capture and settlement. The hold consists of the network amount, an applicable reserve, and estimated program-configured fees. Both `hold_amount` and `hold_amount_details` require a preview API version according to the guide, which links to `2026-08-26.preview`. Reserve, estimated fee and its per-fee breakdown are nullable when their corresponding amounts do not apply (raw lines 9–25).

- Read `pending_request.hold_amount` and `pending_request.hold_amount_details` in `issuing_authorization.request`.
- Read the corresponding `request_history` fields on the Authorization and in `issuing_authorization.created` and `issuing_authorization.updated`.

See [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization pending request and history]] and [[stripe-issuing#Authorizations and transactions|Issuing authorization and capture]] (raw lines 11–25).

## Reserves and fee reversals

The guide lists 20% reserves for restaurants and drinking places for US cardholders only, and separate 20% rows for taxi/limousine and car/truck rental. The reserve scales with signed changes for increments and partial reversals in the worked example. Automated fuel dispensers use a network-required top-up on the status check when applicable. The completion example releases that reserve as the actual amount arrives (raw lines 56–86).

Domestic and international transaction fees may be fixed or percentage-based. The FX fee is percentage-based. Qualifying transaction and FX fees can apply together when configured. Partial reversals return the percentage on the reversed amount and retain the fixed fee. Full reversals return the fixed fee too (raw lines 88–111).

The first restaurant fixture shows a USD 2.90 estimate and a USD 122.90 hold under stated fee terms of USD 0.50 plus 2% on a USD 100 authorization. Those terms compute to USD 2.50, as the separate fee fixture shows. The capture does not reconcile the figures (raw lines 27–49 and 104–111).

## Settlement reconciliation

At settlement the final fee is based on the captured amount. Stripe records an immutable, append-only FeeEntry per applied fee rule for the settled transaction. Request-time estimates are per request and can be superseded by increments or reversals. The `2026-08-26.preview` FeeEntries list example filters `incurred_by` using the Issuing Transaction ID and sets `Stripe-Context` to the account that holds the cardholder (raw lines 113–132).

## Raw Sources

- [[raw/stripe-issuing-bridge-stablecoin-cards-hold-details-2026-11-07|November 7, 2026 capture]]
