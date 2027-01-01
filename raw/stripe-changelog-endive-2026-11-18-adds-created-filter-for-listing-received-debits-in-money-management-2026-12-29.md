<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/adds-created-filter-for-listing-received-debits-in-money-management -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds date filters for listing received debits in Money Management

## What’s new

Adds optional [created](https://docs.stripe.com/api/v2/money-management/received-debits/list.md?api-version=2026-11-18.preview#list_received_debits-created) date filter parameters to the [List Received Debits](https://docs.stripe.com/api/v2/money-management/received-debits/list.md?api-version=2026-11-18.preview) endpoint in API v2. You can filter results by timestamp using `created[gt]`, `created[gte]`, `created[lt]`, and `created[lte]` to retrieve received debits within a specific time window. This aligns the `List Received Debits` endpoint with the existing date filtering support on the [List Received Credits](https://docs.stripe.com/api/v2/money-management/received-credits/list.md?api-version=2026-11-18.preview) and [List Transactions](https://docs.stripe.com/api/v2/money-management/transactions/list.md?api-version=2026-11-18.preview) endpoints.

## Impact

You can query for received debits within a specific date range instead of paginating through all records.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `created` | Added | [V2.MoneyManagement.ReceivedDebit#list](/api/v2/money-management/received-debits/list?api-version=2026-11-18.preview#v2_list_received_debits) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `created` | Added | [V2::MoneyManagement::ReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-11-18.preview#v2_list_received_debits) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `created` | Added | [v2.money_management.ReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-11-18.preview#v2_list_received_debits) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `created` | Added | [V2\MoneyManagement\ReceivedDebit.all().$params](/api/v2/money-management/received-debits/list?api-version=2026-11-18.preview#v2_list_received_debits) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `created` | Added | [v2.moneymanagement.ReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-11-18.preview#v2_list_received_debits) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `created` | Added | [V2.MoneyManagement.ReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-11-18.preview#v2_list_received_debits) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Created` | Added | [V2MoneyManagementReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-11-18.preview#v2_list_received_debits) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Created` | Added | [V2.MoneyManagement.ReceivedDebitListOptions](/api/v2/money-management/received-debits/list?api-version=2026-11-18.preview#v2_list_received_debits) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-11-18.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v21.2.0-beta.1](https://github.com/stripe/stripe-ruby/releases/tag/v21.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0b1](https://github.com/stripe/stripe-python/releases/tag/v17.2.0b1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v23.2.0-beta.1](https://github.com/stripe/stripe-php/releases/tag/v23.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v34.3.0-beta.1](https://github.com/stripe/stripe-java/releases/tag/v34.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0-beta.1](https://github.com/stripe/stripe-node/releases/tag/v23.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0-beta.1](https://github.com/stripe/stripe-go/releases/tag/v87.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0-beta.1](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds originating bank account and network details to the Received Debits object](https://docs.stripe.com/changelog/endive/2026-11-18/adds-originating-bank-account-and-network-details-to-received-debits.md)
