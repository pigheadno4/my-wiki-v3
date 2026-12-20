---
title: "Stripe Bank Reconciliation"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/bank-reconciliation"
raw_files:
  - "stripe-bank-reconciliation-2026-11-07.md"
tags: [stripe, bank-reconciliation, payouts, reporting, financial-connections]
---

## Overview

The [[stripe|Stripe]] guide captured November 7, 2026 describes the Dashboard [[stripe-bank-reconciliation|Bank reconciliation]] report for matching Stripe payouts to actual deposits. The guide limits availability to direct US-based Stripe accounts on an automated payout schedule. It excludes Connect accounts, users outside the United States, and manual or instant payouts (raw lines 7–25).

## Bank connection and matching

Link the bank account that receives the payouts and authorize access for reconciliation. An already linked bank account can skip the linking step. With access to the bank statement, Stripe automatically matches payouts to deposits to show the amount received and any outstanding balance. The payout report's `matching_key` is the shared reference between Stripe payout data and bank statements. Stripe says summaries use the account's timezone and UTC (raw lines 27–42 and 122–132).

## Reading the reports

- **Summary** ties monthly Stripe balance activity such as charges, refunds, disputes, adjustments and fees to payable, paid and bank-reconciled amounts. Track activity reconciled in its originating month or a subsequent month separately (raw lines 44–92).
- **Cash realized in bank** follows cash received in the bank during the calendar month. It can include payouts tied to activity from prior months (raw lines 94–104).
- **Payouts** lists payout status and reconciliation status separately. The example shows a paid payout still unreconciled. The table includes expected payout arrival, bank receipt date and amount received (raw lines 106–132).

The report uses Stripe transactions and Financial Connections account data. Access by Stripe products is controlled from linked external account settings. The guide describes the service as provided as-is, flags potential rendering delays and assigns accuracy and completeness checks to the user (raw lines 134–138).

## Related Pages

- [[stripe-bank-reconciliation]] — Bank deposit matching and monthly reports.
- [[stripe-payouts#Reconciliation]] — Payout reporting and reconciliation routes.
- [[source-stripe-payouts-reconciliation]] — Separate payout-component reconciliation guide.
- [[source-stripe-api-financial-connections-accounts]] — Financial Connections Accounts API.

## Raw Sources

- [[raw/stripe-bank-reconciliation-2026-11-07|Stripe guide captured November 7, 2026]]
