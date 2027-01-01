---
title: "Stripe — Payout reconciliation report"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/payout-reconciliation"
raw_files:
  - "stripe-reports-payout-reconciliation-2026-12-29.md"
  - "stripe-reports-payout-reconciliation-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## December 29, 2026 · Payout reconciliation report

Select automatic payouts by when they affect the Stripe balance. Match each payout to its settlement batch using `automatic_payout_id` and download the itemized CSV to inspect the transactions.

- The report covers accounts with automatic payouts and platforms on manual payouts whose connected accounts have automatic payouts enabled. Other manual-payout users and users reconciling their balance like a bank account should use the Balance report. Users must reconcile instant payouts against their own transaction history. (L13–15)
- The Reporting API requires `interval_start <= payout_balance_transaction.available_on < interval_end` plus other eligibility conditions. The payout’s balance transaction determines `automatic_payout_effective_at`. Each itemized row’s `available_on` describes when its own net funds become available. Neither the payout’s effective time nor its inclusion confirms bank receipt. (L49–55, L103–107)
- Supported versions use `timezone` to format `automatic_payout_effective_at` without changing the supplied interval timestamps. Omitting it defaults to UTC. Legacy versions without time zone support and the explicit `_utc` column use UTC. Dashboard reports cover complete days, while the API supports partial days. Reconciliation data can lag the deposit. (L53, L59–63)

On November 7, 2026, Stripe directed readers to select the estimated bank arrival date and described it as the balance deduction date (L20, L49, L95–96). On December 29, 2026, Stripe instead specified the payout balance transaction’s `available_on`, explained the inclusive start and exclusive end, and directed readers to match by payout ID (L20, L26, L49–57). The December guide also lists optional `terminal_location_id` and `terminal_reader_id` for payments created with a Terminal reader under the same `payout_reconciliation.itemized.7` version (November 7 L89–91, L167–171, December 29 L97–99, L175–181). Eligibility and itemized CSV instructions remained the same (both captures L13–15, L21–22).

Evidence — [[raw/stripe-reports-payout-reconciliation-2026-12-29|Payout reconciliation report, December 29]] · Payout timing and report availability (L47–63), Itemized payout reconciliation (L97–108, L176–177), Itemized failed payouts (L196–207), Itemized ending balance reconciliation (L289–300, associated payout when present).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Dashboard guide described how to match automatic bank payouts to the batches of transactions they settled. It covered users with automatic payouts and platforms on manual payouts whose connected accounts had automatic payouts enabled. It also documented report exports, failure tracking, reconciliation timing and versioned Reporting API schemas.

## Key takeaways and detail locators

- The guide directed other manual-payout users and those reconciling their Stripe balance like a bank account to the Balance report. Users controlled the timing and amount of instant payouts, so Stripe could not identify their constituent transactions. Users were responsible for matching them against transaction history. (L11–15)
- The Dashboard grouped payouts by estimated arrival date rather than the bank posting date. The guide recommended selecting a range covering that estimate and downloading the itemized CSV. Report processing could lag the deposit. Dashboard reports covered complete days, while the Reporting API supported partial-day requests and sent `reporting.report_type.updated` events when new data became available. (L17–22, L47–55)
- Balance summary showed opening and closing balances and period activity. Payout reconciliation grouped automatic payout transactions by reporting category. Failed payouts appeared only when automatic payouts failed within the selected range. Ending balance reconciliation covered transactions still unsettled at period end. (L24–30)
- Payout reconciliation and Ending balance reconciliation offered summary totals or individual transactions. CSV was available to all accounts and supported custom metadata and individual category downloads. PDF depended on the download dialog offering it, with a 5,000-row limit for itemized PDFs. Only Connect platforms viewing their own platform reports could click amounts in these two sections to inspect transactions. This feature excluded connected-account reports. (L32–45)
- The guide listed `balance.summary.2` (L65–74), `payout_reconciliation.summary.2` and `payout_reconciliation.itemized.7` (L76–171), `failed_payouts.summary.1` and `failed_payouts.itemized.2` (L173–264), and `ending_balance_reconciliation.summary.1` and `ending_balance_reconciliation.itemized.4` (L266–356). The itemized failed-payout report used `retried_payout_id` to identify the subsequent payout retrying the failed transactions. (L252)
- Balance summary `net_amount` and reconciliation `gross`, `fee` and `net` used major units of the stated currency. The itemized reports distinguished `automatic_payout_effective_at`, the expected bank arrival date and date of deduction from the Stripe balance, from `available_on`, when the transaction’s net funds became available in that balance. Both used the requested time zone or UTC by default, with explicit UTC columns also available. (L71–74, L82–86, L95–100, L142–149, L179–183, L192–197, L239–244, L272–276, L285–290, L331–337)
- API requests for `payment_metadata[key]`, `refund_metadata[key]` and `transfer_metadata[key]` required a bracketed key and could repeat the column for additional keys. Payment metadata fell back to the related charge when no PaymentIntent metadata existed. Only Brazilian accounts had populated `regulatory_tag` values, with separate automatic payouts for each regulatory tag. (L152–157, L170, L247–250, L264, L339–342, L355)
- The itemized payout and ending balance schemas included withheld sales tax, VAT or GST within `fee`. The processing fee excluding that tax was `fee_net_of_withheld_tax = fee - withheld_tax`. The payout report’s `is_managed_payments` indicated Managed Payments processing regardless of whether tax was withheld. (L142–149, L171, L331–337, L356)
- The guide separately listed Product IDs, Product Names and Country as additional Dashboard itemized download columns. Country reflected card issuance or billing address country for cards, was inferred from the payment method type for local methods, and defaulted to the account country for multi-region methods such as SEPA or PayPal. (L358–366)

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-payout-reconciliation-2026-12-29|December 29, 2026 · Payout reconciliation report]]

- [[raw/stripe-reports-payout-reconciliation-2026-11-07|reports/payout-reconciliation · 2026-11-07]]
