---
title: "Stripe SSO with OneLogin"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso/onelogin"
raw_files:
  - "stripe-get-started-account-sso-onelogin-2026-11-07.md"
tags: [stripe, dashboard, sso, saml, onelogin]
---

## November 2026 Stripe SSO with OneLogin

The November 7 guide configures Stripe Dashboard SAML SSO with OneLogin. Verify every business email domain using the Stripe DNS TXT code, then keep the record because Stripe periodically checks it. Domain verification can take 24 hours or more (raw lines 13–35).

### Connector and trust settings

The guide says the Stripe app available in OneLogin at capture time was password-based. For SAML, use **SAML Test Connector (IdP w/ attr w/ sign response)**. Set the audience to `https://dashboard.stripe.com/saml/metadata`, and use `https://dashboard.stripe.com/login/saml/consume` for Recipient, Consumer URL Validator and Consumer URL. Set the signature algorithm to `SHA-256` (raw lines 37–50).

In Stripe, map OneLogin's **Issuer URL**, **SAML 2.0 Endpoint (HTTP)** and **X.509 certificate** to Stripe's Issuer ID, Identity provider URL and Identity provider certificate. Run the sign-in test before saving and choosing enforcement. **Off** allows regular authentication alone, **Optional** allows both methods, and **Required** allows SSO alone (raw lines 126–163).

### Role assignment and revocation

For IdP-managed roles, include the OneLogin parameter in the SAML assertion. The setup text abbreviates the name as `Stripe-Role-`, describes a separate parameter for each additional account using its account token, and separates multiple user roles with a semicolon after each role. The active revocation example uses the fully scoped `Stripe-Role-STRIPE-ACCOUNT-ID` assertion. IdP role changes appear after the user signs in again with the updated assertion (raw line 11, raw lines 52–107 and 193–208).

Existing roles carry over when role assignment moves from the IdP to **Stripe Dashboard**. SCIM can sync groups for Dashboard role assignment. Required SSO controls the sign-in method. Reverting role assignment to the IdP while Required can lock out users, including admins, whose SAML role attributes are missing or incorrect. The regular sign-in fallback is unavailable in Required mode (raw lines 110–124 and 155–163).

For active revocation assign `none` in the account's SAML role assertion. The guide excludes that account's owner. Passive revocation in Required mode prevents the IdP from authenticating the user, with no session cutoff timing stated in this guide (raw lines 193–212).

### Sign-in routing

When the user has multiple accounts, Stripe authenticates them against the default account associated with the user. Users with only SAML accounts or with no accounts go to the IdP regardless of the password field. A direct SSO URL selects a domain and account token. The guide recommends the direct URL for businesses sharing a domain but using different IdP settings. Its IdP-initiated subsection conditions that route on the IdP supporting service-provider-initiated login (raw lines 165–191).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe SCIM group role assignments]]
- [[source-stripe-get-started-account-orgs-sso#SAML role claims]]

## Raw Sources

- [[raw/stripe-get-started-account-sso-onelogin-2026-11-07|November 2026 OneLogin SSO guide]]
