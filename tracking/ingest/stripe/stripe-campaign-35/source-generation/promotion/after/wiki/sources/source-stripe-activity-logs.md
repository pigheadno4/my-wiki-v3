---
title: "Stripe — Activity Logs API"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/activity-logs"
raw_files:
  - "stripe-changelog-endive-2026-09-30-adds-authentication-and-money-movement-actions-to-activity-logs-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-activity-logs-scim-and-sso-user-role-change-actions-2026-11-07.md"
  - "stripe-activity-logs-2026-11-07.md"
tags: [stripe, activity-logs, account-security, audit, iam]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes preview API access to an account’s security history. Activity Logs include an actor, timestamp, affected resources and contextual details. The guide requires a secret API key with **Activity logs → Read** and `Stripe-Version: 2026-09-30.preview` for requests. Stripe retains logs for six months (raw lines 7–24 and 144–148).

## List, poll and retrieve

- List results are in ascending `created` order. Events take at least 10 minutes to appear in the list. The polling interval adds to the delay.
- The list always returns `next_page_url`, including at the end of available logs. Persist it and reuse it to poll for up to 10 days. After that, restart pagination from the beginning. Reuse the original filters with the page token. Changed filters return HTTP 400 with `invalid_fields`.
- Retrieving a log by ID returns `not_found` if it does not exist, is outside the six-month window, or does not belong to the requested account.

See raw lines 146–170 for access and monitoring behavior.

- [[raw/stripe-changelog-dahlia-2026-05-27-activity-logs-api-retrieve-endpoint-2026-11-07]] — 2026-05-27.preview reference. Dated Activity Logs Retrieve introduction preview.

- [[source-stripe-activity-logs#September 2026 preview Activity Logs authentication and money movement actions]] — 2026-09-30.preview reference. Dated Activity Logs action additions and separate access conditions.

## Action coverage

The API returns the action types listed in the guide. Additional SDK enum values do not establish API coverage. Filter by `action_groups` for the group in `details.type`, or use `actions` for the individual log `type` (raw lines 22–26).

The list covers API key, invitations and roles, SSO, SCIM groups, profiles, account security, authentication, and Issuing actions. Account key rotation may be absent. If logged, it appears as a deletion and a creation. Revealing a sandbox key does not produce the live-mode key-view action. Coverage dates vary by action group. See raw lines 28–142 for the dates, action names and Issuing related-object conditions.

### July 2026 preview Activity Logs SCIM and SSO role actions

The July 29, 2026 preview adds SCIM and SSO user-role update and deletion actions to Activity Logs. The changelog uses the returned `details.user_roles.source` field to distinguish where a role change was made. Its three values are `dashboard` for Stripe Dashboard, `scim` for SCIM and `sso` for SSO (changelog raw lines 9–17).

The REST row adds the field on the Activity Log object and the seven SDK tables list their corresponding object bindings. Direct REST upgrade uses `Stripe-Version: 2026-07-29.preview`. This is returned audit metadata. The release gives no server-side `source` filter, full payload, action identifiers, nullability or backfill rule. The November guide above separately describes action filters, coverage and its request version. See [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]] (changelog raw lines 21–78).

- [[source-stripe-get-started-account-sso-scim#November 2026 Stripe SCIM provisioning]] — SCIM user and group lifecycle, organization scope and role assignment.

### September 2026 preview Activity Logs authentication and money movement actions

The September 30, 2026 preview adds `sso`, `scim`, `user_profile`, `account_security`, `authentication`, `payout` and `issuing` to both the Activity Logs List `action_groups` filter and the returned `details.type` enum. It adds 50 individual action values to the object’s `type` and the List `actions` filter. The REST row includes, for example, `user_auth_challenge_failed`, `payout_destination_added` and `issuing_card_created` (changelog raw lines 9–13 and 29–40).

The five new structured `details` branches are `sso`, `scim`, `user_profile`, `account_security` and `authentication`. The prose gives examples such as SSO enforcement levels, SCIM group membership changes and the authentication challenge type. `actor.type=stripe_action` identifies an action by a Stripe system or support. `related_object` carries the related resource’s ID and type, and `request` carries the ID of the API request that initiated the action (raw lines 15–21 and 29–39).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.preview` (raw lines 122–129). The release leaves availability dates and backfill per action, field presence per entry, related-resource access, and delivery unspecified. See [[#List, poll and retrieve|List, poll and retrieve]] for the guide’s separate access and polling conditions.

## Related API references

- [Activity Logs API overview](https://docs.stripe.com/api/v2/iam/activity-logs.md?api-version=2026-09-30.preview)
- [List activity logs](https://docs.stripe.com/api/v2/iam/activity-logs/list.md?api-version=2026-09-30.preview)
- [Retrieve an activity log](https://docs.stripe.com/api/v2/iam/activity-logs/retrieve.md?api-version=2026-09-30.preview)

- [[raw/stripe-changelog-dahlia-2026-04-22-programmatic-access-to-activity-logs-2026-11-07]] — 2026-04-22.preview reference. Dated Activity Logs API preview and separate operational routes.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-adds-authentication-and-money-movement-actions-to-activity-logs-2026-11-07|September 2026 preview Activity Logs authentication and money movement actions]]
- [[raw/stripe-changelog-dahlia-2026-07-29-activity-logs-scim-and-sso-user-role-change-actions-2026-11-07|July 2026 preview Activity Logs SCIM and SSO user role changes]]
- [[raw/stripe-activity-logs-2026-11-07|Stripe Activity Logs guide, captured November 7, 2026]]
