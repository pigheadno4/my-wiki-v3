<!-- Source URL: https://developer.paypal.com/platforms/reports/partner-reports-overview.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Reports overview for partners
description: Learn which PayPal reports to use for common partner reconciliation
  use cases, including merchant reconciliation and partner financial
  reconciliation.
---

# Reports overview for partners (/platforms/reports/partner-reports-overview)



Use PayPal reports to monitor and reconcile business activity across one or more merchant accounts.

Reports help you track transactions, revenue, fees, payouts, and disputes.

All partner reports are delivered through SFTP only. Partners have two primary use cases:

* Reconciling data for their merchants
* Reconciling their own revenue, losses, and related financials

These are separated into two areas: Partner Merchant Reconciliation and Partner Financial Reconciliation.

## How to access reports [#how-to-access-reports]

1. Identify the relevant use case using the tables.
2. Enable secure SFTP access so reports can be automatically delivered to your SFTP endpoint.
3. Work with your PayPal Customer Success Manager to subscribe to the appropriate reports.

## Recommended reports by use case [#recommended-reports-by-use-case]

The **Recommended report** column in the tables on the following tabs highlights reports that offer enhanced data visibility and simpler reconciliation workflows. Other reports remain fully supported, but we encourage all users, new and existing, to transition to the recommended reports for richer insights and easier accounting.

#### Partner merchant reconciliation

Use these reports to reconcile transactions processed on behalf of your merchants.

| Use case                                                                                                                                                                                                                     | Recommended report                                                                                                                                                                                                                                                              | Access method |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- |
| **Reconcile daily payments and fees** <br /><br />Reconcile daily payments and fees to account for all payment activity including sales, refunds, disputes, fees, and withdrawals. Understand payouts to your bank accounts. | [Balance Reconciliation Report (BRR)](/platforms/reports/partner-merchant-reconciliation/balance-reconciliation-report) <br /> Clear transaction categorization for simpler accounting, and end-to-end and full-stack reporting.                                                | SFTP          |
|                                                                                                                                                                                                                              | [Payouts Reconciliation Report (PYT)](/platforms/reports/partner-merchant-reconciliation/payouts-reconciliation) (Legacy merchants)                                                                                                                                             | SFTP          |
| **Reconcile IC++ fees** <br /><br />Reconcile IC++ fees for transaction-level breakdown of interchange, scheme, and PayPal fees for card transactions. Only applicable if you use IC++ pricing with gross billing.           | [Pricing Transaction Report](/platforms/reports/partner-merchant-reconciliation/pricing-transaction) (Legacy merchants)                                                                                                                                                         | SFTP          |
|                                                                                                                                                                                                                              | [Pricing Summary Report](/platforms/reports/partner-merchant-reconciliation/pricing-summary) (Legacy merchants)                                                                                                                                                                 | SFTP          |
| **Analyze payment attempts and declines** <br /><br />Analyze payment attempts and declines to understand reasons behind processor and card declines, including fraud risk data if you use PayPal fraud protection.          | [Attempts and Declines report](/platforms/reports/partner-merchant-reconciliation/attempts-declines)                                                                                                                                                                            | SFTP          |
| **Track disputes and chargebacks** <br /><br />Track disputes and chargebacks for a consolidated view of case status and outcomes.                                                                                           | [Marketplaces Case Reconciliation report](/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation)                                                                                                                                                   | SFTP          |
| **Reconcile revenue share** <br /><br />Reconcile revenue share payouts from PayPal against the transactions that contribute to revenue share.                                                                               | [Revenue Share Transactions report](/platforms/reports/partner-merchant-reconciliation/revenue-share-transactions) <br /> Complete revenue-share payout reconciliation, and transaction-level fee transparency and revenue-share visibility. Supports all revenue-share models. | SFTP          |
|                                                                                                                                                                                                                              | [Pricing Transaction report](/platforms/reports/partner-merchant-reconciliation/pricing-transaction) (Legacy merchants)                                                                                                                                                         | SFTP          |
|                                                                                                                                                                                                                              | [Pricing Summary report](/platforms/reports/partner-merchant-reconciliation/pricing-summary) (Legacy merchants)                                                                                                                                                                 | SFTP          |

#### Partner financial reconciliation

Use these reports to reconcile your own revenue and losses.

| Use case                                                                                                                                                                | Recommended report                                                                                             | Delivery |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | -------- |
| **Partner fee reconciliation** <br /><br />Reconcile revenue from the partner fee account maintained with PayPal.                                                       | [Partner Fee Balance report](/platforms/reports/partner-financial-reconciliation/balance)                      | SFTP     |
| **Partner fee payout reconciliation** <br /><br />Reconcile payouts from the partner fee account.                                                                       | [Partner Fee Disbursement report](/platforms/reports/partner-financial-reconciliation/disbursement)            | SFTP     |
| **Partner loss reconciliation** <br /><br />Reconcile activity in the loss account and any financial account maintained with PayPal other than the partner fee account. | [Financial Detail report](/platforms/reports/partner-financial-reconciliation/partner-loss/financial-detail)   | SFTP     |
| **Financial summary for partner accounts** <br /><br />High-level summary of partner financial account activity.                                                        | [Financial Summary report](/platforms/reports/partner-financial-reconciliation/partner-loss/financial-summary) | SFTP     |
