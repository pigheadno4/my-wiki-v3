---
title: "Stripe Custom Roles Private Preview"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/teams/custom-roles"
raw_files:
  - "stripe-get-started-account-teams-custom-roles-2026-11-07.md"
tags: [stripe, dashboard, team-access, roles, private-preview]
---

## November 2026 custom roles private preview

The November 7 guide describes tailoring a Stripe Dashboard team role from a built-in role and assigning the result the same way as other roles. The private preview is limited to enrolled accounts and requires the Administrator role to create or manage custom roles. The registration example is a request for access (raw lines 5–25 and 52–54).

## Role derivation and base changes

Permissions govern access to specific data or actions. Jobs group the permissions needed for a task, and roles are named sets of jobs and permissions. Start from a copy of the base role, then remove unneeded jobs or permissions. Within a job, write permission can be reduced to read (raw lines 27–37).

Once created, a custom role is independent of its base. If the base gains permissions, the custom role does not gain them automatically. Stripe says it notifies users of base changes so they can choose whether to apply them. The guide illustrates using narrower roles for tiered support and removing the jobs for refunds, disputes or connected-account updates (raw lines 39–50).

## Scope and limits

The only base in this preview is **Support Specialist**. The custom role can contain only jobs and permissions available in that base. The limit is 50 custom roles per account. Assignment, viewing and editing are scoped to the account or organization where the role was created. The preview does not support testing custom roles in a sandbox before live use (raw lines 56–64).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-orgs-team#November 2026 Stripe organization team access]]
- [[source-stripe-get-started-account-teams#November 2026 Stripe account team access]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]
- [[source-stripe-get-started-account-sso-scim#November 2026 Stripe SCIM provisioning]]

## Raw Sources

- [[raw/stripe-get-started-account-teams-custom-roles-2026-11-07|November 2026 Custom roles guide]]
