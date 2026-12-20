---
title: "Stripe SCIM Provisioning"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso/scim"
raw_files:
  - "stripe-get-started-account-sso-scim-2026-11-07.md"
tags: [stripe, dashboard, sso, scim, team-access]
---

## November 2026 Stripe SCIM provisioning

SAML normally provisions users just in time on their first sign-in. The November 7 SCIM guide describes provisioning users and groups before sign-in and deprovisioning team members through the account or organization SCIM endpoint and key. Existing users retain access when SCIM is enabled. Enablement requires configured SSO and a Dashboard Administrator or Super Administrator, and applies to live-mode accounts or organizations. Accounts in a Stripe organization configure both SSO and SCIM at the organization level (raw lines 7–11 and 40–71).

### User and group lifecycle

Stripe lists create, retrieve, update, list and delete for the SCIM 2.0 `/scim/v2/Users` and `/scim/v2/Groups` resources. Stripe identifies users by email. Changing email or renaming a group requires reprovisioning. Stripe handles the user attributes `id`, `userName`, `displayName`, `active` and `meta`. Of those, only `displayName` and `active` are updatable (raw lines 11–38 and 221–229).

`PATCH active=false` and `DELETE` both remove the user from the Stripe account. Once Stripe receives the deprovisioning request, it immediately revokes access, removes the member from the Team list and signs the member out of the Dashboard. Dashboard **Inactive** reports no sign-in for 90 days, a separate state from SCIM deactivation (raw lines 21–26, 40–46 and 221–229).

### Group membership and role authority

A user provisioned by SCIM under SAML role assignment has no permissions until they sign in. SCIM group provisioning disables SAML role assignment for the group-based path. Group sync supplies membership, and the Dashboard supplies the assigned roles, which members inherit. Stripe ignores a SAML group assertion received in the federating entity SAML when a role is assigned to the SCIM-synced group. When a user authenticates through SSO and has both directly assigned Dashboard roles and roles from membership in a SCIM-synced group, Stripe applies the union. A user cannot receive roles from both SAML and a SCIM-synced group. The guide directs users to Stripe Support to switch back to the older SAML role-assignment path (raw lines 44–56).

### Limits, providers and credentials

The guide sets a rate of 100 group membership changes per second per account or organization, allows bursts up to 500 per second, and says sustained traffic at 500 per second returns `429`. A separate request-rate limit also applies. Organizations can sync up to 250 groups (raw lines 73–86).

Okta can use its catalog app or a custom SAML app. Create Users, Update User Attributes, Deactivate Users and Group Push are supported in the documented direction from Okta to Stripe. Import New Users, Import Profile Updates and Sync Password are unsupported. Use different groups for app assignment and Group Push. The guide also gives endpoint and token setup for Entra ID and outbound bearer connection setup for PingOne. Entra's fixed 40-minute automatic provisioning interval describes when Entra provisions. Stripe's immediate revocation statement concerns processing after Stripe receives the deprovisioning request (raw lines 88–204).

Disabling SCIM provisioning automatically deletes the SCIM API key. Rotation is a separate **API keys > Rotate key** operation, with a separate keys page for organizations. The guide does not describe the effect of disabling SCIM on already-provisioned users or a key overlap window during rotation (raw lines 206–219).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-sso#Provisioning and removal]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe SCIM group role assignments]]
- [[source-stripe-get-started-account-orgs-sso#SAML role claims]]
- [[source-stripe-activity-logs#July 2026 preview Activity Logs SCIM and SSO role actions]]

## Raw Sources

- [[raw/stripe-get-started-account-sso-scim-2026-11-07|November 2026 SCIM provisioning guide]]
