---
title: "Stripe Issuing — Postfund your integration"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/funding/post-fund"
raw_files:
  - "stripe-issuing-funding-post-fund-2026-12-29.md"
  - "stripe-issuing-funding-post-fund-2026-11-07.md"
tags: [stripe, issuing, postfunding, funding-obligations, reserves]
---

## December 29, 2026 · Postfund your integration with Stripe

Connect platforms and Direct users can fund captured card spend after their Issuing balance goes negative within Stripe’s program exposure limit. They must be able to send bank wires and first post the program’s `required_reserve_amount` in an account owned and controlled by Stripe.

- Stripe controls the program `CreditPolicy` separately from connected-account policies. Postfunding leaves connected-account relationships unchanged. Stripe posts obligations daily, including weekends and holidays. Sum `amount_outstanding` across `unpaid` and `past_due` obligations and pay by each `due_at`, usually 20:00 UTC. Weekday obligations are due that day, except that weekend and holiday obligations fall due the next business day (lines 9–32, 109–128).
- Missing the deadline incurs the contractual late fee. Stripe draws on the reserve, which can lead to a lower exposure limit or higher reserve requirement. An insufficient draw leaves the original obligation `past_due`. Restore `required_reserve_amount` using the same reserve `FundingInstruction` by the separate reserve obligation’s `due_at` (lines 100–105, 256, 367–388, 452).

> [!warning] Contradiction
> Stripe says authorization declines begin when the reserve obligation becomes `past_due`. It also describes declines if spending continues without replenishment after a grace period, usually 24 hours following a draw. The guide does not reconcile these timings. For general overdue obligations, Stripe specifies declines beyond `grace_period_ends_at` (lines 500, 518, 536, 558).

On November 7, 2026, the replenishment instruction used `reserve_amount` while setup and decline guidance used `required_reserve_amount`. On December 29, 2026, all three use `required_reserve_amount`. The reserve funding instructions and deadline stayed the same (both captures, lines 260, 452, 558). Transaction examples moved from `2026-10-28.preview` to `2026-12-16.preview` and revised ID placeholders. Decline examples changed `object` from `issuing_authorization` to `issuing.authorization` while retaining the event name and decline reasons (both captures, lines 175–246, 536–572).

Evidence — [[raw/stripe-issuing-funding-post-fund-2026-12-29|Postfund your integration with Stripe, December 29]] · December 29, 2026, lines 9–32, 100–166, 168–246, 254–286, 365–388, 450–500 and 516–572.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes postfunding captured Issuing spend for Connect platforms and Direct users. Stripe permits a negative Issuing balance within program limits and the program funds Stripe after capture. Before postfunding, the program must have the ability to send bank wires and post the Stripe-held collateral at the `required_reserve_amount` in its program CreditPolicy. See [[stripe-issuing#Funding]] and the [[source-stripe-issuing-credit-connect-credit-setup|separate connected-account CreditPolicy flow]]. The guide says postfunding leaves the platform’s relationship with connected accounts intact (raw lines 9–32, 254–260).

## Program policy, daily obligations, and payment

- Stripe controls the program CreditPolicy. It defines aggregate exposure beyond prefunded balances across connected accounts or the Direct account, the minimum required reserve, and a one-day credit period. The separate program FundingObligation measures what the platform or Direct user owes Stripe. The morning `issuing_funding_obligation.updated` reports the obligation and the amount owed in `amount_outstanding` (raw lines 26–77).
- Sum `amount_outstanding` for `unpaid` and `past_due` obligations. Obligations post daily, including weekends and holidays. Weekday obligations are due that day and weekend or holiday obligations mature the next business day. Use each `due_at`. The guide gives 20:00 UTC as the usual deadline. The guide says a missed FundingObligation due date sets `past_due`, emits `issuing_funding_obligation.updated`, and incurs the late payment fee stated in the Stripe contract. It separately says multiple late payments over time can lead to additional penalties, such as a lower card program exposure limit (raw lines 9, 79–120).
- Available payment paths in the guide are a same-day wire to the Issuing balance, a US Stripe Payments-balance transfer through Dashboard or gated API access, and application of prefunded or excess funds carried forward. Full payment moves the obligation to `paid`. Partial payment updates the amounts while the example remains `unpaid`. These changes use the updated event (raw lines 122–166).
- For transaction reconciliation, Direct uses `funding_obligation_for_account`. The Connect platform examples send a connected account ID as `Stripe-Account` and use `funding_obligation_for_platform` for a platform obligation or `funding_obligation_for_account` for a known connected account obligation. The sample pin is `2026-10-28.preview` with `issuing_credit_beta=v1`. See [[source-stripe-api-issuing-transactions#Related raw API references|Transaction List navigation]] (postfunding raw lines 168–252).

## Reserve funding, draw, and replenishment

- Use separate [[source-stripe-api-issuing-funding-instructions-create#Inputs and returned instructions|Funding Instructions]] for collateral with `destination_balance=issuing_credit_reserved`. The guide describes wire and ACH credit to that reserve, `topup.succeeded` on receipt, and `issuing_credit_reserved` in Balance API readback (raw lines 254–363).
- Stripe first draws on the reserve for a past-due program obligation. The updated event and obligation show the amount paid from reserve. A draw too small to cover the outstanding total leaves the obligation `past_due`. See the reserve-to-Issuing `BalanceTransfer` and paired Balance Transaction examples for draw reconciliation (raw lines 365–448).
- **A draw creates a separate reserve FundingObligation and an `issuing_funding_obligation.created` event. Replenish the reserve using the same reserve FundingInstruction by the replenishment obligation’s `due_at`.** The replenishment paragraph calls the minimum `reserve_amount`, while the setup and decline descriptions use `required_reserve_amount`. The reserve requirement update event is `issuing_credit_policy.updated`. An increase creates a new reserve obligation for the additional requirement. A decrease moves the excess to the Issuing balance (raw lines 258–260, 450–500, 556–576).

## Declines and available spend

The overdue-reserve section says authorizations begin declining when the reserve obligation is `past_due`. A separate general obligation section describes declines past `grace_period_ends_at` with `request_history.reason=past_due_funding_obligation_to_stripe`. The reserve replenishment decline section describes a grace period, usually 24 hours, following a reserve draw, and shows `insufficient_reserve_balance` for failure to replenish. The latter two examples appear in `issuing_authorization.created` events. The guide leaves the relationship between the reserve-overdue and reserve-grace descriptions unspecified (raw lines 498–500, 509–576).

The guide computes program available spend as `credit_limit_amount + Issuing balance`, where the balance may be negative. It says live enablement turns on default purchase-limit email notifications at 25% of exposure, with settings in live mode or a sandbox. See the distinct [[source-stripe-issuing-funding-post-fund-with-dynamic-reserves|dynamic reserves guide]] for that program variant (postfunding raw lines 502–507, 578–597).

## Raw Sources

- [[raw/stripe-issuing-funding-post-fund-2026-12-29|December 29, 2026 · Postfund your integration with Stripe]]

- [[raw/stripe-issuing-funding-post-fund-2026-11-07|November 7, 2026 capture]]
