<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-02-25/sri-lanka-tax-id -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for Sri Lanka VAT numbers

## What’s new

Adds support for Sri Lanka VAT numbers (`lk_vat`) as a valid tax ID type. You can now use `lk_vat` when creating [customers](https://docs.stripe.com/api/customers/create.md?api-version=2026-02-25.clover#create_customer-tax_id_data-type), [tax IDs](https://docs.stripe.com/api/tax_ids/create.md?api-version=2026-02-25.clover#create_tax_id-type), [Checkout Sessions](https://docs.stripe.com/api/checkout/sessions/object.md?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [invoices](https://docs.stripe.com/api/invoices/create.md?api-version=2026-02-25.clover#create_invoice-customer_details-tax_ids), [tax calculations](https://docs.stripe.com/api/tax/calculations/create.md?api-version=2026-02-25.clover#calculate_tax-customer_details-tax_ids-type), and [tax transactions](https://docs.stripe.com/api/tax/transactions/object.md?api-version=2026-02-25.clover#tax_transaction_object-customer_details-tax_ids-type).

## Impact

You can now collect and validate Sri Lanka VAT numbers from customers in your tax compliance workflows. This enables more accurate tax calculations and reporting for businesses operating in or with customers from Sri Lanka.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `lk_vat` | Added | [Checkout.Session.customer_details.tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [Invoice.customer_tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_tax_ids-type), [Tax.Calculation.customer_details.tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [Tax.Transaction.customer_details.tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [TaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-type), [Customer#create.tax_id_data[]](/api/customers/create?api-version=2026-02-25.clover#create_customer-tax_id_data-type), [Invoice#create_preview.customer_details.tax_ids[]](/api/customers/create?api-version=2026-02-25.clover#create_customer-customer_details-tax_ids-type), [Tax.Calculation#create.customer_details.tax_ids[]](/api/customers/create?api-version=2026-02-25.clover#create_customer-customer_details-tax_ids-type), [TaxId#create](/api/customers/create?api-version=2026-02-25.clover#create_customer-type) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `lk_vat` | Added | [Checkout.Session.CustomerDetail.TaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [Invoice.CustomerTaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_tax_ids-type), [Tax.Calculation.CustomerDetail.TaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [Tax.Transaction.CustomerDetail.TaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [TaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-type), [CustomerCreateParamsTaxIdDatum](/api/customers/create?api-version=2026-02-25.clover#create_customer-tax_id_data-type), [CustomerCreateTaxIdParams](/api/customers/create?api-version=2026-02-25.clover#create_customer-type), [InvoiceCreatePreviewParamsCustomerDetailTaxId](/api/customers/create?api-version=2026-02-25.clover#create_customer-customer_details-tax_ids-type), [tax.CalculationCreateParamsCustomerDetailTaxId](/api/customers/create?api-version=2026-02-25.clover#create_customer-customer_details-tax_ids-type), [TaxIdCreateParams](/api/customers/create?api-version=2026-02-25.clover#create_customer-type) |

#### PHP

| Value | Change | Enums |
| --- | --- | --- |
| `lk_vat` | Added | [Checkout.Session.customer_details.tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [Invoice.customer_tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_tax_ids-type), [Tax.Calculation.customer_details.tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [Tax.Transaction.customer_details.tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [TaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-type) |

#### Java

| Value | Change | Enums |
| --- | --- | --- |
| `lk_vat` | Added | [CustomerCreateParams.tax_id_data[]](/api/customers/create?api-version=2026-02-25.clover#create_customer-tax_id_data-type), [TaxIdCreateParams](/api/customers/create?api-version=2026-02-25.clover#create_customer-type), [InvoiceCreatePreviewParams.customer_details.tax_ids[]](/api/customers/create?api-version=2026-02-25.clover#create_customer-customer_details-tax_ids-type), [tax.CalculationCreateParams.customer_details.tax_ids[]](/api/customers/create?api-version=2026-02-25.clover#create_customer-customer_details-tax_ids-type) |

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `lk_vat` | Added | [Checkout.Session.customer_details.tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [Invoice.customer_tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_tax_ids-type), [Tax.Calculation.customer_details.tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [Tax.Transaction.customer_details.tax_ids[]](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-type), [TaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-type), [CustomerCreateParams.tax_id_data[]](/api/customers/create?api-version=2026-02-25.clover#create_customer-tax_id_data-type), [CustomerCreateTaxIdParams](/api/customers/create?api-version=2026-02-25.clover#create_customer-type), [InvoiceCreatePreviewParams.customer_details.tax_ids[]](/api/customers/create?api-version=2026-02-25.clover#create_customer-customer_details-tax_ids-type), [Tax.CalculationCreateParams.customer_details.tax_ids[]](/api/customers/create?api-version=2026-02-25.clover#create_customer-customer_details-tax_ids-type), [TaxIdCreateParams](/api/customers/create?api-version=2026-02-25.clover#create_customer-type) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `lk_vat` | Added | [CheckoutSessionCustomerDetailsTaxIds](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-Type), [TaxCalculationCustomerDetailsTaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-Type), [TaxTransactionCustomerDetailsTaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-customer_details-tax_ids-Type), [TaxId](/api/checkout/sessions/object?api-version=2026-02-25.clover#checkout_session_object-Type) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-02-25.clover`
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

- [Adds support for tax collection in Sri Lanka for digital services](https://docs.stripe.com/changelog/clover/2026-02-25/tax-registrations-sri-lanka.md)
