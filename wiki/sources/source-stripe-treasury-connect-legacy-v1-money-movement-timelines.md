---
title: "Stripe — Treasury for platforms v1 money movement timelines"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/money-movement/timelines"
raw_files:
  - "stripe-treasury-connect-legacy-v1-money-movement-timelines-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide documented network schedules, bank partner cutoffs, payout access and same-day ACH limits for legacy Treasury for platforms v1. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L9–L13).

## Key takeaways and detail locators

- For `OutboundPayment` and `OutboundTransfer`, standard ACH requests processed before cutoff went to the banking partner that day, with expected receiving-bank arrival in one to two business days. Same-day ACH requests received before cutoff arrived that business day. Domestic wires processed before cutoff were expected that business day. The `stripe` network posted immediately and delivered within 30 minutes, including outside business hours (L15–L21).
- The submission cutoff applied to the sender. Processing meant the partner bank submitted the transaction to the network. Tracking details indicated Stripe had received settlement confirmation, subject to complications at the receiving institution. They were the best evidence of network submission because v1 `OutboundPayment` lacked a precise submission status. Both outbound objects exposed an estimated `expected_arrival_date`. Late requests processed the following business day, with late same-day ACH due by that day's end (L25–L35).
- The outbound schedules listed submission cutoff, processing and tracking receipt in that order, all in ET. Same-day ACH windows were 7:45 am → 8:50 am → 12:45 pm, 12:15 pm → 1:20 pm → 4:15 pm, and 1:45 pm → 2:50 pm → 2:00 am the next day (L37–L45). Standard ACH had an 8:30 pm cutoff, processing every one to two hours between 9:30 am and midnight on T+1, and tracking at 5:00 am on T+2 (L47–L55). Wires had an 8:00 am–5:00 pm submission window, same-day processing and individual tracking usually within an hour of processing (L57–L63).
- Default-speed ACH `InboundTransfer` requests processed before cutoff went to the partner that business day, otherwise the following business day. Funds were expected in the financial account on the morning of the fourth business day after partner submission if no returns intervened. The guide illustrated expected arrivals by submission weekday (L65–L69, L80–L88).
- Same-day inbound requests went to partners that day. The guide described arrival in the “originating account” that day before cutoff or the following business day after cutoff. It left the meaning of “originating account” unresolved. Evolve's standard and same-day ACH cutoffs were 7:00 pm and noon ET respectively. Fifth Third Bank's were 8:30 pm and 1:00 pm ET (L71–L78).
- Stripe processed externally initiated `ReceivedCredit` and `ReceivedDebit` transactions on notification. Completion depended on the originating institution. ACH was available the same or following business day. Wires received by the federal wire network during a business day were typically available the following business morning. RTP was available immediately around the clock, including weekends and bank holidays, settled within seconds and was irreversible on arrival. The `stripe` network posted immediately with arrival expected within minutes. Card capture usually occurred within 24 hours of authorization approval, though some companies could capture up to 30 days after authorization (L90–L100).
- All platforms in scope had standard automatic payouts from Stripe Payments to a financial account, measured from the transaction at T+2 for cards and slower for ACH. Platforms could request a risk review through treasury-support@stripe.com. Approval enabled T+1 automatic payouts for connected accounts across payment types, including cards and ACH, measured from the transaction without waiting for standard settlement (L102–L110).
- Standard manual payouts took one business day and required settled funds in the `available` payments balance. Faster-payout approval also enabled instant manual payouts from the connected account's `instant_available` balance to its financial account within an hour, including nights, weekends and holidays (L112–L118).
- Connect platform users could top up an existing Stripe platform account balance from a financial account by verifying routing and account numbers. The guide deferred settlement timing to [Top-ups settlement timing](https://docs.stripe.com/connect/top-ups.md#settlement-timing) (L120–L124).
- Stripe rejected individual same-day ACH transactions above 1,000,000 USD and directed larger transactions to standard ACH. ACH operators monitored suspected evasion, including splitting a single large transaction. Suspected attempts went into the next available processing window for next-day settlement (L126–L132).

> [!warning] Contradiction
> In the November 7, 2026 captures, the [[source-stripe-treasury-connect-legacy-v1-moving-money-payouts|legacy v1 payouts guide]] says standard manual payouts generally arrive within two hours and instant manual payouts within 30 minutes for platforms with faster payouts enabled. The legacy v1 timing guide and the [[source-stripe-treasury-connect-money-movement-timelines|current timing guide]] give one business day for standard and within an hour for eligible instant payouts. The standard estimates disagree. The instant windows overlap. These guides do not establish a single delivery time.

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-money-movement-timelines-2026-11-07|treasury/connect/legacy/v1/money-movement/timelines · 2026-11-07]]
