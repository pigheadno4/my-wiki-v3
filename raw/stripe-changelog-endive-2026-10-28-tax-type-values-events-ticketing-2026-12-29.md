<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/tax-type-values-events-ticketing -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds tax type values for events and ticketing to the Tax Rate object

## What’s new

Adds eight supported values to the [tax_type](https://docs.stripe.com/api/tax_rates/object.md?api-version=2026-10-28.endive#tax_rate_object-tax_type) property on the [Tax Rate](https://docs.stripe.com/api/tax_rates/object.md?api-version=2026-10-28.endive) object: `admissions_tax`, `attendance_tax`, `entertainment_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, `resort_tax`, and `tourism_tax`. Set these values when you [create](https://docs.stripe.com/api/tax_rates/create.md?api-version=2026-10-28.endive#create_tax_rate-tax_type) or [update](https://docs.stripe.com/api/tax_rates/update.md?api-version=2026-10-28.endive#update_tax_rate-tax_type) a Tax Rate.

Also adds the [Tax Locations](https://docs.stripe.com/api/tax/location.md?api-version=2026-10-28.endive) API. Use it to specify a performance location in [tax calculations](https://docs.stripe.com/api/tax/calculations.md?api-version=2026-10-28.endive) for [location-based sales](https://docs.stripe.com/tax/location-sales.md).

## Impact

If your integration validates `tax_type` values, update it to accept the new values. If you use [Stripe Tax for Tickets](https://docs.stripe.com/tax/tax-for-tickets/integration-guide.md), you can set these values on tax rates and use the [Tax Locations](https://docs.stripe.com/api/tax/location.md?api-version=2026-10-28.endive) API.

## Changes

#### REST API

| Values | Change | Enums |
| --- | --- | --- |
| `admissions_tax`, `attendance_tax`, `entertainment_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, `resort_tax`, `tourism_tax` | Added | [Invoice#add_lines.lines[].tax_amounts[].tax_rate_data.tax_type](/api/invoice-line-item/bulk?api-version=2026-10-28.endive#bulk_add_lines-lines-tax_amounts-tax_rate_data-tax_type), [Invoice#update_lines.lines[].tax_amounts[].tax_rate_data.tax_type](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-10-28.endive#bulk_update_lines-lines-tax_amounts-tax_rate_data-tax_type), [InvoiceLineItem#update.tax_amounts[].tax_rate_data.tax_type](/api/invoice-line-item/update?api-version=2026-10-28.endive#update_line-tax_amounts-tax_rate_data-tax_type), [TaxRate#create.tax_type](/api/tax_rates/create?api-version=2026-10-28.endive#create_tax_rate-tax_type), [TaxRate#update.tax_type](/api/tax_rates/update?api-version=2026-10-28.endive#update_tax_rate-tax_type), [TaxRate.tax_type](/api/tax_rates/object?api-version=2026-10-28.endive#tax_rate_object-tax_type) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Values | Change | Enums |
| --- | --- | --- |
| `admissions_tax`, `attendance_tax`, `entertainment_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, `resort_tax`, `tourism_tax` | Added | [InvoiceAddLinesParamsLineTaxAmountTaxRateDatum.tax_type](/api/invoice-line-item/bulk?api-version=2026-10-28.endive#bulk_add_lines-lines-tax_amounts-tax_rate_data-tax_type), [InvoiceUpdateLinesParamsLineTaxAmountTaxRateDatum.tax_type](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-10-28.endive#bulk_update_lines-lines-tax_amounts-tax_rate_data-tax_type), [InvoiceLineItemModifyParamsTaxAmountTaxRateDatum.tax_type](/api/invoice-line-item/update?api-version=2026-10-28.endive#update_line-tax_amounts-tax_rate_data-tax_type), [TaxRateCreateParams.tax_type](/api/tax_rates/create?api-version=2026-10-28.endive#create_tax_rate-tax_type), [TaxRateModifyParams.tax_type](/api/tax_rates/update?api-version=2026-10-28.endive#update_tax_rate-tax_type), [TaxRate.tax_type](/api/tax_rates/object?api-version=2026-10-28.endive#tax_rate_object-tax_type) |

#### PHP

| Values | Change | Enum |
| --- | --- | --- |
| `admissions_tax`, `attendance_tax`, `entertainment_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, `resort_tax`, `tourism_tax` | Added | [TaxRate.tax_type](/api/tax_rates/object?api-version=2026-10-28.endive#tax_rate_object-tax_type) |

#### Java

| Values | Change | Enums |
| --- | --- | --- |
| `admissions_tax`, `attendance_tax`, `entertainment_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, `resort_tax`, `tourism_tax` | Added | [InvoiceAddLinesParams.lines[].tax_amounts[].tax_rate_data.taxType](/api/invoice-line-item/bulk?api-version=2026-10-28.endive#bulk_add_lines-lines-tax_amounts-tax_rate_data-taxType), [InvoiceUpdateLinesParams.lines[].tax_amounts[].tax_rate_data.taxType](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-10-28.endive#bulk_update_lines-lines-tax_amounts-tax_rate_data-taxType), [InvoiceLineItemUpdateParams.tax_amounts[].tax_rate_data.taxType](/api/invoice-line-item/update?api-version=2026-10-28.endive#update_line-tax_amounts-tax_rate_data-taxType), [TaxRateCreateParams.taxType](/api/tax_rates/create?api-version=2026-10-28.endive#create_tax_rate-taxType), [TaxRateUpdateParams.taxType](/api/tax_rates/update?api-version=2026-10-28.endive#update_tax_rate-taxType) |

#### Node.js

| Values | Change | Enums |
| --- | --- | --- |
| `admissions_tax`, `attendance_tax`, `entertainment_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, `resort_tax`, `tourism_tax` | Added | [InvoiceAddLinesParams.lines[].tax_amounts[].tax_rate_data.tax_type](/api/invoice-line-item/bulk?api-version=2026-10-28.endive#bulk_add_lines-lines-tax_amounts-tax_rate_data-tax_type), [InvoiceUpdateLinesParams.lines[].tax_amounts[].tax_rate_data.tax_type](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-10-28.endive#bulk_update_lines-lines-tax_amounts-tax_rate_data-tax_type), [InvoiceLineItemUpdateParams.tax_amounts[].tax_rate_data.tax_type](/api/invoice-line-item/update?api-version=2026-10-28.endive#update_line-tax_amounts-tax_rate_data-tax_type), [TaxRateCreateParams.tax_type](/api/tax_rates/create?api-version=2026-10-28.endive#create_tax_rate-tax_type), [TaxRateUpdateParams.tax_type](/api/tax_rates/update?api-version=2026-10-28.endive#update_tax_rate-tax_type), [TaxRate.tax_type](/api/tax_rates/object?api-version=2026-10-28.endive#tax_rate_object-tax_type) |

#### Go

| Values | Change | Enum |
| --- | --- | --- |
| `admissions_tax`, `attendance_tax`, `entertainment_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, `resort_tax`, `tourism_tax` | Added | [TaxRate.TaxType](/api/tax_rates/object?api-version=2026-10-28.endive#tax_rate_object-TaxType) |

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
- [Adds tax ID support for Botswana, Ghana, and Ivory Coast](https://docs.stripe.com/changelog/endive/2026-10-28/tax-id-support-botswana-ghana-ivory-coast.md)
- [Adds digital excise tax and utility users tax as supported US registration types](https://docs.stripe.com/changelog/endive/2026-10-28/digital-excise-tax-utility-users-tax-registration-types.md)
