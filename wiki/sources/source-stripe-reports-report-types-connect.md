---
title: "Stripe — Connect financial report types and CSV reconciliation"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/report-types/connect"
raw_files:
  - "stripe-reports-report-types-connect-2026-12-29.md"
  - "stripe-reports-report-types-connect-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## December 29, 2026 · Connect report

Connect platforms reconcile automatic payouts by the time the payout affects the Stripe balance in the specified itemized reports. The December 29, 2026 reference distinguishes this timestamp from bank arrival and documents optional Terminal identifiers in date-ranged payout reconciliation version 7.

- The API defaults to platform activity. Use Connect-specific report types for connected accounts. The Dashboard report setting controls account selection. Required inputs, optional filters and CSV defaults vary by report version (L9–60).
- For `connected_account_payout_reconciliation.itemized.1` through `.7` and `connected_account_failed_payouts.itemized.1` and `.2`, the payout must meet `interval_start <= payout_balance_transaction.available_on < interval_end` and the report’s other eligibility conditions. The itemized transaction’s own `available_on` describes its funds availability. Where supported, `timezone` formats the effective timestamp without changing API interval boundaries. The display defaults to UTC and `_utc` fields always use UTC (L976–978, L1012, L1048, L1118–1122, L1257–1259, L1328–1332, L1417–1421, L1491–1493, L1563–1567).
- Single-payout reconciliation requires `connected_account` and `payout`. Itemized versions 1–4 select by payout ID. `connected_account_ending_balance_reconciliation.itemized.4` requires only `interval_end` and reports the associated automatic payout’s balance impact when present. These effective timestamps neither predict bank arrival nor confirm receipt (L35–39, L45, L787, L823, L859, L908–912, L1181–1185).
- Date-ranged payout reconciliation version 7 lists optional `terminal_location_id` and `terminal_reader_id` for payments created with a Terminal reader. Its `automatic_payout_id` is a default column populated only for accounts on an automatic payout schedule (L1559–1565, L1633–1634).

> [!warning] Contradiction
> The December reference still describes `automatic_payout_effective_at` as expected bank arrival and balance deduction in itemized balance activity versions 1–3, 6 and 7 and ending balance reconciliation versions 1–3 (L68, L113, L182–183, L371, L441–442, L610, L655, L725–726). The revised reconciliation and failed-payout rows expressly exclude expected bank arrival. Check the exact report ID before interpreting the field.

On November 7, 2026, the affected `automatic_payout_effective_at` and `_utc` descriptions linked expected bank arrival with balance deduction (L787, L823, L859, L908–909, L976, L1012, L1048, L1118–1119, L1181–1182, L1257, L1328–1329, L1417–1418, L1491, L1563–1564). On December 29, 2026, those rows identify the payout balance transaction’s `available_on` as the balance-impact timestamp and explicitly exclude expected arrival and confirmation of receipt. They clarify selection by ID for single payouts, the inclusive start and exclusive end for date-ranged reconciliation and failed payouts subject to other eligibility conditions, and the associated payout timing when present for ending balance reconciliation version 4 (same lines in December). Date-ranged version 7 also adds two optional Terminal identifiers absent on November 7 (November L1628–1635, December L1628–1637). The run parameter table stayed unchanged (both dates L13–60). The edits do not establish a service rollout or a change to payout processing.

Evidence — [[raw/stripe-reports-report-types-connect-2026-12-29|Connect report, December 29]] · December 29, 2026 L9–60, L781–912, L970–978, L1006–1014, L1042–1050, L1112–1122, L1175–1185, L1251–1260, L1322–1333, L1411–1422, L1485–1494, L1557–1568 and L1628–1637.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Connect report reference documented how platforms could retrieve financial reports for connected accounts. The API defaulted to platform activity, while the Dashboard used a report setting to select account data. The reference listed Connect-specific report IDs, versioned run parameters and CSV schemas for balances, payouts, fees, negative balances and tax transactions.

## Key takeaways and detail locators

- The report type table specified each version’s required and optional inputs. Most reports required `interval_start` and `interval_end`. Ending balance reconciliation and the negative balance overview required only `interval_end`. Single-payout reconciliation required `connected_account` and `payout`. Support for `connected_accounts`, `timezone`, currency and other filters varied by report ID (L9–60).
- CSV defaults also varied by version. For `connected_account_balance_change_from_activity.itemized.1`, automatic payout fields and customer-facing amounts and currencies were default columns. Version 2 made those columns optional. Version 3 defaulted to `available_on` and `created` in the requested timezone or UTC if omitted, with separate optional UTC columns (L64–83, L109–140, L178–203).
- The balance summary calculated ending balance from starting balance plus activity excluding payouts, less payouts. Activity summaries grouped transaction counts and gross, fee and net amounts by reporting category, with amounts in major units of the indicated currency. Itemized activity distinguished the customer-facing currency and amount from the balance transaction currency (L464–474, L515–535).
- In `connected_account_payouts.itemized.3`, `effective_at` meant expected bank arrival for automatic payouts and initiation for manual payouts. Both marked deduction from the Stripe balance. The separate scheduled arrival date accounted for weekends and bank holidays. `payout_reversed_at` recorded entry into `failed` or `canceled`. Only Brazilian accounts populated `regulatory_tag`, with a separate automatic payout per tag when automatic payouts were enabled (L315–336).
- Date-ranged payout reconciliation versions 5 and 7 included the automatic payout ID and effective date by default, while version 6 made both optional. The ID was set only for accounts on automatic payout schedules. Version 7 also distinguished the platform’s `source_payment_intent_id` from the related payment’s `payment_intent_id` and identified source transactions for separate charges and transfers and destination charges (L1413–1422, L1487–1494, L1559–1568, L1612, L1628–1630).
- Both itemized failed-payout versions included `retried_payout_id` by default to identify the subsequent payout retrying the failed transactions. Version 2 also included the automatic payout ID and effective date by default, while version 1 made them optional (L1253–1260, L1307, L1324–1333, L1383).
- The four `connected_account_stripe_fees` report IDs offered itemized and summary views by `balance_transaction_created`, when the fee affected the balance, or `incurred_at`, when the originating event incurred it. Itemized reports separately identified the fee transaction and containing balance transaction. Summaries totaled fees by category and product or feature, with fee and tax amounts in major currency units (L53–56, L1650–1720).
- `connect.negative_balance_refunds_disputes_overview.1` distinguished available plus pending funds from balance excluding pending debits. It included 24-hour balance changes and compared seven-day refund and dispute amounts with the preceding seven days (L1722–1744).
- `connected_account_tax.transactions.itemized.2` distinguished buyer transaction currency from filing currency and included the filing exchange rate. Multiple tax rates could produce several rows for one `line_item_id`. For credit notes, `transaction_date` recorded issuance and `tax_date` referred to the original tax calculation. Refund tax dates could differ from transaction dates (L1746–1788).
- The card payments plan report calculated `fee_amount` as `variable_rate × variable_volume_amount + fixed_rate × count`. The transaction report distinguished billing, captured and fee currencies. `captured_amount` could be nonzero only on `platform_fee` rows (L1791–1810, L1812–1838).
- In `connect_card_payments_fees.transaction_level.1`, `invoice_id` identified the gross-settlement multiparty invoice. Both `invoice_id` and `invoice_created` were null for net settlement. `platform_transfer_id` identified the platform balance movement and `transfer_id` the connected account movement. `source_transaction_id` matched `charge_id` for direct charges and identified the underlying platform charge for destination charges (L1839–1849).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-report-types-connect-2026-12-29|December 29, 2026 · Connect report]]

- [[raw/stripe-reports-report-types-connect-2026-11-07|reports/report-types/connect · 2026-11-07]]
