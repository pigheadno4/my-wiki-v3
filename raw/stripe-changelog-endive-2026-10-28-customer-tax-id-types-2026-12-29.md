<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/customer-tax-id-types -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds customer tax ID types

## What’s new

Adds support for the following tax ID types when creating or updating [Customer.tax_ids](https://docs.stripe.com/api/customers/object.md?api-version=2026-10-28.endive#customer_object-tax_ids):

- `au_acn`: Australian Company Number
- `nz_bn`: New Zealand Business Number
- `pt_nif`: Portugal Número de Identificação Fiscal
- `cz_dic`: Czechia Daňové identifikační číslo
- `fr_siret`: France SIRET
- `fr_siren`: France SIREN
- `fr_spi`: France SPI / NIF
- `sm_coe`: San Marino
- `tt_vat`: Trinidad and Tobago VAT registration number
- `tt_bir`: Trinidad and Tobago Board of Inland Revenue
- `mu_vat`: Mauritius
- `mz_nuit`: Mozambique Número de Identificação Tributária
- `au_wpn`: Australia Withholding Payer Number
- `md_cf`: Moldova Cod Fiscal number
- `is_kt`: Iceland

Stripe Invoicing supports these tax ID types in the [Customers](https://docs.stripe.com/api/customers/create.md?api-version=2026-10-28.endive#create_customer-tax_id_data-type), [Tax IDs](https://docs.stripe.com/api/tax_ids/create.md?api-version=2026-10-28.endive#create_tax_id-type), [Invoices](https://docs.stripe.com/api/invoices/create_preview.md?api-version=2026-10-28.endive#create_invoice-customer_details-tax_ids-type), [Tax Calculations](https://docs.stripe.com/api/tax/calculations/create.md?api-version=2026-10-28.endive#calculate_tax-customer_details-tax_ids-type), and [Tax Transactions](https://docs.stripe.com/api/tax/transactions/object.md?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type) APIs.

## Impact

You can now collect and store customer tax identification information using 15 additional tax ID types. Use these types to support tax compliance and record-keeping in the corresponding jurisdictions. Learn how to [collect and store tax IDs for Invoicing](https://docs.stripe.com/tax/invoicing/tax-ids.md).

## Changes

#### REST API

| Values | Change | Enums |
| --- | --- | --- |
| `au_acn`, `au_wpn`, `cz_dic`, `fr_siren`, `fr_siret`, `fr_spi`, `is_kt`, `md_cf`, `mu_vat`, `mz_nuit`, `nz_bn`, `pt_nif`, `sm_coe`, `tt_bir`, `tt_vat` | Added | [Checkout.Session.customer_details.tax_ids[].type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-type), [Invoice.customer_tax_ids[].type](/api/invoices/object?api-version=2026-10-28.endive#invoice_object-customer_tax_ids-type), [Tax.Calculation.customer_details.tax_ids[].type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-type), [Tax.Transaction.customer_details.tax_ids[].type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type), [TaxId.type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-type), [Customer#create.tax_id_data[].type](/api/customers/create?api-version=2026-10-28.endive#create_customer-tax_id_data-type), [Invoice#create_preview.customer_details.tax_ids[].type](/api/invoices/create_preview?api-version=2026-10-28.endive#create_invoice-customer_details-tax_ids-type), [Tax.Calculation#create.customer_details.tax_ids[].type](/api/tax/calculations/create?api-version=2026-10-28.endive#calculate_tax-customer_details-tax_ids-type), [TaxId#create.type](/api/tax_ids/customer_create?api-version=2026-10-28.endive#create_customer_tax_id-type), [TaxId#create.type](/api/tax_ids/create?api-version=2026-10-28.endive#create_tax_id-type) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Values | Change | Enums |
| --- | --- | --- |
| `au_acn`, `au_wpn`, `cz_dic`, `fr_siren`, `fr_siret`, `fr_spi`, `is_kt`, `md_cf`, `mu_vat`, `mz_nuit`, `nz_bn`, `pt_nif`, `sm_coe`, `tt_bir`, `tt_vat` | Added | [Checkout.Session.CustomerDetail.TaxId.type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-type), [Invoice.CustomerTaxId.type](/api/invoices/object?api-version=2026-10-28.endive#invoice_object-customer_tax_ids-type), [Tax.Calculation.CustomerDetail.TaxId.type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-type), [Tax.Transaction.CustomerDetail.TaxId.type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type), [TaxId.type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-type), [CustomerCreateParamsTaxIdDatum.type](/api/customers/create?api-version=2026-10-28.endive#create_customer-tax_id_data-type), [CustomerCreateTaxIdParams.type](/api/tax_ids/customer_create?api-version=2026-10-28.endive#create_customer_tax_id-type), [InvoiceCreatePreviewParamsCustomerDetailTaxId.type](/api/invoices/create_preview?api-version=2026-10-28.endive#create_invoice-customer_details-tax_ids-type), [tax.CalculationCreateParamsCustomerDetailTaxId.type](/api/tax/calculations/create?api-version=2026-10-28.endive#calculate_tax-customer_details-tax_ids-type), [TaxIdCreateParams.type](/api/tax_ids/create?api-version=2026-10-28.endive#create_tax_id-type) |

#### PHP

| Values | Change | Enums |
| --- | --- | --- |
| `au_acn`, `au_wpn`, `cz_dic`, `fr_siren`, `fr_siret`, `fr_spi`, `is_kt`, `md_cf`, `mu_vat`, `mz_nuit`, `nz_bn`, `pt_nif`, `sm_coe`, `tt_bir`, `tt_vat` | Added | [Checkout.Session.customer_details.tax_ids[].type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-type), [Invoice.customer_tax_ids[].type](/api/invoices/object?api-version=2026-10-28.endive#invoice_object-customer_tax_ids-type), [Tax.Calculation.customer_details.tax_ids[].type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-type), [Tax.Transaction.customer_details.tax_ids[].type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type), [TaxId.type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-type) |

#### Java

| Values | Change | Enums |
| --- | --- | --- |
| `au_acn`, `au_wpn`, `cz_dic`, `fr_siren`, `fr_siret`, `fr_spi`, `is_kt`, `md_cf`, `mu_vat`, `mz_nuit`, `nz_bn`, `pt_nif`, `sm_coe`, `tt_bir`, `tt_vat` | Added | [CustomerCreateParams.tax_id_data[].type](/api/customers/create?api-version=2026-10-28.endive#create_customer-tax_id_data-type), [TaxIdCreateParams.type](/api/tax_ids/customer_create?api-version=2026-10-28.endive#create_customer_tax_id-type), [InvoiceCreatePreviewParams.customer_details.tax_ids[].type](/api/invoices/create_preview?api-version=2026-10-28.endive#create_invoice-customer_details-tax_ids-type), [tax.CalculationCreateParams.customer_details.tax_ids[].type](/api/tax/calculations/create?api-version=2026-10-28.endive#calculate_tax-customer_details-tax_ids-type), [TaxIdCreateParams.type](/api/tax_ids/create?api-version=2026-10-28.endive#create_tax_id-type) |

#### Node.js

| Values | Change | Enums |
| --- | --- | --- |
| `au_acn`, `au_wpn`, `cz_dic`, `fr_siren`, `fr_siret`, `fr_spi`, `is_kt`, `md_cf`, `mu_vat`, `mz_nuit`, `nz_bn`, `pt_nif`, `sm_coe`, `tt_bir`, `tt_vat` | Added | [Checkout.Session.customer_details.tax_ids[].type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-type), [Invoice.customer_tax_ids[].type](/api/invoices/object?api-version=2026-10-28.endive#invoice_object-customer_tax_ids-type), [Tax.Calculation.customer_details.tax_ids[].type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-type), [Tax.Transaction.customer_details.tax_ids[].type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type), [TaxId.type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-type), [CustomerCreateParams.tax_id_data[].type](/api/customers/create?api-version=2026-10-28.endive#create_customer-tax_id_data-type), [CustomerCreateTaxIdParams.type](/api/tax_ids/customer_create?api-version=2026-10-28.endive#create_customer_tax_id-type), [InvoiceCreatePreviewParams.customer_details.tax_ids[].type](/api/invoices/create_preview?api-version=2026-10-28.endive#create_invoice-customer_details-tax_ids-type), [Tax.CalculationCreateParams.customer_details.tax_ids[].type](/api/tax/calculations/create?api-version=2026-10-28.endive#calculate_tax-customer_details-tax_ids-type), [TaxIdCreateParams.type](/api/tax_ids/create?api-version=2026-10-28.endive#create_tax_id-type) |

#### Go

| Values | Change | Enums |
| --- | --- | --- |
| `au_acn`, `au_wpn`, `cz_dic`, `fr_siren`, `fr_siret`, `fr_spi`, `is_kt`, `md_cf`, `mu_vat`, `mz_nuit`, `nz_bn`, `pt_nif`, `sm_coe`, `tt_bir`, `tt_vat` | Added | [CheckoutSessionCustomerDetailsTaxIds.Type](/api/checkout/sessions/object?api-version=2026-10-28.endive#checkout_session_object-customer_details-tax_ids-type), [TaxCalculationCustomerDetailsTaxId.Type](/api/tax/calculations/object?api-version=2026-10-28.endive#tax_calculation_object-customer_details-tax_ids-type), [TaxTransactionCustomerDetailsTaxId.Type](/api/tax/transactions/object?api-version=2026-10-28.endive#tax_transaction_object-customer_details-tax_ids-type), [TaxId.Type](/api/tax_ids/object?api-version=2026-10-28.endive#tax_id_object-type) |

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
- [Adds tax ID support for Botswana, Ghana, and Ivory Coast](https://docs.stripe.com/changelog/endive/2026-10-28/tax-id-support-botswana-ghana-ivory-coast.md)
- [Adds tax type values for events and ticketing to the Tax Rate object](https://docs.stripe.com/changelog/endive/2026-10-28/tax-type-values-events-ticketing.md)
- [Adds digital excise tax and utility users tax as supported US registration types](https://docs.stripe.com/changelog/endive/2026-10-28/digital-excise-tax-utility-users-tax-registration-types.md)
