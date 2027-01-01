---
title: "Stripe Build an Organization"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/orgs/build"
raw_files:
  - "stripe-get-started-account-orgs-build-2026-11-07.md"
tags: [stripe, organizations, dashboard, sso]
---

## November 2026 building with Stripe organizations

The creator needs Super Administrator on each account being added. Consolidate existing SSO identity providers before adding accounts with SSO. In the Dashboard account picker, select **Create organization**, name it, select up to 75 accounts and accept the Organization terms. After creation, SSO configurations transfer to the Organization. Obtain its ID and update the IdP role attribute to `Stripe-Role-org_id` in place of `Stripe-Role-acct_id` to avoid restricted user access.

### Manage membership

An Organization can include up to 75 accounts, and each account can belong to one Organization. An existing account’s Super Administrator can add it directly. Its Administrator can invite that account’s Super Administrator. The capture excludes India Stripe accounts from the existing-account add procedure.

The account picker has separate flows for creating an account inside or outside the Organization. For a new account inside, the guide allows optionally copying legal entity, business or payout bank details from existing Organization accounts.

Removing an account requires Organization Super Administrator. Assign account-level roles to users who must retain permissions previously inherited from the Organization. Removal also drops the account from all Organization data pipelines. Removing every account permanently closes the Organization. The guide does not describe the disposition of previously delivered warehouse data.

### Use reporting groups

Administrators and Super Administrators can create and manage named account groups. An account can belong to multiple groups. Organization users can filter Dashboard pages and lists, Sigma queries and Reports by a group.

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-orgs#November 2026 Stripe organizations overview]]
- [[source-stripe-get-started-account-orgs-sso-consolidation#November 2026 Stripe organization SSO consolidation]]
- [[source-stripe-dashboard-basics#Organization and account scope]]
- [[source-stripe-data-access-data-in-warehouse#Schema and Organization controls]]

## Raw Sources

- [[raw/stripe-get-started-account-orgs-build-2026-11-07|November 2026 capture]]
