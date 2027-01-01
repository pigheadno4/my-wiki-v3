<!-- Source URL: https://docs.stripe.com/reports/report-types/financial-accounts -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Financial account report

Reconcile your Financial account balance and download your categorized transaction history.

Use Financial account reports to analyze activity that impacts your financial account balance and view data related to your payments activity. The Balance summary section displays your starting and ending Stripe balance for the selected date range. You can view a detailed list of your transactions by [reporting category](https://docs.stripe.com/reports/reporting-categories.md) in the **Balance change from activity** section, including all transactions that affect your balance. These reports help you understand your payments activity and allow you to include the data in your API calls.

You can also download the CSV from the Financial account report in the Dashboard.

The tables below define the required and optional parameters to run each report type, and the schema of the CSV output.

| Report type | Required run parameters | Optional run parameters |
| --- | --- | --- |
| connected_account_financial_account_balance_change_from_activity.itemized.1 | interval_start, interval_end | timezone, decimal_separator, connected_account, connected_accounts, columns |
| connected_account_financial_account_balance_change_from_activity.summary.1 | interval_start, interval_end | timezone, decimal_separator, connected_account, connected_accounts, columns |
| connected_account_financial_account_balance.summary.1 | interval_start, interval_end | timezone, decimal_separator, connected_account, connected_accounts, columns |
| financial_account_balance_change_from_activity.itemized.1 | interval_start, interval_end | currency, decimal_separator, timezone, columns |
| financial_account_balance_change_from_activity.itemized.2 | interval_start, interval_end | currency, decimal_separator, timezone, columns |
| financial_account_balance_change_from_activity.itemized.3 | interval_start, interval_end | decimal_separator, timezone, columns |
| financial_account_balance_change_from_activity.summary.1 | interval_start, interval_end | timezone, decimal_separator, columns |
| financial_account_balance.summary.1 | interval_start, interval_end | timezone, currency, decimal_separator, columns |
| financial_account_balance.summary.2 | interval_start, interval_end | timezone, decimal_separator, columns |

## Available columns  

You can customize the columns that appear in the reports when you download them in the Dashboard or using the [Reporting API](https://docs.stripe.com/reports/api.md). The available columns in each type of report are described below.

### Itemized financial account balance change from activity

API report type: financial_account_balance_change_from_activity.itemized.1

| Column name | Default | Description |
| --- | --- | --- |
| amount | ✓ | Amount of this activity, expressed in minor units like 123 for 1.23 USD. |
| cash_balance_impact | ✓ | Impact to the `cash` balance. In minor units like 123 for 1.23 USD. |
| category | ✓ | A category used to classify the Transaction. Possible values are `adjustment`, `outbound_payment`, `outbound_transfer`, `received_credit`, `received_debit`, `return`, `inbound_transfer`, `stripe_fee`. |
| created | ✓ | Time at which the object was created. All dates in the requested timezone, or UTC if not provided. |
| created_utc |  | Time at which the object was created. Dates in UTC. |
| currency | ✓ | Three-letter [ISO code for the currency](https://stripe.com/docs/currencies) of the Transaction. All Transactions are single currency. |
| description | ✓ | An arbitrary string attached to the Transaction. Often useful for displaying to users. |
| financial_account_id |  | ID of the Financial account that this Transaction is for. |
| flow_id |  | The ID of the flow that produced this Transaction. |
| flow_type | ✓ | The type of the flow that produced this Transaction. Possible values are `adjustment`, `outbound_payment`, `outbound_transfer`, `received_credit`, `received_debit`. |
| inbound_pending_balance_impact | ✓ | Impact to the `inbound_pending` balance. In minor units like 123 for 1.23 USD. |
| outbound_payment_metadata[key] |  | Additional metadata fields associated with OutboundPayments. |
| outbound_pending_balance_impact | ✓ | Impact to the `outbound_pending` balance. In minor units like 123 for 1.23 USD. |
| posted_at |  | Time at which the status transitioned to posted. All dates in the requested timezone, or UTC if not provided. |
| posted_at_utc |  | Time at which the status transitioned to posted. Dates in UTC. |
| recipient_email |  | The default contact email address of the recipient of the transaction, if any. |
| status | ✓ | Status of the Transaction. Possible values are `pending`, `posted`, `void`. |
| to_destination_id |  | The outbound destination ID to which funds were sent, if any. |
| transaction_id | ✓ | Unique identifier for the object. |
| void_at |  | Time at which the status transitioned to void. All dates in the requested timezone, or UTC if not provided. |
| void_at_utc |  | Time at which the status transitioned to void. Dates in UTC. |

### Itemized financial account balance change from activity

API report type: financial_account_balance_change_from_activity.itemized.2

| Column name | Default | Description |
| --- | --- | --- |
| amount | ✓ | Amount of this activity, expressed in minor units like 123 for 1.23 USD. |
| available_balance_impact | ✓ | Impact to the `available` balance. In minor units like 123 for 1.23 USD. |
| category | ✓ | A category used to classify the Transaction. Possible values are `adjustment`, `outbound_payment`, `outbound_transfer`, `received_credit`, `received_debit`, `return`, `inbound_transfer`, `stripe_fee`. |
| created | ✓ | Time at which the object was created. All dates in the requested timezone, or UTC if not provided. |
| created_utc |  | Time at which the object was created. Dates in UTC. |
| currency | ✓ | Three-letter [ISO code for the currency](https://stripe.com/docs/currencies) of the Transaction. All Transactions are single currency. |
| description | ✓ | An arbitrary string attached to the Transaction. Often useful for displaying to users. |
| financial_account_id | ✓ | ID of the Financial account that this Transaction is for. |
| flow_id |  | The ID of the flow that produced this Transaction. |
| flow_type | ✓ | The type of the flow that produced this Transaction. Possible values are `adjustment`, `outbound_payment`, `outbound_transfer`, `received_credit`, `received_debit`. |
| inbound_pending_balance_impact | ✓ | Impact to the `inbound_pending` balance. In minor units like 123 for 1.23 USD. |
| outbound_payment_metadata[key] |  | Additional metadata fields associated with OutboundPayments. |
| outbound_pending_balance_impact | ✓ | Impact to the `outbound_pending` balance. In minor units like 123 for 1.23 USD. |
| posted_at |  | Time at which the status transitioned to posted. All dates in the requested timezone, or UTC if not provided. |
| posted_at_utc |  | Time at which the status transitioned to posted. Dates in UTC. |
| recipient_email |  | The default contact email address of the recipient of the transaction, if any. |
| status | ✓ | Status of the Transaction. Possible values are `pending`, `posted`, `void`. |
| to_payout_method_id |  | The payout method ID to which funds were sent, if any. |
| transaction_id | ✓ | Unique identifier for the object. |
| void_at |  | Time at which the status transitioned to void. All dates in the requested timezone, or UTC if not provided. |
| void_at_utc |  | Time at which the status transitioned to void. Dates in UTC. |

### Financial account summary

API report type: financial_account_balance.summary.1

| Column name | Default | Description |
| --- | --- | --- |
| amount | ✓ | Amount of this activity, expressed in minor units like 123 for 1.23 USD. |
| category | ✓ | One of `starting_balance` or `ending_balance`. |
| currency | ✓ | Three-letter [ISO code for the currency](https://stripe.com/docs/currencies) in which the amount is defined. |
| description | ✓ | One of Starting balance (YYYY-MM-DD) - the balance at the start of the period, or Ending balance (YYYY-MM-DD) - the balance at the end of a given period. |
| financial_account_id | ✓ | The unique identifier for the financial account for the given balance. |
