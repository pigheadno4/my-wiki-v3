---
title: "Stripe SSO with Okta"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso/okta"
raw_files:
  - "stripe-get-started-account-sso-okta-2026-12-29.md"
  - "stripe-get-started-account-sso-okta-2026-11-07.md"
tags: [stripe, dashboard, sso, saml, okta]
---

## December 29, 2026 · Single sign-on with Okta

You can manage Stripe Dashboard roles directly in Stripe even when Okta SSO is **Required**. If you choose Okta to manage roles, changes take effect when the team member signs in again with the updated SAML assertion.

- Verify each business email domain, retain its DNS `TXT` record and pass the sign-in test before saving enforcement. Removing the record can jeopardize Dashboard access.
- Switching to Dashboard role management preserves existing assignments. Switching back to Okta with **Required** SSO can lock out even administrators whose SAML role attributes are missing or incorrect because email and password sign-in is unavailable.

On November 7, 2026, the introduction required IdP role updates under **Required** SSO, although the guide also described Dashboard role management and switching back under **Required** SSO (lines 11, 173–187). On December 29, 2026, the introduction explicitly permits Dashboard role management under **Required** SSO, resolving that ambiguity. The switching instructions and lockout warning remain unchanged (lines 11–14, 176–190). The direct login URL example renames `{{STRIPE_ACCOUNT_ID}}` to `{{ACCOUNT_ID}}` without changing how the account token selects the account (November 7, lines 244–252, December 29, lines 247–255).

Evidence — [[raw/stripe-get-started-account-sso-okta-2026-12-29|Single sign-on with Okta, December 29]] · December 29, 2026, lines 11–14, 16–26, 176–190, 205–229 and 245–257.

Related — [[stripe]] · [[stripe-team-access]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe SSO with Okta

The November 7 guide documents the Dashboard integration through Okta's preconfigured Stripe app in the Okta Integration Network or a custom SAML 2.0 app. It describes first-sign-in just-in-time provisioning, Stripe-initiated sign-in, and sign-in through the Okta tile. In the separate IdP-initiated instructions, the guide says the IdP must support service-provider-initiated login (raw lines 29–70 and 228–240).

Verify each business email domain by adding Stripe's unique code as a DNS TXT record and choosing **Save and verify** in Dashboard. The DNS step can take 24 hours or more. Keep the record after verification because Stripe rechecks it and removal can affect access (raw lines 13–27).

### Configure and test the SAML connection

Use the preconfigured app or set the custom Stripe ACS to `https://dashboard.stripe.com/login/saml/consume` and audience to `https://dashboard.stripe.com/saml/metadata`. The custom settings use `EmailAddress` for Name ID, `Email` for application username, `RSA-SHA256` for signature and `SHA256` for digest. In Stripe, supply the Okta SSO URL, issuer and X.509 signing certificate. Use a test email and complete the sign-in test before saving the selected **Off**, **Optional** or **Required** enforcement setting (raw lines 38–70 and 189–226).

When a user can access several accounts, the general sign-in page authenticates them against the default account associated with that user. Users who have only SAML accounts or have no accounts are redirected to the IdP. The direct SSO URL includes the domain and account, and the guide recommends direct login URLs when several Stripe businesses share the same domain but use different IdP settings (raw lines 228–254).

### Account and organization roles

For IdP role assignment, the guide uses a required group-level Okta `stripe_roles` String Array, enumerates allowed values, and combines values across groups. Map `appuser.stripe_roles` in a Basic SAML attribute named `Stripe-Role-<account-id>` for each account. Use `Stripe-Role-<organization-id>` for an organization grant that includes its accounts. Updated SAML role claims take effect after the user signs in again (raw line 11, raw lines 76–171).

The Okta setup note calls for at least one user or group with `super_admin` to receive account-health notifications. It says only Super Admin users can alter account structure, close the account or change the default bank account (Okta raw line 119).

The separate November 7 role catalog says the Account Owner can close the account, only the owner can transfer ownership, and a Super Administrator cannot delete the default bank account. Changing the default and deleting the account used as the default are distinct operations. Whether a non-owner Super Administrator can close the account remains unresolved. [User roles catalog, lines 137–146](../../raw/stripe-get-started-account-teams-roles-2026-11-07.md#L137-L146).

The guide also documents switching role authority to **Stripe Dashboard**, where existing role assignments carry over. With SCIM, the IdP can sync group memberships while Stripe manages Dashboard role assignment. Required SSO is a sign-in enforcement setting and can coexist with the documented Dashboard role management path (raw lines 173–187 and 220–226).

> [!warning] Required SSO and role authority
> Switching from Dashboard back to IdP management while SSO is **Required** can lock out users, including admins, whose SAML role attributes are missing or incorrect. Required mode blocks email-and-password fallback (raw lines 185–187).

### Revocation and signing certificate rotation

In the IdP assertion path, assigning `none` for a Stripe account revokes that account's access for the team member. The account owner is excluded from this operation. In Required mode the guide also describes passive revocation by preventing the IdP from authenticating the team member (raw lines 256–275).

To rotate the signing certificate, generate it in Okta, add it as secondary in Stripe, activate it in Okta, then sign out of both services and test SSO. Set the tested certificate as primary in Stripe before optionally deleting the old one (raw lines 277–325).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe SCIM group role assignments]]
- [[source-stripe-get-started-account-orgs-sso#SAML role claims]]

## Raw Sources

- [[raw/stripe-get-started-account-sso-okta-2026-12-29|December 29, 2026 · Single sign-on with Okta]]

- [[raw/stripe-get-started-account-sso-okta-2026-11-07|November 2026 Okta SSO guide]]
