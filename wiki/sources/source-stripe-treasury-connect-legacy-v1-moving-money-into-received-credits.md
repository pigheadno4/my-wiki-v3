---
title: "Stripe — Moving money into financial accounts with ReceivedCredit objects"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/into/received-credits"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-into-received-credits-2026-12-29.md"
  - "stripe-treasury-connect-legacy-v1-moving-money-into-received-credits-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## December 29, 2026 · Moving money using ReceivedCredit objects

Stripe creates a `ReceivedCredit` on the receiving financial account when funds arrive. The legacy Treasury for platforms v1 guide directs new integrations away from v1 and points to v2.

- Senders use routing and account numbers for ACH, US domestic wire or RTP, or a financial account ID between financial accounts. Stripe links the originating flow when the platform can see both accounts. A declined credit has status `failed`, a `failure_code` and no Transaction (L13–L15, L46–L49, L90–L102).
- Any financial account with active `financial_addresses.aba` can receive RTP credits using its ACH routing and account numbers. RTP settles within seconds around the clock, including weekends and bank holidays. The balance increase and Transaction post on receipt. RTP credits are final, with `reversal_details.restricted_reason` set to `network_restricted` and `reversal_details.deadline` set to `null`. A `CreditReversal` attempt returns an error (L147–L152).

> [!warning] Contradiction
> The ACH test example describes both an external bank origin and a same-platform `OutboundPayment`. Its request supplies neither the external `initiating_payment_method_details` specified in the instructions nor an `OutboundPayment` reference, leaving the simulated origin unclear (L156–L168).

The November 7, 2026 retrieval example showed `object` as `received_credit` and used `received_payment_method_details` (L37, L53). On December 29, 2026 it showed `treasury.received_credit` and `initiating_payment_method_details` (L37, L53), matching the field name already used in the external-bank test instructions (both L156). Other edits standardized example account identifiers and quoting (both L26, L138–L139, L163–L164, L174). Neither capture documents a runtime migration. RTP finality, failure handling and webhook names were unchanged (both L46–L49, L147–L152, L195–L198).

Evidence — [[raw/stripe-treasury-connect-legacy-v1-moving-money-into-received-credits-2026-12-29|Moving money using ReceivedCredit objects, December 29]] · December 29, 2026 · Retrieve a ReceivedCredit L19–L30, L37–L53, L90–L112 · List ReceivedCredits L118–L143 · Real-Time Payments credits L147–L152 · Test ReceivedCredits L156–L188 · ReceivedCredit webhooks L193–L198

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how legacy Treasury for platforms v1 recorded incoming funds on connected accounts, including Real-Time Payments (RTP) credits. It warned against building new v1 integrations and pointed to Treasury for platforms v2 (L5–L13).

## Key takeaways and detail locators

- Stripe created a `ReceivedCredit` on the receiving financial account. Senders could use routing and account numbers for ACH, US domestic wire or RTP, or a financial account ID for transfers between financial accounts. The guide described a source `OutboundPayment` on the `stripe` network for transfers from another financial account (L13–L15).
- Stripe linked the originating flow through `linked_flows.source_flow` when the platform could see both accounts. The response and filter examples illustrated `outbound_payment` and `payout` without establishing an exhaustive list (L90–L102, L126–L129).
- The connected-account retrieval example used `GET /v1/treasury/received_credits` with the credit ID appended and `expand[]=transaction` in the query. Listing required the `financial_account` query parameter and supported filters for status and source flow type (L19–L30, L116–L143).
- Credits started in `succeeded` on approval or `failed` on decline. A decline created no Transaction and exposed the reason in `failure_code`. The guide distinguished the `treasury.received_credit.created` webhook from `treasury.received_credit.succeeded` and `treasury.received_credit.failed` events for status changes (L46–L49, L191–L198).
- Any financial account with active `financial_addresses.aba` could receive RTP credits at its ACH routing and account numbers. RTP settled within seconds around the clock, including weekends and bank holidays, with no cutoff or business-day delay. The balance increase and Transaction posted when Stripe received the transfer (L145–L151).
- RTP credits were final on arrival. `reversal_details.restricted_reason` was `network_restricted`, `reversal_details.deadline` was `null`, and attempting to create a `CreditReversal` returned an error (L152).
- For an external bank transfer simulation, the guide directed users to send external account details in `initiating_payment_method_details` and select `ach`, `us_domestic_wire` or `rtp` in the body of `POST /v1/test_helpers/treasury/received_credits` (L154–L156).

> [!warning] Contradiction
> The test example described both an external bank account and an `OutboundPayment` between two financial accounts on the same platform. Its ACH request supplied neither `initiating_payment_method_details` nor an `OutboundPayment` reference, leaving the intended origin unclear (L156–L168).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-into-received-credits-2026-12-29|December 29, 2026 · Moving money using ReceivedCredit objects]]

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-into-received-credits-2026-11-07|treasury/connect/legacy/v1/moving-money/into/received-credits · 2026-11-07]]
