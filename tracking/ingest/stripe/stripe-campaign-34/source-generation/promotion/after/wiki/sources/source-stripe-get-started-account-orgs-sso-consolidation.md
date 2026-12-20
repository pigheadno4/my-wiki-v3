---
title: "Stripe Organization SSO Consolidation"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/orgs/sso-consolidation"
raw_files:
  - "stripe-get-started-account-orgs-sso-consolidation-2026-11-07.md"
tags: [stripe, organizations, sso, saml]
---

## November 2026 Stripe organization SSO consolidation

Before onboarding accounts that already use SSO into a Stripe Organization, configure those accounts to share one SSO integration. Stripe recommends consolidation even outside Organizations. When configuring SSO for multiple Organizations, use a distinct IdP application for each Organization. An already consolidated setup needs no additional work. Stripe describes the procedure as requiring no change to existing group assignments and no user sign-in downtime.

### Preserve account roles in the primary app

The guide uses Okta as its example. Select one existing app as primary and create a role profile mapping for each Stripe account. Assign each existing Okta group to the primary app and choose the roles and accounts its users can access. In the app’s SAML settings, name the attribute statements `Stripe-Role-acct_id` or `Stripe-Role-org_id` and set each value to its corresponding role mapping.

### Point Stripe accounts at the primary app

Copy the three required metadata items from the primary app’s **Sign On > View SAML Setup Instructions**. In each Stripe account, open **Settings > Team and security > Single sign-on (SSO)**. In the domain menu, choose **Edit Configuration**, paste the metadata and confirm. The body does not enumerate the three metadata items. Then users sign in from the primary app and can switch accounts in Stripe’s account picker.

For an optional account-specific Okta bookmark, the guide gives `https://dashboard.stripe.com/login/saml_direct/domain/{YOUR_DOMAIN_NAME}/merchant/{acct_id}` with the actual domain and account ID substituted.

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-orgs-sso#November 2026 Stripe organization single sign-on]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]
- [[source-stripe-activity-logs#July 2026 preview Activity Logs SCIM and SSO role actions]]

## Raw Sources

- [[raw/stripe-get-started-account-orgs-sso-consolidation-2026-11-07|November 2026 capture]]
