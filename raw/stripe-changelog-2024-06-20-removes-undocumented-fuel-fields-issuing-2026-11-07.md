<!-- Source URL: https://docs.stripe.com/changelog/2024-06-20/removes-undocumented-fuel-fields-issuing -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Removes undocumented fuel fields

## What’s new

Removes the following undocumented fuel fields from the [Issuing Transaction](https://docs.stripe.com/api/issuing/transactions/object.md?api-version=2024-06-20) resource in favor of the `_decimal` equivalents:

- `purchase_details.fuel.unit_cost`
- `purchase_details.fuel.volume`

## Impact

Removes undocumented attributes of the `Transaction` [object](https://docs.stripe.com/api/issuing/transactions/object.md?api-version=2024-06-20), replacing them with equivalent attributes in the form of `*_decimal`.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `purchase_details.fuel.unit_cost`, `purchase_details.fuel.volume` | Removed | [Issuing.Transaction](/api/issuing/transactions/object?api-version=2024-06-20) |
| `unit_cost`, `volume`, `volume_decimal` | Removed | [Issuing.Transaction.purchase_details.fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fuel) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `unit_cost`, `volume`, `volume_decimal` | Removed | [Issuing::Transaction::PurchaseDetail::Fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fuel) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `unit_cost`, `volume`, `volume_decimal` | Removed | [Issuing.Transaction.PurchaseDetail.Fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fuel) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `unit_cost`, `volume`, `volume_decimal` | Removed | [Issuing.Transaction.purchase_details.fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fuel) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `unitCost`, `volume`, `volumeDecimal` | Removed | [issuing.Transaction.purchase_details.fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fuel) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `unit_cost`, `volume`, `volume_decimal` | Removed | [Issuing.Transaction.purchase_details.fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fuel) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `UnitCost`, `Volume`, `VolumeDecimal` | Removed | [IssuingTransactionPurchaseDetailsFuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fuel) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `UnitCost`, `Volume`, `VolumeDecimal` | Removed | [Issuing.Transaction.PurchaseDetails.Fuel](/api/issuing/transactions/object?api-version=2024-06-20#issuing_transaction_object-purchase_details-fuel) |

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
