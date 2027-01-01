---
title: "Stripe Account Single Sign-On"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso"
raw_files:
  - "stripe-get-started-account-sso-2026-11-07.md"
tags: [stripe, dashboard, sso, saml, scim]
---

## November 2026 Stripe account single sign-on

Stripe Dashboard team access supports SAML 2.0 identity providers. The account can require SSO for all users or allow either SSO or email and password. Sign-in can start from the identity provider or Stripe. The guide describes just-in-time creation of team member accounts for users without existing access on their first SSO sign-in, and granular roles assigned in the IdP or Dashboard. A compromised IdP can expose Stripe access.

### Provisioning and removal

SCIM is the separate lifecycle synchronization path for user provisioning, deprovisioning and user details. Without SCIM, Stripe says it does not receive immediate notice when access is revoked at the IdP. It revokes access when the user attempts SSO sign-in again after the session expires. The guide directs immediate removal through Stripe Team settings or SCIM user provisioning. It does not give a session lifetime or a measured SCIM propagation delay.

The provider-specific guides cover configuration for Okta, Entra ID, Google Workspace, OneLogin and other providers. Organization SSO and consolidation have separate configuration guidance.

## Related Pages

- [[stripe]]
- [[source-stripe-dashboard-basics#Organization and account scope]]
- [[source-stripe-get-started-account-orgs-team#November 2026 Stripe organization team access]]
- [[source-stripe-get-started-account-orgs-sso#November 2026 Stripe organization single sign-on]]
- [[source-stripe-get-started-account-orgs-sso-consolidation#November 2026 Stripe organization SSO consolidation]]

- [[source-stripe-get-started-account-sso-entra-id#November 2026 Stripe SSO with Microsoft Entra ID]] — Microsoft Entra ID SAML setup and administrator scope.

- [[source-stripe-get-started-account-sso-google-workspace#November 2026 Stripe SSO with Google Workspace]] — Google Workspace account SSO setup and administrator scope.

## Raw Sources

- [[raw/stripe-get-started-account-sso-2026-11-07|November 2026 capture]]
