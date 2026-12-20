---
title: "November 2026 Connect cross-border and Global Payouts comparison"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/cross-border-payouts-to-recipients/compare-global-payouts"
raw_files:
  - "stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts-2026-11-07.md"
tags: [stripe, connect, payouts, global-payouts, cross-border]
---

## November 2026 Connect cross-border and Global Payouts comparison

The November 7, 2026 [[stripe|Stripe]] guide compares two payout designs. **Global Payouts** sends funds from the sender's Stripe financial account directly to an external recipient's bank account, debit card or crypto wallet. There is no recipient Stripe balance in that payout flow and the funds are not directly associated with payments. The sender owns any tracking of recipient funds. **Connect payouts** follow the connected account's Stripe balance to its external bank account or debit card. In the documented cross-border flow the platform balance can participate in the preceding payment funds flow. Recipients must complete Connected Account KYC and AML onboarding, and the balance is available for Connect reporting (raw lines 9–26 and 31).

- [[source-stripe-global-payouts-payout-methods#November 2026 sender rails and capabilities]] — Global Payouts sender rails and country-specific sending and receiving limits.

- [[source-stripe-global-payouts-recipient-requirements#November 2026 Global Payouts recipient requirements]] — Dated recipient identity, payout method and stablecoin requirements.

- [[source-stripe-global-payouts-testing#November 2026 Stripe Global Payouts testing]] — Sandbox funding and payout fixtures with distinct resource states and risk outcomes.

### Timing, risk and recipient setup

The guide describes Global Payouts to debit cards and crypto wallets as typically arriving within minutes. It says to cancel only while a payout is in progress and, for eligible completed reversals, request help from Stripe Support within 24 hours. A reversal is not guaranteed. Connect typically uses scheduled payouts. The guide describes manual and Instant Payouts for making funds available immediately after the associated payment, and routes reversals to a flow for platforms responsible for connected-account negative balances. Connect crypto payouts are US-platform private preview in this capture. In that preview, the connected account adds its wallet from the Express Dashboard (raw lines 26–30).

Stripe presents Connect's payout flow as covered by its own licensing and says that a Global Payouts sender managing customer funds might need a license. Those statements belong to the dated comparison and do not determine licensing for an individual platform. The table supplies no preview approval, eligible payout result or current location matrix (raw lines 11–12 and 18–31).

- [[source-stripe-global-payouts-send-money-stablecoins#Public preview crypto wallet payouts]] — External wallet payouts and separate private-preview stablecoin-funded bank route.

## Related Pages

- [[source-stripe-api-v2-core-accounts#November 2026 Connect Accounts v2 guide]] — Account configuration and related cross-border routing.
- [[stripe-payouts#Payout Schedule]] — Payout schedules and separate settlement timing.
- [Connect cross-border payouts](https://docs.stripe.com/connect/connect-cross-border-payouts.md) and [Global Payouts](https://docs.stripe.com/global-payouts.md) — Product-specific requirements.

- [[source-stripe-global-payouts#November 2026 Stripe Global Payouts overview]] — Global Payouts product overview, supported roles and onboarding boundaries.

- [[source-stripe-global-payouts-tax-reporting#November 2026 US tax reporting for Global Payouts]] — Dated US Global Payouts tax-reporting routes and eligibility scope.

## Raw Sources

- [[raw/stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts-2026-11-07|Global Payouts and Connect cross-border comparison, captured 2026-11-07]]
