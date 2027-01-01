---
title: "Stripe — Create a Connect Account Link"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account_links/create"
raw_files:
  - "stripe-connect-standard-accounts-2026-11-07.md"
  - "stripe-connect-custom-hosted-onboarding-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-account-link-api-default-fields-v1-2026-11-07.md"
  - "stripe-api-account-links-create-2026-11-07.md"
tags: [stripe, connect, onboarding, account-links, api-v1]
---

## Summary

Stripe's November 7, 2026 reference describes `POST /v1/account_links` creating an AccountLink object with a single-use Stripe URL for Connect Onboarding. The example uses `Stripe-Version: 2026-10-28.endive` and shows an `account_link` object with `created`, `expires_at` and `url`. The timestamps are example values (raw lines 5–29).

## Required fields and update eligibility

Supply the connected Account ID in `account`, a link `type`, `refresh_url`, and `return_url`. `account_onboarding` collects outstanding requirements. `account_update` displays populated fields and lets the user edit previously supplied information (raw lines 32–46 and 57–61).

The platform must be responsible for requirements collection to create an `account_update` link, as with Custom accounts. Accounts with access to a Stripe-hosted Dashboard are excluded from `account_update`. For accounts without that access where Stripe is liable for negative balances, the reference directs platforms to use embedded components. The optional `collection_options` object controls what Stripe collects in the onboarding flow. It replaces the deprecated `collect` parameter (raw lines 40–55).

- [[source-stripe-connect-hosted-onboarding#November 2026 Stripe-hosted Connect onboarding]] — Dated Connect hosted onboarding and Account Link redirect boundaries.

### September 2024 Acacia Account Link collection fields

For `2024-09-30.acacia`, the changelog makes `collection_options.fields` optional when creating an Accounts v1 Account Link and defaults it to `currently_due`. An integration that specifies `future_requirements` can omit `fields` (Changelog raw lines 5–21 and 55–64).

The binding change tables mark the field optional in Java and Node.js. They list no binding change for Ruby, Python, PHP, Go or .NET. The separate Upgrade section provides package-version and testing guidance (Changelog raw lines 23–53 and 68–141). See [[source-stripe-api-v2-core-account-links-create|Accounts v2 Account Link Create]] for the separate v2 contract.

## Redirect handling

The flow redirects to `refresh_url` when the link has expired, has already been visited or is otherwise invalid. The refresh handler should try to create a new Account Link using the same parameters, redirect to the fresh URL, and show a useful error if generation or redirection fails. The separate `return_url` is used when the user leaves or completes the linked flow. Its receipt alone does not distinguish those outcomes (raw lines 57–65).

- [[source-stripe-api-accounts#November 2026 legacy Custom onboarding choices]] — Dated legacy Custom hosted, embedded and API onboarding comparison.

- [[source-stripe-connect-dashboard-remediation-links#November 2026 Connect Dashboard remediation links]] — Dated Connect Dashboard remediation-link lifecycle and messaging.

- [[source-stripe-connect-express-accounts#November 2026 legacy Express connected accounts]] — Dated legacy Express account model and platform responsibilities.

- [[source-stripe-connect-hosted-onboarding#November 2026 Stripe-hosted Connect onboarding]] — Dated Connect hosted onboarding and Account Link redirect boundaries.

- [[source-stripe-connect-migrate-from-api-onboarding#November 2026 migration from Connect API onboarding]] — Dated migration routes from fully owned API onboarding.

### November 2026 legacy Custom hosted onboarding

The [November 7, 2026 legacy Custom guide](https://docs.stripe.com/connect/custom/hosted-onboarding) is for platforms already using legacy connected-account types. Hosted onboarding adapts requirements to the connected account's country, business type and capabilities. Configure the platform's branding and prefill known information using Account Create or Update. The legacy v1 Account Link example sends the account, redirect URLs, type and `collection_options[fields]=eventually_due` for upfront collection. Use `currently_due` for incremental collection. In this guide `account_onboarding` collects outstanding requirements and `account_update` presents populated fields for user edits (raw lines 11–55 and 100–110). See [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide]].

Only present the single-use URL to the authenticated account holder inside the platform application. Hosted Custom onboarding does not collect `external_account` by default. Enable **Collect external account information for accounts where the platform is responsible for collecting requirements** in payout onboarding settings for that collection. Turning on that setting triggers additional Stripe authentication before entry. Requesting the `treasury` capability also triggers additional Stripe authentication. Hosted onboarding uses a standalone supported browser and excludes embedded webviews (raw lines 58–62, 98 and 112–120).

The legacy guide permits HTTP redirect URLs in testing and requires HTTPS in live mode (raw lines 64–68). The separate [Marketplace Accounts v2 hosted-onboarding task](../../raw/stripe-connect-marketplace-tasks-onboard-2026-11-07.md#L135-L139) instead requires HTTPS for its redirect URLs in both sandbox and live, and documents failure when HTTP is used. Its example is an Accounts v2 preview request (Marketplace raw lines 66–86 and 135–139). Each rule belongs to its documented flow.

A return after completion or **Save for later** passes no state. Inspect Account requirements by retrieval or the `account.updated` webhook rather than treating the return as verification or payout readiness. Expired, visited or link-previewed URLs redirect to the refresh handler, which should request a fresh link with the same parameters (raw lines 70–94).

- [[source-stripe-connect-marketplace-tasks-onboard#Hosted Account Links and collection]] — The separate Marketplace Accounts v2 preview guide requires HTTPS redirect URLs in sandbox and live mode.

### November 2026 legacy Standard Connect onboarding

The November 7, 2026 Standard guide is for platforms already using deprecated legacy account types. Standard accounts have a direct Stripe relationship, full Dashboard access and the ability to process their own charges. The guide recommends branded Stripe-hosted onboarding for new legacy Standard accounts. OAuth remains a separate route for extensions or applications that need access to an existing account. See [[source-stripe-api-accounts-create#November 2026 legacy account types to controller properties|legacy type and controller guidance]] for migration. [Standard raw lines 5–38.](../../raw/stripe-connect-standard-accounts-2026-11-07.md#L5-L38)

Create the Account with `type=standard` on `/v1/accounts`. The guide defaults the country to the platform’s and asks the connected account to confirm it. Capabilities and prefill are optional. The Person fixture prepopulates a representative with `relationship.representative=true`. Hosted onboarding asks the account holder to confirm prefilled information before accepting the agreement. [Standard raw lines 40–68.](../../raw/stripe-connect-standard-accounts-2026-11-07.md#L40-L68)

Create the single-use Account Link with the Account ID, `refresh_url`, `return_url` and `type=account_onboarding`. Make the URL available only inside the platform application to the authenticated account holder. The Standard guide tells platforms to prefill KYC before the first Account Link and says the platform loses KYC read and write access after creating it. [Standard raw lines 70–92.](../../raw/stripe-connect-standard-accounts-2026-11-07.md#L70-L92)

> [!warning] Versioned KYC read scope
> The separate [[source-stripe-api-accounts-object#March 2025 Basil read-only KYC fields|March 2025 Basil changelog]] gives platforms read-only access to enumerated fields regardless of `controller.requirement_collection`, with the REST upgrade pinned to `2025-03-31.basil`. It names `business_type`, specified company-name and structure fields, and specified individual and Person identity and relationship fields. Keep that read-only qualification alongside the Standard guide’s broad post-link wording. It provides no basis for write access or unlisted field visibility. [Standard raw line 90](../../raw/stripe-connect-standard-accounts-2026-11-07.md#L90), [Basil raw lines 9–41](../../raw/stripe-changelog-basil-2025-03-31-availability-of-additional-kyc-data-2026-11-07.md#L9-L41) and [Basil raw lines 45–52.](../../raw/stripe-changelog-basil-2025-03-31-availability-of-additional-kyc-data-2026-11-07.md#L45-L52)

The legacy Standard guide allows HTTP redirects in a sandbox and requires HTTPS live. Expiration, prior use, lost account access or rejection routes to the refresh handler, which generates a new link with the same parameters and redirects the user. The return URL carries no state and signals an orderly exit. Check `details_submitted` through `account.updated` or Account retrieval, use `charges_enabled` for readiness, and issue a new link for incomplete onboarding. Optional Tax obligation monitoring adds a tax-information step for accounts with Dashboard access. No example demonstrates completed account activation or a charge. [Standard raw lines 94–126.](../../raw/stripe-connect-standard-accounts-2026-11-07.md#L94-L126)

## Related Pages

- [[stripe]]
- [Connect Onboarding](https://docs.stripe.com/connect/custom/hosted-onboarding.md)
- [Create a Login Link](https://docs.stripe.com/api/accounts/login_link/create) is the separate API reference for access to the Express Dashboard.

- [[source-stripe-api-v2-core-account-links-create]] — Separate Core Accounts v2 Account Link creation contract.

## Related raw API references

- [[raw/stripe-api-account-links-2026-11-07|Account Links family]]
- [[raw/stripe-api-account-links-object-2026-11-07|The Account Link object]]
- [[raw/stripe-api-accounts-login-link-create-2026-11-07|Express Dashboard Login Link creation]]

- [[source-stripe-connect-integrate-express-dashboard#November 2026 Connect Express Dashboard Login Links]] — Dated Express Dashboard Login Links integration, private redirect and sign-in.

## Raw Sources

- [[raw/stripe-connect-custom-hosted-onboarding-2026-11-07|Stripe-hosted onboarding for legacy Custom accounts, captured 2026-11-07]]
- [[raw/stripe-changelog-acacia-2024-09-30-account-link-api-default-fields-v1-2026-11-07|Acacia Accounts v1 Account Link collection fields default, API 2024-09-30.acacia]]
- [[raw/stripe-api-account-links-create-2026-11-07|Create an Account Link API reference, captured 2026-11-07]]
- [[raw/stripe-connect-standard-accounts-2026-11-07|November 7, 2026 legacy Standard connected accounts and hosted onboarding]]
