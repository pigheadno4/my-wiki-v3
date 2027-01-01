---
title: "Stripe — Payout reconciliation report schemas and parameters"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/report-types/payout-reconciliation"
raw_files:
  - "stripe-reports-report-types-payout-reconciliation-2026-12-29.md"
  - "stripe-reports-report-types-payout-reconciliation-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## December 29, 2026 · Payout reconciliation report

Use Stripe’s Payout reconciliation report to match bank payouts to underlying transactions. In the revised itemized schemas, `automatic_payout_effective_at` records when the payout affects your Stripe balance and supplies neither an expected bank arrival time nor confirmation of receipt.

- For `payout_reconciliation.itemized.1` through `.7` and `failed_payouts.itemized.1` and `.2`, apply `interval_start <= payout_balance_transaction.available_on < interval_end` alongside other eligibility conditions. The itemized transaction’s own `available_on` describes its funds availability. Where supported, `timezone` formats the effective time without changing API interval timestamps.
- Single-payout reports require `payout` and select by ID. Ending balance reports require only `interval_end`. In `ending_balance_reconciliation.itemized.4`, the effective time describes the associated payout’s balance impact when present. Versions 1–3 retain the older expected-arrival wording.

On November 7, 2026, the affected effective-time fields described expected bank arrival and Stripe balance deduction. On December 29, 2026, Stripe defined them using the payout balance transaction’s `available_on`, excluded bank arrival and receipt, and clarified interval versus ID selection (both captures L210–211, L292, L367–368, L663–664, L1042–1043). Run parameters stayed the same (both L13–36). Version 7 added nondefault `terminal_location_id` and `terminal_reader_id` for payments created with a Terminal reader (November L1118–1120, December L1118–1122). The Dashboard link label changed from “Payment fees report” to “Payout reconciliation report” at the same URL (both L9).

Evidence — [[raw/stripe-reports-report-types-payout-reconciliation-2026-12-29|Payout reconciliation report, December 29]] · L9–36 for report selection, L44, L84, L157–158 and L210–213 for ending balance versions, L292 and L367–370 for failed payouts, L538, L573, L611 and L663–666 for single payouts, L1042–1047 and L1119–1120 for itemized version 7.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 reference documented version-specific API run parameters and CSV schemas for matching bank payouts to their underlying transactions. It covered itemized and summary reports for payout periods, individual payouts, failed payouts and ending balances.

## Key takeaways and detail locators

- The run parameter table required `interval_start` and `interval_end` for period-based payout reconciliation and failed payouts, `interval_end` alone for ending balance reconciliation, and `payout` for single-payout reports. It listed `columns` as optional throughout. The exact report IDs and other options appear at L13–36.
- `payout_reconciliation.itemized.6` omitted `timezone` from its listed options and defaulted to `available_on_utc` and `created_utc`. `payout_reconciliation.itemized.7` listed `timezone` as optional and defaulted to `available_on` and `created` in the requested time zone or UTC if omitted. Version 7 also included `automatic_payout_id` and `automatic_payout_effective_at` by default. The ID was only populated for automatic payout schedules. The effective date represented expected bank arrival and deduction from the Stripe balance (L34–35, L958–965, L981, L1038–1047, L1066–1067).
- `payout_reconciliation.by_id.itemized.4` required `payout` and allowed an optional `timezone`. Its nondefault `acquirer_reference_number` was populated only for refund rows when available. The schema marked `connected_account_direct_charge_id` as beta for direct charges on connected accounts (L26, L658–676).
- In itemized versions 6 and 7, `payout_reference_token` identified a unique reference on the beneficiary’s bank statement. Most banks truncated or inconsistently displayed the separate `payout_statement_descriptor`, and some could omit it. Both fields were nondefault. The bank-generated `trace_id` had a separate status of `pending`, `unsupported` or `supported` (L1017–1018, L1031–1032, L1103–1104, L1119–1120).
- Version 7 expressed `gross`, `fee` and `net` in major units of the reported currency. The customer-facing amount and currency could differ. `fee` already included `withheld_tax`, and `fee_net_of_withheld_tax` subtracted it. `is_managed_payments` identified processing through Stripe Managed Payments regardless of tax withholding (L1068, L1077–1078, L1090–1098, L1122).
- Version 7 populated `regulatory_tag` only for Brazilian accounts and documented separate automatic payouts for each tag. API requests for payment, refund or transfer metadata required a key in brackets and could repeat the column for additional keys. Payment metadata fell back to related charge metadata when PaymentIntent metadata was absent (L1101, L1107–1108, L1121).
- `failed_payouts.itemized.1` and `failed_payouts.itemized.2` included `retried_payout_id` by default to identify the subsequent payout retrying the failed transactions (L288, L347, L363, L427). The summary schemas defaulted to transaction count, currency, fees, gross and net totals by reporting category (L441–452, L715–739, L943–954, L1124–1135).
- The Dashboard CSV link was labeled “Payment fees report” and pointed to `/reports/reconciliation`. The separate overview appeared under See also (L9, L1137–1139).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-report-types-payout-reconciliation-2026-12-29|December 29, 2026 · Payout reconciliation report]]

- [[raw/stripe-reports-report-types-payout-reconciliation-2026-11-07|reports/report-types/payout-reconciliation · 2026-11-07]]
