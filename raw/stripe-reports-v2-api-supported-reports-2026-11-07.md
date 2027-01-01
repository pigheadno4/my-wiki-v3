<!-- Source URL: https://docs.stripe.com/reports/v2-api-supported-reports -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# [Deprecated] Supported reports

Report types available with the v2 Reporting API.

The content on this page is deprecated and is superseded by:

- [Run a report from the Reports v2 API](https://docs.stripe.com/data/api/reports.md)

> #### Use the Queries and Reports API for new integrations
> 
> The [Queries and Reports API](https://docs.stripe.com/data/api/reports.md) replaces the v2 Reporting API. Its report catalog is larger than the list on this page, includes Stripe Sigma query templates, and can show the SQL behind a report. To see the reports you can run with the Queries and Reports API, [list available reports](https://docs.stripe.com/data/api/reports.md#list-reports).

This guide lists the reports you can generate with the v2 Reporting API.

## Balance reports

The Balance summary report is similar to a bank statement, helping you to reconcile your Stripe balance at the end of the month. You can use it to reconcile your Stripe balance and download your categorized transaction history. For more details, see the [Balance report](https://docs.stripe.com/reports/balance.md).

| Report name | Live mode report ID | Sandbox report ID | Supports aggregated execution |
| --- | --- | --- | --- |
| `balance_change_from_activity.itemized` | `report_61SucuXxBYxjgGS9S5` | `report_test_61SucuXLznFThA3WE5` | False |
| `balance_change_from_activity.summary` | `report_61SucxGjCGSg88wJ35` | `report_test_61SucxGq2c7o4WsCv5` | True |
| `balance.summary` | `report_61Sud3n5oAGVCWiSr5` | `report_test_61Sud3nd37HpUFYD75` | True |
| `connected_account_balance_change_from_activity.itemized` | `report_61SzynA3fHL4mB8oA5` | `report_test_61SzynA5GEyQ4ozfF5` | False |
| `connected_account_balance_change_from_activity.summary` | `report_61SzyfUwaJOWeK1Ci5` | `report_test_61SzyfU025CEjE4Tg5` | True |
| `connected_account_balance.summary` | `report_61SzxuMc9QCVud7Rw5` | `report_test_61SzxuMxWjr81HBtM5` | True |
| `payouts.itemized` | `report_61Sud0tJaM66vrZ2H5` | `report_test_61Sud0t61LpHNNwwl5` | False |
| `payouts.summary` | `report_61SzyOrweavWyp7is5` | `report_test_61SzyOrt9YZfsm1HD5` | True |
| `connected_account_payouts.itemized` | `report_61SzyYQ59SCBgQeaz5` | `report_test_61SzyYQrv7QnY9dY05` | False |
| `connected_account_payouts.summary` | `report_61SzyRiBWAW917aFW5` | `report_test_61SzyRiJf7X3XUi4d5` | True |

## Payout reconciliation reports

The Payout reconciliation report helps you match the payouts you receive in your bank account with the batches of payments and other transactions that they relate to. You can use it to reconcile each payout with the batch of transactions it settles. For more details, see the [Payout reconciliation report](https://docs.stripe.com/reports/payout-reconciliation.md).

| Report name | Live mode report ID | Sandbox report ID | Supports aggregated execution |
| --- | --- | --- | --- |
| `connected_account_ending_balance_reconciliation.itemized` | `report_61TKKQELcyAVpfaLE5` | `report_test_61TKKQE4w2ht9oRdT5` | False |
| `connected_account_ending_balance_reconciliation.summary` | `report_61TKKb9wKDA896cHH5` | `report_test_61TKKb94mMHg6Ip9G5` | True |
| `connected_account_payout_reconciliation.itemized` | `report_61TKJ11Z2wJnY2PeX5` | `report_test_61TKJ11frwtnlUGn15` | False |
| `connected_account_payout_reconciliation.summary` | `report_61TKKXoRWbWfqrcnI5` | `report_test_61TKKXoRtmPMWjCUa5` | True |
| `ending_balance_reconciliation.itemized` | `report_61TKJ4vlx175CjGzY5` | `report_test_61TKJ4vO5EWQd3pBw5` | False |
| `ending_balance_reconciliation.summary` | `report_61TKJqxahbh2GoQ1r5` | `report_test_61TKJqxpbk0Ejt6H35` | True |
| `payout_reconciliation.itemized` | `report_61St5yw7RsajzBbho5` | `report_test_61St5ywQTx5EGQiyI5` | False |
| `payout_reconciliation.summary` | `report_61TKJfL2AjnQ9DrtT5` | `report_test_61TKJfL0lwHgEsRXL5` | True |

## Fees reports

The Fees report provides a list of all the fees taken from your Stripe balance, Fee credits balance, and financial accounts. It includes fees charged by Stripe, networks, and external partners for your use of Stripe products and services. For more details, see the [Fees report](https://docs.stripe.com/reports/all-fees.md).

| Report name | Live mode report ID | Sandbox report ID | Supports aggregated execution |
| --- | --- | --- | --- |
| `all_fees.balance_transaction_created.itemized` | `report_61TPLAzZpGsc9VHLi5` | Not applicable | False |
| `all_fees.balance_transaction_created.summary` | `report_61TPLFZuuIrHk00Hs5` | Not applicable | True |
| `all_fees.incurred_at.itemized` | `report_61TPL7tYl3Dc5K8VN5` | Not applicable | False |

## Tax reports

The Tax report provides data related to the tax calculated and charged for your transactions by location. For more details, see [Tax reporting](https://docs.stripe.com/tax/reports.md).

| Report name | Live mode report ID | Sandbox report ID | Supports aggregated execution |
| --- | --- | --- | --- |
| `tax.filing.itemized` | `report_61TPAeqEn26SZAJPl5` | `report_test_61TPAeqK48tOMkcJk5` | False |
| `tax.transactions.itemized` | `report_61TP67K21YKqOqy5j5` | `report_test_61TP67KmBk8K5jI1c5` | False |
| `connected_account_tax.transactions.itemized` | `report_61TP6Bx9j8B6Va7EN5` | `report_test_61TP6BxJvlq7axF1i5` | False |

## Revenue recognition reports

The Revenue recognition report provides recognized and deferred revenue data for accounting. Specifically, the debits and credits report shows a granular view of all transaction entries recorded within your accounting system. For more details, see [Debits and credits](https://docs.stripe.com/revenue-recognition/reports/debits-and-credits.md).

| Report name | Live mode report ID | Sandbox report ID | Supports aggregated execution |
| --- | --- | --- | --- |
| `revenue_recognition.debit_credit_by_customer` | `report_61T0MT287O64NG0CK5` | `report_test_61T0MT2zEjq0K3wH05` | False |
| `revenue_recognition.debit_credit_by_invoice` | `report_61T0MZm7rxeWcETQC5` | `report_test_61T0MZmRSIpg5VBTC5` | False |
| `revenue_recognition.debit_credit_by_invoice_line_item` | `report_61T0MWjdlv8zAmpU85` | `report_test_61T0MWjtDxqDBnDQy5` | False |
| `revenue_recognition.debit_credit_by_price` | `report_61T0Mcsh9H7SkQP2i5` | `report_test_61T0McsycvuJ8MBp35` | False |
| `revenue_recognition.debit_credit_by_product` | `report_61T0MYHWIgOhu03W75` | `report_test_61T0MYHBJJv4dQxKN5` | False |
| `revenue_recognition.debit_credit_summary` | `report_61T0Mb1jJlTJWtn2w5` | `report_test_61T0Mb1m4SG7GODMe5` | True |
