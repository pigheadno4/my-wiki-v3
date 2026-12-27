---
title: "Stripe — Cross-border payouts and automatic transfer rules"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/examples/cross-border-and-automatic-transfer-rules"
raw_files:
  - "stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 Treasury for platforms sandbox example showed how a Connect platform could automate transfers of rental income into a property manager’s financial account and initiate a GBP-to-NOK payment to a Norwegian landlord. It used v2 preview APIs alongside v1 PaymentIntents and balance settings. The example required a sandbox with Treasury for platforms access and its test API keys for all requests (L7–L20, L127–L140, L165–L194, L465–L488).

## Key takeaways and detail locators

- The platform requested `merchant` and `money_manager` configurations for the property manager. The initial response showed restricted GBP storage capabilities. The platform could collect onboarding information itself or use a Stripe-hosted account link, then confirm capability activation through the money manager capability status webhook (L22–L29, L95–L109, L113–L123).
- The platform used the manager’s `Stripe-Context` to create the storage financial account and simulated rental income with a confirmed test PaymentIntent. Automatic transfers required scheduled payouts. The example selected daily payouts and `transfer_all` for GBP from the manager’s payments balance to the financial account. The `v2.money_management.received_credit.created` event indicated movement had started. The platform then listed financial accounts to verify balances (L125–L140, L165–L177, L180–L203).
- The platform created the Norwegian landlord as a recipient account under the property manager. It used both account IDs in `Stripe-Context` for recipient onboarding and payout method setup, checked that recipient capabilities were active, and used an `OutboundSetupIntent` to add the Norwegian bank account (L229–L247, L313–L329, L357–L391).
- The cross-border `OutboundPayment` required an `OutboundPaymentQuote` with estimated fees and exchange rates. The platform supplied the manager’s financial account, the recipient, the payout method and the quote in the payment request. The quote and payment requests used `2026-10-28.preview`. The sandbox payment response showed `processing` with no posting timestamp (L395–L418, L463–L489, L513–L526).

> [!warning] Contradiction
> The UK/GBP scenario conflicted with the US identity and USD default in the manager request and the US/USD storage account creation example. The later balance showed GB/GBP (L9, L37, L86, L127–L161, L210–L221). The PaymentIntent prose specified `Stripe-Context`, while the command used `Stripe-Account` (L167–L174). The recipient’s local bank capability appeared active with no requirement entries, yet the deadline summary remained `past_due` (L338–L352).
>
> The September 9, 2025 quote showed a five-minute FX lock and raw debit and credit values of 10250 GBP and 130000 NOK. The October 1 payment response showed 10000 GBP and 131129 NOK. The request described rental remittance, while the response said “Streamer earnings” (L431–L456, L487–L509, L520–L526). These samples did not establish one completed payment, guaranteed pricing or live eligibility.

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules-2026-11-07|treasury/connect/examples/cross-border-and-automatic-transfer-rules · 2026-11-07]]
