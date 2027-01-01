---
title: "Stripe — Reject a connected account"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account/reject"
raw_files:
  - "stripe-changelog-dahlia-2026-07-29-reject-connected-accounts-with-non-zero-balances-2026-11-07.md"
  - "stripe-api-account-reject-2026-11-07.md"
tags: [stripe, connect, connected-accounts, radar, account-rejection, payouts]
---

## Summary

Stripe's November 7, 2026 Connect API reference documents `POST /v1/accounts/{id}/reject` for suspicious connected accounts. Eligibility is limited to accounts whose negative balances are the platform's liability, including Custom and Express accounts. The example uses `Stripe-Version: 2026-10-28.endive` and `reason=fraud_other` (raw lines 5–17).

## Parameters and payout ambiguity

The Account ID is required. The optional `reason` enum lists `credit`, `fraud_no_intent_to_fulfill`, `fraud_other`, `fraud_payment_method_casher`, `fraud_payment_method_tester`, `other`, and `terms_of_service`. The optional `payouts_action` defaults to `pause`. The parameter description says `none` leaves payouts enabled (raw lines 186–206).

The example omits `payouts_action` and shows `charges_enabled: false`, `payouts_enabled: true`, and `requirements.disabled_reason: rejected.fraud`. The Returns section says that both enablement flags are false on success and that an unknown Account ID raises an error. The parameter description, example and Returns section leave the payout behavior unresolved in this capture (raw lines 14–17, 40, 85, 101, 191–195 and 208–210).

### July 2026 Dahlia connected account rejection with nonzero balances

The July 29, 2026 changelog allows a Connect platform to reject a connected account with either a positive or negative balance without first bringing it to zero. Stripe says the previous operation errored on a nonzero balance and always paused payouts. This release introduces `payouts_action` on Account Reject. Its default is `pause`, and `none` keeps payouts enabled according to the release. Direct REST uses `Stripe-Version: 2026-07-29.dahlia`. (Changelog raw lines 9–25 and 71–78.)

The release leaves eligibility beyond the balance rule, the previous error code, treatment of liabilities and effects on already-paused payouts unspecified. The separately dated November reference has the payout ambiguity described above. See [[source-stripe-api-account-unreject#Restoration and failure outcomes|Unreject restoration and failure outcomes]] for the distinct reversal route. (Changelog raw lines 9–25 and 159–166.)

## Dashboard and reversal routes

The May 10, 2026 [[source-stripe-radar-for-platforms|Radar for Platforms guide]] describes the Dashboard action. It lists `fraud_card_casher` and `fraud_card_tester` where the November API reference uses the `fraud_payment_method_*` names. In the Dashboard workflow, the May guide directs the platform operator to Stripe Support for reversal (May raw lines 116–141).

The separate November 7 [Unreject API reference](https://docs.stripe.com/api/account/unreject) describes reversal only for accounts previously rejected by the calling platform. It excludes Stripe rejections and leaves separately imposed pauses in place (Unreject raw lines 7–11 and 159–161). Taken together, the dated Dashboard and API guides leave API reversal of a Radar Dashboard rejection unresolved. See [[source-stripe-api-account-unreject]] for the API route.

## Related Pages

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-07-29-reject-connected-accounts-with-non-zero-balances-2026-11-07|July 29, 2026 Dahlia connected account rejection with nonzero balances changelog]]
- [[raw/stripe-api-account-reject-2026-11-07|Reject an account API reference, captured 2026-11-07]]
