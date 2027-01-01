---
title: "Stripe — Connect Accounts v1 API overview"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/accounts"
raw_files:
  - "stripe-connect-custom-onboarding-2026-12-29.md"
  - "stripe-api-accounts-2026-12-29.md"
  - "stripe-connect-custom-onboarding-2026-11-07.md"
  - "stripe-connect-accounts-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-08-26-2026-08-17-blocks-unsupported-integration-patterns-2026-11-07.md"
  - "stripe-api-accounts-2026-11-07.md"
tags: [stripe, connect, connected-accounts, accounts-v1, accounts-v2, onboarding]
---

## December 29, 2026 · Onboarding solutions for Custom accounts

To change a Custom account’s country or an already accepted service agreement type, the platform must create a new connected account and collect the resulting requirements. The December 29 guide places the agreement restriction at acceptance and applies only to platforms already using legacy connected account types.

- Stripe recommends hosted or embedded onboarding because both adapt to changing requirements. Hosted redirects users through an Account Link. Embedded keeps users in the platform’s application. API onboarding requires the platform to build and maintain collection and validation forms (lines 11–27, 41–52, 66–109).
- In the legacy `v1` API flow, specify `type` and `capabilities` at creation. The agreement defaults to `full` and the country defaults to the platform’s country. Update capabilities or business type on the existing account and adjust forms for new requirements. Connected accounts must accept Stripe’s terms before activation (lines 106–132).
- Collect `requirements.currently_due` incrementally or `requirements.eventually_due` upfront. Changes after Stripe confirms terms acceptance trigger reverification. Monitor `account.updated`, capability status and requirements. Check both `charges_enabled` and `payouts_enabled` for operational readiness. Risk policies can permit transactions before payouts are enabled, but payouts must eventually be enabled to pay connected accounts (lines 135–147, 192–215).
- Outstanding `currently_due` fields at `current_deadline` enter `past_due` and disable the corresponding functionality. The API can submit ordinary corrections. For Stripe risk reviews, connected accounts can respond through embedded components, hosted onboarding or remediation links, or the platform can respond through the Dashboard on their behalf (lines 262–272, 294–298, 318–322).

> [!warning] Contradiction
> The embedded demo note says production users of accounts without Stripe Dashboard access need no authentication. The integration instructions say Stripe user authentication defaults to enabled and describe `disable_stripe_user_authentication` for supported configurations such as Custom. For those configurations, the platform bears liability if connected accounts cannot repay negative balances. Stripe recommends two-factor authentication or equivalent safeguards. The demo alone cannot establish production authentication settings (lines 64, 312–316).

On November 7, 2026, the guide treated country and service agreement type as immutable without qualification and directed platforms to create a new account to change either (lines 113–116). On December 29, 2026, country remains immutable, but the agreement type becomes immutable after the connected account accepts it. The new-account instruction now specifies an accepted agreement. Both versions allow updates to capabilities and business type and require collection forms to accommodate new requirements (lines 106–109). The revised wording does not specify a pre-acceptance update procedure or establish an API rollout. The December Ruby display example checks whether requirement arrays contain entries or are empty instead of relying on Ruby truthiness, avoiding misleading status labels for empty arrays (November lines 232–260, December lines 225–253). The Update Account example changes `CONNECTEDACCOUNT_ID` to `CONNECTED_ACCOUNT_ID` while retaining the stored account ID and endpoint (November lines 187–197, December lines 180–190). The comparison table consolidates rows without changing the three options or their trade-offs (November lines 19–30, December lines 19–23).

Evidence — [[raw/stripe-connect-custom-onboarding-2026-12-29|Onboarding solutions for Custom accounts, December 29]] · December 29, 2026, lines 11–27 and 41–68 for scope and onboarding choices, 83–119 for requirements and agreement acceptance, 135–147 and 180–215 for collection and verification, 225–253 for the Ruby example, 262–322 for remediation and embedded authentication.

Related — [[stripe]] · [[stripe-connect-onboarding]]

## December 29, 2026 · Accounts

Retrieve a Stripe Account to check whether it is enabled to make live charges or receive payouts. Connect platforms can also retrieve a connected account to inspect its current requirements.

- With `controller.requirement_collection=application`, including Custom accounts, the referenced properties are always returned. With `stripe`, including Standard and Express accounts, some properties are returned only until you create an Account Link or Account Session to start Connect Onboarding.
- For new integrations, Stripe recommends Accounts v2 in place of `/v1/accounts` and `/v1/customers` to represent a user.

On November 7, 2026, line 44 listed current requirements as a general Account retrieval example. On December 29, 2026, line 44 explicitly describes a Connect platform retrieving a connected account for that purpose. Both captures retain the live charge and payout checks and the same onboarding visibility conditions (lines 44–48). The wording clarifies scope without establishing a runtime change.

Evidence — [[raw/stripe-api-accounts-2026-12-29|Accounts, December 29]] · Endpoints, lines 7–35. Events and Account retrieval guidance, lines 37–48.

Related — [[stripe]] · [[stripe-connect-accounts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 Accounts overview lists the v1 Connect Account operations and describes the Account as a Stripe account representation. Retrieving it can show current requirements and whether the account can make live charges or receive payouts. Stripe recommends Accounts v2 for new integrations representing a user in place of `/v1/accounts` and `/v1/customers`. The capture still lists the v1 endpoints (raw lines 7–44).

- [[source-stripe-connect-dashboard-viewing-all-accounts#November 2026 Connect Dashboard connected account list]] — Dated Connect Dashboard connected account list, search and status views.

### November 2026 Accounts v1 legacy Connect guide

The November 7, 2026 Connect guide classifies Standard, Express, and Custom as legacy types for existing users. An existing platform can add Accounts v2 or Accounts v1 controller-property support for new accounts while continuing to serve existing accounts during and after migration. Once an account is created, its type cannot change. Stripe recommends controller properties over legacy types. The separately scoped [[#August 2026 preview unsupported legacy Connect integration patterns]] applies to new-platform legacy restrictions (guide raw lines 11–33).

- **Standard:** A direct Stripe relationship, full Dashboard and direct-charge path. The guide says Connect extensions must use OAuth for Standard accounts. Stripe handles onboarding and verification and updates information requirements. The supported-charge row says `Direct only`; the separate fraud/dispute liability row also mentions platform liability for destination charges. Keep the charge-support and liability rows within their stated scopes (lines 29–50, 184–201).
- **Express:** Stripe handles onboarding and identity verification. The Express Dashboard shows personal details and payouts, and can expose disputes and refunds if the platform enables them. The platform typically handles disputes and refunds and can set charge and payout options (lines 35–50, 56–70).
- **Custom:** The platform owns account interactions and support. Custom accounts have no Stripe Dashboard or direct contact from Stripe. The guide recommends hosted onboarding to reduce investment in collection and updates to verification requirements. Platforms collecting identity data themselves handle the sensitive information (lines 41–52, 203–219).

The comparison lists added cost for Express and Custom. A footnote says direct charges on these legacy types bill connected accounts at standard sticker rates. Country is fixed after creation for each described type. Express and Custom availability lists are separate in the capture and some countries require cross-border payouts (lines 33, 54, 72–182, 199–201, 221–331). Consult [[source-stripe-api-v2-core-accounts]] for separate v2 routing. This guide gives no evidence of a particular migration, price or eligibility result.

- [[source-stripe-api-account-links-create#November 2026 legacy Custom hosted onboarding]] — Dated legacy Custom-hosted onboarding and return, refresh and URL scope.

- [[source-stripe-api-accounts#November 2026 legacy Custom onboarding choices]] — Dated legacy Custom hosted, embedded and API onboarding comparison.

- [[source-stripe-connect-customize-express-dashboard#November 2026 Express Dashboard customization]] — Dated Express Dashboard customization and enabled feature scope.

- [[source-stripe-connect-dashboard-change-connected-account-owner#November 2026 Connect Dashboard account owner change]] — Dated connected-account ownership transfer paths.

- [[source-stripe-connect-design-an-integration#November 2026 Connect integration design]] — Dated Connect integration design and responsibility choices.

- [[source-stripe-connect-express-accounts#November 2026 legacy Express connected accounts]] — Dated legacy Express account model and platform responsibilities.

- [[source-stripe-api-accounts-create#November 2026 legacy account types to controller properties]] — Dated controller-property migration for Accounts v1.

- [[raw/stripe-connect-oauth-changes-for-standard-platforms-2026-11-07]] — Exact dated Standard platform OAuth change reference.

- [[source-stripe-connect-oauth-reference#November 2026 Connect OAuth reference]] — Dated Connect OAuth authorization, token and deauthorization contract.

- [[source-stripe-connect-oauth-standard-accounts#November 2026 OAuth for legacy Standard Connect accounts]] — Dated legacy Standard account OAuth integration and scope.

#### November 2026 legacy Custom onboarding choices

The [November 7, 2026 onboarding choices guide](https://docs.stripe.com/connect/custom/onboarding) is for platforms already using legacy connected-account types. Stripe recommends hosted or embedded onboarding because both adapt to changing requirements. Hosted uses a single-use Account Link to redirect to Stripe and offers limited flow and branding control. Embedded stays in the platform's application and supports theming with limited flow control. API onboarding gives the platform control of the UI and requires it to maintain forms, validation and requirements collection. See [[source-stripe-api-account-links-create#Redirect handling]] for the hosted return and refresh contract (raw lines 11–36 and 48–99).

In the legacy API branch, the guide names typed `type` and `capabilities` as the minimum Create inputs. Default country follows the platform and service agreement defaults to `full`. The sample says it creates an individual, while the cURL omits explicit `business_type`. Activation requires terms acceptance. Changing country or agreement requires a new account. Updating capabilities or business type can create new requirements. Inspect `currently_due` for incremental collection and `eventually_due` for upfront collection (raw lines 101–154).

After terms acceptance, changes can trigger reverification. Capabilities can be pending, become active and later leave active. Check both `charges_enabled` and `payouts_enabled`, together with the relevant requirements and `account.updated`. The Ruby display-state example tests array-valued requirements fields without explicit emptiness checks and is not evidence of account readiness. Unresolved `currently_due` fields move to `past_due` at `current_deadline` and disable the corresponding functionality (raw lines 187–267 and 269–329). See [[source-stripe-api-accounts-object#Requirements and field visibility]] and [[source-stripe-connect-api-onboarding#Reverification, readiness and remediation]].

Use Account Update for ordinary corrections in an API flow. Stripe risk reviews require embedded components, hosted onboarding, remediation links or a platform Dashboard response. The embedded demo has a separate authentication caveat for accounts without Stripe Dashboard access. The integration text says Stripe authentication is enabled by default. Configurations that support the `disable_stripe_user_authentication` opt-out include Custom. In that branch the guide says the platform assumes liability if connected accounts cannot repay negative balances. It recommends two-factor authentication or equivalent safeguards. The demo does not establish production authentication behavior across configurations (raw lines 69–71 and 269–329).

## Accounts v1 operations and events

| Operation | Method and path |
| --- | --- |
| Create | `POST /v1/accounts` |
| Update | `POST /v1/accounts/{id}` |
| Retrieve | `GET /v1/accounts/{id}` |
| List connected accounts | `GET /v1/accounts` |
| Delete | `DELETE /v1/accounts/{id}` |
| Reject | `POST /v1/accounts/{id}/reject` |
| Unreject | `POST /v1/accounts/{id}/unreject` |

The overview says `account.updated` occurs when the account's status or a property changes (raw lines 7–40). Endpoint-specific conditions and response schemas are in the related references below.

## Field visibility during onboarding

When `controller.requirement_collection=application`, as with Custom accounts, the overview says the referenced Account properties are always returned. For `controller.requirement_collection=stripe`, which includes Standard and Express accounts, some properties are returned only until the platform creates an Account Link or Account Session to start Connect Onboarding. Use the object reference to check particular fields (raw lines 44–48).

- [[source-stripe-api-persons-object]] — Person object field reference, including selected identity fields and the separate verification status.

- [[source-stripe-api-persons-retrieve]] — Connected Account Person retrieval by Account and Person IDs.

- [[source-stripe-api-persons]] — Persons API family and its separate onboarding-related read and update limits.

- [[source-stripe-api-persons-update]] — Amend a Person relationship and review its separate onboarding field scope.

- [[source-stripe-api-accounts-object#March 2025 Basil read-only KYC fields]] — 2025-03-31.basil reference. Listed Account and Person read-only KYC fields across requirement collection modes.

### August 2026 preview unsupported legacy Connect integration patterns

The August 26, 2026 changelog describes a preview restriction for new Connect platforms. Setting up direct charges with legacy Express or legacy Custom accounts is one example of a legacy pattern that might return an API error. Stripe recommends destination charges for those account types and says this change does not affect existing platforms. Direct REST uses `Stripe-Version: 2026-08-26.preview`. See [[stripe-connect-transfers#Related routes|Connect charge and transfer routes]]. (Changelog raw lines 5–13 and 17–24.)

Platforms with a legitimate use case can request an exemption from the [Connect Dashboard platform profile](https://dashboard.stripe.com/settings/connect/platform-profile). The release gives no definition of a new platform, complete list of blocked operations, exact error code, exemption criteria or approval guarantee. (Changelog raw lines 9–13.)

- [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide]] — Dated Connect guide for legacy account models.

## Related Pages

- [[stripe]]
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — customer-configured Account integration guide
- [[source-stripe-api-account-links-create]] and [[source-stripe-api-account-sessions]] — onboarding routes
- [[source-stripe-api-account-reject]] and [[source-stripe-api-account-unreject]] — endpoint-specific rejection and reversal rules

- [[source-stripe-api-capabilities]] — Capabilities API family and capability event scope.

- [[source-stripe-api-authentication#Connected-account request context]] — Connected-account request context.

- [[source-stripe-api-v2-core-accounts]] — Separate Accounts v2 family and its configuration model.

- [[source-stripe-connect-api-onboarding#November 2026 Connect API onboarding]] — Dated guide for API-based connected account onboarding.

- [[source-stripe-connect-design-an-integration#November 2026 Connect integration design]] — Dated Connect integration design and responsibility choices.

- [[source-stripe-connect-migrate-to-stripe#November 2026 Connect migration to Stripe]] — Dated platform and connected-account migration guide.

## Related raw API references

- [[raw/stripe-api-accounts-object-2026-11-07|Accounts v1 object schema]]
- [[raw/stripe-api-accounts-create-2026-11-07|Create an account]]
- [[raw/stripe-api-accounts-update-2026-11-07|Update an account]]
- [[raw/stripe-api-accounts-retrieve-2026-11-07|Retrieve an account]]
- [[raw/stripe-api-accounts-list-2026-11-07|List connected accounts]]
- [[raw/stripe-api-accounts-delete-2026-11-07|Delete an account]]
- [[raw/stripe-api-v2-core-accounts-2026-11-07|Accounts v2 API family]]

## Raw Sources

- [[raw/stripe-connect-custom-onboarding-2026-12-29|December 29, 2026 · Onboarding solutions for Custom accounts]]

- [[raw/stripe-api-accounts-2026-12-29|December 29, 2026 · Accounts]]

- [[raw/stripe-connect-custom-onboarding-2026-11-07|Connect onboarding choices for legacy Custom accounts, captured 2026-11-07]]
- [[raw/stripe-connect-accounts-2026-11-07|Connected account types, 2026-11-07]]
- [[raw/stripe-changelog-dahlia-2026-08-26-2026-08-17-blocks-unsupported-integration-patterns-2026-11-07|August 26, 2026 preview unsupported legacy Connect integration patterns changelog]]
- [[raw/stripe-api-accounts-2026-11-07|Accounts v1 overview, captured 2026-11-07]]
