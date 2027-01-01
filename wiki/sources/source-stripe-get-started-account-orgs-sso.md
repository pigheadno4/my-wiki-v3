---
title: "Stripe Organization-Level SSO"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/orgs/sso"
raw_files:
  - "stripe-get-started-account-orgs-sso-2026-11-07.md"
tags: [stripe, organizations, sso, saml]
---

## November 2026 Stripe organization single sign-on

Consolidate preexisting authentication apps before grouping accounts with SSO. Stripe moves the member SSO settings to the Organization and makes them read-only at the individual account. Individual account sign-in remains available. Edit verified domains and enforcement in the Organization settings, where they apply to its accounts.

After Organization SSO is configured, accounts with the same SSO configuration can join. Accounts without SSO can also join when the Organization’s enforcement is **Optional**. The guide excludes accounts with separate SSO authentication.

### Domain and provider scope

Configure SSO separately for each verified domain or reuse a configuration across domains. The guide gives examples of Required, Optional and disabled settings. Multiple IdPs are supported when each verified domain has only one provider. When same-domain accounts use the same provider, users can switch without reauthentication. Switching between accounts with different providers requires reauthentication each time.

- [[source-stripe-get-started-account-sso-troubleshooting#November 2026 troubleshooting Stripe SSO]] — SAML login and assertion troubleshooting with account scope.

### SAML role claims

Use `Stripe-Role-{account-id}` for account-level roles and `Stripe-Role-{org-id}` for organization-level roles. A SAML assertion can contain both. The fixture grants Developer at its two named accounts and View only in its named Organization and across that Organization’s accounts. It does not establish precedence for conflicting roles.

- [[source-stripe-get-started-account-sso-okta#November 2026 Stripe SSO with Okta]] — Okta SAML setup, role assignment paths and account scope.

- [[source-stripe-get-started-account-sso-scim#November 2026 Stripe SCIM provisioning]] — SCIM user and group lifecycle, organization scope and role assignment.

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-orgs#November 2026 Stripe organizations overview]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]
- [[source-stripe-get-started-account-orgs-sso-consolidation#November 2026 Stripe organization SSO consolidation]]
- [[source-stripe-get-started-account-orgs-team#November 2026 Stripe organization team access]]
- [[source-stripe-dashboard-basics#Organization and account scope]]

## Raw Sources

- [[raw/stripe-get-started-account-orgs-sso-2026-11-07|November 2026 capture]]
