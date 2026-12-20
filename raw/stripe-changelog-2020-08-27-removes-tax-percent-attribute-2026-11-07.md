<!-- Source URL: https://docs.stripe.com/changelog/2020-08-27/removes-tax-percent-attribute -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Removes the tax_percent attribute

## What’s new

Removes `tax_percent` from objects and requests in favor of [tax rates](https://docs.stripe.com/api/tax_rates.md?api-version=2024-06-20).

## Impact

Lets you manage taxation more flexibly by using the dedicated Tax Rates API instead of the previously available `tax_percent` property.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `tax_percent` | Removed | [Invoice](/api/invoices/object?api-version=2024-06-20), [Invoice#create](/api/invoices/create?api-version=2024-06-20), [Invoice#update](/api/invoices/update?api-version=2024-06-20), [Subscription](/api/subscriptions/object?api-version=2024-06-20), [Subscription#create](/api/subscriptions/create?api-version=2024-06-20), [Subscription#update](/api/subscriptions/update?api-version=2024-06-20), [SubscriptionSchedule.phases[]](/api/subscription_schedules/object?api-version=2024-06-20#subscription_schedule_object-phases) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `tax_percent` | Removed | [Invoice](/api/invoices/object?api-version=2024-06-20), [InvoiceCreateParams](/api/invoices/create?api-version=2024-06-20), [InvoiceUpdateParams](/api/invoices/update?api-version=2024-06-20), [Subscription](/api/subscriptions/object?api-version=2024-06-20), [SubscriptionCreateParams](/api/subscriptions/create?api-version=2024-06-20), [SubscriptionSchedule::Phase](/api/subscription_schedules/object?api-version=2024-06-20#subscription_schedule_object-phases), [SubscriptionUpdateParams](/api/subscriptions/update?api-version=2024-06-20) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `tax_percent` | Removed | [Invoice](/api/invoices/object?api-version=2024-06-20), [InvoiceCreateParams](/api/invoices/create?api-version=2024-06-20), [InvoiceModifyParams](/api/invoices/update?api-version=2024-06-20), [Subscription](/api/subscriptions/object?api-version=2024-06-20), [SubscriptionCreateParams](/api/subscriptions/create?api-version=2024-06-20), [SubscriptionModifyParams](/api/subscriptions/update?api-version=2024-06-20), [SubscriptionSchedule.Phase](/api/subscription_schedules/object?api-version=2024-06-20#subscription_schedule_object-phases) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `tax_percent` | Removed | [Invoice](/api/invoices/object?api-version=2024-06-20), [Invoice.create().$params](/api/invoices/create?api-version=2024-06-20), [Invoice.update().$params](/api/invoices/update?api-version=2024-06-20), [Subscription](/api/subscriptions/object?api-version=2024-06-20), [Subscription.create().$params](/api/subscriptions/create?api-version=2024-06-20), [Subscription.update().$params](/api/subscriptions/update?api-version=2024-06-20), [SubscriptionSchedule.phases[]](/api/subscription_schedules/object?api-version=2024-06-20#subscription_schedule_object-phases) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `taxPercent` | Removed | [Invoice](/api/invoices/object?api-version=2024-06-20), [InvoiceCreateParams](/api/invoices/create?api-version=2024-06-20), [InvoiceUpdateParams](/api/invoices/update?api-version=2024-06-20), [Subscription](/api/subscriptions/object?api-version=2024-06-20), [SubscriptionCreateParams](/api/subscriptions/create?api-version=2024-06-20), [SubscriptionSchedule.phases[]](/api/subscription_schedules/object?api-version=2024-06-20#subscription_schedule_object-phases), [SubscriptionUpdateParams](/api/subscriptions/update?api-version=2024-06-20) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `tax_percent` | Removed | [Invoice](/api/invoices/object?api-version=2024-06-20), [InvoiceCreateParams](/api/invoices/create?api-version=2024-06-20), [InvoiceUpdateParams](/api/invoices/update?api-version=2024-06-20), [Subscription](/api/subscriptions/object?api-version=2024-06-20), [SubscriptionCreateParams](/api/subscriptions/create?api-version=2024-06-20), [SubscriptionSchedule.phases[]](/api/subscription_schedules/object?api-version=2024-06-20#subscription_schedule_object-phases), [SubscriptionUpdateParams](/api/subscriptions/update?api-version=2024-06-20) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TaxPercent` | Removed | [Invoice](/api/invoices/object?api-version=2024-06-20), [InvoiceParams](/api/invoices/update?api-version=2024-06-20), [Subscription](/api/subscriptions/object?api-version=2024-06-20), [SubscriptionParams](/api/subscriptions/update?api-version=2024-06-20), [SubscriptionSchedulePhase](/api/subscription_schedules/object?api-version=2024-06-20#subscription_schedule_object-phases) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TaxPercent` | Removed | [Invoice](/api/invoices/object?api-version=2024-06-20), [InvoiceCreateOptions](/api/invoices/create?api-version=2024-06-20), [InvoiceUpdateOptions](/api/invoices/update?api-version=2024-06-20), [Subscription](/api/subscriptions/object?api-version=2024-06-20), [SubscriptionCreateOptions](/api/subscriptions/create?api-version=2024-06-20), [SubscriptionSchedule.Phase](/api/subscription_schedules/object?api-version=2024-06-20#subscription_schedule_object-phases), [SubscriptionUpdateOptions](/api/subscriptions/update?api-version=2024-06-20) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2020-08-27`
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
