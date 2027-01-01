---
title: "Stripe — Balance summary report"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/balance"
raw_files:
  - "stripe-reports-balance-2026-12-29.md"
  - "stripe-reports-balance-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## December 29, 2026 · Balance summary report

Reconcile opening and closing Stripe balances and export categorized transactions in your settlement currency. The December 29, 2026 guide adds an optional `link_funding_source_group` column to `balance_change_from_activity.itemized.7` for applicable Link payments.

- Use Payout reconciliation to match automatic payouts to their underlying transactions, including transactions from earlier periods. Balance summary covers activity and payouts within the selected period. (L9–11)
- Itemized PDFs include the first 5,000 activity rows. Use a section-specific CSV for all itemized rows. Balance summary itself offers only a summary CSV. India-based Stripe accounts cannot export PDFs. (L19–31)
- The Dashboard covers complete calendar days, with complete data due by noon the next day in the selected time zone. Use the Reporting API for partial days. (L225–231)

On November 7, 2026, `balance_change_from_activity.itemized.7` listed `is_link` but no Link funding source group (L61–65, L121–124). On December 29, 2026, the same report version retains `is_link` and adds the non-default `link_funding_source_group` column for applicable Link payments (L61–65, L121–125).

Evidence — [[raw/stripe-reports-balance-2026-12-29|Balance summary report, December 29]] · Itemized balance change from activity, L61–65 and L121–125. See Export data, L13–31, and Reporting periods and data availability, L225–231.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described the Dashboard Balance summary report for reconciling opening and closing Stripe balances over a selected period. It covered settlement-currency transactions after any required conversion, PDF and CSV exports, versioned Reporting API schemas, and data availability.

## Key takeaways and detail locators

- The report included transactions and payouts occurring within the selected period. For matching automatic payouts to their underlying transactions, including earlier transactions associated with payouts in that period, the guide directed readers to the Payout reconciliation report. The optional `automatic_payout_id` column in itemized activity was populated only for accounts on an automatic payout schedule. (L9–11, L68–70)
- Ending balance equaled starting balance plus net activity less payouts. Activity included charges, refunds, disputes, adjustments and fees. The balance included available, pending and applicable reserved funds. Amounts in the summary tables used major currency units. (L43–46, L54–59, L203–209)
- Balance Transactions determined opening and closing pending and available balances. `Created` marked the initial balance effect, usually after payment capture. Creating a PaymentIntent had no balance effect, and `processing` alone did not establish pending funds. Funds entered the pending balance only after Stripe created a Balance Transaction and moved to available on its `Available on` date. (L217–222)
- For Connect platforms, the interactive activity breakdown applied only to the platform account’s own balance report. Reports scoped to connected accounts lacked that breakdown. (L211–213)
- Summary PDFs covered all three sections. Itemized PDFs added the first 5,000 activity rows. CSV exports covered only the selected section and supported all itemized rows, with summary-only CSV for Balance summary. India-based accounts could not export PDFs. The guide also described daily, weekly and monthly scheduled exports. (L15–31, L197–199)
- The guide documented customizable Dashboard and Reporting API columns for `balance.summary.2` (L37–46), `balance_change_from_activity.summary.2` (L48–59), `balance_change_from_activity.itemized.7` (L61–144), `payouts.summary.2` (L146–157) and `payouts.itemized.5` (L159–185). It separately listed Product IDs, Product Names and Country as additional Dashboard itemized download columns. (L33–35, L187–195)
- Itemized activity included withheld tax within `fee`. The `fee_net_of_withheld_tax` field subtracted that tax. API metadata columns required a bracketed key and could be repeated for additional keys. Payment metadata fell back to related charge metadata when PaymentIntent metadata was absent. (L116, L125, L129, L143–144)
- The payout deduction date was the expected bank arrival date for automatic payouts and the initiation date for manual payouts. The itemized payout table separately documented scheduled arrival, status transitions and reversal timestamps for canceled or failed payouts. (L169–180)
- The Dashboard covered complete calendar days in the selected time zone, with each day’s complete data due by noon the following day. The guide directed partial-day reporting to the Reporting API and identified `reporting.report_type.updated` as the webhook event for newly available reporting data. (L224–230)

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-balance-2026-12-29|December 29, 2026 · Balance summary report]]

- [[raw/stripe-reports-balance-2026-11-07|reports/balance · 2026-11-07]]
