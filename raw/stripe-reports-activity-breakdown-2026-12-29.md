<!-- Source URL: https://docs.stripe.com/reports/activity-breakdown -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Activity breakdown

View your data from summary totals to individual transaction details.

View your financial report data from summary totals to individual transaction details in the Stripe Dashboard. Filter and analyze transactions instead of downloading CSV files. Use activity breakdown for:

- **Transaction reconciliation**: Understand the specific transactions that contribute to summary totals.
- **Audit preparation**: Provide detailed transaction history for accounting periods.
- **Customer analysis**: Analyze payment patterns and activity for specific customers.
- **Financial reporting**: Support detailed financial analysis and reporting requirements.
![Activity breakdown view showing transaction details](https://b.stripecdn.com/docs-statics-srv/assets/activity-breakdown.954cb8cda6462906936a8eea0ee1ead5.png)

## Before you begin

Activity breakdown is only available for [platform account](https://docs.stripe.com/connect.md) reports.

## Access activity breakdown 

Access activity breakdown by clicking amounts in the following reports to audit the underlying transactions that contribute to account balances and changes:

- [Balance summary](https://docs.stripe.com/reports/balance.md): Click amounts in the **Balance change from activity** section.
- [Payout reconciliation](https://docs.stripe.com/reports/payout-reconciliation.md): Click amounts in the **Payout reconciliation** and **Ending balance reconciliation** sections.

Activity breakdown automatically inherits the date range and currency from the report you’re navigating from.

## Key features 

Activity breakdown provides the following features to help you analyze your transaction data.

### Filter 

Filter transaction-level activity to focus your analysis on specific subsets of data:

- **Customer**: Focus on activity from specific customers using search functionality to find customers by name, email, or ID.
- **Payment method**: Filter by payment method type to analyze transactions by how customers paid.
- **Country**: View transactions from specific countries to understand geographic payment patterns.
- **Products**: Analyze activity for specific products or services to understand product-specific transaction patterns.

### Export 

Download detailed reports in CSV format. If pagination limits the display, the export still includes the full dataset.

- Click **Download** to export the filtered data as a CSV file.
- The export includes all transactions matching your current filters, not just the visible page.

### Customize columns 

Customize which columns display in your view using **Edit columns**. Your column preferences apply to the on-screen view. For exports, column selection is available similar to itemized reports.

## Available columns 

The available columns vary depending on the report you select.

### Balance change from activity drilldown

| Column name | Default | Description |
| --- | --- | --- |
| amount | ✓ | Gross amount of the transaction in major currency units |
| automatic_transfer_id |  | ID of the automatically created payout associated with this transaction |
| available_on |  | The date the transaction's net funds will become available in the Stripe balance |
| balance_transaction_id |  | Unique identifier for the balance transaction |
| card_country |  | Two-letter ISO code representing the country of the card |
| country |  | Country of transaction for both card and non-card payments |
| created | ✓ | Time at which the balance transaction was created in the requested timezone |
| currency | ✓ | Three-letter ISO currency code |
| customer_email | ✓ | Email address of the customer associated with this transaction |
| customer_id |  | The unique ID of the related customer, if any |
| customer_name | ✓ | Name of the customer associated with this transaction |
| description |  | Description attached to the balance transaction |
| fee |  | Fees paid for this transaction in major currency units |
| invoice_id |  | Unique ID for the associated invoice, if any |
| net |  | Net amount of the transaction in major currency units |
| payment_intent_id |  | The unique ID of the related Payment Intent, if any |
| payment_method_type | ✓ | The type of payment method used in the related payment |
| product_ids |  | List of product IDs associated with this balance transaction. |
| product_names |  | List of product names associated with this balance transaction. |
| reporting_category | ✓ | Categorization of the balance transaction |
| source_id |  | The Stripe object to which this transaction is related |

### Payout reconciliation drilldown

| Column name | Default | Description |
| --- | --- | --- |
| amount | ✓ | Gross amount of the transaction in major currency units |
| automatic_transfer_id |  | ID of the automatically created payout associated with this transaction |
| available_on |  | The date the transaction's net funds will become available in the Stripe balance |
| balance_transaction_id |  | Unique identifier for the balance transaction |
| card_country |  | Two-letter ISO code representing the country of the card |
| country |  | Country of transaction for both card and non-card payments |
| created | ✓ | Time at which the balance transaction was created in the requested timezone |
| currency | ✓ | Three-letter ISO currency code |
| customer_email | ✓ | Email address of the customer associated with this transaction |
| customer_id |  | The unique ID of the related customer, if any |
| customer_name | ✓ | Name of the customer associated with this transaction |
| description |  | Description attached to the balance transaction |
| fee |  | Fees paid for this transaction in major currency units |
| invoice_id |  | Unique ID for the associated invoice, if any |
| net |  | Net amount of the transaction in major currency units |
| payment_intent_id |  | The unique ID of the related Payment Intent, if any |
| payment_method_type | ✓ | The type of payment method used in the related payment |
| product_ids |  | List of product IDs associated with this balance transaction. |
| product_names |  | List of product names associated with this balance transaction. |
| reporting_category | ✓ | Categorization of the balance transaction |
| source_id |  | The Stripe object to which this transaction is related |
| trace_id |  | Unique trace ID of the automatic payout associated with this transaction, provided by the receiving bank or payment network (if available) |

### Ending balance drilldown

| Column name | Default | Description |
| --- | --- | --- |
| amount | ✓ | Gross amount of the transaction in major currency units |
| automatic_transfer_id |  | ID of the automatically created payout associated with this transaction |
| available_on |  | The date the transaction's net funds will become available in the Stripe balance |
| balance_transaction_id |  | Unique identifier for the balance transaction |
| card_country |  | Two-letter ISO code representing the country of the card |
| country |  | Country of transaction for both card and non-card payments |
| created | ✓ | Time at which the balance transaction was created in the requested timezone |
| currency | ✓ | Three-letter ISO currency code |
| customer_email | ✓ | Email address of the customer associated with this transaction |
| customer_id |  | The unique ID of the related customer, if any |
| customer_name | ✓ | Name of the customer associated with this transaction |
| description |  | Description attached to the balance transaction |
| fee |  | Fees paid for this transaction in major currency units |
| invoice_id |  | Unique ID for the associated invoice, if any |
| net |  | Net amount of the transaction in major currency units |
| payment_intent_id |  | The unique ID of the related Payment Intent, if any |
| payment_method_type | ✓ | The type of payment method used in the related payment |
| product_ids |  | List of product IDs associated with this balance transaction. |
| product_names |  | List of product names associated with this balance transaction. |
| reporting_category | ✓ | Categorization of the balance transaction |
| source_id |  | The Stripe object to which this transaction is related |

## Feedback and improvements 

Click **Give feedback** in activity breakdown to share your input and suggest improvements. Your feedback helps us improve functionality, usability, and add features that support your reconciliation and analysis workflows.

## Integrate with other reports 

Activity breakdown integrates with other financial reports. Use the breadcrumb navigation to maintain context as you navigate across your analysis workflow.

- [Balance summary](https://docs.stripe.com/reports/balance.md): Access activity breakdown from the **Balance change from activity** section.
- [Payout reconciliation](https://docs.stripe.com/reports/payout-reconciliation.md): Access activity breakdown from payout and ending balance sections.
