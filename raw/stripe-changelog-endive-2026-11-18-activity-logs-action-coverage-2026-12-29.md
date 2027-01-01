<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/activity-logs-action-coverage -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Expands action coverage in Activity Logs

## What’s new

Expands the actions that the [Activity Logs API](https://docs.stripe.com/api/v2/iam/activity-logs.md?api-version=2026-11-18.preview) records to include app installations, Connect settings, user access, data exports, event destinations, payout schedules, and Radar settings.

The [action_groups](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) parameter now supports `app`, `connect`, `user_access`, `data_export`, `event_destination`, and `radar`. Use these values to filter results to activity logs in the specified action groups. The [details.type](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=2026-11-18.preview#v2_activity_log_object-details-type) enum includes the same values.

Adds 26 [type](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=2026-11-18.preview#v2_activity_log_object-type) enum values that cover app installation and authorization, Connect settings, user access, data export requests, event destination changes, payout schedule updates, and Radar rules and settings. You can pass these values to the [actions](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=2026-11-18.preview#v2_list_activity_logs-actions) parameter to filter results to specific actions.

The [details](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=2026-11-18.preview#v2_activity_log_object-details) property now returns action-specific fields for the `connect`, `user_access`, `data_export`, `event_destination`, and `radar` action groups.

The [related_object.type](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=2026-11-18.preview#v2_activity_log_object-related_object-type) enum now includes `apps.install`, `v2.core.event_destination`, and `webhook_endpoint`.

## Impact

You can now track and filter app, Connect, user access, data export, event destination, payout schedule, and Radar actions in Activity Logs. Use the added `action_groups` and `actions` values to retrieve these activity logs, and use the action-specific `details` to investigate changes in your security information and event management (SIEM) and audit workflows. `related_object` can now reference an app installation, event destination, or webhook endpoint. If your integration parses `type`, `details.type`, or `related_object.type` against a fixed list of values, update it to handle the values added in this release. To learn more, see [Activity Logs](https://docs.stripe.com/activity-logs.md).

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `connect` | Added | [V2.Iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `user_access` | Added | [V2.Iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `data_export`, `event_destination`, `radar` | Added | [V2.Iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |

| Values | Change | Enums |
| --- | --- | --- |
| `app`, `connect` | Added | [V2.Iam.ActivityLog.details.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type), [V2.Iam.ActivityLog#list.action_groups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) |
| `apps.install` | Added | [V2.Iam.ActivityLog.related_object.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-type) |
| `app_installed`, `app_uninstalled`, `application_authorized`, `application_created`, `application_deauthorized`, `connect_express_branding_updated`, `connect_oauth_disabled`, `connect_oauth_enabled`, `connect_settings_updated`, `connect_site_link_updated` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type), [V2.Iam.ActivityLog#list.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |
| `user_access` | Added | [V2.Iam.ActivityLog.details.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type), [V2.Iam.ActivityLog#list.action_groups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) |
| `user_access_started` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type), [V2.Iam.ActivityLog#list.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |
| `data_export`, `event_destination`, `radar` | Added | [V2.Iam.ActivityLog.details.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type), [V2.Iam.ActivityLog#list.action_groups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) |
| `v2.core.event_destination`, `webhook_endpoint` | Added | [V2.Iam.ActivityLog.related_object.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-type) |
| `data_export_requested`, `event_destination_added`, `event_destination_removed`, `event_destination_updated`, `payout_schedule_updated`, `radar_adaptive_3ds_disabled`, `radar_dynamic_risk_thresholds_disabled`, `radar_early_fraud_warning_disabled`, `radar_for_setup_intents_disabled`, `radar_fraud_dispute_protection_disabled`, `radar_rule_added`, `radar_rule_disabled`, `radar_rule_enabled`, `radar_rule_removed`, `radar_rule_updated` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type), [V2.Iam.ActivityLog#list.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `connect` | Added | [V2::Iam::ActivityLog::Detail](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `user_access` | Added | [V2::Iam::ActivityLog::Detail](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `data_export`, `event_destination`, `radar` | Added | [V2::Iam::ActivityLog::Detail](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `connect` | Added | [V2.Iam.ActivityLog.Detail](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `user_access` | Added | [V2.Iam.ActivityLog.Detail](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `data_export`, `event_destination`, `radar` | Added | [V2.Iam.ActivityLog.Detail](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |

| Values | Change | Enums |
| --- | --- | --- |
| `app`, `connect` | Added | [V2.Iam.ActivityLog.Detail.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type), [v2.iam.ActivityLogListParams.action_groups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) |
| `apps.install` | Added | [V2.Iam.ActivityLog.RelatedObject.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-type) |
| `app_installed`, `app_uninstalled`, `application_authorized`, `application_created`, `application_deauthorized`, `connect_express_branding_updated`, `connect_oauth_disabled`, `connect_oauth_enabled`, `connect_settings_updated`, `connect_site_link_updated` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type), [v2.iam.ActivityLogListParams.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |
| `user_access` | Added | [V2.Iam.ActivityLog.Detail.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type), [v2.iam.ActivityLogListParams.action_groups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) |
| `user_access_started` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type), [v2.iam.ActivityLogListParams.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |
| `data_export`, `event_destination`, `radar` | Added | [V2.Iam.ActivityLog.Detail.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type), [v2.iam.ActivityLogListParams.action_groups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) |
| `v2.core.event_destination`, `webhook_endpoint` | Added | [V2.Iam.ActivityLog.RelatedObject.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-type) |
| `data_export_requested`, `event_destination_added`, `event_destination_removed`, `event_destination_updated`, `payout_schedule_updated`, `radar_adaptive_3ds_disabled`, `radar_dynamic_risk_thresholds_disabled`, `radar_early_fraud_warning_disabled`, `radar_for_setup_intents_disabled`, `radar_fraud_dispute_protection_disabled`, `radar_rule_added`, `radar_rule_disabled`, `radar_rule_enabled`, `radar_rule_removed`, `radar_rule_updated` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type), [v2.iam.ActivityLogListParams.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `connect` | Added | [V2.Iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `user_access` | Added | [V2.Iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `data_export`, `event_destination`, `radar` | Added | [V2.Iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |

| Values | Change | Enums |
| --- | --- | --- |
| `app`, `connect` | Added | [V2.Iam.ActivityLog.details.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type) |
| `apps.install` | Added | [V2.Iam.ActivityLog.related_object.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-type) |
| `app_installed`, `app_uninstalled`, `application_authorized`, `application_created`, `application_deauthorized`, `connect_express_branding_updated`, `connect_oauth_disabled`, `connect_oauth_enabled`, `connect_settings_updated`, `connect_site_link_updated` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type) |
| `user_access` | Added | [V2.Iam.ActivityLog.details.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type) |
| `user_access_started` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type) |
| `data_export`, `event_destination`, `radar` | Added | [V2.Iam.ActivityLog.details.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type) |
| `v2.core.event_destination`, `webhook_endpoint` | Added | [V2.Iam.ActivityLog.related_object.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-type) |
| `data_export_requested`, `event_destination_added`, `event_destination_removed`, `event_destination_updated`, `payout_schedule_updated`, `radar_adaptive_3ds_disabled`, `radar_dynamic_risk_thresholds_disabled`, `radar_early_fraud_warning_disabled`, `radar_for_setup_intents_disabled`, `radar_fraud_dispute_protection_disabled`, `radar_rule_added`, `radar_rule_disabled`, `radar_rule_enabled`, `radar_rule_removed`, `radar_rule_updated` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `connect` | Added | [v2.iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `userAccess` | Added | [v2.iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `dataExport`, `eventDestination`, `radar` | Added | [v2.iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |

| Values | Change | Enums |
| --- | --- | --- |
| `app`, `connect` | Added | [v2.iam.ActivityLogListParams.actionGroups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actionGroups) |
| `app_installed`, `app_uninstalled`, `application_authorized`, `application_created`, `application_deauthorized`, `connect_express_branding_updated`, `connect_oauth_disabled`, `connect_oauth_enabled`, `connect_settings_updated`, `connect_site_link_updated` | Added | [v2.iam.ActivityLogListParams.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |
| `user_access` | Added | [v2.iam.ActivityLogListParams.actionGroups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actionGroups) |
| `user_access_started` | Added | [v2.iam.ActivityLogListParams.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |
| `data_export`, `event_destination`, `radar` | Added | [v2.iam.ActivityLogListParams.actionGroups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actionGroups) |
| `data_export_requested`, `event_destination_added`, `event_destination_removed`, `event_destination_updated`, `payout_schedule_updated`, `radar_adaptive_3ds_disabled`, `radar_dynamic_risk_thresholds_disabled`, `radar_early_fraud_warning_disabled`, `radar_for_setup_intents_disabled`, `radar_fraud_dispute_protection_disabled`, `radar_rule_added`, `radar_rule_disabled`, `radar_rule_enabled`, `radar_rule_removed`, `radar_rule_updated` | Added | [v2.iam.ActivityLogListParams.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `connect` | Added | [V2.Iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `user_access` | Added | [V2.Iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `data_export`, `event_destination`, `radar` | Added | [V2.Iam.ActivityLog.details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |

| Values | Change | Enums |
| --- | --- | --- |
| `app`, `connect` | Added | [V2.Iam.ActivityLog.details.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type), [V2.Iam.ActivityLogListParams.action_groups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) |
| `apps.install` | Added | [V2.Iam.ActivityLog.related_object.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-type) |
| `app_installed`, `app_uninstalled`, `application_authorized`, `application_created`, `application_deauthorized`, `connect_express_branding_updated`, `connect_oauth_disabled`, `connect_oauth_enabled`, `connect_settings_updated`, `connect_site_link_updated` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type), [V2.Iam.ActivityLogListParams.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |
| `user_access` | Added | [V2.Iam.ActivityLog.details.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type), [V2.Iam.ActivityLogListParams.action_groups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) |
| `user_access_started` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type), [V2.Iam.ActivityLogListParams.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |
| `data_export`, `event_destination`, `radar` | Added | [V2.Iam.ActivityLog.details.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-type), [V2.Iam.ActivityLogListParams.action_groups](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-action_groups) |
| `v2.core.event_destination`, `webhook_endpoint` | Added | [V2.Iam.ActivityLog.related_object.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-type) |
| `data_export_requested`, `event_destination_added`, `event_destination_removed`, `event_destination_updated`, `payout_schedule_updated`, `radar_adaptive_3ds_disabled`, `radar_dynamic_risk_thresholds_disabled`, `radar_early_fraud_warning_disabled`, `radar_for_setup_intents_disabled`, `radar_fraud_dispute_protection_disabled`, `radar_rule_added`, `radar_rule_disabled`, `radar_rule_enabled`, `radar_rule_removed`, `radar_rule_updated` | Added | [V2.Iam.ActivityLog.type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-type), [V2.Iam.ActivityLogListParams.actions](/api/v2/iam/activity-logs/list?api-version=2026-11-18.preview#v2_list_activity_logs-actions) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Connect` | Added | [V2IamActivityLogDetails](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `UserAccess` | Added | [V2IamActivityLogDetails](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `DataExport`, `EventDestination`, `Radar` | Added | [V2IamActivityLogDetails](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |

| Values | Change | Enums |
| --- | --- | --- |
| `app`, `connect` | Added | [V2IamActivityLogDetails.Type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-Type) |
| `apps.install` | Added | [V2IamActivityLogRelatedObject.Type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-Type) |
| `app_installed`, `app_uninstalled`, `application_authorized`, `application_created`, `application_deauthorized`, `connect_express_branding_updated`, `connect_oauth_disabled`, `connect_oauth_enabled`, `connect_settings_updated`, `connect_site_link_updated` | Added | [V2IamActivityLog.Type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-Type) |
| `user_access` | Added | [V2IamActivityLogDetails.Type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-Type) |
| `user_access_started` | Added | [V2IamActivityLog.Type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-Type) |
| `data_export`, `event_destination`, `radar` | Added | [V2IamActivityLogDetails.Type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details-Type) |
| `v2.core.event_destination`, `webhook_endpoint` | Added | [V2IamActivityLogRelatedObject.Type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-related_object-Type) |
| `data_export_requested`, `event_destination_added`, `event_destination_removed`, `event_destination_updated`, `payout_schedule_updated`, `radar_adaptive_3ds_disabled`, `radar_dynamic_risk_thresholds_disabled`, `radar_early_fraud_warning_disabled`, `radar_for_setup_intents_disabled`, `radar_fraud_dispute_protection_disabled`, `radar_rule_added`, `radar_rule_disabled`, `radar_rule_enabled`, `radar_rule_removed`, `radar_rule_updated` | Added | [V2IamActivityLog.Type](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-Type) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Connect` | Added | [V2.Iam.ActivityLog.Details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `UserAccess` | Added | [V2.Iam.ActivityLog.Details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |
| `DataExport`, `EventDestination`, `Radar` | Added | [V2.Iam.ActivityLog.Details](/api/v2/iam/activity-logs/object?api-version=2026-11-18.preview#v2_activity_log_object-details) |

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
