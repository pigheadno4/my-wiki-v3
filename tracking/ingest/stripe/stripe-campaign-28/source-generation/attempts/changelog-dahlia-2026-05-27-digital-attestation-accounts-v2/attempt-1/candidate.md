---
title: "November 2026 Create an Accounts v2 Account API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/create"
raw_files:
  - "stripe-changelog-dahlia-2026-05-27-digital-attestation-accounts-v2-2026-11-07.md"
  - "stripe-api-v2-core-accounts-create-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## Create a configured Account

`POST /v2/core/accounts` creates an entity Account with any combination of Customer, Merchant and Recipient configurations. The top-level table marks the token, configuration, identity, contact fields, Dashboard, defaults, display name, metadata and `include` optional. Dashboard options are `express`, `full`, and `none`, with access depending on enabled configurations. The response `include` values expose each configuration independently, plus defaults, identity, requirements and future requirements. The Endive example requests Customer and Merchant configurations and shows active capabilities on a non-live response. Those fields are fixture values. (Raw line 7 and lines 11–167, 169–233.)

- [[source-stripe-api-v2-core-accounts-object#June 2025 Accounts v2 proof of address preview]] — 2025-06-30.preview reference. Versioned Accounts v2 proof_of_address field and qualified endpoint links.

- [[source-stripe-api-v2-core-accounts-object#September 2025 preview Accounts v2 defaults profile migration]] — 2025-09-30.preview reference. Dated move of Accounts v2 business identity fields to the defaults profile.

- [[source-stripe-api-v2-core-accounts-object#October 2025 preview Accounts v2 representative attestation]] — 2025-10-29.preview reference. Dated representative attestation and exact Accounts v2 operation coverage.

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 Storer euro capability]] — 2025-11-17.preview reference. Dated Accounts v2 Storer euro capability configuration and scope.

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 future requirements]] — 2025-11-17.preview reference. Dated future requirements and include-dependent access.

- [[raw/stripe-changelog-clover-2026-01-28-accounts-contact-phone-2026-11-07]] — 2026-01-28.clover reference. Dated Accounts v2 contact_phone field and exact token and account scopes.

### May 2026 Dahlia Accounts v2 digital attestation

The May 27, 2026 Dahlia release adds digital attestation for proof of registration and proof of ultimate beneficial ownership in Accounts v2. In the described European onboarding context, authorized signers can electronically sign attestation agreements as an alternative to uploading physical documents. On Account Create or [[source-stripe-api-v2-core-accounts-update#Update a configured Account|Update]], supply the Person ID of the signer in the relevant field:

- `identity.business_details.documents.proof_of_registration.signer.person`
- `identity.business_details.documents.proof_of_ultimate_beneficial_ownership.signer.person`

The REST table lists the `signer` branch for both document types on Account Create, Update, the returned Account object, and [[source-stripe-api-v2-core-account-tokens-create#Create an Account Token for Accounts v2|Account Token Create]]. The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`. The announcement links to signer validation requirements and leaves eligible jurisdictions, validation errors and an observed verification outcome unspecified. See [[stripe-accounts-v2#Account and Person Tokens]] and [[stripe-accounts-v2#Requirements and events]].

## Platform and token conditions

- Express Dashboard requires the application to collect both fees and losses. Application loss collection also requires application fee collection. The platform must be activated to create connected accounts. The error table requires identity verification before creating a connected account when the platform bears negative-balance liability and gives separate liability and requirements-collection acknowledgement errors. (Raw lines 239–257.)
- Accept terms before adding a Merchant configuration. The error table disallows accepting terms on behalf of an account whose requirements collector is Stripe. Platforms in mandated countries, with France as an example, require an account token. The table includes incompatible fields supplied with a token, expired tokens, token reuse with a different idempotency key, v1 token use in v2, and invalid Account Tokens. HTTP 409 `idempotency_error` covers retries with different parameters. (Raw lines 258–260, 311 and 329–341.)

- [[raw/stripe-changelog-clover-2025-12-15-account-tokens-identity-optional-2026-11-07]] — 2025-12-15.preview reference. Dated preview optional Account Token Create identity.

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

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-05-27-digital-attestation-accounts-v2-2026-11-07|May 2026 Accounts v2 digital attestation changelog]]
- [[raw/stripe-api-v2-core-accounts-create-2026-11-07|November 2026 Accounts v2 Create Account reference]]
