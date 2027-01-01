<!-- Source URL: https://docs.stripe.com/changelog/2024-06-20/removes-undocumented-fleet-fields-issuing -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Removes undocumented fleet fields

## What’s new

Removes the following undocumented `fleet` fields from the [Issuing Transaction](https://docs.stripe.com/api/issuing/transactions/object.md?api-version=2024-06-20) resource in favor of their corresponding `_decimal` equivalents:

- `purchase_details.fleet.reported_breakdown.fuel.gross_amount`
- `purchase_details.fleet.reported_breakdown.non_fuel.gross_amount`
- `purchase_details.fleet.reported_breakdown.tax.local_amount`
- `purchase_details.fleet.reported_breakdown.tax.national_amount`

## Impact

This change removes undocumented fleet fields from the `Issuing Transaction` resource, replacing them with decimal equivalents. You need to update your code to use the new `_decimal` fields for more precise financial reporting.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `purchase_details.fleet.reported_breakdown.fuel.gross_amount`, `purchase_details.fleet.reported_breakdown.non_fuel.gross_amount`, `purchase_details.fleet.reported_breakdown.tax.local_amount`, `purchase_details.fleet.reported_breakdown.tax.national_amount` | Removed | [Issuing.Transaction](/api/issuing/transactions/object?api-version=2024-06-20) |
| `gross_amount` | Removed | [Issuing.Transaction.purchase_details.fleet.reported_breakdown.fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-fuel), [Issuing.Transaction.purchase_details.fleet.reported_breakdown.non_fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-non_fuel) |
| `local_amount`, `national_amount` | Removed | [Issuing.Transaction.purchase_details.fleet.reported_breakdown.tax](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-tax) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `gross_amount` | Removed | [Issuing::Transaction::PurchaseDetail::Fleet::ReportedBreakdown::Fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-fuel), [Issuing::Transaction::PurchaseDetail::Fleet::ReportedBreakdown::NonFuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-non_fuel) |
| `local_amount`, `national_amount` | Removed | [Issuing::Transaction::PurchaseDetail::Fleet::ReportedBreakdown::Tax](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-tax) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `gross_amount` | Removed | [Issuing.Transaction.PurchaseDetail.Fleet.ReportedBreakdown.Fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-fuel), [Issuing.Transaction.PurchaseDetail.Fleet.ReportedBreakdown.NonFuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-non_fuel) |
| `local_amount`, `national_amount` | Removed | [Issuing.Transaction.PurchaseDetail.Fleet.ReportedBreakdown.Tax](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-tax) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `gross_amount` | Removed | [Issuing.Transaction.purchase_details.fleet.reported_breakdown.fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-fuel), [Issuing.Transaction.purchase_details.fleet.reported_breakdown.non_fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-non_fuel) |
| `local_amount`, `national_amount` | Removed | [Issuing.Transaction.purchase_details.fleet.reported_breakdown.tax](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-tax) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `grossAmount` | Removed | [issuing.Transaction.purchase_details.fleet.reported_breakdown.fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-fuel), [issuing.Transaction.purchase_details.fleet.reported_breakdown.non_fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-non_fuel) |
| `localAmount`, `nationalAmount` | Removed | [issuing.Transaction.purchase_details.fleet.reported_breakdown.tax](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-tax) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `gross_amount` | Removed | [Issuing.Transaction.purchase_details.fleet.reported_breakdown.fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-fuel), [Issuing.Transaction.purchase_details.fleet.reported_breakdown.non_fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-non_fuel) |
| `local_amount`, `national_amount` | Removed | [Issuing.Transaction.purchase_details.fleet.reported_breakdown.tax](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-tax) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `GrossAmount` | Removed | [IssuingTransactionPurchaseDetailsFleetReportedBreakdownFuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-fuel), [IssuingTransactionPurchaseDetailsFleetReportedBreakdownNonFuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-non_fuel) |
| `LocalAmount`, `NationalAmount` | Removed | [IssuingTransactionPurchaseDetailsFleetReportedBreakdownTax](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-tax) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `GrossAmount` | Removed | [Issuing.Transaction.PurchaseDetails.Fleet.ReportedBreakdown.Fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-fuel), [Issuing.Transaction.PurchaseDetails.Fleet.ReportedBreakdown.NonFuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-non_fuel) |
| `LocalAmount`, `NationalAmount` | Removed | [Issuing.Transaction.PurchaseDetails.Fleet.ReportedBreakdown.Tax](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fleet-reported_breakdown-tax) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-06-20`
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
