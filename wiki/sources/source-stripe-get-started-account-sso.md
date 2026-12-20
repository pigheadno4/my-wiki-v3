---
title: "Stripe Account Single Sign-On"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso"
raw_files:
  - "stripe-get-started-account-sso-group-role-assignments-2026-11-07.md"
  - "stripe-get-started-account-sso-2026-11-07.md"
tags: [stripe, dashboard, sso, saml, scim]
---

## November 2026 Stripe account single sign-on

Stripe Dashboard team access supports SAML 2.0 identity providers. The account can require SSO for all users or allow either SSO or email and password. Sign-in can start from the identity provider or Stripe. The guide describes just-in-time creation of team member accounts for users without existing access on their first SSO sign-in, and granular roles assigned in the IdP or Dashboard. A compromised IdP can expose Stripe access.

- [[source-stripe-get-started-account-sso-other#November 2026 provider-neutral Stripe SSO setup]] — SAML configuration, domain ownership and role-handling scope.

### Provisioning and removal

SCIM is the separate lifecycle synchronization path for user provisioning, deprovisioning and user details. Without SCIM, Stripe says it does not receive immediate notice when access is revoked at the IdP. It revokes access when the user attempts SSO sign-in again after the session expires. The guide directs immediate removal through Stripe Team settings or SCIM user provisioning. It does not give a session lifetime or a measured SCIM propagation delay.

The provider-specific guides cover configuration for Okta, Entra ID, Google Workspace, OneLogin and other providers. Organization SSO and consolidation have separate configuration guidance.

- [[source-stripe-get-started-account-sso#November 2026 Stripe SCIM group role assignments]] — Dashboard role assignments for SCIM groups and separate SAML scope.

- [[source-stripe-get-started-account-sso-scim#November 2026 Stripe SCIM provisioning]] — SCIM user and group lifecycle, organization scope and role assignment.

- [[source-stripe-get-started-account-sso-troubleshooting#November 2026 troubleshooting Stripe SSO]] — SAML login and assertion troubleshooting with account scope.

## November 2026 Stripe SCIM group role assignments

The November 7 guide requires SSO, SCIM, and an identity provider configured to sync users and groups to Stripe. The synced groups appear under **Team and security > Groups**. If Stripe prompts you to enable SCIM, enable it there to trigger a group sync update. If SCIM is enabled on both sides, check the IdP provisioning logs to see whether it pushed group sync events (raw lines 9–24).

Group and user role assignments in Dashboard under SSO require **Configure role assignment > Stripe Dashboard**. SCIM supplies group membership and members inherit the Dashboard roles assigned to their group. A group can carry multiple roles, with their permissions applied together. For a group synced to an organization, assign roles to selected accounts or at organization scope. An organization-level assignment propagates to every account in that organization. See [[source-stripe-get-started-account-orgs-team#November 2026 Stripe organization team access]] (raw lines 26–48).

> [!warning] Required SSO and role authority
> Switching from Dashboard role assignment back to the identity provider while SSO is **Required** can lock out team members, including administrators, if their SAML role attributes are missing or incorrect. Required mode also blocks the email-and-password fallback (raw lines 50–52).

Groups follow the IdP's synchronization cycle. Microsoft Entra ID taking as long as 40 minutes is the guide's example. Stripe synchronizes users who match configured domains. If users or groups still fail to appear, check the SCIM provisioning logs for key mismatches or incorrect endpoint URLs (raw lines 54–58).

## Related Pages

- [[stripe]]
- [[source-stripe-dashboard-basics#Organization and account scope]]
- [[source-stripe-get-started-account-orgs-team#November 2026 Stripe organization team access]]
- [[source-stripe-get-started-account-orgs-sso#November 2026 Stripe organization single sign-on]]
- [[source-stripe-get-started-account-orgs-sso-consolidation#November 2026 Stripe organization SSO consolidation]]

- [[source-stripe-get-started-account-sso-entra-id#November 2026 Stripe SSO with Microsoft Entra ID]] — Microsoft Entra ID SAML setup and administrator scope.

- [[source-stripe-get-started-account-sso-google-workspace#November 2026 Stripe SSO with Google Workspace]] — Google Workspace account SSO setup and administrator scope.

- [[source-stripe-get-started-account-sso-okta#November 2026 Stripe SSO with Okta]] — Okta SAML setup, role assignment paths and account scope.

- [[source-stripe-get-started-account-sso-onelogin#November 2026 Stripe SSO with OneLogin]] — OneLogin SAML setup, role handling and sign-in scope.

## Raw Sources

- [[raw/stripe-get-started-account-sso-group-role-assignments-2026-11-07|November 2026 SCIM group role assignment guide]]
- [[raw/stripe-get-started-account-sso-2026-11-07|November 2026 capture]]
