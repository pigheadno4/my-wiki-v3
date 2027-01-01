<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/organization-level-support-list-activity-logs-endpoint -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds organization-level support to the List Activity Logs endpoint

## What’s new

Adds the [logs_from](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=2026-11-18.preview#v2_list_activity_logs-logs_from) parameter to the [List Activity Logs](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=2026-11-18.preview) endpoint. This parameter accepts an array of values that control which activity logs the endpoint returns when you call it in an organization context.

You can use it to retrieve organization-level activity logs, member account activity logs, or both:

- `@self` returns only the activity logs for the organization itself. This is the default when you omit `logs_from`.
- `@organization_members` returns the activity logs for accounts that belong to the organization.
- Combining both values returns aggregated activity logs across the organization and its member accounts.

## Impact

If your integration uses organization API keys, you can call the [List Activity Logs](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=2026-11-18.preview) endpoint to retrieve activity logs for the organization and its member accounts. The default behavior returns only organization-level logs (`@self`), so existing integrations that don’t pass `logs_from` aren’t affected. To learn how to retrieve and filter activity logs, see [Activity logs](https://docs.stripe.com/activity-logs.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `logs_from` | Added | [V2.Iam.ActivityLog#list](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `logs_from` | Added | [V2::Iam::ActivityLogListParams](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `logs_from` | Added | [v2.iam.ActivityLogListParams](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `logs_from` | Added | [V2\Iam\ActivityLog.all().$params](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `logsFrom` | Added | [v2.iam.ActivityLogListParams](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `logs_from` | Added | [V2.Iam.ActivityLogListParams](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `LogsFrom` | Added | [V2IamActivityLogListParams](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `LogsFrom` | Added | [V2.Iam.ActivityLogListOptions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs) |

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
