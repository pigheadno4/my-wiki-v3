---
title: "Stripe — Treasury for platforms money movement timelines"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/money-movement/timelines"
raw_files:
  - "stripe-treasury-connect-money-movement-timelines-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 Treasury for platforms guide described how payment networks, banking partners, submission cutoffs and payout eligibility affected expected arrival and settlement times. It linked to v2 preview references for `expected_arrival_date` without specifying one API version for the entire guide (L7–L9, L32–L39, L133–L143).

## Key takeaways and detail locators

- **Outbound payments and transfers.** Standard ACH requests processed before cutoff went to the banking partner that day, with expected receiving-bank arrival in 1–2 business days. Same-day ACH requests received before cutoff and domestic wires processed before cutoff had same-business-day arrival estimates. The `stripe` network posted immediately with arrival within 30 minutes, including outside business hours. After cutoff, processing moved to the following business day, with same-day ACH arrival by that day's end (L11–L17, L37–L39).
- **Recipient estimates.** The separate US payout table listed typically 2–3 business days for standard `bank_accounts.local`, typically one business day for `bank_accounts.wire` and immediate arrival for instant `cards`. Outside the US, standard payouts typically took 1–7 days, with capability and timing varying by country (L23–L28).
- **Submission and settlement.** The guide identified tracking details as the best indication of network submission. Processing meant the partner bank submitted the transaction to the network. Federal Reserve settlement at the receiving institution could differ from the actual recipient deposit time. `expected_arrival_date` was an estimate subject to delays (L21, L30–L37).

> [!warning] Contradiction
> The guide defined receipt of tracking details as settlement confirmation, generally implying destination deposit (L34–L35). Direct FedACH tables showed tracking before Federal Reserve settlement, including 10:45 am tracking and 1:00 pm settlement for the first same-day window. The guide did not reconcile these timings (L71–L83).

- **Legacy ACH and wires.** Same-day ACH cutoffs were 7:45 am, 12:15 pm and 1:45 pm ET. The last window showed tracking at 2:00 am the next day. Standard ACH had an 8:30 pm ET cutoff, processing no earlier than T+1 and tracking usually at T+2. The wire table listed an 8:00 am–5:00 pm ET submission window, same-day processing and tracking usually within an hour of processing (L41–L61, L89–L95).
- **Direct FedACH private preview.** Originated ACH credit outflows required separate access requested through a Stripe representative. Same-day cutoffs were 9:30 am, 1:45 pm and 3:45 pm ET, with recipient-institution settlement at 1:30 pm, 5:00 pm or the institution's processing-day end, respectively, in local time. Future-dated ACH had an 11:50 pm ET cutoff, tracking within 15 minutes of each listed transmission batch, Federal Reserve settlement at 8:30 am ET the next business day and recipient-institution settlement at 9:00 am local time that day. The tables give each processing and tracking window (L63–L87).
- **Inbound ACH.** Default-speed requests processed before cutoff went to the partner that business day, otherwise the next business day. Expected financial-account arrival was the morning of the fourth business day after partner submission if no returns intervened. Same-day requests went to partners that day. The guide described arrival in the originating account on the same day before the partner cutoff or the following business day after it (L97–L103).
- **Inbound partner cutoffs.** Evolve listed 7:00 pm ET for ACH and noon ET for same-day ACH. Fifth Third Bank listed 8:30 pm and 1:00 pm ET respectively. The weekday table gives expected arrival dates for submissions before cutoff (L105–L120).
- **Received credits and debits.** Stripe processed externally initiated movements on notification, with completion dependent on the originating institution. ACH availability was same day or next business day. Wires received by the federal wire network during a business day were typically available the next business morning. The `stripe` network posted immediately with arrival expected within minutes. Card capture typically occurred within 24 hours of authorization approval, though some companies could capture up to 30 days after authorization (L122–L131).
- **Automatic payouts.** All platforms using Treasury for platforms had access to standard automatic payouts from Stripe Payments to a financial account, measured from the transaction at T+2 for cards and slower for ACH. Platforms approved through a risk review could use T+1 automatic payouts for connected accounts across all payment types, including ACH, measured from the transaction (L133–L137).
- **Manual payouts.** Standard T+1 payouts required settled funds in the `available` payments balance. Platforms granted faster payouts could use the connected account's `instant_available` balance for T+0 manual payouts to its financial account within an hour, including nights, weekends and holidays (L139–L143).
- **Top-ups.** Connect platforms could fund an existing platform account balance from a financial account by verifying routing and account numbers. The guide linked to a separate top-up settlement schedule without giving the times (L145–L149).
- **Same-day ACH limit.** Stripe rejected individual same-day ACH transactions above 1,000,000 USD and directed larger transactions to standard ACH. If ACH operators suspected evasion, including splitting one large transaction, they processed the transactions for next-day settlement in the next available window (L151–L157).

> [!warning] Contradiction
> In the November 7, 2026 captures, the [[source-stripe-treasury-connect-legacy-v1-moving-money-payouts|legacy v1 payouts guide]] says standard manual payouts generally arrive within two hours and instant manual payouts within 30 minutes for platforms with faster payouts enabled. The [[source-stripe-treasury-connect-legacy-v1-money-movement-timelines|legacy v1 timing guide]] and the current timing guide give one business day for standard and within an hour for eligible instant payouts. The standard estimates disagree. The instant windows overlap. These guides do not establish a single delivery time.

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-money-movement-timelines-2026-11-07|treasury/connect/money-movement/timelines · 2026-11-07]]
