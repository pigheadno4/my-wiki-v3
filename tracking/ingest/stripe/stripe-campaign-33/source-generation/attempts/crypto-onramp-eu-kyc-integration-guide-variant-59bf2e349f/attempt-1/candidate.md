---
title: "Stripe — Crypto Onramp: KYC Tier Integration Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/kyc-integration-guide"
raw_files:
  - "stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md"
  - "stripe-crypto-onramp-kyc-integration-guide-2026-11-07.md"
  - "stripe-crypto-onramp-kyc-integration-2026.md"
tags: [stripe, crypto, onramp, kyc, embedded-components, identity-verification, private-preview]
---

## Overview

Stripe's Embedded Components onramp KYC guide describes L0/L1/L2 identity tiers, asynchronous verification, CryptoCustomer status checks, and how to respond to token or session errors. All customers must pass sufficient KYC before buying crypto; collecting a payment method, submitting information, creating a payment token, and completing a purchase are separate steps. The guide assumes the Embedded Components integration. Its November 2026 capture adds a **mobile Platform Pay collection-before-KYC path**, EU-customer qualifications, and a narrower meaning for the minimum-identity error.

> [!warning] Contradiction
> The 2026-05-11 guide said L0 information must be submitted before collecting payment methods. The 2026-11-07 guide explicitly permits **Apple Pay or Google Pay** collection before Link registration/authentication and KYC submission on **iOS, Android, and React Native**. This does not authorize the same order for every payment method. Registration or authentication and minimum identity submission still precede `createCryptoPaymentToken`; collection alone verifies no one and completes no purchase.

> [!warning] Contradiction
> A separate 2026-05-11 Embedded Components integration capture described headless access as private preview and US-only excluding New York. This November KYC guide says EU customers have additional identifier and attestation requirements, but links an EU guide not read for this update. The captures do not settle current region or merchant eligibility, nor remove the older access qualification.

## KYC tiers and API boundaries

| Tier | Customer information in guide's tier table | Verification route |
| --- | --- | --- |
| L0 | Name, phone, email, address | `attachKYCInfo` for first name, last name, address |
| L1 | L0 plus date of birth and SSN | `attachKYCInfo` adds `dateOfBirth`, `idNumber`, `idType` |
| L2 | L1 plus photo ID and selfie | Stripe-hosted `verifyIdentity` |

The tier table describes **customer information**, not one `attachKYCInfo` request body. In the new mobile Platform Pay path, wallet email and phone support **Link registration**; wallet name and address can prefill L0; submit `firstName`, `lastName`, and `address` through `attachKYCInfo` (`attachKycInfo` on Android/React Native). The guide explicitly says email and phone are **not** submitted through the KYC API (November lines 21–38).

L0 and L1 verification are asynchronous: after submission, retrieve/check status until no verification is pending before creating a CryptoOnrampSession; session creation returns HTTP 400 while verification is pending. L2 document/selfie verification is also asynchronous and its result is available from CryptoCustomer. See November lines 40–46.

## Payment-token and session errors

- **Minimum identity:** The November guide interprets `crypto_onramp_missing_minimum_identity_verification` as missing **minimum identity submission** before token/session creation, whereas the May error table said L0 verification failed. Complete Link registration/authentication and any missing contact details, then submit the name/address KYC fields. November line 131 loosely says to send all name/phone/email/address through `attachKYCInfo`, conflicting with the explicit API split at line 38; do **not** infer that phone or email belong in that KYC call. If minimum information was submitted but L0 verification failed, the guide says the customer may still use the onramp after completing L1, which supersedes L0 (November lines 48–52, 129–131; May lines 43–45, 126–129).
- **L1 required:** `crypto_onramp_missing_identity_verification` may mean an attempted L1 did not pass or a verified L0 transaction requires L1. Inspect `kyc_tiers`; from current L0 the guide gives a partial submission of only `dob`, `id_number`, `id_type`; from current L1, collect full L1 information. See November lines 132–136.
- **L2 required:** `crypto_onramp_missing_document_verification` can reflect an L2 failure, a transaction requiring L2 from verified L0/L1, **or a risk-rule identity challenge even below the current tier's amount limit**. Inspect `kyc_tiers`; use `verifyIdentity` for L1/L2, and the guide's partial L1 step before `verifyIdentity` for L0. See November lines 137–144.

## Status interpretation

Retrieve CryptoCustomer by `customerId` and inspect `kyc_tiers`. The guide defines **current tier** as the highest tier with status other than `not_available` or `not_started`; `pending` and `rejected` count as attempted, **not verified**. Verify a tier only when its own `verification_status` is `verified`. Other values are `not_available`, `not_started`, `pending`, and `rejected`. The guide also lists the deprecated `verifications` fallback and a `provided_fields` table; consult November lines 54–115 for the exact response schema and example.

## November 2026 React Native EU onramp KYC and wallet ownership

The November 7 React Native [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] guide assumes Link authentication. Check `kyc_region`, `kyc_tiers`, and `provided_fields` on CryptoCustomer. A null region prompts residence selection in the KYC form, and the US region uses its own flow. EU L0 and L1 are `not_available`. EU KYC is complete when L2 is `verified` and `provided_fields` includes both `identifiers` and `attestation`. The identifiers marker can mean no identifier was required. The guide routes missing information, pending verification, and rejected L2 to the appropriate next step. The server view examples use `Stripe-OAuth-Token` and `2026-05-27.preview;crypto_onramp_beta=v2`. [Status and resume logic](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L37-L132) · [Server wallet view](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L369-L384)

### React Native verification sequence

Use `attachKycInfo` with name, birth date, address, `nationalities`, `birthCity`, and `birthCountry`. The guide requires the state field for Irish addresses among EU addresses. Call `retrieveMissingIdentifiers` to identify MiCA requirements for nationalities or residence in EE, ES, IS, IT, MT, or PL. Use the returned alternatives for Malta or Poland. `carfTinRequired` is unused in the example. Validate format and read the returned missing or invalid results after `submitIdentifiers`. Await `completed: true` before calling `presentUserAttestation` for the Stripe Terms of Service. This is the dated EU KYC attestation flow. [Basic KYC](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L134-L174) · [Identifier lookup and submission](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L176-L279) · [Attestation](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L281-L304) · [Identifier types](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L523-L542)

After confirmed attestation, `verifyIdentity` opens the document and selfie UI. Its standalone example comments that the user is fully verified after the call, while the guide's operational gate uses the server readback of verified L2 plus identifiers and attestation. Inspect `verification_errors` on rejected L2. Retry the document failure unless maximum attempts are exhausted, which calls for Stripe support. [Completion conditions](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L47-L82) · [Identity and rejection](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L306-L349)

### Separate purchase-time wallet ownership

For EU purchases at or above EUR 1,000, the guide requires proof of ownership for the specific registered destination address and network. Check persisted `verified_ownership`, which the guide says defaults to false until verified. The [[source-stripe-crypto-onramp-embedded-components#Crypto Consumer Wallet API object|Consumer Wallet object reference]] supplies the separate field description. If needed, use `getWalletOwnershipChallenge` with the address and network. The challenge is short-lived, single-use, and bound to the authenticated user and wallet. Launch support is for EVM-compatible networks and Solana. [Threshold and existing status](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L351-L371) · [Challenge](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L401-L420)

Sign the exact opaque message. EVM uses `personal_sign` and `0x`-prefixed hex signature bytes. For Solana, sign unprefixed UTF-8 bytes and base58-encode the raw 64-byte Ed25519 signature. Submit the challenge ID and signature with `submitWalletOwnershipSignature`. Expiry calls for a fresh challenge and signature; an invalid signature calls for restarting the flow. Canceling signing stops before submission. On verified ownership, retry a checkout blocked by `wallet_ownership_verification_required`. The capture demonstrates no completed live transaction. [Signing and recovery](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L422-L468) · [Checkout retry condition](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md#L359-L367) · [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 React Native Embedded Components onramp error handling|React Native error handling]]

## Related

- [[stripe-crypto-onramp]] — onramp modes, historical access scope, and related sources.
- [[stripe]] — Stripe provider.
- [[source-stripe-crypto-onramp-embedded-components-integration]] — separate Embedded Components integration guide with May 2026 regional/access qualifications.

## Raw Sources

- [[raw/stripe-crypto-onramp-kyc-integration-guide-2026-11-07|Embedded Components KYC guide, 2026-11-07]] — new Platform Pay sequencing, identity/error semantics, EU note and risk challenge.
- [[raw/stripe-crypto-onramp-kyc-integration-2026|Embedded Components KYC guide, 2026-05-11]] — earlier KYC sequence and tier/error table.
- [[raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07|November 2026 React Native EU onramp KYC and wallet ownership]]
