<!-- Source URL: https://docs.stripe.com/tax/imports -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Import transactions into Stripe Tax

Import transaction data from external platforms into Stripe Tax.

> #### Sign in to enable Stripe Tax
> 
> [Log in](https://dashboard.stripe.com/settings/tax) or [sign up](https://dashboard.stripe.com/register) to enable Stripe Tax.

Import transaction data from third-party platforms into Stripe Tax using CSV files. Consolidate sales data from multiple platforms to get a unified view of your tax obligations, simplify compliance, and make informed decisions about tax registration requirements.

Importing your transaction data from external platforms into Stripe Tax has several benefits:

- **Unified tax obligation monitoring**: Monitor thresholds for all sales channels, including non-Stripe transactions.
- **Simplified compliance**: Avoid manual reconciliation and aggregation of data from different platforms.
- **More accurate threshold monitoring**: Identify where you need to register for tax collection by consolidating transaction data in one place.
- **Manage data flexibly**: Import historical data for past obligations or maintain regular imports for ongoing monitoring.

## How it works

When you import transaction data into Stripe Tax:

1. You export your transaction data from external platforms.
2. You format the data into a CSV file with one row per line item (not per transaction).
3. [You upload the CSV file to Stripe Tax through the Dashboard](https://docs.stripe.com/tax/imports.md#import-your-transaction-data).
4. Stripe Tax validates and processes your data.
5. Access imported transactions in [reports](https://docs.stripe.com/tax/reports.md), [obligations monitoring](https://docs.stripe.com/tax/monitoring.md), and [filing and remittance](https://docs.stripe.com/tax/filing.md).

## CSV file format requirements

Your CSV file must follow a specific format with required columns. Include a header row in each file. Each row represents a line item, not a complete transaction. If a single transaction consists of multiple products or line items, list each line item as a separate row in the CSV file.

### Column reference

| Column name | Type | Example | Description |
| --- | --- | --- | --- |
| `source_transaction_id` | Text (Required) | `order_123abc` | Unique identifier for the transaction |
| `transaction_type` | Either `Sale`, `Refund`, or `Void` (Required) | `Sale` | The type of transaction |
| `transaction_version` | Number (Optional) | `1`, `1712863281` (Unix timestamp) | Numeric field to specify the most recent version of the transaction. Defaults to `1`. |
| `provider` | Text (Required) | `amazon`, `tax_jar`, `shopify` | External source of the transaction |
| `liable_transaction_id` | Text (Required for Refund or Void) | `order_abc123` | Source transaction ID that this refund or void is handling |
| `tax_rules_at` | Date and time (`yyyy-MM-dd HH:mm:ss z`) (Required) | `2024-02-22 18:42:47 UTC` | Date used to determine the tax rules and rates.6 |
| `created_at` | Date and time (`yyyy-MM-dd HH:mm:ss z`) (Required) | `2024-02-22 18:42:47 UTC` | Transaction creation date. Stored in transaction metadata as `external_created_at`.4 |
| `posted_at` | Date and time (`yyyy-MM-dd HH:mm:ss z`) (Required) | `2024-02-22 18:42:47 UTC` | The date that liability is assumed or reduced.6 |
| `currency` | Text ([ISO 4217](https://docs.stripe.com/currencies.md)) (Required) | `USD`, `EUR`, `GBP` | Settlement currency of the transaction |
| `tax_exempt` | Either `exempt`, `none`, or `reverse` (Required) | `exempt` | Tax exempt status of the transaction |
| `line_item.id` | Text (Required) | `item_123` | ID of the line item, must be unique across all line items and shipping line items. |
| `line_item.amount` | Decimal number1 (Optional) | `150.50` | Total amount for the line item **after applying discounts and including tax** |
| `line_item.product_id` | Text (Optional) | `prod_123` | Stripe product ID |
| `line_item.product_name` | Text (Optional) | `Premium Widget` | User-provided product name. Stored in line item metadata as `external_product_name`.4 |
| `line_item.product_description` | Text (Optional) | `High-quality widget for premium customers` | Free-form product description. Stored in line item metadata as `external_product_description`.4 |
| `line_item.product_tax_code` | Text (Required) | `txcd_99999999` | A Stripe [product tax code](https://docs.stripe.com/tax/tax-codes.md) that classifies this transaction.5 |
| `line_item.external_product_id` | Text (Optional) | `SKU123` | External product ID (for example, merchant SKUs). Stored in line item metadata as `external_product_id`.4 |
| `line_item.external_tax_code` | Text (Optional) | `TX456` | External tax code for the product. Stored in line item metadata as `external_tax_code`.4 |
| `line_item.tax_behavior` | Either `exclusive` (default) or `inclusive` (Optional) | `exclusive` | Tax behavior for line item unit amount |
| `line_item.unit_amount` | Decimal number1 (Required) | `50.12` | Cost of a single unit before applying discounts and before tax (if exclusive) or including tax (if inclusive) |
| `line_item.quantity` | Decimal number (Required) | `1`, `2`, `3.5` | Quantity of the unit |
| `line_item.amount_discount` | Decimal number1 (Optional) | `10.00` | Discount for given line item |
| `line_item.amount_tax` | Decimal number1 (Required) | `12.18` | Total amount of tax collected for the given line item |
| `shipping_line_item.id` | Text (Required if using shipping)2 | `ship_123` | ID of the shipping line item, must be unique across all line items and shipping line items. |
| `shipping_line_item.tax_behavior` | Either `exclusive` (default) or `inclusive` (Optional) | `exclusive` | Tax behavior for shipping line item |
| `shipping_line_item.amount` | Decimal number1 (Required if using shipping) | `5.99` | Cost of shipping before applying discounts and before tax (if exclusive) or including tax (if inclusive) |
| `shipping_line_item.amount_tax` | Decimal number1 (Required if using shipping) | `0.48` | Tax collected for shipping line item |
| `shipping_line_item.description` | Text (Optional) | `Express Shipping` | Free-form shipping line item description. Stored in shipping line item metadata as `external_description`.4 |
| `shipping_line_item.tax_code` | Either `txcd_00000000` or `txcd_92010001` (Required) | `txcd_92010001` | A Stripe [product tax code](https://docs.stripe.com/tax/tax-codes.md) that classifies the shipping line item. |
| `shipping_line_item.external_tax_code` | Text (Optional) | `TX789` | External tax code for shipping. Stored in shipping line item metadata as `external_tax_code`.4 |
| `shipping_line_item.amount_discount` | Decimal number1 (Optional) | `2.00` | Discount for shipping line item |
| `merchant_address.city` | Text (Optional) | `San Francisco` | Merchant city |
| `merchant_address.country` | Text ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)) (Required) | `US` | Merchant country |
| `merchant_address.line1` | Text (Optional) | `123 Commerce St` | Merchant address line 1 |
| `merchant_address.line2` | Text (Optional) | `Suite 400` | Merchant address line 2 |
| `merchant_address.postal_code` | Text (Required for US/CA) | `94111` | Merchant postal code |
| `merchant_address.state` | Text ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2) without country prefix) (Optional) | `CA` | Merchant state |
| `tax_ids.type` | [Tax ID Type](https://docs.stripe.com/billing/customer/tax-ids.md) (Required if any tax_ids fields are provided) | `eu_oss_vat`, `ca_qst` | Type of tax ID provided. |
| `tax_ids.value` | Text (Required if any tax_ids fields are provided) | `12-3456789` | Tax ID value. |
| `buyer_address.city` | Text3 (Optional) | `Boston` | Customer city |
| `buyer_address.country` | Text ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2))3 (Required) | `US` | Customer country |
| `buyer_address.line1` | Text3 (Optional) | `456 Main St` | Customer address line 1 |
| `buyer_address.line2` | Text3 (Optional) | `Apt 789` | Customer address line 2 |
| `buyer_address.postal_code` | Text3 (Required for US/CA) | `02108` | Customer postal code |
| `buyer_address.state` | Text ([ISO 3166-2](https://en.wikipedia.org/wiki/ISO_3166-2) without country prefix)3 (Optional) | `MA` | Customer state |

1 Amounts are represented as the currency in the primary denomination in decimal form. For example, `10.00` in USD is equal to `$10.00`.

2 Shipping line items are optional, but if included, certain fields become required.

3 For customer addresses, the [Stripe Tax address requirements](https://docs.stripe.com/tax/customer-locations.md#supported-formats) apply.

4 Use retained metadata for reporting and reconciliation.

5 Product tax codes with **Required** in the **Performance location requirement** column of the [product tax codes table](https://docs.stripe.com/tax/tax-codes.md) aren’t supported for imported transactions. Imports don’t include performance location data, so these codes aren’t supported for them.

6 `tax_rules_at` and `posted_at` must be on or after October 1, 2023, and no more than 31 days in the future.

[Download example CSV file](https://docs.stripecdn.com/73c0497bfcbc1b8be1fbe75b3cbadfbd0119d3629f16ef97161505002f731ac8.csv)

### Guidance for each transaction type

#### Sale transactions

When importing sale transactions, follow these guidelines to ensure proper processing. You can only include one shipping line item per transaction.

**For transactions with a single line item:**

- Create one row with all required fields
- Set `transaction_type` to `Sale`

**For transactions with multiple line items:**

- Create a separate row for each line item
- Make sure these fields match exactly across all line items in the same transaction:
  - `source_transaction_id`
  - `transaction_type`
  - `provider`
  - `tax_rules_at`
  - `currency`
  - All `tax_ids.*` fields
  - All `shipping_line_item.*` fields

#### Refund and void transactions

When importing refunds or voids, you need to reference the original transaction:

**For transactions with a single line item:**

- Create one row with all required fields
- Set `transaction_type` to `Refund` or `Void`
- Set `liable_transaction_id` to the `source_transaction_id` of the original transaction
- Use the negative values for amount fields (add a minus sign)
- Verify that `currency` matches the original transaction

**For transactions with multiple line items:**

- Create a separate row for each line item
- Set `transaction_type` to `Refund` or `Void`
- Set `liable_transaction_id` to the `source_transaction_id` of the original transaction
- Use the negative values for all amount fields
- Make sure these fields match exactly across all line items in the same refund/void transaction:
  - `source_transaction_id`
  - `transaction_type`
  - `provider`
  - `tax_rules_at`
  - `currency`
  - All `tax_ids.*` fields
  - All `shipping_line_item.*` fields

#### Correct transactions 

To correct any previously imported transaction:

1. Duplicate the transaction you want to correct, using the same:
   - `source_transaction_id`
   - `transaction_type`
   - `provider`
2. Update any fields that need correction.
3. Increase the `transaction_version` value (for example, from `1` to `2`).
4. Re-import the corrected transactions.

Stripe Tax maintains a record of all versions and uses the version with the highest `transaction_version` value in its calculations and reporting. This approach effectively replaces the original transaction data in your tax calculations rather than reversing it.

The [Transactions](https://dashboard.stripe.com/tax/transactions) page in the Dashboard displays all three records: the original transaction, an invalidation transaction that negates the original, and the new corrected transaction.

### Import limitations

| Limitation | Details |
| --- | --- |
| Maximum file size | 50MB |
| Supported file format | CSV only |
| Header row | Required (must include column names as specified above) |
| File processing | Large files might take longer to process |
| Reporting impact | The imported transactions don’t impact your calculations or reporting for transactions processed through Stripe. |

## Import your transaction data

To import your third-party transaction data:

1. Go to the **[Tax](https://dashboard.stripe.com/tax)** section in the Stripe Dashboard.
2. Click **Quick actions** then select **Import transactions**.
3. Click **Import CSV**.
4. Select your prepared CSV file and click **Import File**.
5. Monitor import status in the drawer that appears. You can close this drawer and return later to check progress or view validation results.

If any errors occur during import, you can download a CSV of all rows with issues and the specific errors that occurred.

Test your imported data using the validation steps in [Testing Stripe Tax](https://docs.stripe.com/tax/testing.md).

> You can’t remove imported transactions. Importing a new transaction version allows for correction of previously imported transactions. For any transactions imported unintentionally, importing a void transaction removes any tax liability.

### Re-upload

You can safely re-upload a CSV file that has transaction records you’ve already imported. Stripe skips records that are identical to existing imported records, so you don’t need to remove unchanged records from the file.

To correct a previously imported transaction, keep the same `source_transaction_id`, `transaction_type`, and `provider`, update the fields that changed, and increase `transaction_version`. Stripe imports the higher version and uses it for calculations and reporting. For more details, see [Correcting transactions](https://docs.stripe.com/tax/imports.md#correcting-transactions).

## Additional information

### Limitations on use

The transaction import tool has limitations on what you can use it for:

- **Scope of data**: The tool is for importing external sales data to help monitor tax obligations. Don’t use it to import VAT reportable purchases. Importing VAT reportable purchases inaccurately inflates gross sales figures and doesn’t correctly adjust tax liability.
- **External transactions only**: This tool exclusively supports importing transaction data from external sources. Don’t use it to correct or modify transactions that were originally processed through Stripe.

### Pricing

During the public preview, you can import CSV transactions for no fee. These imports also don’t count against any entitlements or API usage limits.

### Tax calculation handling

Stripe doesn’t automatically recalculate tax for imported transactions. Imported transactions are reported using the tax amount you provide in the CSV file, regardless of whether you have an active Stripe Tax registration for that location.

Stripe uses its tax engine to determine the jurisdictions, rates, taxability, and taxability reasons that appear in reports. Stripe preserves these classifications even when they conflict with the tax amount provided in the import.

Jurisdiction-level taxable and nontaxable amounts for imported transactions are gross-adjusted to reflect the imported tax amount and Stripe determined tax rate, where applicable. These amounts are best-effort approximations and can differ from the gross amount provided in the import. To see the adjusted amounts as well as the unadjusted imported amounts, use an itemized export and filter by the `determination_method` column.

Review affected transactions before filing.

### Visibility in reports 

- [Transaction exports](https://docs.stripe.com/tax/reports.md#exports): Itemized exports include the full, unadjusted imported amounts alongside the jurisdiction-level tax rates, taxable amounts, nontaxable amounts, taxability, and taxability reasons. Summarized exports include the corresponding jurisdiction-level reporting data. To find transactions whose reporting amounts were gross-adjusted, filter the itemized export’s [determination_method](https://docs.stripe.com/tax/reports.md#itemized-exports-columns) column for `back_calculated`.
- [Location reports](https://docs.stripe.com/tax/reports.md#us-location-reports): Reports include imported transactions. The taxable and nontaxable amounts can appear to have conflicting tax amounts if the imported tax amount conflicts with the taxability determined by Stripe. For example, a report can show an exemption or deduction with a taxable amount of zero alongside a nonzero imported tax amount. In this case, the tax rate multiplied by the taxable amount doesn’t equal the tax amount. When a report contains gross-adjusted amounts, Stripe displays a warning so you can review the affected transactions before filing.

### Visibility in other Stripe products

Transactions imported using the import tool only appear in Stripe Tax reports and interfaces. To include third-party transactions in other products like [Revenue Recognition](https://docs.stripe.com/revenue-recognition.md), you need to use a separate product-specific import tool.

### Data handling

#### Historical transaction data

You can import historical transaction data for any period on or after October 1, 2023.

#### Processing time

It usually takes up to 24 hours, but sometimes up to 3 days, for the applicable processed transactions to be reflected in some Stripe Tax reports and interfaces.

## See also

- [Tax reporting](https://docs.stripe.com/tax/reports.md)
- [Monitoring tax obligations](https://docs.stripe.com/tax/monitoring.md)
- [Registering for tax](https://docs.stripe.com/tax/registering.md)
