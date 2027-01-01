---
title: "Stripe SSO with Microsoft Entra ID"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/sso/entra-id"
raw_files:
  - "stripe-get-started-account-sso-entra-id-2026-11-07.md"
tags: [stripe, dashboard, sso, saml, entra-id]
---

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

- [[raw/stripe-get-started-account-sso-entra-id-2026-11-07|November 2026 capture]]
