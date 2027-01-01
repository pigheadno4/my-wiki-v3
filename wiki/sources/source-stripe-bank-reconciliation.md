---
title: "Stripe Bank Reconciliation"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/bank-reconciliation"
raw_files:
  - "stripe-bank-reconciliation-2026-12-29.md"
  - "stripe-bank-reconciliation-2026-11-07.md"
tags: [stripe, bank-reconciliation, payouts, reporting, financial-connections]
---

## December 29, 2026 · Bank reconciliation

Stripe’s Dashboard Bank reconciliation report matches payouts to bank deposits and shows cash received and outstanding balances. The December 29, 2026 guide limits the report to direct US-based Stripe accounts on an automated payout schedule and excludes Connect accounts, users outside the United States, and manual or instant payouts.

- Link the account receiving payouts unless already linked, then approve statement access for reconciliation. Stripe uses `matching_key` to match records. A paid payout can remain unreconciled until the bank credits it.
- The monthly summary groups activity by originating month, while cash realized follows the month of bank receipt. Stripe uses transaction and Financial Connections data. The service is provided as-is, rendering can be delayed, and users must check accuracy and completeness. It does not replace professional advice.

On November 7, 2026, the daily automatic payout example specified 2 business days, attributed the missing February 4 credit to Sunday banking practice and listed 120 USD in transit on February 5 (lines 50, 65, 92, 114). On December 29, 2026, it counts 2 calendar days without skipping weekends or holidays, assumes the February 4 credit is outstanding and lists 110 USD in transit on February 5 (lines 50, 65, 92, 114). Both captures retain the same eligibility and matching instructions and show 100 USD paid but unreconciled on February 4 (both lines 19–31, 115). The revisions concern the example and establish no general payout timing change.

Evidence — [[raw/stripe-bank-reconciliation-2026-12-29|Bank reconciliation, December 29]] · Lines 19–42 cover eligibility and statement access, 44–104 cover monthly activity and cash received, 106–132 cover payout matching and statuses, and 134–138 cover data use and accuracy checks.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-bank-reconciliation-2026-12-29|December 29, 2026 · Bank reconciliation]]

- [[raw/stripe-bank-reconciliation-2026-11-07|Stripe guide captured November 7, 2026]]
