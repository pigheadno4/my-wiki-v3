<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/tax-id-support-botswana-ghana-ivory-coast -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds tax ID support for Botswana, Ghana, and Ivory Coast

## What’s new

Adds three supported values to the [type](https://docs.stripe.com/api/tax_ids/object.md?api-version=2026-10-28.endive#tax_id_object-type) property of the [Tax ID](https://docs.stripe.com/api/tax_ids/object.md?api-version=2026-10-28.endive) object:

- `bw_vat`: Botswana Value Added Tax number
- `gh_tin`: Ghana Tax Identification Number
- `ci_vat`: Ivory Coast Value Added Tax number

Pass these values when you [create a Tax ID](https://docs.stripe.com/api/tax_ids/create.md?api-version=2026-10-28.endive#create_tax_id-type) or [create a Tax ID for a Customer](https://docs.stripe.com/api/tax_ids/customer_create.md?api-version=2026-10-28.endive#create_customer_tax_id-type). They can also appear in responses from endpoints that return [Tax IDs](https://docs.stripe.com/tax/invoicing/tax-ids.md), including Checkout Sessions, invoice previews, and tax calculations.

## Impact

If your integration [collects tax IDs](https://docs.stripe.com/tax/invoicing/tax-ids.md#customer-tax-ids) from customers in Botswana, Ghana, or Ivory Coast, set `type` to `bw_vat`, `gh_tin`, or `ci_vat`, respectively, when creating a Tax ID. If your integration validates or filters the `type` property on returned Tax ID objects, update it to accept these values.

## Changes

#### REST API

| Values | Change | Enums |
| --- | --- | --- |
| `bw_vat`, `ci_vat`, `gh_tin` | Added | [Checkout.Session.customer_details.tax_ids[].type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-type), [Invoice.customer_tax_ids[].type](/api/invoices/object?api-version=2026-10-28.endive#invoice_object-customer_tax_ids-type), [Tax.Calculation.customer_details.tax_ids[].type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-type), [Tax.Transaction.customer_details.tax_ids[].type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type), [TaxId.type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-type), [Customer#create.tax_id_data[].type](/api/customers/create?api-version=2026-10-28.endive#create_customer-tax_id_data-type), [Invoice#create_preview.customer_details.tax_ids[].type](/api/invoices/create_preview?api-version=2026-10-28.endive#create_invoice-customer_details-tax_ids-type), [Tax.Calculation#create.customer_details.tax_ids[].type](/api/tax/calculations/create?api-version=2026-10-28.endive#calculate_tax-customer_details-tax_ids-type), [TaxId#create.type](/api/tax_ids/customer_create?api-version=2026-10-28.endive#create_customer_tax_id-type), [TaxId#create.type](/api/tax_ids/create?api-version=2026-10-28.endive#create_tax_id-type) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Values | Change | Enums |
| --- | --- | --- |
| `bw_vat`, `ci_vat`, `gh_tin` | Added | [Checkout.Session.CustomerDetail.TaxId.type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-type), [Invoice.CustomerTaxId.type](/api/invoices/object?api-version=2026-10-28.endive#invoice_object-customer_tax_ids-type), [Tax.Calculation.CustomerDetail.TaxId.type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-type), [Tax.Transaction.CustomerDetail.TaxId.type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type), [TaxId.type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-type), [CustomerCreateParamsTaxIdDatum.type](/api/customers/create?api-version=2026-10-28.endive#create_customer-tax_id_data-type), [CustomerCreateTaxIdParams.type](/api/tax_ids/customer_create?api-version=2026-10-28.endive#create_customer_tax_id-type), [InvoiceCreatePreviewParamsCustomerDetailTaxId.type](/api/invoices/create_preview?api-version=2026-10-28.endive#create_invoice-customer_details-tax_ids-type), [tax.CalculationCreateParamsCustomerDetailTaxId.type](/api/tax/calculations/create?api-version=2026-10-28.endive#calculate_tax-customer_details-tax_ids-type), [TaxIdCreateParams.type](/api/tax_ids/create?api-version=2026-10-28.endive#create_tax_id-type) |

#### PHP

| Values | Change | Enums |
| --- | --- | --- |
| `bw_vat`, `ci_vat`, `gh_tin` | Added | [Checkout.Session.customer_details.tax_ids[].type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-type), [Invoice.customer_tax_ids[].type](/api/invoices/object?api-version=2026-10-28.endive#invoice_object-customer_tax_ids-type), [Tax.Calculation.customer_details.tax_ids[].type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-type), [Tax.Transaction.customer_details.tax_ids[].type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type), [TaxId.type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-type) |

#### Java

| Values | Change | Enums |
| --- | --- | --- |
| `bw_vat`, `ci_vat`, `gh_tin` | Added | [CustomerCreateParams.tax_id_data[].type](/api/customers/create?api-version=2026-10-28.endive#create_customer-tax_id_data-type), [TaxIdCreateParams.type](/api/tax_ids/customer_create?api-version=2026-10-28.endive#create_customer_tax_id-type), [InvoiceCreatePreviewParams.customer_details.tax_ids[].type](/api/invoices/create_preview?api-version=2026-10-28.endive#create_invoice-customer_details-tax_ids-type), [tax.CalculationCreateParams.customer_details.tax_ids[].type](/api/tax/calculations/create?api-version=2026-10-28.endive#calculate_tax-customer_details-tax_ids-type), [TaxIdCreateParams.type](/api/tax_ids/create?api-version=2026-10-28.endive#create_tax_id-type) |

#### Node.js

| Values | Change | Enums |
| --- | --- | --- |
| `bw_vat`, `ci_vat`, `gh_tin` | Added | [Checkout.Session.customer_details.tax_ids[].type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-type), [Invoice.customer_tax_ids[].type](/api/invoices/object?api-version=2026-10-28.endive#invoice_object-customer_tax_ids-type), [Tax.Calculation.customer_details.tax_ids[].type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-type), [Tax.Transaction.customer_details.tax_ids[].type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type), [TaxId.type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-type), [CustomerCreateParams.tax_id_data[].type](/api/customers/create?api-version=2026-10-28.endive#create_customer-tax_id_data-type), [CustomerCreateTaxIdParams.type](/api/tax_ids/customer_create?api-version=2026-10-28.endive#create_customer_tax_id-type), [InvoiceCreatePreviewParams.customer_details.tax_ids[].type](/api/invoices/create_preview?api-version=2026-10-28.endive#create_invoice-customer_details-tax_ids-type), [Tax.CalculationCreateParams.customer_details.tax_ids[].type](/api/tax/calculations/create?api-version=2026-10-28.endive#calculate_tax-customer_details-tax_ids-type), [TaxIdCreateParams.type](/api/tax_ids/create?api-version=2026-10-28.endive#create_tax_id-type) |

#### Go

| Values | Change | Enums |
| --- | --- | --- |
| `bw_vat`, `ci_vat`, `gh_tin` | Added | [CheckoutSessionCustomerDetailsTaxIds.Type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-Type), [TaxCalculationCustomerDetailsTaxId.Type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-Type), [TaxTransactionCustomerDetailsTaxId.Type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-Type), [TaxId.Type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-Type) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-10-28.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds tax registration support for Botswana, Ghana, Ivory Coast, and Mauritius](https://docs.stripe.com/changelog/endive/2026-10-28/tax-registration-support-ghana-botswana-mauritius-ivory-coast.md)
- [Adds Ghana levy tax types](https://docs.stripe.com/changelog/endive/2026-10-28/ghana-levy-tax-types.md)
- [Adds customer tax ID types](https://docs.stripe.com/changelog/endive/2026-10-28/customer-tax-id-types.md)
- [Adds tax type values for events and ticketing to the Tax Rate object](https://docs.stripe.com/changelog/endive/2026-10-28/tax-type-values-events-ticketing.md)
- [Adds digital excise tax and utility users tax as supported US registration types](https://docs.stripe.com/changelog/endive/2026-10-28/digital-excise-tax-utility-users-tax-registration-types.md)
