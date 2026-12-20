---
title: "Stripe SSO with Google Workspace"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso/google-workspace"
raw_files:
  - "stripe-get-started-account-sso-google-workspace-2026-11-07.md"
tags: [stripe, dashboard, sso, saml, google-workspace]
---

## November 2026 Stripe SSO with Google Workspace

Verify each business sign-in domain with the Stripe-generated DNS TXT record. Verification may take 24 hours or more. Retain the record after verification because periodic checks can affect Dashboard access if it is removed.

In Google Workspace, create a custom SAML app using ACS URL `https://dashboard.stripe.com/login/saml/consume`, Entity ID `https://dashboard.stripe.com/saml/metadata`, Name ID **Basic Information > Primary Email** and format `EMAIL`. In Stripe, map Google’s SSO URL to the identity provider URL, its Entity ID to Issuer ID and its X.509 signing certificate to identity provider certificate. Test before saving and choosing enforcement.

### Roles and enforcement

For Google-managed roles, map a custom user property per Stripe account. The guide shows the abbreviated `Stripe-Role-` prefix in the mapping instructions and an account-suffixed attribute in the later SAML example. Set the member’s role value in Google and separate multiple roles with semicolons. Changes in the assertion appear after the user signs in again.

Stripe says current roles carry over when switching to Dashboard-managed roles. SCIM group sync is another assignment route. Switching back to IdP-managed roles while SSO is **Required** can lock out users, including administrators, if role attributes are missing or incorrect. Enforcement controls authentication separately. **Off** allows regular sign-in, **Optional** allows regular sign-in and SSO, and **Required** allows SSO only. The guide also provides a direct SSO URL using domain and account ID.

### Revoke access and rotate certificates

For active team-member revocation, send the account-scoped `Stripe-Role-STRIPE-ACCOUNT-ID` assertion with value `none`. The active route excludes the account owner. Under **Required**, blocking user authentication in the IdP is a separate passive revocation route.

Add the new certificate to Stripe as secondary, select and save it in the Google app, then sign out of both services and test SSO. After testing, make the new certificate primary in Stripe. Removing the old certificate afterward is optional.

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]
- [[source-stripe-get-started-account-orgs-sso#November 2026 Stripe organization single sign-on]]
- [[source-stripe-dashboard-basics#Organization and account scope]]

## Raw Sources

- [[raw/stripe-get-started-account-sso-google-workspace-2026-11-07|November 2026 capture]]
