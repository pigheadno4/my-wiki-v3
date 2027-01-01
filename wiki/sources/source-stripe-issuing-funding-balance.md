---
title: "Stripe Issuing — Issuing balance funding"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/funding/balance"
raw_files:
  - "stripe-issuing-funding-balance-2026-12-29.md"
  - "stripe-issuing-funding-balance-2026-11-07.md"
tags: [stripe, issuing, funding, balance, top-ups, payouts]
---

## December 29, 2026 · Issuing balance

For fiat-funded Stripe Issuing programs, use the `issuing` object from Retrieve Balance to track funds available for card spend. To track pending top-ups, use List Top-ups with `status=pending`.

- Push funds from your external bank using reusable currency-specific instructions. Funds become available on receipt. US preview wires must originate at US banks. International wires are returned to the sender’s account, which can take up to three business days. Create Funding Instructions requires an activated Euro area or UK account (lines 17–49, 61–67, 159–165).
- Transfer up to your available Stripe balance instantly around the clock in the US or in one business day in the UK and Euro area. US-only bank pull top-ups can take up to five business days. Pending transfers and pulls are unavailable for spend. To pay out available funds, set `source_balance=issuing` (lines 244–260, 262–288, 338–348).

On November 7, 2026, Retrieve Balance prose included available and pending Issuing funds (line 307). On December 29, 2026, it describes available funds alone (line 294). Both non-live examples show only `issuing.available` within `issuing`, and both guides direct readers to List Top-ups with `status=pending` (November lines 328–349, December lines 315–336). December also makes amount entry and external-bank initiation explicit for Euro area SEPA and UK FPS, CHAPS or Bacs transfers (November lines 53–66, 157–170, December lines 53–59, 150–157). The US pull example changes only the description date from November 6 to December 29, 2026 (November lines 292–301, December lines 279–288).

Evidence — [[raw/stripe-issuing-funding-balance-2026-12-29|Issuing balance, December 29]] · Push funding, lines 17–67 and 148–165. Track your Issuing balance, lines 290–336. Payouts and notifications, lines 338–357.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes fiat funding for an Issuing balance reserved for card spend, separate from earnings, payouts, and balances for other products. The guide points stablecoin-funded programs to separate wallet documentation. See [[stripe-issuing#Funding]] and the [[source-stripe-api-issuing-funding-instructions#Overview|Funding Instructions API]] (balance guide raw lines 5–21).

## Push funding and regional rails

The guide describes reusable bank details unique for a currency. The push top-up becomes available when the receiving account gets the funds, so rail arrival timing is separate from when a received amount is available. The table and examples give these dated details (raw lines 17–49, 53–70, 155–174):

| Region and rail | Timing in the guide | Maximum in the guide |
| --- | --- | --- |
| US preview domestic wire | A few minutes to one business day | Bank-dependent |
| US ACH credit transfer | Several hours to several business days | Bank-dependent |
| Euro area SEPA Credit Transfer | About a day | 999,999,999.99 EUR |
| UK FPS | About one hour | 1 million GBP |
| UK CHAPS | About one hour | No upper limit listed |
| UK Bacs | Two to three business days | 20 million GBP |

The US preview wire instructions exclude wires from banks outside the US. A return to the sender can take up to three business days. The Euro area and UK sections describe Dashboard push funding. The guide limits its Create Funding Instructions API to activated Euro area or UK accounts. The UK guide describes CHAPS in the Dashboard, while its non-live API fixture lists only Bacs and FPS (raw lines 36–49, 53–110, 155–213).

> [!warning] Contradiction
> The separate [[source-stripe-issuing-connect-funding#Bank funding and sandbox simulation|Connect funding guide]] lists EUR as the supported SEPA currency and prints a maximum of **999,999,999.99 GBP** in its EU rows. The direct balance guide prints **999,999,999.99 EUR**. The captures leave the discrepancy unresolved (direct raw line 27 and Connect raw lines 116, 217 and 318).

The separate [[source-stripe-api-issuing-funding-instructions-fund|Fund test helper]] simulates one new transfer per call. Supply a positive integer in the smallest currency unit and its currency. The simulated funds are added to the test Issuing balance (balance guide raw lines 113–124, 215–226).

## Internal transfer and US pull top-up

- A transfer from main Stripe balance can use only the available amount. The guide describes instant 24×7 availability in the US, and one business day in the UK and Euro area. The Dashboard itemizes funding by `source_type`, and pending transfers remain unavailable in the Issuing balance (raw lines 257–273).
- The US-only pull top-up debits an external bank account. The API example sets `destination_balance=issuing`. The guide states it can take up to five business days for availability, and pending top-ups are not credited to the Issuing balance (raw lines 275–301).

## Readback, payout, and alerts

Read the `issuing` field from Balance Retrieve. The guide says it covers available and pending Issuing funds, but the non-live fixture shows only `issuing.available`. It separately directs users to List Top-ups with `status=pending`. The [[source-stripe-api-balance-balance-object#Other balance fields|Balance object]] describes the nullable Issuing balance. Pay out available Issuing funds using `source_balance=issuing` (balance guide raw lines 303–361).

The settings described in the guide support an email alert below a fixed balance or below a configured ratio of the balance to rolling spend over the previous 24 hours (raw lines 363–370).

## Raw Sources

- [[raw/stripe-issuing-funding-balance-2026-12-29|December 29, 2026 · Issuing balance]]

- [[raw/stripe-issuing-funding-balance-2026-11-07|November 7, 2026 capture]]
