---
title: "November 2026 Connect 1099 calculation and reconciliation"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/calculation-methods"
raw_files:
  - "stripe-connect-calculation-methods-2026-11-07.md"
tags: [stripe, connect, 1099, tax-reporting, reconciliation]
---

## November 2026 Connect 1099 calculation and reconciliation

The November 7, 2026 guide describes Stripe's 1099 calculation options. Payments including fees and payments excluding fees are available in its table for 1099-K, MISC, and NEC. Payouts only is listed for MISC and NEC. Stripe separates the product options from its description of the 1099-K gross-reportable-amount rule without fee, refund, or other adjustments (raw lines 9–30, 61–76).

### How Stripe calculates amounts

- **Payments including fees:** Count charges and transfers including Stripe processing, currency conversion and platform fees. Stripe does not deduct refunded charges.
- **Payments excluding fees:** Count charges and transfers excluding those fees. Stripe does not deduct refunded charges.
- **Payouts only:** Use bank payouts minus reversals. This method omits direct Stripe balance payments and can include payouts unrelated to an individual charge (lines 19–30, 61–76, 95–115, 163–165).

The platform's totals include transactions for `controller.fees.payer` values `application`, `application_custom`, or `application_express`. Transactions at `account` may instead appear on a Stripe-issued form. For a payment, Stripe assigns the tax year by the balance transaction's `available_on`. For 1099-K box 1b, `card_present` and `interac_present` are card-present. Others are card-not-present in this guide. The 1099-K calculation includes credit Transfers to connected accounts and excludes debits. A separate charge and transfer normally use the transfer amount. Use `source_transaction` to associate the charge, since Stripe classifies an unlinked transfer as card-not-present. Later linking on the Charge can make the guide treat it as a destination charge for calculation. The exchange rate uses the market rate on transaction creation day. A canceled asynchronous payment that otherwise would have succeeded might still appear in either payment-based method (lines 121–165).

- [[source-stripe-connect-get-started-tax-reporting#November 2026 Connect 1099 tax form settings]] — US Connect 1099 settings, calculation method, consent and delivery.

- [[source-stripe-connect-file-tax-forms#November 2026 Connect 1099 issuer and consolidation workflow]] — Connect pricing and 1099 issuer scope, grouped thresholds and manual consolidation.

### Reconcile forms in bulk

1. Export each form type and confirm filters. Match by connected account ID, form type and tax year. Keep manual adjustments separate from Stripe-calculated amounts.
2. For payment-based totals use **Balance change from activity → Itemized** in UTC. Include early-created rows if available in the tax year, since report date filtering uses creation time. Filter the result by UTC `available_on` and apply the selected method's fee, refund and transfer rules.
3. For payouts-only totals use **Payouts → Itemized**, which lacks `available_on` and separate payout-reversal rows. Retrieve underlying payout balance transactions using `balance_transaction_id` and account for reversals separately. Use the payout and reversal transactions' UTC `available_on` for tax-year matching, and compare payouts minus reversals.
4. Compare **Calculation Amount** in individual form logs if differences remain. The Dashboard supports these logs for tax year 2022 onward. Manual CSV/editor adjustments and custom metadata are outside the log. Use a connected-account itemized Balance report from the Reporting API with the relevant metadata and join on shared balance transaction or charge IDs. Itemized reports can omit calculations used for the form (lines 167–195).

- [[source-stripe-connect-file-tax-forms#November 2026 Connect tax form filing]] — Dated Connect Dashboard filing windows and filing inputs.

## Related Pages

- [[stripe]] and [[stripe-tax-reporting-forms#Related routes]] — provider and form-specific guidance.
- [[stripe-index#api/tax_reporting]] — Tax Reporting API routes.
- [[stripe-financial-reporting#Report Types]] — related report types.

- [[source-stripe-connect-correct-tax-forms#November 2026 Connect tax form corrections]] — Dated 1099 corrections and platform workflows.

- [[source-stripe-connect-identify-forms-missing-information#November 2026 Connect tax forms missing information]] — Dated Connect 1099 missing tax information and correction routes.

## Raw Sources

- [[raw/stripe-connect-calculation-methods-2026-11-07|Connect 1099 calculation methods, 2026-11-07]]
