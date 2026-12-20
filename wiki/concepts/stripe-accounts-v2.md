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

## Account Links

- [[source-stripe-api-v2-core-account-links-create|Create an Accounts v2 Account Link]] takes the Account ID and a typed `use_case` with matching flow options and returns a single-use hosted URL. The November reference lists a configuration-mismatch error.

- [[raw/stripe-api-v2-core-account-links-2026-11-07]] — Account Links API family and operation map.

- [[raw/stripe-api-v2-core-account-links-object-2026-11-07]] — Account Links object reference.

- [[source-stripe-api-v2-core-account-links-create#July 2025 preview Connect Account Links|July 2025 preview Connect Account Links]] — July 2025 Preview changelog for native Connect Account Links, collection settings, and the returned event rename.

- [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal|September 2026 Endive Account Link configurations removal]] — September 2026 Endive Account Link Create configuration-input removal and separately documented response fixture

## Account and Person Tokens

- [[source-stripe-api-v2-core-account-tokens-create|Create an Accounts v2 Account Token]] documents live creation with the application's publishable key and test creation with a secret or publishable key. Its example's secret-key and live-mode pairing conflicts with the documented rule.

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

