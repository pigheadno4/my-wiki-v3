---
title: "Stripe Revenue Recognition"
type: concept
category: technology
tags: [stripe, revenue-recognition, accrual-accounting]
---

## Overview

Stripe Revenue Recognition calculates, defers and reports revenue for accrual accounting. The November 7, 2026 guides describe how the timing of recognition depends on the transaction and the service period.

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

> [!warning] Contradiction
> **Cancellation without a refund.** The November 7, 2026 [[source-stripe-revenue-recognition-methodology-subscriptions-and-invoicing|subscriptions and invoicing methodology]] says cancellation alone leaves a finalized invoice on its original revenue schedule. In the [[source-stripe-revenue-recognition-examples-contra|contra example]], immediate cancellation without a refund causes immediate recognition of the remaining deferred revenue because the example treats the performance obligation as fulfilled. The guides do not establish when that assumption applies.

## Sources

- [[source-stripe-revenue-recognition-chart-of-accounts]] — Guide to Revenue Recognition account classifications, general ledger mapping rules and closed-period corrections.
- [[source-stripe-revenue-recognition-chart-of-accounts-bulk-account-mappings]] — Revenue Recognition guide to bulk CSV account mappings, conditional rules and recovery from partial uploads.
- [[source-stripe-revenue-recognition-connect]] — Connect platform guide comparing recognized revenue and access across three charge models, including the private preview for application fee amortization.
- [[source-stripe-revenue-recognition-connect-charges-transfers]] — Connect accounting guide covering separate platform charges, transfers as contra revenue and transfer reversals.
- [[source-stripe-revenue-recognition-connect-destination-charges]] — November 7, 2026 guide to Connect destination charge fee recognition, refund accounting, journal audits and private preview setup.
- [[source-stripe-revenue-recognition-connect-direct-charges]] — Connect direct charges guide covering platform application-fee recognition and contra revenue under both fee refund paths.
- [[source-stripe-revenue-recognition-examples]] — Revenue Recognition examples guide covering default amortization granularity and configurable alternatives.
- [[source-stripe-revenue-recognition-examples-contra]] — Revenue Recognition guide with worked contra accounting examples for customer balances, refunds, voids, bad debt, recoveries, disputes, losses and subscription cancellations.

> [!warning] Contradiction
> The guide contains unresolved discrepancies in the full-refund amount and the February recognition schedule for an uncollectible invoice with applied customer credit. See [[source-stripe-revenue-recognition-examples-contra]].

- [[source-stripe-revenue-recognition-examples-credit-notes]] — Credit note accounting examples covering payment timing, invoice line allocation, contra revenue, deferred revenue and a May void reversal.

> [!warning] Contradiction
> The example without line items contains unresolved discrepancies in the March DeferredRevenue and June CreditNotes ending balances. See [[source-stripe-revenue-recognition-examples-credit-notes]].

- [[source-stripe-revenue-recognition-examples-currency]] — Revenue Recognition guide with monthly FX loss entries for delayed payments, refunds and disputes, plus examples of single and multiple settlement currencies.
- [[source-stripe-revenue-recognition-examples-exclusion]] — Revenue Recognition examples covering exclusion of cash payments, customer credit payments and unpaid invoices across accounting periods.
- [[source-stripe-revenue-recognition-examples-other-examples]] — Revenue Recognition accounting examples for externally paid invoices, refunds, cash-basis fees and fee reconciliation.
- [[source-stripe-revenue-recognition-examples-subscriptions]] — Subscription accounting examples covering monthly and annual deferrals and unbilled receivables for mid-cycle upgrades and downgrades.
- [[source-stripe-revenue-recognition-examples-tax]] — Revenue Recognition tax examples covering exemptions, inclusive and exclusive rates, and invoice items billed across accounting periods.
- [[source-stripe-revenue-recognition-get-started]] — November 7, 2026 setup guide for subscription and usage recognition, billing rules, service periods and Dashboard reporting.
- [[source-stripe-revenue-recognition-invite-accountant]] — Guide to Revenue Recognition Accountant permissions, Dashboard restrictions and email invitations.
- [[source-stripe-revenue-recognition-methodology]] — Methodology guide covering recognition timing by transaction type, the default chart of accounts and journal entries for billing events and negative invoice lines.
- [[source-stripe-revenue-recognition-methodology-bank-transfers]] — November 7, 2026 methodology guide to customer-level accounting for bank transfers, unused funds, overdrafts and FX differences.

> [!warning] Contradiction
> The guide’s timelines and ledgers disagree on several amounts and totals. Its FX transfer example also conflicts with the account and FX descriptions and does not demonstrate the stated more-than-90-day condition. See [[source-stripe-revenue-recognition-methodology-bank-transfers]].

- [[source-stripe-revenue-recognition-methodology-multi-currency]] — Multi-currency Revenue Recognition methodology guide covering exchange-rate timing, invoice and refund journal entries, and functional currency translation.
- [[source-stripe-revenue-recognition-methodology-refunds-and-disputes]] — Revenue Recognition methodology guide covering refund and dispute accounting, same-period refund presentation and recoverables after a dispute win.
- [[source-stripe-revenue-recognition-methodology-subscriptions-and-invoicing]] — November 7, 2026 methodology guide covering subscription and invoice service periods, contra revenue, tax liabilities, customer credit and payment allocation corrections.
- [[source-stripe-revenue-recognition-overrides]] — Guide to Revenue Recognition transaction overrides, exclusion eligibility, correction and deletion timing, and planned deprecation.
- [[source-stripe-revenue-recognition-performance-obligations-api]] — Preview API guide to recording invoice-line fulfillment and recognizing deferred revenue as a prepaid package is used.
- [[source-stripe-revenue-recognition-revenue-settings]] — Dashboard settings guide covering recognition timing, journal entries, deferred revenue classification and corrections to closed periods.
- [[source-stripe-revenue-recognition-revenue-settings-accounting-period-control]] — Revenue Recognition controls guide covering calendar transitions, closing and reopening periods, and the order of rule changes and corrections.
- [[source-stripe-revenue-recognition-revenue-settings-examples]] — Revenue Recognition settings guide with worked examples of recognition timing, recovery entries, deferred balances, currency conversion and discount accounting.
- [[source-stripe-revenue-recognition-rules]] — November 7, 2026 guide to default revenue treatments, custom rule priority, report status, audit history and closed-period corrections.
- [[source-stripe-revenue-recognition-rules-create-a-rule]] — Dashboard guide to Revenue Recognition rule matching, retroactive corrections, treatment compatibility and ordered amortization examples.
- [[source-stripe-revenue-recognition-standalone-selling-price]] — November 2026 guide to standalone selling prices for bundles, component recognition schedules and retroactive accounting corrections.

> [!warning] Contradiction
> The example described both a three-month and a one-year warranty and showed February receivables of −45 at invoice level versus −450 across components. See [[source-stripe-revenue-recognition-standalone-selling-price]].

## Related

- [[stripe-financial-reporting]]
- [[stripe]]
