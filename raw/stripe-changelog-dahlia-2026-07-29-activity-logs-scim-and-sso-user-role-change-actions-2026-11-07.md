<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-07-29/activity-logs-scim-and-sso-user-role-change-actions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds SCIM and SSO user role change actions to Activity Logs

## What’s new

Adds user role update and deletion actions made using SCIM or SSO to [Activity Logs](https://docs.stripe.com/activity-logs.md). To separate these actions from role change actions made using the Stripe Dashboard, the [Activity Logs API](https://docs.stripe.com/api/v2/iam/activity-logs.md?api-version=2026-07-29.preview) adds a [source](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles-source) property to [details.user_roles](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles) of Activity Log events. The `source` property is an enum with three possible values:

- `dashboard`: The role change was made through the Stripe Dashboard
- `scim`: The role change was made through [SCIM](https://docs.stripe.com/get-started/account/sso/scim.md)
- `sso`: The role change was made through [SSO](https://docs.stripe.com/get-started/account/sso.md)

## Impact

You can now track user role updates and deletions made using SCIM or SSO in Activity Logs and determine how a role change was made by checking the `source` property on `details.user_roles`. To learn more, see [Activity Logs](https://docs.stripe.com/activity-logs.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `source` | Added | [V2.Iam.ActivityLog.details.user_roles](/api/v2/iam/activity-logs/object?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `source` | Added | [V2::Iam::ActivityLog::Detail::UserRole](/api/v2/iam/activity-logs/object?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `source` | Added | [v2.iam.ActivityLog.Detail.UserRole](/api/v2/iam/activity-logs/object?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `source` | Added | [V2.Iam.ActivityLog.details.user_roles](/api/v2/iam/activity-logs/object?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `source` | Added | [v2.iam.ActivityLog.details.user_roles](/api/v2/iam/activity-logs/object?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `source` | Added | [V2.Iam.ActivityLog.details.user_roles](/api/v2/iam/activity-logs/object?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Source` | Added | [V2IamActivityLogDetailsUserRoles](/api/v2/iam/activity-logs/object?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Source` | Added | [V2.Iam.ActivityLog.Details.UserRoles](/api/v2/iam/activity-logs/object?api-version=2026-07-29.preview#v2_activity_log_object-details-user_roles) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-07-29.preview`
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
