---
title: "Stripe — Unreject a connected account"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account/unreject"
raw_files:
  - "stripe-api-account-unreject-2026-11-07.md"
tags: [stripe, connect, connected-accounts, radar, account-rejection, payouts]
---

## Summary

The November 7, 2026 Connect API reference documents `POST /v1/accounts/{id}/unreject` for a currently rejected account previously rejected by the calling platform. It excludes Stripe-rejected accounts. The only listed parameter is the required Account ID. The request example uses `Stripe-Version: 2026-10-28.endive` (raw lines 5–18 and 154–161).

## Restoration and failure outcomes

Charges and payouts become enabled only to the extent the prior rejection was the only restriction. Separately imposed pauses remain in force after unrejection. Success returns an Account object. The sample shows both enablement flags true and `requirements.disabled_reason: null`. The Returns section documents errors for an unknown ID, a Stripe-rejected account, and an account that is no longer or was never rejected (raw lines 9–11, 41, 86, 91 and 159–161).

- [[source-stripe-api-account-reject#July 2026 Dahlia connected account rejection with nonzero balances]] — 2026-07-29.dahlia reference. Dated account rejection balance requirements and separate unreject.

## Dashboard reversal and related Connect API

The May 10, 2026 [[source-stripe-radar-for-platforms|Radar for Platforms guide]] and the November 7, 2026 [Account fraud prevention guide](https://docs.stripe.com/radar/account-fraud-prevention#reject-a-connected-account) direct platform operators to Stripe Support to reverse a Dashboard rejection (May raw lines 116–141 and November Dashboard raw lines 113–144). The dated Dashboard instructions and Unreject API reference leave eligibility for API reversal of a Radar Dashboard rejection unresolved. See [[source-stripe-api-account-reject]] for the separate v1 rejection endpoint and its payout ambiguity.

- [[raw/stripe-changelog-dahlia-2026-07-29-unreject-connected-account-endpoint-2026-11-07]] — 2026-07-29.dahlia reference. Dated Accounts v1 Unreject introduction.

## Related Pages

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-api-account-unreject-2026-11-07|Unreject an account API reference, captured 2026-11-07]]
