---
title: "Stripe Issuing — Post-fund your integration with Dynamic Reserves"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/funding/post-fund-with-dynamic-reserves"
raw_files:
  - "stripe-issuing-funding-post-fund-with-dynamic-reserves-2026-12-29.md"
  - "stripe-issuing-funding-post-fund-with-dynamic-reserves-2026-11-07.md"
tags: [stripe, issuing, funding, credit]
---

## December 29, 2026 · Post-fund your integration with Dynamic Reserves

A Connect platform or Direct card program can post collateral and pay Stripe for accrued spend after network capture. To withdraw reserve funds, the December 29, 2026 guide specifies `/v1/payouts` with `source_balance=issuing_credit_reserved`.

- Reserve changes adjust exposure in real time. Only the fixed portion of the maximum exposure limit carries Stripe’s T+2 business-day delay at 20:00 UTC. After a withdrawal, keep the current exposure limit strictly greater than the magnitude of the negative Issuing balance and top up the reserve if necessary (lines 71–94, 140–149).
- The immediate payout webhook reflects the reserve balance change. `issuing_credit_policy.updated` reports revised limits. The payout example allows extra time for wire disbursement on Mondays or after holiday weekends (lines 509–532, 581).

The earlier November summary incorrectly described equality as unresolved. Stripe immediately begins declining authorizations when spend meets or exceeds the maximum exposure limit. The examples describing spend above the limit do not exclude equality (November 7, 2026, lines 46–50, 640–642 and December 29, 2026, lines 46–50, 639–641).

> [!warning] Contradiction
> The guide instructs callers to use `issuing_credit_beta=v2` on all Dynamic Reserves API requests, but both transaction lookup examples use `issuing_credit_beta=v1` (lines 15, 224, 264).

On November 7, 2026, the payout prose named `v1/payout` and the example called `/v1/payouts`, both with `source_type=issuing_credit_reserved` (lines 497–506). On December 29, 2026, both specify `/v1/payouts` with `source_balance=issuing_credit_reserved` (lines 497–506). The transaction examples moved from `2026-10-28.preview` to `2026-12-16.preview`. The decline examples changed the object label from `issuing_authorization` to `issuing.authorization` while retaining `issuing_authorization.created` (November lines 224, 264–265, 618–647 and December lines 224, 264–265, 617–646).

Evidence — [[raw/stripe-issuing-funding-post-fund-with-dynamic-reserves-2026-12-29|Post-fund your integration with Dynamic Reserves, December 29]] · December 29, 2026, lines 15–32, 71–100, 140–210, 212–266, 298–302, 495–532, 581–658

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes dynamic reserve funding for a platform or Direct [[stripe-issuing#Funding|Issuing card program]]. The program can post-fund accrued spend after network capture and use its reserve to vary exposure limits in real time. The guide identifies the typical payment deadline as 20:00 UTC. See [[source-stripe-issuing-funding-post-fund|ordinary post-funding]] for the companion guide and [[source-stripe-issuing-credit-connect-credit-setup|connected-account credit setup]], [[source-stripe-issuing-credit-manage-credit-terms|credit terms]] and [[source-stripe-issuing-credit-manage-account-obligations|account obligations]] for the separate platform-to-business relationship (raw lines 9–32).

## Program CreditPolicy and exposure tiers

Stripe sets the program `CreditPolicy` for aggregate connected-account spend or a single Direct account. The current exposure limit is the lesser of `funded_reserve_amount × reserve_multiplier_decimal` and the maximum exposure limit. The guide describes the maximum as a Stripe-set fixed value plus the funded reserve. The policy also supplies the exposure limit currency. Spend above the funded reserve incurs a credit usage fee, and the guide’s example assigns a higher emergency capital fee between the current and maximum limits. Stripe says to treat the additional capacity as emergency capital. The capture gives illustrative thresholds (raw lines 34–50).

Stripe describes a T+2 business-day delay at 20:00 UTC for its policy changes and exposes the timestamp at `credit_policy.upcoming_attributes.effective_at`. For the maximum exposure limit, the delay applies only to its fixed portion. Reserve changes alter the maximum dynamically in real time. The guide’s general Dynamic Reserves instruction names `issuing_credit_beta=v2`. The illustrated `GET /v1/issuing/credit_policy` uses `2024-06-20; issuing_credit_beta=v2`. The transaction filter examples below use a different version and beta, and some other fixtures omit the version header (raw lines 16, 52–94, 224, 264, 330–337, 383–386 and 501–515).

## Program obligations and payment

Every morning the guide says Stripe emits `issuing_funding_obligation.updated` for the program obligation owed to Stripe. Stripe generates obligations daily, including weekends and holidays. Sum `amount_outstanding` across `unpaid` and `past_due` obligations. Weekday obligations fall due that day, and weekend or holiday obligations fall due the next business day. Refer to each obligation’s `due_at` for payment timing. The guide lists same-day wires using [[source-stripe-api-issuing-funding-instructions#Overview|Funding Instructions]] for the Issuing balance, instant US payments balance transfers through the Dashboard or API (contact Stripe for API access), and US carryforward of prefunded or overfunded Issuing funds. It separately says EMEA charge-card users cannot prefund Issuing, and a positive Issuing balance moves to the reserve (raw lines 96–121 and 151–174).

Full payment changes status to `paid`. Partial payment updates the amounts and leaves the example `unpaid`. After a missed deadline Stripe draws from the reserve. A sufficient draw pays the obligation in full. Insufficient reserve leaves it `past_due` with `grace_period_ends_at` at 20:00 UTC on the next business day. The late-payments section says Stripe charges the late payment fee stated in the contract if the obligation becomes past due. The reserve section says an obligation that becomes past due with insufficient reserve might incur a late fee. Repeated late payments can lead to additional penalties, including a lower exposure limit. The late-payment bullets use the shorthand `FundingObligation.updated`. The payment and reserve sections explicitly show `issuing_funding_obligation.updated` (raw lines 119–149, 174–210 and 298–302).

To find contributing Issuing transactions, the examples use `GET /v1/issuing/transactions` with `2026-10-28.preview; issuing_credit_beta=v1`. Direct uses `funding_obligation_for_account`. Connect platforms set `Stripe-Account` to a connected account ID and use `funding_obligation_for_platform` for a platform obligation, or `funding_obligation_for_account` when the connected account obligation is known (raw lines 212–295).

## Reserve funding, balance, draws, and payouts

Stripe holds the reserve as collateral. Its bank-transfer funding instructions specify `destination_balance=issuing_credit_reserved`, distinct from funding the Issuing balance. The guide describes accepted wire or ACH credits and the `topup.succeeded` and `issuing_credit_policy.updated` notifications when funds arrive. The Balance API shows `issuing_credit_reserved`. The reserve draw example tracks `amount_paid_from_reserve`, a BalanceTransfer from the reserve to Issuing, and corresponding outbound and inbound BalanceTransactions (raw lines 298–302 and 324–493).

The payout example uses `POST /v1/payouts` with `source_type=issuing_credit_reserved`. Stripe immediately sends a webhook indicating the reserve balance reflects the created payout. The guide leaves that event unnamed and separately identifies `issuing_credit_policy.updated` for recalculated exposure. The example describes wire disbursement by the end of the same business day for Tuesday through Friday requests before 10:00 UTC, and likely by the end of the next business day after cutoff. For Monday or post-holiday-weekend requests, even before 10:00 UTC, it describes wire disbursement by the end of the day after the next business day (raw lines 495–582).

## Available spend, declines, and notifications

The guide calculates a display value for available credit as maximum exposure limit plus the Issuing balance, which can be negative. Past-due obligations beyond the grace period can trigger declines. The `issuing_authorization.created` examples record `approved=false`, `status=closed` and [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|request history]] reasons `past_due_funding_obligation_to_stripe` or `platform_exposure_limit_exceeded`. The maximum-limit section says declines begin when spend meets or exceeds the limit. The numerical example and a following sentence instead describe declines above the limit. The capture leaves exact equality unresolved (raw lines 46–50 and 584–659).

The guide lists mandatory emails for Stripe-initiated reserve withdrawal, an insufficient-reserve past-due obligation and a negative Issuing balance exceeding 90% of the maximum exposure amount. It also documents an optional configurable percentage threshold on current exposure (raw lines 662–670).

## Raw Sources

- [[raw/stripe-issuing-funding-post-fund-with-dynamic-reserves-2026-12-29|December 29, 2026 · Post-fund your integration with Dynamic Reserves]]

- [[raw/stripe-issuing-funding-post-fund-with-dynamic-reserves-2026-11-07|November 7, 2026 capture]]
