---
title: "Stripe — Balance report parameters and CSV schemas"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/report-types/balance"
raw_files:
  - "stripe-reports-report-types-balance-2026-12-29.md"
  - "stripe-reports-report-types-balance-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## December 29, 2026 · Balance report

Use Stripe’s Balance report to reconcile transaction activity, payouts and opening and closing balances. The December 29 reference documents an optional Link funding source group in itemized activity versions 6 and 7 and warns that four Stripe Tax fields in version 7 can be blank on new rows.

- Every listed API report requires `interval_start` and `interval_end`. Both itemized activity versions 6 and 7 allow `columns`, but only version 7 of the two lists `timezone`.
- In version 7, `customer_tax_ids`, `tax_collected`, `tax_currency` and `tax_transaction_id` refresh daily. A blank `tax_collected` on a new row does not establish zero tax. Amounts in that column use major units of `tax_currency`.

On November 7, 2026, itemized activity versions 6 and 7 listed `is_link` without `link_funding_source_group`, and version 7 described four tax fields without a refresh warning (L85–87, L163, L173–175, L195–197). On December 29, 2026, both versions listed the optional funding source group for applicable Link payments, and version 7 warned that all four tax fields refresh daily and may be blank on new rows (L85–88, L164, L174–177, L197–199). Report IDs and run parameters stayed the same (both captures L13–29).

Evidence — [[raw/stripe-reports-report-types-balance-2026-12-29|Balance report, December 29]] · L9–29 for report selection and run parameters, L85–88 and L174–177 for Link, L164 and L197–199 for Stripe Tax, L514–523 for balance reconciliation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Balance report reference documented version-specific API run parameters and CSV schemas for reconciling transaction activity, payouts and opening and closing balances. It also described downloading the report from the Dashboard.

## Key takeaways and detail locators

- Every listed report type required `interval_start` and `interval_end` and allowed `currency` and `columns`. Itemized reports also allowed `reporting_category` and `decimal_separator`. Among itemized reports, only activity versions 3 and 7 and payout versions 3 and 5 listed `timezone`. All summaries allowed `timezone`, and only `balance_change_from_activity.summary.2` and `payouts.summary.2` listed `balance_type`. The full report IDs and parameter matrix appear at L13–29.
- `balance.summary.1` reported `category`, `currency`, `description` and `net_amount` by default. Ending balance equaled starting balance plus net activity excluding payouts, less payouts to the bank account. Amounts were in major currency units. Activity and payout summaries reported transaction counts and gross, fee and net totals by reporting category, with the currency identified (L203–214, L409–420, L499–521, L576–587).
- `balance_change_from_activity.itemized.6` defaulted to `available_on_utc` and `created_utc`. Version 7 defaulted to `available_on` and `created` in the requested time zone or UTC if omitted. Both included `balance_transaction_id` by default. The optional `automatic_payout_id` was set only for accounts on an automatic payout schedule. Fund availability in the Stripe balance was distinct from expected automatic payout arrival and balance deduction (L31–41, L57–58, L110–123, L142–144).
- In activity version 7, `gross`, `fee` and `net` used major units of the reported currency. Customer-facing amounts and currencies could differ. `fee` already included `withheld_tax`, and `fee_net_of_withheld_tax` subtracted that tax from the fee (L144, L153–154, L167–175, L201).
- In `payouts.itemized.5`, the default `effective_at` marked expected bank arrival for automatic payouts and initiation for manual payouts. Both marked deduction from the Stripe balance, in the requested time zone or UTC by default. `payout_expected_arrival_date` accounted for weekends and bank holidays. The guide described `pending` before bank submission, `in_transit` upon submission, then `paid` on success or `failed` or `canceled` on failure. Optional reversal timestamps recorded entry into either unsuccessful status (L548–569).
- The `application_fee` column covered fees paid to the platform only for Standard connected accounts. The activity schemas marked `connected_account_direct_charge_id` as beta for direct charges on connected accounts. Stripe populated `regulatory_tag` only for Brazilian accounts and described separate payouts for each tag when automatic payouts were enabled (L116, L138, L184, L338, L358, L477, L554, L571).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-report-types-balance-2026-12-29|December 29, 2026 · Balance report]]

- [[raw/stripe-reports-report-types-balance-2026-11-07|reports/report-types/balance · 2026-11-07]]
