---
title: "Adyen invoice reconciliation guide"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/reporting/invoice-reconciliation"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/reporting/invoice-reconciliation/2026-12-27.md"
  - "adyen/docs/reporting/invoice-reconciliation/2026-09-15.md"
tags: [adyen, reporting, invoice-reconciliation, payment-processing-fees]
---

## Overview

Adyen’s December 27 guide uses the Interactive Payment Accounting Report (IPAR) at company or merchant account level to check Payment Processing invoice charges, prior deductions and monthly turnover. The Monthly Finance Report and Settlement details report support only partial reconciliation (lines 19, 48–56).

## Key takeaways

An active Customer Area user needs Merchant admin, Merchant report role, Merchant financial or Merchant POS Report role and an understanding of the invoice layout (lines 21–32). Configure the required columns, including applicable columns disabled by default (lines 58–90). For manual generation, select one invoice month from midnight on its first day to midnight on the next month’s first day, CET regardless of location. Select all events and check Generated reports. Generation may take up to three hours (lines 56, 92–126).

Match Record Type to each fee. Separate processing deductions from month-end charges (lines 136–173), non-settled Interchange++ authorisation fees from settled fees (lines 175–243), and refunds and chargebacks from both (lines 260–280). Non-transactional scheme fees and Account Updater require separate reports (lines 282–286, 313–318). Taxes and tier adjustments affect the monthly calculation (lines 288–298). Lines 304–403 cover additional services and contract-specific filters.

Gross fees minus prior deductions yield an amount due, credit or zero. Adyen adjusts the next payout by default and records the adjustment as Invoice deduction in the corresponding Settlement details report (lines 34–46).

> [!warning] Contradiction
> Conflict. The 2026-09-15 guide said acquiring and payment method fees arose only at Settled and listed Markup, Scheme Fees and Interchange (lines 64–74). The earlier wiki’s settled-only instruction is too broad for the 2026-12-27 guide. The wiki finds that December retains that wording at line 202 but explicitly includes non-settled Interchange++ authorisation scheme fees at lines 175–198. Use Settled for the settled component, now including Commission (lines 206–229). September’s four entries described a settled transaction (lines 26–33), not a required sequence for cancelled, refused or refunded payments. December gives separate refund and chargeback filters (lines 260–280).
>
> The 2026-09-15 guide required the report and invoice and specified the CET month boundaries without listing roles (lines 19–24). The 2026-12-27 guide retains those boundaries, specifies account and role requirements, and adds column configuration and all-event selection (lines 21–32, 58–126). September’s Received and SentForRefund processing comparison and possible extra charges remain, with conditional ReceivedIncrementalAuth and explicit blank-fee cases now documented (September lines 37–62, December lines 136–173). Both describe rounding differences and month-end costs less deductions. December qualifies the next-payout adjustment as the default and distinguishes credit and zero balances (September lines 78–90, December lines 34–46, 245–258).
>
> December adds separate report exceptions, taxes, tiering and service-specific checks (lines 282–403). September supplied no Accelerated Sales Day Payout filter rule. December makes extra filters contract-dependent, with merchant account and region as examples (lines 304–311). The wiki also finds an unresolved field conflict in December’s management and reconciliation service instructions. Lines 361–362 assign both Settled and Amex or Paypal to Payment Method, although lines 67–73 and 217 distinguish event status from payment method. The intended first filter is uncertain.

## Related

- [[adyen]] · [[adyen-reporting]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's invoice reconciliation guide explains how to match transaction costs in the [[source-adyen-docs-reporting-invoice-reconciliation-payment-accounting-report|Payment accounting report]] to items on the monthly Payment processing invoice. It is a reconciliation workflow using two separate artifacts, not the Payment accounting report's field specification or proof that a payout reached a bank. [[adyen]] [[adyen-reporting]]

### Key takeaways · 2026-09-15

- The guide requires the Payment accounting report and invoice for the relevant month. For a full month, it directs an Interactive payment accounting report from the first day of that month at `00:00:00` through the first day of the next month at `00:00:00`, using Central European Time. The linked report reference owns account access, column definitions, and generation behavior; this guide states no user-role prerequisite.
- For a settled transaction, the guide says to identify `Received`, `Authorised`, `SentForSettle`, and `Settled` report entries. To total Adyen processing fees, select `Received` and `SentForRefund` entries and add their `Processing Fee` amounts in the stated `Processing Fee Currency`. Compare that total with the invoice's **Specification of amounts already deducted from settlement → Processing Fees → Subtotal**.
- If that amount differs from the invoice Summary's **Processing Fees** line, consult **Specification of final calculation including discounts**. The guide also says extra lines may cover externally acquired transactions or transactions refused by the risk engine; do not assume a single report subtotal explains every invoice line.
- Acquiring and payment-method fees are charged at `Settled` status in this guide. For those entries, total `Markup`, `Scheme Fees`, and `Interchange`, then compare with the invoice's calculated amounts and itemized fees. Differences between payment-method fee sections may arise from transaction-level versus aggregate rounding; the sample amounts illustrate that mechanism, not a merchant-specific fee outcome.
- The invoice's **Amount due** is month-end calculated costs minus amounts already deducted. The guide says it is added to or deducted from the next payout and appears as an `Invoice deduction` entry in the corresponding Settlement details report. That is an invoice and future payout booking relationship, not proof of final bank receipt, complete reconciliation, or correct accounting treatment. Do not collapse processing fee, acquiring fee, invoice amount due, and payment gross/net into one figure.

### Detail locators · 2026-09-15

- Opening and prerequisites, lines 19–24: two required artifacts and the exact Interactive report month window/time zone.
- `## Step 1`, lines 26–35: the four `Record Type` entries for a settled transaction.
- `## Step 2` and `## Step 3`, lines 37–62: processing-fee record types/currency/amount, invoice subtotal versus Summary, and additional-fee lines.
- `## Step 4`, lines 64–86: `Settled` acquiring/payment-method fee fields, invoice comparison, and rounding illustration.
- `## Step 5`, lines 88–90: `Amount due` and next-payout `Invoice deduction` relationship.

### Related · 2026-09-15

- [[adyen-reporting]] — Adyen reporting and reconciliation routes.
- [[source-adyen-docs-reporting-invoice-reconciliation-payment-accounting-report]] — report grain, fields, generation, and access qualifications.
- [[source-adyen-docs-reporting-settlement-reconciliation-transaction-level-settlement-details-report]] — later payout-batch invoice-deduction entry.

## Raw Sources

- [[raw/adyen/docs/reporting/invoice-reconciliation/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/reporting/invoice-reconciliation/2026-09-15|Adyen invoice reconciliation guide, fetched 2026-09-15]]
