---
title: "Troubleshoot Stripe SSO"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso/troubleshooting"
raw_files:
  - "stripe-get-started-account-sso-troubleshooting-2026-11-07.md"
tags: [stripe, dashboard, sso, saml, troubleshooting]
---

## November 2026 troubleshooting Stripe SSO

Test Dashboard SSO before saving. For a failed test, the guide distinguishes expired requests from invalid responses, mismatched issuer IDs, incorrect or unreachable IdP URLs, wrong signing certificates, unverified email domains and missing or invalid role assertions. Use the specific row in the captured table to isolate the cause (raw lines 9–20).

### Sign-in and assertion errors

- A required `RelayState` error can indicate that the IdP lacks service-provider-initiated support or failed to return the parameter with the assertion. Users can launch from the IdP when it supports service-provider-initiated authentication. Stripe treats that launch as SP-initiated. The guide lists native IdP initiation as unsupported (raw lines 26–34 and 87–94).
- **Invalid signature type** points to the signing configuration. The required signature is `RSA-SHA256` and the digest is `SHA256`. For a CSRF token error, verify the configured SSO URL and Audience URI or Entity ID (raw lines 36–44 and 73–75).
- Check the exact verified email domain if UI sign-in fails. If the same verified domain is configured on multiple accounts with different IdP settings, use the direct SSO URL with the domain and account token. Account switching with the same domain and IdP can proceed without reauthentication. Different IdPs require it each time (raw lines 46–56 and 83–85).
- For missing roles, check that Stripe receives a valid role value. The diagnostic fixture abbreviates the attribute to `Stripe-Role-`. The multi-account fixture uses one account-specific role attribute for each account in a single assertion (raw lines 58–71 and 102–119).

### Locked out of the Dashboard

For one locked-out member, have the IdP administrator verify the assertion includes the needed role for each account. For a full-team lockout, the account representative contacts Stripe Support. After identity verification, Stripe changes enforcement from **Required** to **Optional** so the IdP administrator can sign in and repair the configuration. A full-team lockout may follow an IdP outage, a misconfiguration or a return from group-based to IdP-managed roles (raw lines 77–82).

### Access lifecycle and enforcement

The guide says the SSO session lasts 12 hours and is fixed. For IdP revocation with SAML alone, Stripe picks it up when the person tries to sign in again through SSO after the session expires. For immediate removal, the guide points to Dashboard Team removal or SCIM provisioning. Stripe mobile apps do not support SSO in this guide (raw lines 87–94).

Just-in-time provisioning creates a Stripe account for an eligible team member without one on first Dashboard SSO sign-in. The guide says role updates appear at the next sign-in. Setting enforcement to **Off** disables SSO and removes team access for SAML-only users, including users without a password. When switching IdPs, choose **Optional** first and verify the new settings in a test account if available (raw lines 96–98 and 121–125).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-sso#Provisioning and removal]]
- [[source-stripe-get-started-account-orgs-sso#Domain and provider scope]]
- [[source-stripe-get-started-account-sso-scim#November 2026 Stripe SCIM provisioning]]

## Raw Sources

- [[raw/stripe-get-started-account-sso-troubleshooting-2026-11-07|November 2026 SSO troubleshooting guide]]
