<!-- Source URL: https://docs.stripe.com/changelog/2018-08-23/customers-provide-tax-info-object -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Customers now provide a tax_info object with their tax ID details

## What’s new

In both requests and responses, changes the [Customer](https://docs.stripe.com/api/customers.md?api-version=2024-06-20) object `business_vat_id` attribute from a string to hash called `tax_info`, consisting of `tax_id` and `type`.

## Impact

This change restructures the customer’s VAT information from a simple string to a more detailed hash structure. You can now provide and access more comprehensive tax information, including both the tax ID and its type. This modification requires updates to code that creates, updates, or retrieves customer tax information.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `business_vat_id` | Removed | [Customer](/api/customers/object?api-version=2024-06-20), [Customer#create](/api/customers/create?api-version=2024-06-20), [Customer#update](/api/customers/update?api-version=2024-06-20) |
| `tax_info` | Added | [Customer](/api/customers/object?api-version=2024-06-20#customer_object-tax_info) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `business_vat_id` | Removed | [Customer](/api/customers/object?api-version=2024-06-20), [CustomerCreateParams](/api/customers/create?api-version=2024-06-20), [CustomerUpdateParams](/api/customers/update?api-version=2024-06-20) |
| `tax_info` | Added | [Customer](/api/customers/object?api-version=2024-06-20#customer_object-tax_info) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `business_vat_id` | Removed | [Customer](/api/customers/object?api-version=2024-06-20), [CustomerCreateParams](/api/customers/create?api-version=2024-06-20), [CustomerModifyParams](/api/customers/update?api-version=2024-06-20) |
| `tax_info` | Added | [Customer](/api/customers/object?api-version=2024-06-20#customer_object-tax_info) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `business_vat_id` | Removed | [Customer](/api/customers/object?api-version=2024-06-20), [Customer.create().$params](/api/customers/create?api-version=2024-06-20), [Customer.update().$params](/api/customers/update?api-version=2024-06-20) |
| `tax_info` | Added | [Customer](/api/customers/object?api-version=2024-06-20#customer_object-tax_info) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `businessVatId` | Removed | [Customer](/api/customers/object?api-version=2024-06-20), [CustomerCreateParams](/api/customers/create?api-version=2024-06-20), [CustomerUpdateParams](/api/customers/update?api-version=2024-06-20) |
| `taxInfo` | Added | [Customer](/api/customers/object?api-version=2024-06-20#customer_object-tax_info) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `business_vat_id` | Removed | [Customer](/api/customers/object?api-version=2024-06-20), [CustomerCreateParams](/api/customers/create?api-version=2024-06-20), [CustomerUpdateParams](/api/customers/update?api-version=2024-06-20) |
| `tax_info` | Added | [Customer](/api/customers/object?api-version=2024-06-20#customer_object-tax_info) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `BusinessVATID` | Removed | [Customer](/api/customers/object?api-version=2024-06-20), [CustomerParams](/api/customers/update?api-version=2024-06-20) |
| `TaxInfo` | Added | [Customer](/api/customers/object?api-version=2024-06-20#customer_object-tax_info) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `BusinessVatId` | Removed | [Customer](/api/customers/object?api-version=2024-06-20), [CustomerCreateOptions](/api/customers/create?api-version=2024-06-20), [CustomerUpdateOptions](/api/customers/update?api-version=2024-06-20) |
| `TaxInfo` | Added | [Customer](/api/customers/object?api-version=2024-06-20#customer_object-tax_info) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2018-08-23`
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
