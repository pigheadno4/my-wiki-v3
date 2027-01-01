---
title: "Adyen Customer Area User Migration to SSO"
type: source
date_ingested: 2026-10-15
original_format: webpage
canonical_url: "https://docs.adyen.com/account/single-sign-on/migrate-users-to-sso"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/single-sign-on/migrate-users-to-sso/2026-12-27.md"
  - "adyen/docs/account/single-sign-on/migrate-users-to-sso/2026-09-15.md"
tags: [adyen, customer-area, sso, user-migration, identity-access]
---

## Overview

Adyen makes migration of existing Customer Area users to SSO optional. After company account SSO setup, a Merchant admin or Merchant user management role holder can migrate some or all users. Test and live require separate migrations (2026-12-27, lines 19–23, 33–42).

## Key takeaways

Unlinked company accounts require different SSO email addresses. Users can retain username, account and password login instead. Linking legally related accounts under an organization allows one login across accounts. Linking alone grants no blanket access. An admin must start migration for the user in each account (lines 25–31).

Check the migration report. For EMAIL_ADDRESS_ALREADY_IN_USE, correct duplicates in the same company account or outside the organization. Contact Support and copy the user if the duplicate account is unknown or belongs to another organization. For SELECTED_MIGRATION_UNAVAILABLE, first change the separate email user's login method in the other company within the organization (lines 44–83).

Start username users individually or in bulk. For email users, enter first and last names, select company SSO and save. Pending users must use previous credentials to finish before accessing the Customer Area. Afterward, previous credentials no longer work (lines 67–71, 85–143).

Admins can cancel only unfinished migrations and restart them later. The email-login route separately allows switching back to Email at any time (lines 145–176).

> [!warning] Contradiction
> Conflict between the blanket one-company limit in the 2026-09-15 guide (lines 25–28) and the organization option in the 2026-12-27 guide (lines 25–31). December restricts same-email SSO across unlinked accounts and adds a shared login option for legally related accounts linked under an organization. Linking neither migrates users nor grants access to every account. An admin must start each user's migration separately in each company account. September described EMAIL_ADDRESS_ALREADY_IN_USE broadly as reuse across Customer Area accounts (2026-09-15, line 61). December specifies another user in the same company account or a user outside the organization (2026-12-27, line 64). Both retain the general one-user email rule and the separate same-organization conflict with an email user in another company (2026-09-15, lines 62, 72–80 and 2026-12-27, lines 65, 75–83). The general duplicate-address wording does not establish a blanket ban on one user's shared login across linked accounts. Optionality, separate test and live migration, role requirements, user completion, access interruption and recovery limits remain unchanged (2026-09-15, lines 19–23, 30–39, 95–155 and 2026-12-27, lines 19–23, 33–42, 98–158).

## Related

- [[adyen]] · [[adyen-customer-area-iam]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] account guide describes moving existing **Customer Area users** to an already configured single sign-on (SSO) login. Migration is optional for the administrator, can cover some or all users, and requires each affected user to complete the prompted process before their SSO login becomes the recorded method. It concerns Customer Area user access under [[adyen-customer-area-iam]], not web service API credentials or any payment operation.

### Key takeaways · 2026-09-15

- **Prerequisites and environment:** SSO must already be set up for the Customer Area company account. The acting administrator needs either the **Merchant admin** or **Merchant user management** role. Test and live Customer Area users must be migrated separately; completion in test only grants test-area SSO access.
- **Email/account constraints:** an SSO user's email becomes their username and must be assigned to only one user. With the same email across multiple company accounts, migration leaves access to only one company account; the guide offers separate email addresses per account or remaining on username/account/password login. `EMAIL_ADDRESS_ALREADY_IN_USE` and `SELECTED_MIGRATION_UNAVAILABLE` are separate review cases: the latter concerns an email-login user elsewhere in the same organization and requires changing that user's login method first. Use the status report and exact raw conditions before selecting users.
- **Start versus completion:** `Ready to migrate` permits a start; `Pending migration` means the administrator started it and the user must complete the steps. Username-login users can be started individually or in bulk; email-login users use a separate user-details route that includes first/last name and selecting SSO. The email and next-login prompt direct the user to complete migration with previous credentials. A bulk-start success popup confirms a start, not user completion or SSO access.
- **Access interruption and credential change:** the source says the user cannot access the Customer Area until they finish the migration; after completion they cannot use their previous credentials. The Users page can show the updated SSO login method. Plan for user readiness and an identity provider (IdP) that works before initiating the change; this snapshot is procedural guidance, not proof that a real user's account was changed or that an IdP authentication succeeds.
- **Recovery boundaries:** an administrator can cancel a migration only before the user completes it, including when the IdP or migration is not working; a canceled migration may be restarted by starting it again. For an **email-login user**, the guide separately says the login method can be changed from SSO back to Email at any time. That post-migration login-method change is distinct from canceling an unfinished migration; the page does not promise an equivalent completed-migration rollback for every username-login case.

### Detail locators · 2026-09-15

- Optionality, separate test/live migration and multiple-company email limit: raw lines 15–28.
- SSO setup and administrator role alternatives: `## Requirements`, raw lines 30–39.
- Management panel, reports and migration statuses/review conditions: raw lines 41–68.
- Duplicate-email correction and new-address verification: raw lines 70–80.
- Username-login individual/bulk start, old-credential completion and lockout: raw lines 82–124.
- Email-login route, required name fields and change back to Email: raw lines 126–146.
- Incomplete-only cancellation, IdP failure example, restart and individual/bulk paths: raw lines 148–173.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-customer-area-iam]] — Customer Area user identity and access route.
- [[source-adyen-docs-development-resources-security-iam]] — broader RBAC, SSO and MFA guidance.
- [[adyen-api-access]] — separate web service API credential identity and roles.

## Raw Sources

- [[raw/adyen/docs/account/single-sign-on/migrate-users-to-sso/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/single-sign-on/migrate-users-to-sso/2026-09-15|Adyen Customer Area SSO user migration — collected 2026-09-15]]
