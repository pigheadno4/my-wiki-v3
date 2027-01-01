---
title: "November 2026 managing connected-account payouts"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/manage-connected-account-payouts"
raw_files:
  - "stripe-connect-manage-connected-account-payouts-2026-11-07.md"
tags: [stripe, connect, payouts]
---

## November 2026 managing connected-account payouts

This [[stripe|Stripe]] Connect guide addresses platform developers. It describes daily rolling payouts as the default for charges made on behalf of a connected account and separates payout account management from scheduling and manual initiation.

| Hosted Dashboard access | Who manages bank accounts and debit cards | Platform payout control |
| --- | --- | --- |
| Full Dashboard | Connected account holder | Configure Platform controls to schedule automatic payouts or perform manual payouts |
| Express Dashboard | Connected account holder | Platform can schedule automatic payouts and perform manual payouts |
| No Stripe-hosted Dashboard | Platform | Platform can schedule automatic payouts and perform manual payouts |

The guide also points to instant payouts and to retaining funds in the platform balance for destination charges or separate charges and transfers. The captured settlement currency selector has no country table rows.

### Payout state and external-account failure

`pending` is created and awaiting bank submission, `in_transit` is submitted, and `canceled` occurs before submission. A failure exposes `failure_code`. The guide says the failed payout disables the external payout account and it cannot receive payouts until the platform updates the connected account’s external account details.

Track `payout.created`, `payout.updated`, `payout.paid` and `payout.failed`. Failure-related disabling also triggers `account.external_account.updated`. The guide explicitly says the listed payout events are v1 even for Accounts v2 integrations and have no v2 equivalents.

The Connect guide describes `paid` as reaching the external account and gives typical timing of one to two business days after standard submission or about 30 minutes for Instant Payouts. The separate Payout object describes `arrival_date` as expected arrival and allows a payout initially marked `paid` to later report `failed`. The Connect guide also describes `payout.paid` as an event sent when the payout reaches the external account. The November [[source-stripe-api-events-types#Trigger distinctions|Events Types reference]] describes that event as expected availability at the destination and says a later `payout.failed` notification follows if the payout fails. The descriptions concern status and event timing. They supply no observed bank receipt.

## Related Pages

- [[stripe-payouts#Payout Schedule]]
- [[source-stripe-api-payouts-object#State and balance references]]
- [[source-stripe-api-events-types#Trigger distinctions]]
- [[source-stripe-connect-instant-payouts#November 2026 Connect Instant Payouts]]

## Raw Sources

- [[raw/stripe-connect-manage-connected-account-payouts-2026-11-07|Manage connected account payouts]]
