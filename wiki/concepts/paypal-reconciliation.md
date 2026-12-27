---
title: "PayPal reconciliation reports and transaction codes"
type: concept
category: technology
tags: [paypal, reconciliation]
---

## PayPal reconciliation reports and transaction codes

Use these merchant reporting guides to reconcile balances, disbursements, cases and transaction details. The report references explain event codes and terminology. See [[paypal-reports]] for statements and [[paypal-partner-reports]] for partner files.

> [!warning] T-code examples differ by source
> The July 15 and December 26, 2026 [[source-paypal-portal-reports-reference-t-codes|portal references]] list `T0006` for Express Checkout, `T0007` for standard web checkout, `T0111` for a warranty fee and `T0200` for general currency conversion. The April 18, 2026 [[source-paypal-reports-fields-formats|Activity Download examples]] label those codes payment received, payment sent, refund issued and chargeback initiated, respectively. Check the report and reference date before interpreting a code.

## Sources

- [[source-paypal-portal-reports-balance]] - 2026-12-26 · Balance Reconciliation report guide for merchants matching daily activity and totaling net-billed fees with `Total Net Fees` and gross-settled fees by merchant account with `Invoiced Fees`
- [[source-paypal-portal-reports-case-report-specification]] - 2026-12-26 · Case Report (DDR) specification for merchants tracking daily dispute and claim changes, with SFTP account requirements, concurrent version testing and conflicting file limits in the structure and version 8.1 history
- [[source-paypal-portal-reports-disbursement-reconciliation]] - 2026-12-26 · Disbursement Reconciliation Report for automatic settlements, covering deposits, fees and reversals by Transfer ID and merchant account. Use the Balance report for manual withdrawals, auto sweep or daily reconciliation before payouts
- [[source-paypal-portal-reports-reference-t-codes]] - 2026-12-26 · Transaction event code reference for reconciling PayPal reports, interpreting credits and debits relative to the subject, and distinguishing Duty Clear holds pending shipment confirmation from hold releases and post-confirmation fees
- [[source-paypal-portal-reports-reference-terminology]] - 2026-12-26 · PayPal reporting terminology for accounting records, distinct payment method and instrument lists, and individual merchant filenames with conflicting length limits. PayPal ended giropay support July 1, 2024 and Sofort support April 19, 2024
- [[source-paypal-portal-reports-transaction-detail]] - 2026-12-26 · Transaction Detail report specification for reconciling all account transactions, including processing status `R` awaiting final settlement confirmation. Users must be approved merchants. SFTP retrieval also requires an SFTP account
