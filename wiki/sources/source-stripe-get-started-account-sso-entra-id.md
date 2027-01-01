---
title: "Stripe SSO with Microsoft Entra ID"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso/entra-id"
raw_files:
  - "stripe-get-started-account-sso-entra-id-2026-12-29.md"
  - "stripe-get-started-account-sso-entra-id-2026-11-07.md"
tags: [stripe, dashboard, sso, saml, entra-id]
---

## December 29, 2026 · Single sign-on with Entra ID

You can manage Stripe roles in the Dashboard even when Microsoft Entra ID sign-in is **Required**. With IdP-managed roles, changes take effect when the team member signs in again with the updated SAML assertion.

- Verify each business email domain and retain its DNS `TXT` record to avoid losing Dashboard access. Test SSO before selecting enforcement.
- Switching to Dashboard-managed roles preserves assignments. Switching back to IdP-managed roles under **Required** enforcement can lock out even administrators with missing or incorrect SAML role attributes because password sign-in is disabled. Request private preview access to configure Entra-initiated single logout.

On 2026-11-07, the introduction required IdP role updates under **Required** SSO, although the setup instructions already offered Dashboard management and warned about switching back (lines 13, 106–120). On 2026-12-29, the introduction explicitly permits Dashboard management under **Required** SSO and retains the switching guidance (lines 13–16, 110–124). The guide adds private preview access instructions for single logout (lines 93, 167, 179–193). Only the account placeholder changed in the direct sign-in URL example (2026-11-07 lines 190–194, 2026-12-29 lines 211–215).

Evidence — [[raw/stripe-get-started-account-sso-entra-id-2026-12-29|Single sign-on with Entra ID, December 29]] · 2026-12-29 lines 13–28, 110–124, 169–193 and 209–219

Related — [[stripe]] · [[stripe-team-access]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe SSO with Microsoft Entra ID

Configure SSO for each business email domain. Add the Stripe-generated DNS TXT code, verify it and retain the record. The guide says verification can take 24 hours or more and periodic checks can affect Dashboard access if the record is removed. IdP-managed role changes appear after the user signs in again with the updated SAML assertion.

### Map accounts and roles

Assign each team member to only one Entra security group per Stripe account. Create a separate group for each required combination of roles. Some role values depend on product availability. Configure the Entra enterprise app with SAML Identifier `https://dashboard.stripe.com/saml/metadata`, Reply URL `https://dashboard.stripe.com/login/saml/consume` and one `Stripe-Role-{{STRIPE_ACCOUNT_ID}}` claim per account. The guide recommends one app in most cases. Above 50 accounts, individual claims might exceed the Entra limit. Use Organization roles to reduce claims, or separate apps with the account-specific Entity ID `https://dashboard.stripe.com/saml/metadata/{STRIPE_ACCOUNT_ID}` and Stripe’s matching **By Account ID** option. Otherwise use Stripe’s default advanced setting.

Stripe says existing assignments carry over when switching to Dashboard-managed roles. SCIM group sync is another route. Switching back to IdP-managed roles while SSO is **Required** can lock out members with missing or incorrect role attributes, including administrators, because password fallback is unavailable in that mode.

### Configure and test sign-in

Configure Entra to sign SAML assertions with SHA-256. In Stripe’s domain configuration, use Entra’s Login URL, Microsoft Entra Identifier and PEM certificate, including its delimiter text. Test before selecting **Off**, **Optional** or **Required**. The guide describes Stripe’s sign-in page and domain/account-specific SSO URLs. Its IdP-initiated subsection refers to checking service-provider-initiated support, rather than establishing unconditional IdP-initiated compatibility.

### Revoke access and rotate certificates

For active team-member revocation, send the account-specific SAML role `none`. The guide excludes the Stripe account owner from this active route. With enforcement **Required**, the passive route prevents the team member from authenticating through the IdP. The guide gives no separate owner behavior for that route.

For rotation, add the new certificate in Stripe as secondary. Activate it in Entra, sign out of both services and test SSO. Then make the new certificate primary in Stripe. Removing the old certificate afterward is optional.

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]
- [[source-stripe-get-started-account-orgs-sso#November 2026 Stripe organization single sign-on]]
- [[source-stripe-dashboard-basics#Organization and account scope]]
- [[source-stripe-activity-logs#July 2026 preview Activity Logs SCIM and SSO role actions]]

## Raw Sources

- [[raw/stripe-get-started-account-sso-entra-id-2026-12-29|December 29, 2026 · Single sign-on with Entra ID]]

- [[raw/stripe-get-started-account-sso-entra-id-2026-11-07|November 2026 capture]]
