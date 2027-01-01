---
title: "November 2026 managing connected-account payouts"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/manage-connected-account-payouts"
raw_files:
  - "stripe-connect-manage-connected-account-payouts-2026-12-29.md"
  - "stripe-connect-pausing-payments-or-payouts-on-connected-accounts-2026-11-07.md"
  - "stripe-connect-manage-connected-account-payouts-2026-11-07.md"
tags: [stripe, connect, payouts]
---

## December 29, 2026 · Manage connected account payouts

Stripe Connect platforms must use cross-border payouts or Global Payouts to pay connected accounts in a different region from the platform. Dashboard access determines who manages payout destinations and whether the platform needs Platform controls to schedule or initiate payouts.

- Full and Express Dashboard account holders manage their bank accounts and debit cards. The platform needs Platform controls for automatic scheduling or manual payouts with the full Dashboard. It can perform both with Express or without a Stripe-hosted Dashboard and manages payout destinations in the latter case.
- A failed payout disables the external account until the platform updates its details. Check `failure_code` and track `payout.failed` and `account.external_account.updated`. The listed payout events are v1 only, including for Accounts v2 integrations.

On November 7, 2026, the guide went directly from Dashboard configurations to settlement currencies (lines 18–26). On December 29, 2026, it added the requirement to use cross-border payouts or Global Payouts when the connected account and platform are in different regions (lines 24–26). Dashboard responsibilities remained unchanged (lines 18–22 in both captures).

Evidence — [[raw/stripe-connect-manage-connected-account-payouts-2026-12-29|Manage connected account payouts, December 29]] · Payout management configurations, lines 18–26. Payout status and Track payouts with webhooks, lines 36–61.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-saas-tasks-payout-2026-11-07]] — Connect SaaS payouts task and its dated Dashboard flow.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded payout details]] — Embedded Payout Details overlay permissions and distinct payout context.

### November 2026 Connect platform pause of payments or payouts

The November 7, 2026 guide allows a platform liable for the connected account’s negative balance to pause or unpause payments or payouts from [[source-stripe-connect-dashboard-managing-individual-accounts#Find accounts and act on requirements|Connected Account details]] in the Dashboard. This workflow excludes Accounts v2. Sandbox settings can deactivate the associated payment capabilities while still allowing charges, and sandbox payout pauses still allow payout creation. See [eligibility and sandbox scope](../../raw/stripe-connect-pausing-payments-or-payouts-on-connected-accounts-2026-11-07.md#L9-L19).

- **Live payments.** Pausing blocks charge creation and makes transfers, `card_payments` and other payment-method capabilities inactive.
- **Live payouts.** Pausing blocks new automatic and manual payouts and stops in-progress payouts, which remain `pending` for up to 10 days from creation. Unpausing in that window resumes the payout. Otherwise Stripe cancels the payout and returns the funds to the connected balance. The guide does not specify the outcome for a payout already submitted to a bank. See [payment and payout effects](../../raw/stripe-connect-pausing-payments-or-payouts-on-connected-accounts-2026-11-07.md#L21-L32).

The Accounts API shows the affected `charges_enabled` or `payouts_enabled` as `false` according to the action, with `requirements.disabled_reason=platform_paused`. The fixture displays both flags false. Operators can filter restricted accounts in the Dashboard. Express account users see an instruction to contact the platform. The platform must notify connected accounts without a Stripe-hosted Dashboard, including Custom accounts. See [API status and notices](../../raw/stripe-connect-pausing-payments-or-payouts-on-connected-accounts-2026-11-07.md#L34-L56).

## Related Pages

- [[stripe-payouts#Payout Schedule]]
- [[source-stripe-api-payouts-object#State and balance references]]
- [[source-stripe-api-events-types#Trigger distinctions]]
- [[source-stripe-connect-instant-payouts#November 2026 Connect Instant Payouts]]

- [[raw/stripe-connect-supported-embedded-components-payouts-2026-11-07]] — Embedded Payouts component selector.

- [[raw/stripe-connect-supported-embedded-components-payouts-list-2026-11-07]] — Embedded Payouts List component variant capture.

## Raw Sources

- [[raw/stripe-connect-manage-connected-account-payouts-2026-12-29|December 29, 2026 · Manage connected account payouts]]

- [[raw/stripe-connect-manage-connected-account-payouts-2026-11-07|Manage connected account payouts]]
- [[raw/stripe-connect-pausing-payments-or-payouts-on-connected-accounts-2026-11-07|Pause connected-account payments and payouts (2026-11-07)]]
