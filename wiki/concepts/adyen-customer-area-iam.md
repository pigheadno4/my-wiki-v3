---
title: "Adyen Customer Area IAM"
type: concept
category: technology
tags: [adyen, iam, customer-area, rbac, sso, mfa]
---

## Definition

Adyen's IAM guidance recommends role-based access control, single sign-on and multifactor authentication for user access across all integration types. It says Customer Area accounts, roles and user permissions can be structured for RBAC; the Customer Area supports SAML 2.0 SSO and MFA with an authenticator app or SMS. The page recommends documenting and regularly reviewing RBAC. [[source-adyen-docs-development-resources-security-iam]]



## Customer Area login requirement

Adyen's dated Customer Area MFA account guide says users must set up MFA or SSO. It permits one authentication method per device and two registered MFA devices; SMS enrollment is live-environment only. Merchant admins can remove organization users' registered devices, while the user must register a new device at the next login. This is a stated account-guide requirement and procedure, not proof of a particular user's factor enrollment, working login or recovery from lockout. [[source-adyen-docs-account-multifactor-authentication]]
## Evidence boundary

The 2026-09-15 captured page explicitly presents incomplete, non-definitive security guidance. Support for a capability does not prove a merchant has enabled it, that SSO deprovisioning or MFA enforcement is configured, or that access is secure. These are Customer Area **user** access controls; web service API credential identity, roles, account scope and key lifecycle remain under [[adyen-api-access]].

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **Forgotten passwords.** The September 15 administration guide described an administrator-sent link valid for 24 hours. December 27 directs eligible users to self-service first. Both self-service and administrator-sent reset links expire after one hour and work once. Distinguish these from a new user’s verification link. [[source-adyen-docs-account-users]]
>
> **SSO migration.** September’s migration guide described one company per email. The December login guide still gives the one-company limit, but the December migration guide restricts it to unlinked accounts and describes shared login for legally related accounts linked in an organization. The guides leave this difference unresolved. Linking alone neither migrates users nor grants access to all company accounts. Migration is optional. If chosen, an administrator with **Merchant admin** or **Merchant user management** must initiate it after SSO setup for each selected user separately in each company account. Test and live require separate migrations. [[source-adyen-docs-account-single-sign-on-log-in-with-sso]] · [[source-adyen-docs-account-single-sign-on-migrate-users-to-sso]]

> [!warning] Contradiction
> For company-user PATCH, November 3 listed optional account associations without explaining replacement. The December 27 Management v3 TEST reference says that `accountAccess` replaces the full set of access assignments without changing roles. Supply `company`, `merchantAccounts` and `accountGroups` together. Company access covers all company merchants. Empty nested lists clear their respective assignments. Leaving no access gives 422 with no change. Do not mix this object with the legacy lists. [[source-adyen-api-explorer-management-latest-patch-companies-companyid-users-userid]]
>
> To remove company access, retrieve the current object, set `company` to false and resend the direct merchants and groups to keep. The wiki found a tension with the same reference’s 409 for an account, account group or role specified in the request to which the user already has access, or a specified username already in use. The request table lists no username property. It does not say which retained assignments trigger a conflict. The last concurrent update to the same user applies. [[source-adyen-api-explorer-management-latest-patch-companies-companyid-users-userid]]

**Creating versus updating users.** For company-user POST, November did not define the effect of omitted or empty lists. December says that without `accountAccess`, leaving both legacy lists empty or omitted grants company access. Otherwise access is limited to the listed accounts and groups. With `accountAccess` supply all three children and omit the legacy lists. If `company` is false and both nested lists are empty, the response is 422 and no user is created. The wiki found that the POST examples do not follow the rule that the username must equal the email. [[source-adyen-api-explorer-management-latest-post-companies-companyid-users]]

On company-user PATCH without `accountAccess`, omitting either top-level list preserves its assignments. Providing `associatedMerchantAccounts` replaces the direct merchant assignments without changing company assignments. An empty list clears direct merchants. Empty top-level `accountGroups` preserves groups. For SSO, both versions require configuration with Adyen before user creation. The earlier wiki gave the less precise deadline of before use. [[source-adyen-api-explorer-management-latest-patch-companies-companyid-users-userid]]

**Checking access.** November’s company-user GET associations did not identify direct grants. In the December list and individual GET responses, optional `accountAccess` requires all three children when present. Its merchant list excludes group-derived access but includes direct assignments already covered by company access. The November 3 wiki overstated the evidence as a captured read of user records. Both versions of the listing document a 200 response schema with optional `data`. Neither supplies a list response example or records an executed retrieval. [[source-adyen-api-explorer-management-latest-get-companies-companyid-users]] [[source-adyen-api-explorer-management-latest-get-companies-companyid-users-userid]]

December adds a documented 409 response to merchant-user PATCH for an account, account group or role specified in the request to which the user already has access, or a specified username already in use. This supplies no version-control or retry procedure. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-users-userid]]

**MFA recovery.** The December 27 guide limits the second-device recovery route to devices registered before November 2026. Removing another user’s device requires Merchant admin. The affected user registers the replacement at the next login. [[source-adyen-docs-account-users-troubleshoot-login-and-access]]

## Sources

- [[source-adyen-docs-account-users-troubleshoot-login-and-access]] — 2026-12-27 · Adyen’s troubleshooting guide covers user and administrator recovery for login and access issues in the live and test Customer Area.

- [[source-adyen-api-explorer-management-latest-patch-companies-companyid-users-userid]] — 2026-12-27 · The 2026-12-27 Adyen Management API TEST v3 reference covers PATCH /companies/{companyId}/users/{userId} for updating a company user’s details and replacing account access.


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-users-userid]] — 2026-12-27 · The 2026-12-27 Management API v3 TEST reference covers PATCH /merchants/{merchantId}/users/{userId} for updating a merchant user and documents 409 conflicts.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-users-userid]] — 2026-11-03-captured Management API v3 TEST merchant/user detail GET requiring a Users read-and-write API credential role; returned user roles and optional active/apps fields are readback, not proof of working login or effective access.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-users]] — 2026-11-03-captured Management API v3 TEST merchant-user creation reference requiring a Users read-and-write credential role and preconfigured SSO for SSO users; response is user-resource evidence, not working-login proof.

> [!warning] Contradiction
> The request table requires `username` to match `email`, but its examples use `johnsmith` versus `john.smith@example.com`; the response example's `/v1` self link also differs from the `/v3` server. The snapshot does not reconcile these values. [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-users]]


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-users]] — 2026-11-03-captured Management API v3 TEST merchant-associated user list, requiring a Users read-and-write credential role, with username filter and pagination; returned roles and active flags are readback, not working-login or effective-access proof.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-users-userid]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference for GET /companies/{companyId}/users/{userId} describes how an authorized API caller retrieves one company user’s details and optional direct access assignments.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-users]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference describes how an authorized caller creates a company user and specifies account access through POST /companies/{companyId}/users.
> [!warning] Contradiction
> This source requires `username` to equal `email`, but all request examples use different values; its listed `/v3` TEST server also differs from the response example's `/v1` self link. [[source-adyen-api-explorer-management-latest-post-companies-companyid-users]]


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-users]] — 2026-12-27 · Adyen Management API v3 TEST reference for GET /companies/{companyId}/users covers listing company users and reading their optional direct account assignments.


- [[source-adyen-docs-about-our-customer-area]] — 2026-12-27 · Adyen’s 2026-12-27 migration guide covers user access when moving from Balance Platform Customer Area to the unified Customer Area in TEST and LIVE.


- [[source-adyen-docs-new-customer-area-menu]] — 2026-09-15 Customer Area menu-transition and old-to-new page navigation guide; rollout/menu visibility does not establish user roles or successful operations.


- [[source-adyen-docs-account-single-sign-on]] — 2026-09-15 Customer Area SAML 2.0 SSO overview and navigation to setup, SSO-user creation, existing-user migration and login guidance; no merchant enablement or actual access outcome established.


- [[source-adyen-docs-account-single-sign-on-log-in-with-sso]] — 2026-12-27 · Adyen’s 2026-12-27 Customer Area single sign-on guide covers user email verification, IdP login and troubleshooting across test and live environments.


- [[source-adyen-docs-account-users-partner-users]] — 2023-modified, 2026-09-15-captured Customer Area partner-user guide for Partner Portal email matching, merchant-selected account/role grants, later edits and reversible revocation.


- [[source-adyen-docs-account-multifactor-authentication]] — 2026-09-15 Customer Area MFA account guide for MFA-or-SSO login requirement, app/live-only SMS enrollment, two-device limit, and scoped device removal and re-registration.


- [[source-adyen-docs-account-email-log-in]] — 2026-09-15 Customer Area email-login migration guide for Merchant admin control, separate test/live scope, email/SSO uniqueness, pending-user access and unfinished-only cancellation.


- [[source-adyen-docs-account-single-sign-on-set-up-sso]] — 2026-09-15 Adyen Customer Area SAML 2.0 SSO setup guide for company-account configuration, IdP metadata and SSO-user creation.


- [[source-adyen-docs-account-single-sign-on-migrate-users-to-sso]] — 2026-12-27 · Adyen’s 2026-12-27 guide covers migrating existing Customer Area users to SSO across linked and unlinked company accounts.


- [[source-adyen-docs-account-users]] — 2026-12-27 · Adyen’s 2026-12-27 Customer Area user-management guide covers permission grants and self-service or administrator-assisted password recovery.


- [[source-adyen-docs-development-resources-security-iam]] — Adyen RBAC, SAML 2.0 SSO and MFA guidance for Customer Area user access (2026-09-15 snapshot).
