<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-09-30/billing-alerts-contextualizing-filters -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds contextual filters to billing alerts

## What’s new

Moves the `filter` field inside of the [alert type](https://docs.stripe.com/api/billing/alert/object.md?api-version=2024-09-30.acacia#billing_alert_object-alert_type) configuration as a list of `filters`. Also renames the alert type configuration fields to drop the `_config` suffix.

## Why is this a breaking change?

Because this change moves the `filter` parameter into the alert configuration, you can no longer apply the filter at the top level of alerts.

Additionally, you can no longer specify usage threshold configurations with `usage_threshold_config` and instead must use `usage_threshold`.

## Impact

With this change, you can create filters that are unique to each alert type. You can see the filters as part of the alert type configuration.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `filter` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia), [Billing.Alert#create](/api/billing/alert/create?api-version=2024-09-30.acacia) |
| `usage_threshold` | Added | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia#billing_alert_object-usage_threshold) |
| `usage_threshold_config` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `filter` | Removed | [Billing::Alert](/api/billing/alert/object?api-version=2024-09-30.acacia), [Billing::AlertCreateParams](/api/billing/alert/create?api-version=2024-09-30.acacia) |
| `usage_threshold` | Added | [Billing::Alert](/api/billing/alert/object?api-version=2024-09-30.acacia#billing_alert_object-usage_threshold) |
| `usage_threshold_config` | Removed | [Billing::Alert](/api/billing/alert/object?api-version=2024-09-30.acacia) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `filter` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia), [billing.AlertCreateParams](/api/billing/alert/create?api-version=2024-09-30.acacia) |
| `usage_threshold` | Added | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia#billing_alert_object-usage_threshold) |
| `usage_threshold_config` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `filter` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia), [Billing\Alert.create().$params](/api/billing/alert/create?api-version=2024-09-30.acacia) |
| `usage_threshold` | Added | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia#billing_alert_object-usage_threshold) |
| `usage_threshold_config` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `filter` | Removed | [billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia), [billing.AlertCreateParams](/api/billing/alert/create?api-version=2024-09-30.acacia) |
| `usageThreshold` | Added | [billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia#billing_alert_object-usage_threshold) |
| `usageThresholdConfig` | Removed | [billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `filter` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia), [Billing.AlertCreateParams](/api/billing/alert/create?api-version=2024-09-30.acacia) |
| `usage_threshold` | Added | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia#billing_alert_object-usage_threshold) |
| `usage_threshold_config` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Filter` | Removed | [BillingAlert](/api/billing/alert/object?api-version=2024-09-30.acacia), [BillingAlertParams](/api/billing/alert/create?api-version=2024-09-30.acacia) |
| `UsageThreshold` | Added | [BillingAlert](/api/billing/alert/object?api-version=2024-09-30.acacia#billing_alert_object-usage_threshold) |
| `UsageThresholdConfig` | Removed | [BillingAlert](/api/billing/alert/object?api-version=2024-09-30.acacia) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Filter` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia), [Billing.AlertCreateOptions](/api/billing/alert/create?api-version=2024-09-30.acacia) |
| `UsageThreshold` | Added | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia#billing_alert_object-usage_threshold) |
| `UsageThresholdConfig` | Removed | [Billing.Alert](/api/billing/alert/object?api-version=2024-09-30.acacia) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-09-30.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.0.0](https://github.com/stripe/stripe-python/releases/tag/v11.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.0.0](https://github.com/stripe/stripe-php/releases/tag/v16.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v27.0.0](https://github.com/stripe/stripe-java/releases/tag/v27.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.0.0](https://github.com/stripe/stripe-node/releases/tag/v17.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v80.0.0](https://github.com/stripe/stripe-go/releases/tag/v80.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v46.0.0](https://github.com/stripe/stripe-dotnet/releases/tag/v46.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds an Alerts API for usage-based billing](https://docs.stripe.com/changelog/acacia/2024-09-30/billing-alerts-api.md)
- [Adds an event for triggered billing alerts](https://docs.stripe.com/changelog/acacia/2024-09-30/billing-alert-trigger-event.md)
- [Adds support for listening to triggered billing alerts](https://docs.stripe.com/changelog/acacia/2024-09-30/billing-alert-webhook-listener.md)
- [Adds billing alert resources and endpoints](https://docs.stripe.com/changelog/acacia/2024-09-30/adds-billing-alert-resources-endpoints.md)
- [Adds support for subscriptions and subscription items to billing alerts](https://docs.stripe.com/changelog/acacia/2024-09-30/billing-alerts-subscription-items-subscriptions.md)
- [Adds Meter Event v2 API endpoints](https://docs.stripe.com/changelog/acacia/2024-09-30/usage-based-billing-v2-meter-events-api.md)
