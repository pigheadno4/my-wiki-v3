---
title: "November 2026 Marketplace payouts"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/tasks/payout"
raw_files:
  - "stripe-connect-marketplace-tasks-payout-2026-11-07.md"
tags: [stripe, connect, marketplace, payouts]
---

## November 2026 Marketplace payouts

This [[stripe|Stripe]] Connect marketplace task describes transferred funds accumulating in the connected account's Stripe balance, with daily rolling payouts as its stated default. Configure payout frequency in the Dashboard or through Balance Settings. The weekly request example uses the connected-account `Stripe-Account` context and `payments.payouts.schedule.weekly_payout_days` for Monday and Wednesday.

### Destination control and scheduling

Full and Express Dashboard holders manage their bank-account or debit-card destinations. The platform can schedule payouts for Express accounts and must configure Platform controls to schedule payouts for full Dashboard accounts. When there is no Stripe-hosted Dashboard access, the platform manages destinations and scheduling. The task says Accounts v2 does not expose the `external_accounts` hash directly and directs integrations to the v1 Accounts endpoints for those operations.

The country settlement selector is referenced without its currency rows in the capture. The guide estimates typical settlement within 30 minutes for Instant Payouts, including weekend and holiday availability. It separately estimates typical `payout.paid` notification within 30 minutes for an Instant Payout. These are the source's payout settlement and event timing descriptions.

### Payout webhooks and failure

Watch `payout.created`, `payout.updated`, `payout.paid` and `payout.failed`. The task says these are v1 events even when the platform uses Accounts v2. A failed payout supplies a `failure_code` and disables the affected external destination, triggering `account.external_account.updated`. The external account cannot receive payouts until the platform updates the connected account’s external accounts. The capture supplies no observed payout.

## Related Pages

- [[source-stripe-payouts#Related Pages]]
- [[stripe-accounts-v2#Requirements and events]]
- [[source-stripe-connect-manage-connected-account-payouts#Payout state and external-account failure]]
- [[source-stripe-connect-instant-payouts#November 2026 Connect Instant Payouts]]

## Raw Sources

- [[raw/stripe-connect-marketplace-tasks-payout-2026-11-07|Pay out to connected accounts]]
