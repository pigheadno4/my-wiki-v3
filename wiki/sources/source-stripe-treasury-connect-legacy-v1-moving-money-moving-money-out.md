---
title: "Stripe — Moving money out of Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/moving-money-out"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-moving-money-out-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described how funds could leave a financial account in legacy Treasury for platforms v1. Stripe warned against building new v1 integrations because v1 lacked many features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md) (L5–L18).

## Key takeaways and detail locators

- An `OutboundPayment` sent funds to a third party’s external or financial account through ACH, wire or the Stripe network. An `OutboundTransfer` sent funds to the same connected account’s external account through ACH or wire, or moved funds between financial accounts associated with that connected account (L15–L16).
- Stripe Issuing card transactions used card networks. An external account owner could initiate an ACH pull from the financial account, recorded as a `ReceivedDebit` (L17–L18).
- The guide used `SetupIntent` endpoints to create bank account `PaymentMethods` for both attachment types. Customer attachment supported third-party payments and paired with `PaymentIntent` and `OutboundPayment` requests. Stripe account attachment supported a company’s own external bank account and paired with `InboundTransfer` and `OutboundTransfer` requests (L24–L29).
- Destinations could reject either outbound flow over `ach` or `us_domestic_wire`. A `CreditReversal` could also return an `OutboundPayment` over `stripe`. On return, the outbound object entered `returned`, Stripe created a transaction to restore funds to the source financial account and triggered `treasury.outbound_transfer.returned` or `treasury.outbound_payment.returned` (L35).
- Stripe recommended allowing up to three business days for standard ACH processing. Once funds reached the network, the sender could share `tracking_details[ach][trace_id]` from either outbound object with the receiving bank (L39–L43).
- Domestic wires originating at Evolve used FedWire. Wires originating at Fifth Third used CHIPS only if the receiving bank accepted CHIPS and the wire was sent during CHIPS operating hours. Otherwise, Fifth Third used FedWire (L47).
- For FedWire, the guide identified `tracking_details[us_domestic_wire][imad]` and `tracking_details[us_domestic_wire][omad]`. For CHIPS, `tracking_details[us_domestic_wire][chips]` held the System Sequence Number. The receiving bank could use these identifiers to trace the wire (L49–L51).
- `tracking_details` could populate at any time after submission to Stripe’s partner bank once the transaction was no longer cancelable. Updates triggered `treasury.outbound_payment.tracking_details_updated` or `treasury.outbound_transfers.tracking_details_updated` (L53).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-moving-money-out-2026-11-07|treasury/connect/legacy/v1/moving-money/moving-money-out · 2026-11-07]]
