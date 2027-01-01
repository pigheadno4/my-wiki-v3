---
title: "Stripe — Crypto Onramp: KYC Tier Integration Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/kyc-integration-guide"
raw_files:
  - "stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md"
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

## November 2026 Web EU onramp KYC and wallet ownership

The November 7 Web guide assumes an existing [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] integration with Link authentication. Retrieve CryptoCustomer on the server. A null `kyc_region` calls for a residence form; the US region uses the general flow. On the EU path L0 and L1 are `not_available`, and the three verification gates are an L2 `verified` result plus the `identifiers` and `attestation` entries in `provided_fields`. The identifiers marker can mean no identifier was required. Pending L2 can mean document verification has yet to be submitted or is still processing. The server example sends the OAuth header with `2026-05-27.preview;crypto_onramp_beta=v2`. [Prerequisites, status and example](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L12-L94)

### Web identity and attestation

- Submit basic name, birth date and address with `nationalities`, `birth_city`, and `birth_country` using `submitKycInfo`. The guide requires the state field for Irish addresses. Use `getMissingIdentifiers` for MiCA identifier requirements based on nationality or residence in EE, ES, IS, IT, MT or PL. The returned alternatives cover Malta and Poland. [Fields and identifiers](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L134-L241) · [Country/type reference](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L524-L543)
- Use `updateKycInfo` after client-side validation. Inspect the returned missing or invalid identifiers, and wait for `completed: true` before calling `promptUserAttestation('eu_carf', ...)`. Incomplete identifiers cause the SDK to throw `MissingEuIdentifiers`. Mount the returned `HTMLElement`; the Stripe-hosted declaration's callback distinguishes `confirmed` from `abandoned`. [Result fields](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L255-L285) · [Attestation](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L297-L318)
- After accepted terms, `verifyDocuments` presents the photo ID and selfie flow. The standalone example comments that the user is fully verified after the call. Determine readiness from the separate server-side L2 and marker conditions. Inspect `verification_errors` on rejected L2 and allow a document retry unless attempts are exhausted, which calls for Stripe support. [Identity and retry](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L320-L352) · [Server gate](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L39-L82)

### Separate purchase-time wallet ownership

The Web guide says EU purchases at or above EUR 1,000 require proof of control of the registered destination wallet. Check `verified_ownership` for the particular address and network. It defaults to false until verified, and successful verification persists on that wallet. See the [[source-stripe-crypto-onramp-embedded-components#Crypto Consumer Wallet API object|Consumer Wallet object reference]] for the separate REST field description. EVM-compatible networks and Solana support ownership verification at launch. Requesting a challenge for an unsupported network returns an error. [Threshold and wallet scope](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L362-L382)

Use `getWalletOwnershipChallenge` for the short-lived, single-use challenge bound to the authenticated user, registered address and network. Sign the exact opaque message. EVM uses `personal_sign` and complete `0x`-prefixed hexadecimal signature bytes. Solana uses the exact unprefixed UTF-8 message bytes and the raw 64-byte Ed25519 signature encoded as base58. Submit the signature with its `challengeId` through `submitWalletOwnershipSignature`. For an expired challenge request a new challenge and signature; restart for an invalid signature. Stop before submission if signing is canceled. Once `verified_ownership` is true, retry the checkout if it was blocked by `wallet_ownership_verification_required`. The retained guide does not settle current account access or show actual fulfillment. [Challenge and signing](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L412-L473) · [Checkout retry condition](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L370-L378) · [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Web Embedded Components onramp error handling|Web errors]]

## Related

- [[stripe-crypto-onramp]] — onramp modes, historical access scope, and related sources.
- [[stripe]] — Stripe provider.
- [[source-stripe-crypto-onramp-embedded-components-integration]] — separate Embedded Components integration guide with May 2026 regional/access qualifications.

## Raw Sources

- [[raw/stripe-crypto-onramp-kyc-integration-guide-2026-11-07|Embedded Components KYC guide, 2026-11-07]] — new Platform Pay sequencing, identity/error semantics, EU note and risk challenge.
- [[raw/stripe-crypto-onramp-kyc-integration-2026|Embedded Components KYC guide, 2026-05-11]] — earlier KYC sequence and tier/error table.
- [[raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07|November 2026 Web EU onramp KYC and wallet ownership]]
