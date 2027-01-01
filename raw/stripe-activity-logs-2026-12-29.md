<!-- Source URL: https://docs.stripe.com/activity-logs -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Activity logs

Programmatically access your account's security history.

The [Activity Logs API](https://docs.stripe.com/api/v2/iam/activity-logs.md?api-version=preview) provides programmatic access to your account’s security history. Use it to retrieve detailed logs of security-related activities across your Stripe account, including API key management, user invitations, role changes, authentication, money movement configuration, data exports, and event destinations.

With the Activity Logs API, you can:

- Monitor API key lifecycle events for security auditing.
- Track user access changes and role modifications.
- Create custom alerting systems for suspicious activities.
- Integrate activity data with your security information and event management (SIEM) system.

## Get started

Authenticate requests to the Activity Logs API using a [secret API key](https://docs.stripe.com/keys.md) with the **Activity logs** permission set to **Read**. Include the `Stripe-Version: 2026-11-18.preview` header in all requests.

## Tracked action types

The following sections describe the types of security events the Activity Logs API tracks. Stripe only returns the action types listed on this page. SDKs might define additional action types that the API doesn’t currently return.

Each section lists an action group and its supported actions. The action group corresponds to the activity log’s [details.type](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=preview#v2_activity_log_object-details-type) property. Use this property with the list endpoint’s [action_groups](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=preview#v2_list_activity_logs-action_groups) filter. Individual actions correspond to the log’s [type](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=preview#v2_activity_log_object-type) property and the [actions](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=preview#v2_list_activity_logs-actions) filter. For example, `scim_group_updated` is an action in the `scim` action group.

Stripe retains activity logs for 6 months, and you can retrieve them during that period unless otherwise noted.

### API key actions

Action group: `api_key`

- `api_key_created`: When a new API key is created.
- `api_key_deleted`: When an API key is deleted.
- `api_key_updated`: When an API key is modified.
- `api_key_viewed`: When a user reveals the secret for a live mode API key in the Dashboard. Revealing a sandbox API key doesn’t produce this action.

Activity Logs might not include API key rotation events for every account. When included, a rotation produces an `api_key_deleted` action for the old key and an `api_key_created` action for the replacement key.

### User invitation actions

Action group: `user_invite`

- `user_invite_created`: When a user invitation is sent
- `user_invite_deleted`: When a user invitation is revoked
- `user_invite_accepted`: When a user accepts an invitation

### User role actions

Action group: `user_roles`

- `user_roles_updated`: When user roles are modified
- `user_roles_deleted`: When user roles are removed

> User role actions capture changes made through the Stripe Dashboard, [SCIM](https://docs.stripe.com/get-started/account/sso/scim.md), and [SSO](https://docs.stripe.com/get-started/account/sso.md). The [details.user_roles.source](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=preview#v2_activity_log_object-details-user_roles-source) property identifies how a role change was made.

Coverage of role changes made through [SCIM](https://docs.stripe.com/get-started/account/sso/scim.md) or [SSO](https://docs.stripe.com/get-started/account/sso.md) is available since August 12, 2026.

### User access actions

Action group: `user_access`

- `user_access_started`: When a user accesses an account

Available since October 15, 2026.

Use API version `2026-10-28.preview` or later to retrieve user access actions.

### SSO actions

Action group: `sso`

- `sso_settings_created`: SSO (SAML) was configured for the account.
- `sso_settings_updated`: SSO (SAML) settings were updated.
- `sso_settings_deleted`: SSO (SAML) configuration was removed.
- `sso_domain_verified`: A domain was verified for SSO.

Available since October 5, 2026.

### SCIM group actions

Action group: `scim`

- `scim_group_updated`: A SCIM group’s details were updated.
- `scim_group_deleted`: A SCIM group was deleted.
- `scim_group_member_added`: A member was added to a SCIM group.
- `scim_group_member_removed`: A member was removed from a SCIM group.
- `scim_group_roles_updated`: Roles for a SCIM group were changed.

Available since October 5, 2026.

### User profile actions

Action group: `user_profile`

- `user_email_changed`: A user changed their email address.
- `user_email_verified`: A user verified their email address.
- `user_express_phone_number_changed`: A user changed the phone number on their Express account.

Available since October 5, 2026, except `user_email_verified`, which is available since November 23, 2026.

### Account security actions

Action group: `account_security`

- `anomaly_detection_settings_updated`: Anomaly detection settings were updated.
- `two_step_authentication_mandate_enabled`: A two-step authentication requirement was enabled.
- `two_step_authentication_mandate_disabled`: A two-step authentication requirement was disabled.

Available since October 5, 2026.

### Authentication actions

Action group: `authentication`

- `user_password_changed`: The user changed their account password.
- `user_password_initialized`: The user set a password on their account.
- `user_password_reset_requested`: A password reset was requested for the user.
- `user_password_reset_succeeded`: The user successfully reset their password.
- `user_password_reset_failed`: A password reset attempt failed due to an invalid one-time code.
- `user_google_account_connected`: A user connected a Google account for sign-in.
- `user_google_account_disconnected`: A user disconnected their Google account.
- `user_two_step_authentication_method_added`: A two-step authentication method was added for the user.
- `user_two_step_authentication_method_updated`: The user updated an existing two-step authentication method.
- `user_two_step_authentication_method_removed`: A two-step authentication method was removed for the user.
- `user_two_step_authentication_method_reset`: All two-step authentication methods were disabled for the user.
- `user_two_step_authentication_backup_code_used`: The user used an emergency backup code to disable two-step authentication.
- `user_two_step_authentication_reset_requested`: An account admin requested a two-step authentication reset for another user.
- `user_passkey_added`: The user registered a passkey.
- `user_passkey_removed`: The user removed a passkey.
- `user_passkey_updated`: The user renamed a passkey.
- `user_passkey_upgraded`: The user upgraded a device to a passkey.
- `user_auth_challenge_failed`: An identity verification challenge failed.

Available since October 5, 2026, except `user_password_reset_requested`, `user_two_step_authentication_method_added`, `user_two_step_authentication_method_removed`, and `user_two_step_authentication_method_reset`, which are available since November 23, 2026.

### Payout actions

Action group: `payout`

- `payout_destination_added`: A payout destination was added to the account.
- `payout_destination_updated`: A payout destination was updated.
- `payout_destination_removed`: A payout destination was removed from the account.
- `payout_schedule_edits_disabled`: Changes to the account’s payout schedule were disabled.
- `payout_schedule_edits_enabled`: Changes to the account’s payout schedule were enabled.
- `payout_schedule_updated`: The account’s payout schedule was updated.
- `manual_payouts_disabled`: Manual payouts were disabled for the account.
- `manual_payouts_enabled`: Manual payouts were enabled for the account.

Available since November 23, 2026.

### Issuing actions

Action group: `issuing`

- `issuing_activated`: Issuing was activated for the account.
- `issuing_card_created`: An Issuing card was created.
- `issuing_card_updated`: An Issuing card was updated.
- `issuing_card_sensitive_details_viewed`: An Issuing card’s sensitive details (card number, CVC, or PIN) were viewed.
- `issuing_cardholder_created`: An Issuing cardholder was created.
- `issuing_cardholder_updated`: An Issuing cardholder was updated.
- `issuing_dispute_created`: An Issuing dispute was created.
- `issuing_dispute_submitted`: An Issuing dispute was submitted for review.
- `issuing_dispute_updated`: An Issuing dispute was updated.
- `issuing_balance_transfer_created`: An Issuing balance transfer was created to move funds between balances.

For card, cardholder, dispute, and balance transfer actions, the [related_object](https://docs.stripe.com/api/v2/iam/activity-logs/object.md?api-version=preview#v2_activity_log_object-related_object) property references the affected Issuing resource.

Available since October 9, 2026.

### App actions

Action group: `app`

- `app_installed`: A Stripe App was installed on this account.
- `app_uninstalled`: A Stripe App was uninstalled from this account.

Available since November 23, 2026.

### Connect actions

Action group: `connect`

- `application_created`: A Connect application was created for the account.
- `application_authorized`: A Connect application was authorized to access the account through OAuth.
- `application_deauthorized`: A Connect application was deauthorized from the account through OAuth.
- `connect_settings_updated`: The Connect platform’s settings were updated.
- `connect_express_branding_updated`: The Connect platform’s Express branding settings were updated.
- `connect_site_link_updated`: The site link of a Connect embedded component was updated.
- `connect_oauth_enabled`: OAuth onboarding was enabled for a Connect platform.
- `connect_oauth_disabled`: OAuth onboarding was disabled for a Connect platform.

Available since November 23, 2026.

### Data export actions

Action group: `data_export`

- `data_export_requested`: A data export was requested.

Available since November 23, 2026.

### Event destination actions

Action group: `event_destination`

- `event_destination_added`: An event destination was added.
- `event_destination_updated`: An event destination was updated.
- `event_destination_removed`: An event destination was removed.

Available since November 23, 2026.

### Radar actions

Action group: `radar`

- `radar_rule_added`: Radar rules were added to the merchant’s ruleset.
- `radar_rule_updated`: Radar rules were updated in the merchant’s ruleset.
- `radar_rule_removed`: Radar rules were removed from the merchant’s ruleset.
- `radar_rule_enabled`: Radar rules were enabled in the merchant’s ruleset.
- `radar_rule_disabled`: Radar rules were disabled in the merchant’s ruleset.
- `radar_dynamic_risk_thresholds_disabled`: Dynamic risk thresholds were disabled.
- `radar_early_fraud_warning_disabled`: Early fraud warning protection was disabled.
- `radar_fraud_dispute_protection_disabled`: Fraud dispute protection was disabled.
- `radar_for_setup_intents_disabled`: Radar was disabled for SetupIntents.
- `radar_adaptive_3ds_disabled`: Adaptive 3DS was disabled in the merchant’s ruleset.

Available since December 11, 2026.

## Access your activity

Each Activity Log object contains details about a security event, including the actor, timestamp, affected resources, and contextual metadata.

Use the [List activity logs](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=preview) endpoint to retrieve a paginated list of activity logs. Filter the results by action group or specific action types to narrow your search.

### Retrieve organization activity

Use an [organization API key](https://docs.stripe.com/keys/organization-api-keys.md) with the **Activity logs** permission set to **Read** to retrieve activity logs for an organization. Use API version `2026-11-18.preview` or a later version that supports the [logs_from](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=preview#v2_list_activity_logs-logs_from) parameter.

For organization-level requests, use the `logs_from` parameter to control which activity logs the response includes:

- `@self`: Returns activity logs recorded directly in the organization context.
- `@organization_members`: Returns activity logs recorded in the accounts that belong to the organization. It doesn’t include logs recorded directly in the organization context.
- `["@self", "@organization_members"]`: Returns activity logs from the organization and all of its member accounts in one stream.

If you omit `logs_from`, the API defaults to `["@self"]` and excludes member account logs.

To retrieve organization-wide activity, specify both `@self` and `@organization_members`. The `context` property on each activity log identifies the organization or account associated with the record: `org_...` for the organization and `acct_...` for a member account. This lets you retrieve activity across the organization without querying each account separately and combining the results.

> #### Single actions with multiple logs
> 
> When `logs_from` includes `@organization_members`, a single identity action might produce one activity log for each account the user belongs to. For example, if a user changes their password and belongs to three accounts, the response might contain three records for that action.
> 
> Each activity log is a distinct record with its own `id` and `context`. Use `context` to identify the account associated with each record, and don’t assume that every user action produces only one record.

The `logs_from` array must not be empty. Organization-level calls don’t target a member account. Requests that use `Stripe-Context` to target a specific account retrieve that account’s logs instead, and don’t support `@organization_members`.

### Event availability

The Activity Logs API is eventually consistent. New events take at least 10 minutes to appear in list responses after they occur. Account for this delay when polling for events or building security alerts.

### Pagination

The list response always includes `next_page_url`, even at the end of the available logs. Store the URL and use it to poll for new events for up to 10 days, after which you must restart pagination from the beginning.

The page token must be used with the same filters as the original request. Changing filters while reusing a page token returns a `400` error with `invalid_fields`.

## Retrieve a specific activity log

Use the [Retrieve an activity log](https://docs.stripe.com/api/v2/iam/activity-logs/retrieve.md?api-version=preview) endpoint to fetch a single activity log by its ID.

The endpoint returns a `not_found` error if the record doesn’t exist, falls outside the 6-month retention window, or doesn’t belong to the requested account.

## Use cases

You can use your activity detail to help with the following business needs:

- **Security monitoring**: Build automated alerts for sensitive account changes. Poll the list endpoint to detect unexpected API key creation, unusual role changes, or access from unfamiliar actors. Events take at least 10 minutes to appear in list responses, and your polling interval adds to alerting latency. This means polling-based alerts aren’t real-time.
- **Compliance reporting**: Export activity logs to generate audit reports for compliance frameworks such as SOC 2 or PCI DSS. Each log entry includes timestamps, actor details, and affected resource information.

## Related resources

- [Activity Logs API reference](https://docs.stripe.com/api/v2/iam/activity-logs.md?api-version=preview)
- [Platform security](https://docs.stripe.com/security.md)
- [Release phases](https://docs.stripe.com/release-phases.md)
