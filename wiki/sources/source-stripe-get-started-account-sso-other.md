---
title: "Stripe SSO with a SAML Identity Provider"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso/other"
raw_files:
  - "stripe-get-started-account-sso-other-2026-12-29.md"
  - "stripe-get-started-account-sso-other-2026-11-07.md"
tags: [stripe, dashboard, sso, saml]
---

## December 29, 2026 · Single sign-on with a SAML identity provider

You can manage team roles directly in the Stripe Dashboard even when SSO login is **Required**. If you choose **Identity provider**, Stripe applies role changes after the member signs in again with the updated SAML assertion.

- Verify each business email domain and retain its DNS `TXT` record to avoid losing Dashboard access. Configure SAML 2.0 and pass the sign-in test before saving settings and selecting enforcement.
- Switching to Dashboard role assignment preserves existing roles. Switching back to the IdP under **Required** can lock out members, including administrators, if SAML role attributes are missing or incorrect because password sign-in is disabled.

On 2026-11-07, the introduction said required SSO mandated IdP role updates, although the guide already described Dashboard role management and the risks of switching back (lines 11, 134–148). On 2026-12-29, the introduction explicitly allows Dashboard role management under **Required** and retains the IdP sign-in condition and switching warning (lines 11–14, 137–151). The direct login URL example renamed `STRIPE_ACCOUNT_ID` to `ACCOUNT_ID` without changing how the domain and account token select the account (November lines 194–204, December lines 197–207).

Evidence — [[raw/stripe-get-started-account-sso-other-2026-12-29|Single sign-on with a SAML identity provider, December 29]] · December 29 lines 11–14, 24–34, 40–56, 62–89, 137–151, 153–179, 185–207 and 209–228.

Related — [[stripe]] · [[stripe-team-access]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 provider-neutral Stripe SSO setup

The November 7 guide describes connecting a SAML 2.0 identity provider to Stripe Dashboard. Verify every email domain with its unique Stripe DNS TXT value. Verification can take 24 hours or more depending on the DNS provider. Keep the record after verification because Stripe rechecks it and deletion can affect Dashboard access (raw lines 13–39).

### SAML fields and test

Use `RSA-SHA256` for the signature, `SHA256` for the digest, `https://dashboard.stripe.com/login/saml/consume` for the assertion consumer URL, and `https://dashboard.stripe.com/saml/metadata` for the entity ID or audience. The NameID must be the member's email address. Use a relative RelayState path, such as `/payments`, only in the guide's IdP-initiated context (raw lines 37–57).

In Stripe, enter the IdP issuer, sign-in URL and X.509 signing certificate. Run the sign-in test before saving, and fix and retest any reported issues. **Off** allows regular authentication only, **Optional** allows both regular authentication and SSO, and **Required** allows SSO only (raw lines 150–176).

### Roles and access

In the IdP-managed path, send a role attribute per Stripe account. Multiple roles can be values in one multi-value attribute or a single value with semicolon-separated roles. The first two fixtures use the abbreviated `Stripe-Role-` name. The multiple-account fixture shows names with account tokens, one attribute per account. Role changes appear after the member signs in again with the updated assertion (raw line 11, raw lines 59–86 and 117–132).

Switching role authority to **Stripe Dashboard** carries over existing roles. SCIM can synchronize IdP groups for Dashboard role assignment. Switching back to the IdP while SSO is **Required** can lock out members, including admins, with missing or incorrect SAML role claims. Required mode also blocks regular sign-in (raw lines 134–148).

For active revocation, send the account-specific role `none` assertion. The guide excludes the account owner from that operation. Passive revocation under Required enforcement prevents the member from authenticating at the IdP. The guide does not specify an existing-session cutoff for that route (raw lines 206–225).

### Sign-in routing

When users have multiple accounts, Stripe authenticates them against the default account associated with the user. Users with only SAML accounts or with no accounts are redirected to the IdP regardless of the password field. The direct SSO URL takes a domain and account token. The guide recommends that URL when several businesses share a domain but have different IdP settings. The IdP-initiated subsection points to a dependency on service-provider-initiated support. Use the provider's documented flow to check that capability (raw lines 178–204).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe SCIM group role assignments]]
- [[source-stripe-get-started-account-sso-entra-id#Configure and test sign-in]]
- [[source-stripe-get-started-account-orgs-sso#SAML role claims]]

## Raw Sources

- [[raw/stripe-get-started-account-sso-other-2026-12-29|December 29, 2026 · Single sign-on with a SAML identity provider]]

- [[raw/stripe-get-started-account-sso-other-2026-11-07|November 2026 provider-neutral SAML SSO guide]]
