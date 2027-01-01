---
title: "Stripe Custom Roles Private Preview"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/teams/custom-roles"
raw_files:
  - "stripe-get-started-account-teams-custom-roles-2026-12-29.md"
  - "stripe-get-started-account-teams-custom-roles-2026-11-07.md"
tags: [stripe, dashboard, team-access, roles, private-preview]
---

## December 29, 2026 · Custom roles

In Stripe’s private preview, an Administrator, IAM Administrator, or Super Administrator in an enrolled account or organization can create and manage custom roles from scratch or from a template. Only listed jobs and their supported permissions are customizable, and later template changes do not automatically affect saved roles.

- Each account and each organization has a separate limit of 50 custom roles. Account-created roles can be assigned only within that account. Organization-created roles can be assigned throughout the organization and its member accounts. Viewing and editing remain limited to where the role was created.
- You can lower an individual permission from write to read within a job. You can’t test a custom role in a sandbox before live use.

On November 7, 2026, the guide required an Administrator on an enrolled account, limited customization to removing or reducing access from Support Specialist, and confined assignment to the place of creation (lines 37–39, 54–64). On December 29, 2026, it lists three eligible administrator roles, covers enrolled organizations, permits starting from scratch or a template within the supported job catalog, and allows organization roles to be assigned in member accounts. It specifies separate 50-role limits for each account and organization (lines 37–39, 56–68, 70–91). Both captures retain private preview, write-to-read reduction, independence from later base or template changes, local viewing and editing, and the sandbox restriction. December omits November’s statement about change notifications. The revised lookup and connected-account job names are example edits (both captures, lines 47–48).

Evidence — [[raw/stripe-get-started-account-teams-custom-roles-2026-12-29|Custom roles, December 29]] · December 29, 2026, How custom roles work, lines 27–39, Availability and Limitations, lines 54–68, and Available jobs, lines 70–91.

Related — [[stripe]] · [[stripe-team-access]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-get-started-account-teams-custom-roles-2026-12-29|December 29, 2026 · Custom roles]]

- [[raw/stripe-get-started-account-teams-custom-roles-2026-11-07|November 2026 Custom roles guide]]
