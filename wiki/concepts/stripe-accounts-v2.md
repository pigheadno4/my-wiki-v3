---
title: "Stripe Accounts v2"
type: concept
category: technology
tags: [stripe, accounts-v2, connect, api-v2]
---

## Overview

Accounts v2 represents a company, individual or other entity with shared identifying information and one or more product configurations. The [[source-stripe-api-v2-core-accounts|November Accounts v2 reference]] describes broad Connect platform availability, preview access for other users, and Global Payouts preview support.

## Accounts and configurations

- [[source-stripe-api-v2-core-accounts-close|Close an Accounts v2 Account]] removes access to the Account and associated resources and retains limited historical retrieval. The reference says successful closure requires passing all applied configurations and documents balance and pending-resource blockers.
- [[source-stripe-api-v2-core-accounts-create|Create an Accounts v2 Account]] documents combinations of Customer, Merchant and Recipient configurations, platform activation and responsibility rules, and an unresolved Customer-only identity discrepancy.
- [[source-stripe-api-v2-core-accounts-list|List Accounts v2 Accounts]] documents all-configurations matching and the default exclusion of closed Accounts.
- The [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]] documents applied roles, configuration-dependent Dashboard access, nullable closure and separate active and future requirements.
- [[source-stripe-api-v2-core-accounts-retrieve|Retrieve an Accounts v2 Account]] documents operation-specific `include` selectors and errors for v1 Account and Customer IDs.
- [[source-stripe-api-v2-core-accounts-update|Update an Accounts v2 Account]] documents configuration dependencies, default-currency immutability after activation, and identity fields that depend on account state and configurations.

- [[source-stripe-api-v2-core-accounts-object#June 2025 Accounts v2 proof of address preview|June 2025 Accounts v2 proof of address preview]] — See the June 2025 Accounts v2 proof of address preview for the business-identity document field and the distinction between REST response links and SDK request bindings.

- [[source-stripe-api-v2-core-accounts-update#August 2025 preview Accounts v2 configuration deactivation|August 2025 preview Accounts v2 configuration deactivation]] — The August 27, 2025 preview adds configuration deactivation and reapplication and `applied` on each of the four named configuration branches.
- [[source-stripe-api-v2-core-accounts-object#September 2025 preview Accounts v2 defaults profile migration|September 2025 preview Accounts v2 defaults profile migration]] — The September 30, 2025 Accounts v2 preview moves three platform-specific fields from business identity to `defaults.profile` and distinguishes the prose version from the REST upgrade pin.

- [[source-stripe-payouts#July 2025 preview Balance Settings payout schedule]] — 2025-07-30.preview reference. Preview Balance Settings payout schedule customization, separate from June Accounts v1.

- [[source-stripe-api-v2-core-accounts-object#October 2025 preview Accounts v2 representative attestation|October 2025 preview Accounts v2 representative attestation]] — October 2025 preview Accounts v2 representative attestation, with distinct requirement spelling and example version.
- [[source-stripe-api-v2-core-accounts-update#November 2025 preview Accounts v2 Konbini and Japanese descriptors|November 2025 preview Accounts v2 Konbini and Japanese descriptors]] — The preview documents Konbini capability requests for connected accounts in Japan, Merchant support information and the separate kana and kanji descriptor field.
- [[source-stripe-api-v2-core-accounts-update#November 2025 preview stablecoin Financial Account terms|November 2025 preview stablecoin Financial Account terms]] — The dated preview locates the stablecoin storage terms attestation on Accounts v2 Update and distinguishes it from the account-creation prerequisite.
- [[source-stripe-api-v2-core-accounts#December 2025 Clover Accounts v2 Connect rollout|December 2025 Clover Accounts v2 Connect rollout]] — The dated Connect rollout distinguishes availability for new users from Dashboard registration for interested existing platforms.
- [[source-stripe-api-v2-core-accounts-object#December 2025 preview Accounts v2 capability requested field removal|December 2025 preview Accounts v2 capability requested field removal]] — The dated preview changes capability readback from the returned `requested` flag to status or a non-null capability check.
- [[source-stripe-api-v2-core-accounts-retrieve#December 2025 preview Accounts v2 included responsibilities|December 2025 preview Accounts v2 included responsibilities]] — The dated preview documents conditional `defaults.responsibilities` presence and null fees and losses collectors.

- [[raw/stripe-changelog-dahlia-2026-04-22-accounts-v2-expanded-availability-2026-11-07]] — 2026-04-22.preview reference. Dated Accounts v2 public preview expansion and dated eligibility scope.

- [[source-stripe-sunbit#June 2026 preview Sunbit Accounts v2 capability|June 2026 preview Sunbit Accounts v2 capability]] — June preview adds the ability to request the Sunbit payment capability in Accounts v2 and links to the Merchant configuration.
- [[source-stripe-api-v2-core-accounts-update#August 2026 preview Accounts v2 default payout methods|August 2026 preview Accounts v2 default payout methods]] — Dated preview Update and object map for per-currency default payout methods, recipient migration and per-key clearing.

- [[source-stripe-api-v2-core-accounts#November 2026 Connect Accounts v2 guide|November 2026 Connect Accounts v2 guide]] — See the dated Connect guide for configurable identity, the preview Create example, v1 endpoint compatibility and migration of accounts created in v1 and the listed remaining v1 cases.
- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Accounts v2 connected account configuration|November 2026 Accounts v2 connected account configuration]] — See the dated Connect configuration guide for responsibility settings, charge-type fees, Dashboard access, derived KYC assignment and v1 mappings.
- [[source-stripe-connect-accounts-v2-migrate-integration#November 2026 Connect integration migration to Accounts v2|November 2026 Connect integration migration to Accounts v2]] — See the dated migration guide for staged adoption, v1 Account readiness, configured customer interoperability and the captured Stripe balance payment flow.
- [[source-stripe-api-v2-core-accounts#November 2026 Accounts v2 SaaS payments and Billing|November 2026 Accounts v2 SaaS payments and Billing]] — See the dated SaaS comparison for the Merchant and Customer relationship, preserved application-fee ability, shared identity and v1-to-v2 field mappings.
- [[source-stripe-connect-additional-verifications#November 2026 Connect additional verification|November 2026 Connect additional verification]] — See the separate dated Connect supplemental-verification guide for conditional payment/payout gates, false-positive handling and invite-only access.

- [[raw/stripe-connect-2026-11-07]] — Dated Connect overview and integration entry points.

- [[source-stripe-connect-integrate-billing-connect#November 2026 Billing with Connect|Billing with Connect]] — Preview SaaS subscriptions using a v2 Customer and Merchant Account, supported charge types and Stripe Balance collection.

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 marketplace connected account creation and prefill]] — Dated Marketplace Accounts v2 creation, prefill and identity example.

- [[raw/stripe-connect-marketplace-tasks-dashboard-2026-11-07]] — Exact November Marketplace seller Dashboard entry points.

- [[source-stripe-connect-integrate-billing-connect#November 2026 hosted Connect SaaS quickstart]] — Hosted SaaS quickstart account setup, Checkout and workflow boundaries.

- [[raw/stripe-connect-saas-tasks-create-2026-11-07]] — Connect SaaS v2 account creation task and dated preview fixture.

- [[source-stripe-issuing-consumer-prepaid-debit-cards]] — November 2026 consumer prepaid Accounts v2 onboarding, configuration terminology, terms attestations, and close prerequisites.

### Express direct charges: conflicting agent guidance

> [!warning] Contradiction
> In [Stripe AI at `335fe82`](../sources/stripe/github/source-github-ai.md), the Connect specialist calls Express with Stripe-managed losses generally available for self-serve SaaS direct charges. The general guide still requires a full Dashboard and calls the Express combination an API rejection. The [Accounts v2 release note for `2026-11-18.endive`](https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v2-stripe-owned-pricing-negative-balance-liability) supports the specialist's two pricing options: `losses_collector: "stripe"` with `fees_collector` set to `stripe` or `application`. Neither option extends to destination charges or separate charges and transfers. Check the platform's actual eligibility before recommending this setup.
>
> The December 29 [Create reference](https://docs.stripe.com/api/v2/core/accounts/create) still lists an Express error requiring both collectors to be `application`. The version-specific release note and the general error table do not establish how a given account will be validated.

## Account Links

- [[source-stripe-api-v2-core-account-links-create|Create an Accounts v2 Account Link]] takes the Account ID and a typed `use_case` with matching flow options and returns a single-use hosted URL. The November reference lists a configuration-mismatch error.

- [[raw/stripe-api-v2-core-account-links-2026-11-07]] — Account Links API family and operation map.

- [[raw/stripe-api-v2-core-account-links-object-2026-11-07]] — Account Links object reference.

- [[source-stripe-api-v2-core-account-links-create#July 2025 preview Connect Account Links|July 2025 preview Connect Account Links]] — July 2025 Preview changelog for native Connect Account Links, collection settings, and the returned event rename.

- [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal|September 2026 Endive Account Link configurations removal]] — September 2026 Endive Account Link Create configuration-input removal and separately documented response fixture

## Account and Person Tokens

- [[source-stripe-api-v2-core-account-tokens-create#December 29, 2026 · Create an account token|Create an Accounts v2 Account Token]] requires a live publishable key in live mode. In a sandbox, a secret or publishable key is allowed. The example still pairs a secret-key placeholder with a live response, in conflict with the stated live rule.

- The [[source-stripe-api-v2-core-account-tokens-object|Accounts v2 Account Token Object]] describes the single-use flag and token-specific `expires_at` field.

The account-scoped v2 Person Token endpoint creates a single-use token for creating or updating an associated Person. The November prose gives live publishable-key and test secret-key rules. See the conflicting illustrated key and mode at [[source-stripe-api-v2-core-person-tokens-create#Create a single-use Person Token]].

A v2 Person Token can be consumed once. Its `used` flag tracks consumption and `expires_at` gives the expiration time. See [[source-stripe-api-v2-core-person-tokens-object#Person Token attributes]].

- [[raw/stripe-api-v2-core-account-tokens-2026-11-07]] — Account Tokens API family and operation map.

- [[raw/stripe-api-v2-core-account-tokens-retrieve-2026-11-07]] — Account Tokens Retrieve reference.

- [[raw/stripe-api-v2-core-person-tokens-2026-11-07]] — Person Tokens API family and operation map.

- [[raw/stripe-api-v2-core-person-tokens-retrieve-2026-11-07]] — Person Tokens Retrieve reference.

- [[raw/stripe-changelog-clover-2025-12-15-account-tokens-identity-optional-2026-11-07]] — 2025-12-15.preview reference. Dated preview optional Account Token Create identity.

- [[source-stripe-api-v2-core-accounts-create#May 2026 Dahlia Accounts v2 digital attestation|May 2026 Dahlia Accounts v2 digital attestation]] — May Dahlia adds signer fields for two proof types on Accounts v2 Account Token Create and the separate Account API surfaces.

## Account Persons

Accounts v2 Person Create sets identity and relationship details under an Account. Platforms in mandated countries such as France require a Person Token; the endpoint documents wrong-account and changed-idempotency-key reuse checks. See [[source-stripe-api-v2-core-persons-create#Country and eligibility checks]].

The v2 Person Delete path is account-scoped. Its response table specifies the object ID and a nullable object type; `deleted=true` appears in the example. See [[source-stripe-api-v2-core-persons-delete#Delete an Account-associated Person]].

Accounts v2 Person List is account-scoped. It uses optional `limit` and a `page` token, with nullable directional page URLs in the response schema. See [[source-stripe-api-v2-core-persons-list#Account-scoped list and pagination]].

The `v2.core.account_person` object carries its owning Account ID and nullable identity and business relationship fields. The example's identification number entry displays a type. See [[source-stripe-api-v2-core-persons-object#Account association and fields]].

The account-scoped Person Update may reject identity fields made immutable by account state. The documented token-reuse error applies when the idempotency key changes. See [[source-stripe-api-v2-core-persons-update#Role, ownership and token constraints]].

- [[raw/stripe-api-v2-core-persons-2026-11-07]] — Persons API family and operation map.

- [[raw/stripe-api-v2-core-persons-event-types-2026-11-07]] — Persons event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-core-persons-retrieve-2026-11-07]] — Persons Retrieve reference.

## Requirements and events

- The [[source-stripe-api-v2-core-accounts-event-types|Accounts v2 thin event catalog]] gives exact configuration, capability, identity, requirements and lifecycle triggers.

- [[source-stripe-api-v2-core-accounts-object#April 2025 preview Accounts v2 payouts capability|April 2025 preview Accounts v2 payouts capability]] — See the April 2025 preview Accounts v2 payouts capability for automatic requests on balance creation and the migration from `restricts_payouts` to a capability restriction.

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 Storer euro capability|November 2025 preview Accounts v2 Storer euro capability]] — November 2025 preview Storer EUR holding capability and its separate restriction enum.
- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 future requirements|November 2025 preview Accounts v2 future requirements]] — The preview separates current and future requirements, moves entries with the old reason code, and scopes the capability condition to empty entries.
- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 requirements collection|November 2025 preview Accounts v2 requirements collection]] — The preview moves the requirements collector field and replaces the generic verification reference type with more specific values.

- [[source-stripe-api-v2-core-accounts-create#May 2026 Dahlia Accounts v2 digital attestation|May 2026 Dahlia Accounts v2 digital attestation]] — Dated proof of registration and beneficial ownership attestations, authorized signers and operation scope.

- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Accounts v2 connected account configuration|November 2026 Accounts v2 connected account configuration]] — See the Connect configuration guide for the loss-collector and Dashboard condition that assigns KYC collection to the platform.

- [[source-stripe-connect-dashboard#Status badges]] — November 2026 guide to the Connect Dashboard badges and the separate v1 and v2 eventually-due field paths.
- [[source-stripe-connect-marketplace-tasks-payout#Payout webhooks and failure|Marketplace payout events]] — v1 event namespace and external destination update after failure in an Accounts v2 integration.

- [[source-stripe-connect-integrate-billing-connect#November 2026 Billing with Connect]] — Dated connected-account and platform billing flows.

- [[source-stripe-connect-marketplace-tasks-payout#November 2026 Marketplace payouts]] — Dated Marketplace seller payout setup, timing and readiness.

- [[source-stripe-connect-risk-management-best-practices#Rejection notifications and sanctions review]] — Connect rejection notices, appeal states and the documented Accounts v2 event exception.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-non-controlled-accounts-in-accounts-v2#December 29, 2026 · Adds support for non-controlled connected accounts in the Accounts v2 API|Adds support for non-controlled connected accounts in the Accounts v2 API]] — Stripe `2026-12-16.endive` release note for platforms listing, retrieving and making limited updates to non-controlled connected accounts in Accounts v2.
- [[source-stripe-changelog-endive-2026-12-16-v2-reject-unreject-apis#December 29, 2026 · Adds reject and unreject methods to Accounts v2|Adds reject and unreject methods to Accounts v2]] — Stripe `2026-12-16.endive` release note on Accounts v2 `Reject` and `Unreject` for platforms responsible for connected-account losses, including payout preservation and reversal limits.

- [[source-stripe-changelog-endive-2026-10-28-alternative-requirements-accounts-v2-api#December 29, 2026 · Adds alternative requirements to the Accounts v2 API|Adds alternative requirements to the Accounts v2 API]] — Stripe `2026-10-28.endive` release note on identifying and completing alternative onboarding requirements for each Accounts v2 Account.
- [[source-stripe-changelog-endive-2026-11-18-additional-material-parameter-for-konbini-payments-accounts-v2-api#December 29, 2026 · Adds additional material parameter for Konbini payments to the Accounts v2 API|Adds additional material parameter for Konbini payments to the Accounts v2 API]] — Stripe `2026-11-18.endive` changelog for submitting Konbini partner rejection information through Accounts v2 Create and Update.
- [[source-stripe-changelog-endive-2026-11-18-adds-pix-payments-capability-to-the-accounts-api#December 29, 2026 · Adds Pix payments to the Accounts v2 API|Adds Pix payments to the Accounts v2 API]] — Stripe `2026-11-18.endive` release note for platforms requesting and tracking Pix activation on eligible connected accounts through Accounts v2 Create and Update.
- [[source-stripe-changelog-endive-2026-11-18-billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api#December 29, 2026 · Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API|Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API]] — Stripe `2026-11-18.endive` release note on Accounts v2 Merchant capability requests for Billie, MB WAY and NZ BECS Direct Debit, the `card_payments` prerequisite and validator updates.
- [[source-stripe-changelog-endive-2026-11-18-dashboard-access-use-case-account-links-v2#December 29, 2026 · Adds dashboard access to the Account Links v2 API|Adds dashboard access to the Account Links v2 API]] — November 18, 2026 Endive changelog for platforms creating Account Links v2 Dashboard links for Standard and Express connected accounts.
- [[source-stripe-changelog-endive-2026-11-18-express-accounts-v2-stripe-owned-pricing-negative-balance-liability#December 29, 2026 · Create Express accounts with Stripe pricing and negative balance liability in Accounts v2|Create Express accounts with Stripe pricing and negative balance liability in Accounts v2]] — Accounts v2 `2026-11-18.endive` release note for platforms creating Express connected accounts with direct-charge pricing choices and Stripe liability for unrecoverable connected-account losses.
- [[source-stripe-changelog-endive-2026-11-18-paypay-payment-method-support-accounts-v2-api#December 29, 2026 · Adds PayPay payment method support to the Accounts v2 API|Adds PayPay payment method support to the Accounts v2 API]] — Stripe `2026-11-18.endive` release note for PayPay settings and capability requests on Accounts v2 Create and Update for direct merchants in Japan accepting one-time online JPY payments.

- [[source-stripe-api-v2-core-persons-retrieve#December 29, 2026 · Retrieve a person|Retrieve a person]] — Stripe Accounts v2 Retrieve a person REST reference for fetching one Person and diagnosing connected-account KYC read errors.
- [[source-stripe-api-v2-core-accounts#December 29, 2026 · Connect and the Accounts v2 API|Connect and the Accounts v2 API]] — December 2026 Connect Accounts v2 guide for platforms creating Recipient accounts, reusing eligible payment credentials, closing connected accounts and choosing cross-border payout routes.
- [[source-stripe-api-v2-core-accounts#December 29, 2026 · Compare SaaS platform configurations for Accounts v1 and Accounts v2|Compare SaaS platform configurations for Accounts v1 and Accounts v2]] — December 2026 Connect SaaS guide comparing Accounts v1 and v2 for shopper payments, platform subscription billing and cross-border payout routing.

- [[source-stripe-api-v2-core-account-links-create#December 29, 2026 · Create an account link|Create an account link]] — Accounts v2 REST reference for choosing a hosted flow and identifying the HTTP 400 error when an account lacks Dashboard access during Account Link creation.
- [[source-stripe-api-v2-core-accounts#December 29, 2026 · Accounts|Accounts]] — Stripe Accounts v2 REST reference for locating the separate Reject, Unreject and Close operations on an Account.
- [[source-stripe-accounts-v2-use-accounts-as-customers#December 29, 2026 · Represent customers using Account objects|Represent customers using Account objects]] — Stripe Accounts v2 customer guide for using `customer_account` and choosing the Customers v1 cash balance operation and restricted-key permission.
- [[source-stripe-connect-accounts-v2-connected-account-configuration#December 29, 2026 · Configure the behavior of connected accounts|Configure the behavior of connected accounts]] — Accounts v2 Connect guide for when platforms must supply responsibilities and Dashboard access when they add Merchant or request Recipient `stripe_transfers` for a Customer-only account created to bill for their platform’s subscription.
- [[source-stripe-connect-integrate-billing-connect#December 29, 2026 · Charge SaaS fees to your connected accounts|Charge SaaS fees to your connected accounts]] — December 2026 Connect SaaS guide for billing connected Accounts v2 accounts, selecting the settlement merchant for indirect charges and handling Stripe balance invoice failures.

- [[source-stripe-api-v2-core-accounts-event-types#December 29, 2026 · Account event types|Account event types]] — Accounts v2 thin event reference for distinguishing platform or app connection changes from Account creation and closure and choosing what to fetch during processing.
- [[source-stripe-api-v2-core-accounts-object#December 29, 2026 · The Account object|The Account object]] — Accounts v2 Account object reference for interpreting nullable `rejection` when checking whether the platform rejected an Account.
- [[source-stripe-api-v2-core-accounts-update#December 29, 2026 · Update an account|Update an account]] — Accounts v2 Update REST reference for distinguishing unsupported Account updates from configuration, field and platform provisioning restrictions.
- [[source-stripe-connect-accounts-v2-migrate-integration#December 29, 2026 · Use the Accounts v2 API in your existing integration|Use the Accounts v2 API in your existing integration]] — Connect migration guide for staged Accounts v2 adoption, separate snapshot and thin webhook verification, and when platforms must close an Account through v2.

- [[source-stripe-api-v2-core-accounts-create#December 29, 2026 · Create an account|Create an account]] — December 2026 Accounts v2 Create API reference for configuration restrictions and platform provisioning authority errors.
- [[source-stripe-api-v2-core-person-tokens-create#December 29, 2026 · Create a person token|Create a person token]] — Accounts v2 REST reference for creating a single-use Person Token and choosing a key in live mode or a sandbox.
- [[source-stripe-api-v2-core-accounts-retrieve#December 29, 2026 · Retrieve an account|Retrieve an account]] — Stripe Accounts v2 Retrieve an account REST reference covering response field selection and connected-account KYC read errors.
- [[source-stripe-api-v2-core-accounts-list#December 29, 2026 · List accounts|List accounts]] — Accounts v2 List accounts reference covering configuration and closure filters and the KYC Read restricted key exclusion
- [[source-stripe-api-v2-core-account-tokens-create#December 29, 2026 · Create an account token|Create an account token]] — Stripe Accounts v2 Account Token creation reference covering live and sandbox keys and the conflicting live-mode example.
- [[source-stripe-api-v2-core-persons-list#December 29, 2026 · List persons|List persons]] — Stripe Accounts v2 List persons REST reference for account-scoped pagination and KYC read access errors.

- [[source-stripe-connect-risk-management-best-practices#December 29, 2026 · Best practices for risk management|Best practices for risk management]] — Connect risk management guide covering Accounts v1 and v2 payout schedules, negative-balance debits, rejection notices and permanent account removal.
