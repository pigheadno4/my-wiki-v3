---
title: "November 2026 Create an Accounts v2 Account API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/create"
raw_files:
  - "stripe-api-v2-core-accounts-create-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-05-27-digital-attestation-accounts-v2-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-express-connected-accounts-v2-stripe-owned-pricing-negative-balance-liability-2026-11-07.md"
  - "stripe-api-v2-core-accounts-create-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## December 29, 2026 · Create an account

`POST /v2/core/accounts` creates an Account representing an entity with any combination of Customer, Merchant and Recipient configurations. Check the platform’s authority to request capabilities and whether the selected configurations allow `dashboard` and `defaults.responsibilities`.

- Connected account creation requires platform activation and, when the platform bears negative-balance liability, prior identity verification. Terms must be accepted before adding Merchant configuration. Platforms in mandated countries such as France require an Account Token.
- Distinguish a platform barred from requesting a capability for connected accounts from restricted or rejected provisioning authority and from authority that has not been requested or is pending.

> [!warning] Contradiction
> The December Create error table still requires both collectors to be `application` for Express. The earlier chapter records two `2026-06-24.preview` Express combinations with `losses_collector=stripe`. It also records a `2026-10-28.preview` Customer-only guide example supplying identity fields, which the December Create error table disallows for Customer-only Accounts. The Create captures do not resolve either discrepancy.

On 2026-11-07, `unsupported_field_for_configs` mentioned only responsibilities and the table lacked three provisioning errors (lines 270–279, 332). On 2026-12-29, it names `dashboard` and `defaults.responsibilities` and the table adds three distinct HTTP 400 errors for platform and provisioning authority (lines 270–282, 335). The example moves from `2026-10-28.endive` to `2026-12-16.endive`, changes request country values from `us` to `US` and shows Customer and Merchant `applied` as `true` instead of timestamps (both captures, lines 14–34, 85–107). These examples establish no new casing requirement or response contract.

Evidence — [[raw/stripe-api-v2-core-accounts-create-2026-12-29|Create an account, December 29]] · Create an account and Request, lines 7–71. Response, lines 75–107, 156. Parameters and Returns, lines 169–233. Error Codes, lines 239–260, 270–282, 299, 334–336.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Create a configured Account

`POST /v2/core/accounts` creates an entity Account with any combination of Customer, Merchant and Recipient configurations. The top-level table marks the token, configuration, identity, contact fields, Dashboard, defaults, display name, metadata and `include` optional. Dashboard options are `express`, `full`, and `none`, with access depending on enabled configurations. The response `include` values expose each configuration independently, plus defaults, identity, requirements and future requirements. The Endive example requests Customer and Merchant configurations and shows active capabilities on a non-live response. Those fields are fixture values. (Raw line 7 and lines 11–167, 169–233.)

- [[source-stripe-api-v2-core-accounts-object#June 2025 Accounts v2 proof of address preview]] — 2025-06-30.preview reference. Versioned Accounts v2 proof_of_address field and qualified endpoint links.

- [[source-stripe-api-v2-core-accounts-object#September 2025 preview Accounts v2 defaults profile migration]] — 2025-09-30.preview reference. Dated move of Accounts v2 business identity fields to the defaults profile.

- [[source-stripe-api-v2-core-accounts-object#October 2025 preview Accounts v2 representative attestation]] — 2025-10-29.preview reference. Dated representative attestation and exact Accounts v2 operation coverage.

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 Storer euro capability]] — 2025-11-17.preview reference. Dated Accounts v2 Storer euro capability configuration and scope.

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 future requirements]] — 2025-11-17.preview reference. Dated future requirements and include-dependent access.

- [[raw/stripe-changelog-clover-2026-01-28-accounts-contact-phone-2026-11-07]] — 2026-01-28.clover reference. Dated Accounts v2 contact_phone field and exact token and account scopes.

- [[source-stripe-sunbit#June 2026 preview Sunbit Accounts v2 capability]] — 2026-06-24.preview reference. Dated Sunbit Accounts v2 Merchant capability request.

- [[source-stripe-api-v2-core-accounts-object#July 2026 Dahlia Singapore Accounts v2 additional addresses]] — 2026-07-29.dahlia reference. Dated Singapore onboarding additional address fields.

- [[source-stripe-satispay#September 2026 Endive Satispay Accounts v2 capability]] — 2026-09-30.endive reference. Dated Satispay Accounts v2 capability input, readback and events.

- [[source-stripe-connect-charges#November 2026 supported Connect configuration migration]] — Dated charge and account-model migration through new accounts.

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 marketplace connected account creation and prefill]] — Dated Marketplace Accounts v2 creation, prefill and identity example.

### May 2026 Dahlia Accounts v2 digital attestation

The May 27, 2026 Dahlia release adds digital attestation for proof of registration and proof of ultimate beneficial ownership in Accounts v2. In the described European onboarding context, authorized signers can electronically sign attestation agreements as an alternative to uploading physical documents. On Account Create or [[source-stripe-api-v2-core-accounts-update#Update a configured Account|Update]], supply the Person ID of the signer in the relevant field:

- `identity.business_details.documents.proof_of_registration.signer.person`
- `identity.business_details.documents.proof_of_ultimate_beneficial_ownership.signer.person`

The REST table lists the `signer` branch for both document types on Account Create, Update, the returned Account object, and [[source-stripe-api-v2-core-account-tokens-create#Create an Account Token for Accounts v2|Account Token Create]]. The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`. The announcement links to signer validation requirements and leaves eligible jurisdictions, validation errors and an observed verification outcome unspecified. See [[stripe-accounts-v2#Account and Person Tokens]] and [[stripe-accounts-v2#Requirements and events]].

## Platform and token conditions

- Express Dashboard requires the application to collect both fees and losses. Application loss collection also requires application fee collection. The platform must be activated to create connected accounts. The error table requires identity verification before creating a connected account when the platform bears negative-balance liability and gives separate liability and requirements-collection acknowledgement errors. (Raw lines 239–257.)
- Accept terms before adding a Merchant configuration. The error table disallows accepting terms on behalf of an account whose requirements collector is Stripe. Platforms in mandated countries, with France as an example, require an account token. The table includes incompatible fields supplied with a token, expired tokens, token reuse with a different idempotency key, v1 token use in v2, and invalid Account Tokens. HTTP 409 `idempotency_error` covers retries with different parameters. (Raw lines 258–260, 311 and 329–341.)

- [[raw/stripe-changelog-clover-2025-12-15-account-tokens-identity-optional-2026-11-07]] — 2025-12-15.preview reference. Dated preview optional Account Token Create identity.

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Connect account creation with Managed Risk]] — Managed Risk connected-account creation, Dashboard and scoped version conditions.

### June 2026 preview Express Accounts v2 pricing and loss responsibility

The June 24, 2026 changelog documents two newly allowed combinations of existing `defaults.responsibilities` values on Accounts v2 Create with `dashboard=express`. Both set `losses_collector=stripe`. One sets `fees_collector=stripe` and the other sets `fees_collector=application`. When Stripe collects fees, it says standard pricing applies automatically without platform fee configuration or collection. When Stripe collects losses, it says it absorbs negative balances if the connected account cannot cover a refund or chargeback (changelog raw lines 9–22).

The changelog says these accounts can use `POST /v2/core/accounts/:id/close`. The direct REST upgrade specifies `Stripe-Version: 2026-06-24.preview`. (Changelog raw lines 14 and 24–33.)

> [!warning] Contradiction
> The [November Create reference](../../raw/stripe-api-v2-core-accounts-create-2026-11-07.md#L241) lists `account_controller_express_dash_without_application_losses_or_fees`, which requires both collectors to be `application` with `dashboard=express`. The June preview adds two Express pairs with `losses_collector=stripe`. The [November Close reference](../../raw/stripe-api-v2-core-accounts-close-2026-11-07.md#L70) lists `stripe_loss_liable_cannot_be_deleted` for accounts with Stripe-owned loss liability and a Dashboard. The June preview describes closing that Express profile. The two captured references and the preview note leave the reason for the differences, account eligibility and actual Create or Close outcomes unresolved.

The June preview supplies no migration or Update behavior, eligibility by country or program, or exception to other [[source-stripe-api-v2-core-accounts-close#Eligibility and errors|Close prerequisites and errors]]. See [[source-stripe-api-accounts-create#Controller, capabilities, and field update restrictions|Accounts v1 controller]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]] for their separate scopes.

- [[source-stripe-connect-interactive-platform-guide#November 2026 Connect interactive platform guide]] — Dated platform guide options, Managed Risk scope and Express preview.

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Connect account creation with Managed Risk]] — Managed Risk connected-account creation, Dashboard and scoped version conditions.

## Customer-only identity fields

> [!warning] Contradiction
> The Create table lists `identity` as optional. Its `identity_country_required` error describes the case where country is required and missing. Its `unsupported_identity_field_for_configs` error says identity fields cannot be set when the Account is configured only as a customer. The separately captured [Represent Customers with Accounts v2 guide](https://docs.stripe.com/accounts-v2/use-accounts-as-customers) shows a Customer-only Create request supplying `identity.country` and individual details with `Stripe-Version: 2026-10-28.preview`. The Create reference's `2026-10-28.endive` fixture applies both Customer and Merchant. The captures do not establish the cause of the discrepancy. (Create raw lines 11–14, 18–58, 201–202, 296 and 333. Customer guide raw lines 13–42.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 account operations]]
- [[source-stripe-api-v2-core-accounts|Accounts v2 API]]
- [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]]
- [[source-stripe-api-v2-core-account-tokens-create|Create an Accounts v2 Account Token]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]
- [[source-stripe-api-includable-response-values|API v2 response shaping]]

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Accounts v2 connected account configuration]] — Dated Connect guide to configuration, responsibilities and account requirements.

## Raw Sources

- [[raw/stripe-api-v2-core-accounts-create-2026-12-29|December 29, 2026 · Create an account]]

- [[raw/stripe-changelog-dahlia-2026-05-27-digital-attestation-accounts-v2-2026-11-07|May 2026 Accounts v2 digital attestation changelog]]
- [[raw/stripe-changelog-dahlia-2026-06-24-express-connected-accounts-v2-stripe-owned-pricing-negative-balance-liability-2026-11-07|June 2026 preview Express Accounts v2 pricing and loss responsibility changelog]]
- [[raw/stripe-api-v2-core-accounts-create-2026-11-07|November 2026 Accounts v2 Create Account reference]]
