---
title: "Stripe — Crypto Onramp: KYC Tier Integration Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/kyc-integration-guide"
raw_files:
  - "stripe-crypto-onramp-kyc-integration-best-practices-2026-12-29.md"
  - "stripe-crypto-onramp-kyc-integration-guide-2026-12-29.md"
  - "stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07.md"
  - "stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md"
  - "stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07.md"
  - "stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07.md"
  - "stripe-crypto-onramp-kyc-integration-best-practices-2026-11-07.md"
  - "stripe-crypto-onramp-kyc-integration-guide-2026-11-07.md"
  - "stripe-crypto-onramp-kyc-integration-2026.md"
tags: [stripe, crypto, onramp, kyc, embedded-components, identity-verification, private-preview]
---

## December 29, 2026 · KYC integration best practices

After the first failed L1 attempt, an Embedded Components onramp integration can offer document verification to eligible US customers whose address validation passed. Three failed L1 attempts end L1 retries but leave eligible L2 fallback available.

- Inspect L1 `verification_errors` and check fallback eligibility. While attempts remain, customers can correct their information and the integration can resubmit it with `attachKYCInfo` or `submitKycInfo` on the web. Stop L1 retries at `user_has_reached_max_verification_attempts`.
- Use `verifyIdentity` or `verifyDocuments` on the web for L2. Poll `GET /v1/crypto/customers/:id` until the relevant tier is `verified` or `rejected`. After successful verification, refresh `GET /v1/crypto/onramp_transaction_limits` and recheck the amount for the selected currency, payment method and settlement speed.
- A rejected L1 prevents reuse of previously verified L0 limits. If L2 fails after L1 was verified, the customer can still transact within L1 limits.

> [!warning] Contradiction
> The general guidance says customers must pass L1 after submitting L1 information (lines 58 and 247). The specific failure instructions allow eligible customers to complete L2 instead (lines 245 and 264). The ordinary upfront L2 example still verifies L1 first (lines 218 and 232–233).

On November 7, 2026, the guide described L2 after verified L1 and directed customers with rejected L1 to correct and resubmit their information (lines 33, 248 and 267–277). On December 29, 2026, it adds eligible US document fallback after the first failed L1 attempt when address validation passed, names the web methods and limits L1 retries to three failed attempts in total (lines 30, 245 and 264–274). Both versions rule out returning to L0 after L1 failure and retain L1 limits after failed L2 when L1 was verified (November lines 247–248 and December lines 244–245). The edit documents recovery options without establishing a rollout date or a guaranteed allowance.

Evidence — [[raw/stripe-crypto-onramp-kyc-integration-best-practices-2026-12-29|KYC integration best practices, December 29]] · Screen overview, lines 25–30. Step-up detection strategy and Polling verification status, lines 60–85. Handling verification failures, especially Transaction eligibility after a step-up failure and L1 failure, lines 236–274.

## December 29, 2026 · Integrate the KYC tier system for the Embedded Components onramp

For eligible US customers in live mode, an Embedded Components onramp integration can offer L2 document and selfie verification after the first failed L1 person check if address validation passed. The backend must confirm L2 verification on CryptoCustomer before proceeding, even when the customer completes the SDK flow.

- Check the rejected L1 entry for `person_verification_failed` and no `address_validation_failed`. Correct invalid or missing data first. Wait for all pending checks. Three failed L1 attempts end SSN retries. Resubmitting full unchanged data after a completed failure consumes an attempt, while polling does not.
- Use `verifyIdentity` (`verifyDocuments` on web). Retry `id_document_verification_failed` only while L2 attempts remain. Once L2 is `verified` and nothing is pending, refresh limits and retry the session even if L1 remains rejected. The amount may still exceed the limit.

> [!warning] Contradiction
> The session error table groups phone and email with the fields to submit through `attachKYCInfo` (line 199). The explicit mobile Platform Pay instructions assign those contacts to Link registration and send only first name, last name and address through the L0 KYC API (lines 35–38, 52).

On 2026-11-07, the guide directed readers to `id_document_verified` for L2 and full L1 resubmission from current L1 (lines 44–46, 109–115, 132–144). On 2026-12-29, it directs the backend to the L2 `kyc_tiers` status, names the web method and requires checking live US fallback eligibility before another rejected L1 submission (lines 44–48, 111–125, 148, 177–183, 200–201). Both retain asynchronous verification, the L0 partial step-up and risk-based L2 challenges within existing limits (November lines 40, 99–107, 136–144 and December lines 40, 101–109, 200–201).

Evidence — [[raw/stripe-crypto-onramp-kyc-integration-guide-2026-12-29|Integrate the KYC tier system for the Embedded Components onramp, December 29]] · Lines 35–54, 56–68, 99–125, 148–183 and 185–201, especially “Offer L2 after an L1 failure”

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

## November 2026 Android EU onramp KYC and wallet ownership

The November 7 Android guide documents EU verification for an already integrated [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] onramp with Link authentication. The server retrieves CryptoCustomer and checks `kyc_region`, `kyc_tiers`, and `provided_fields`. A null region prompts basic KYC and residence selection; the US flow is separate. In the EU flow L0 and L1 are `not_available`. EU identity verification requires verified L2 and both `identifiers` and `attestation` in `provided_fields`. The identifiers marker can mean that no identifiers were required. Resume at the missing requirement or inspect the reason for rejected L2. The example sends `Stripe-OAuth-Token` and pins `2026-05-27.preview;crypto_onramp_beta=v2`. The archived EU flow does not resolve general regional or merchant eligibility. [Prerequisites and status](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07.md#L12-L82) · [Server example](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07.md#L84-L132)

### Android identity sequence

1. With `attachKycInfo`, submit name, birth date, address, `nationalities`, `birthCity`, and `birthCountry`. The guide requires an address state field for Ireland among EU addresses.
2. Call `retrieveMissingIdentifiers`. MiCA requirements in the guide apply for each relevant nationality or residence in EE, ES, IS, IT, MT, or PL. Read the returned alternatives for Malta or Poland. The guide lists Malta passport `mt_pp` as an alternative to `mt_nic`, and Polish `pl_nip` to `pl_pesel`.
3. Validate the collected identifiers and submit through `submitIdentifiers`. Require `completed: true` before calling `presentCrsCarfDeclaration` on the Presenter to obtain the Stripe terms attestation. Then call Presenter `verifyIdentity` for the Stripe-hosted document and selfie step.
4. On a rejected L2, inspect `verification_errors`. The document failure can be retried unless the customer reached the maximum number of verification attempts. At that limit, direct the customer to Stripe support.

[Android KYC fields and requirements](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07.md#L134-L212) · [Submission, terms and L2](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07.md#L259-L338) · [Identifier types](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07.md#L531-L550)

### Separate EU Travel Rule wallet verification

The guide says an EU purchase at or above EUR 1,000 requires proof of control of its destination wallet. The check is for the specific registered address and network. The guide says `verified_ownership` defaults to false until verification succeeds and persists on that wallet afterward. See the [[source-stripe-crypto-onramp-embedded-components#Crypto Consumer Wallet API object|Consumer Wallet object reference]] for the separate field description. EVM-compatible networks and Solana are supported at launch. [Threshold and wallet scope](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07.md#L362-L382)

Request a short-lived, single-use challenge with Android `getWalletOwnershipChallenge`. It is bound to the authenticated user, address and network. Sign the exact opaque message. For EVM, use `personal_sign` and submit complete signature bytes as `0x`-prefixed hex. For Solana, sign the unprefixed UTF-8 bytes and submit the raw 64-byte Ed25519 signature in base58. Pass the challenge ID and signature to `submitWalletOwnershipSignature`. Get a fresh challenge after expiry, restart the flow after an invalid signature, and stop before submission if signing is canceled. On successful verification the returned wallet has `verifiedOwnership=true`. Retry checkout if this verification was prompted by `wallet_ownership_verification_required`. [Challenge and signature](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07.md#L412-L483) · [Checkout retry condition](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07.md#L370-L378) · [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Android Embedded Components onramp error handling|Android error handling]]

## November 2026 iOS EU onramp KYC and wallet ownership

The November 7 iOS guide assumes the [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] onramp and Link authentication are in place. For existing users inspect CryptoCustomer `kyc_region`, `kyc_tiers`, and `provided_fields`. The guide uses a residence form with a null region and routes US users to the general flow. EU L0 and L1 are `not_available`. The guide requires an L2 `verified` tier, `identifiers`, and `attestation` for completed EU KYC. The identifiers marker covers submitted identifiers or no identifier requirement. Resume at the missing step, and inspect verification errors for rejected L2. Server examples use the OAuth header and `2026-05-27.preview;crypto_onramp_beta=v2`. [Status and first example](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L12-L94) · [Wallet list example](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L375-L386)

### iOS verification sequence

Use `attachKYCInfo(info:)` for basic name, date of birth and address with `nationalities`, `birthCity`, and `birthCountry`. Ireland requires the address state field in this EU flow. Then call `retrieveMissingIdentifiers()` to see which MiCA requirements apply for nationality or residence in EE, ES, IS, IT, MT or PL. Use Malta and Poland alternatives as returned by the response. Submit through `submitIdentifiers` and check `completed: true` before `presentCRSCARFDeclaration(from:)`. A confirmed declaration proceeds to `verifyIdentity(from:)` for document and selfie. The client example comments that the user is fully verified after the call. Use the guide's server-side CryptoCustomer conditions to determine actual verified status. For rejected documents, retry unless the maximum number of attempts has been reached, in which case contact Stripe support. [KYC fields and requirements](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L134-L204) · [Identifier submission](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L240-L286) · [Attestation and L2](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L287-L343) · [Identifier types](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L510-L529)

### Purchase-time wallet verification

At or above EUR 1,000, the dated guide describes a separate ownership check for the registered destination address and network. Reuse persisted `verified_ownership` if present and true. The guide says it defaults to false until verification succeeds. See the [[source-stripe-crypto-onramp-embedded-components#Crypto Consumer Wallet API object|Consumer Wallet object reference]] for its separate field scope. Use `getWalletOwnershipChallenge(walletAddress:network:)` for a short-lived single-use challenge bound to the authenticated customer, wallet address, and network. Supported networks at launch are EVM-compatible networks and Solana. [Threshold and wallet scope](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L353-L384) · [Challenge](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L403-L419)

Sign the opaque message exactly as returned. For EVM, use `personal_sign` and submit complete signature bytes as `0x`-prefixed hex. For Solana, sign the exact unprefixed UTF-8 bytes and submit raw 64-byte Ed25519 signature bytes in base58. Send the ID and signature to `submitWalletOwnershipSignature(challengeId:signature:)`. An expired challenge requires a fresh challenge and new signature. An invalid signature requires restarting the flow. If signing is canceled, stop before submission. Successful wallet verification permits a retry of checkout when it was blocked for `wallet_ownership_verification_required`. The guide states no fixed challenge TTL or account access outcome. [Signing and recovery](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L421-L462) · [Checkout retry condition](../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07.md#L361-L369) · [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 iOS Embedded Components onramp error handling|iOS error handling]]

## Payment-token and session errors

- **Minimum identity:** The November guide interprets `crypto_onramp_missing_minimum_identity_verification` as missing **minimum identity submission** before token/session creation, whereas the May error table said L0 verification failed. Complete Link registration/authentication and any missing contact details, then submit the name/address KYC fields. November line 131 loosely says to send all name/phone/email/address through `attachKYCInfo`, conflicting with the explicit API split at line 38; do **not** infer that phone or email belong in that KYC call. If minimum information was submitted but L0 verification failed, the guide says the customer may still use the onramp after completing L1, which supersedes L0 (November lines 48–52, 129–131; May lines 43–45, 126–129).
- **L1 required:** `crypto_onramp_missing_identity_verification` may mean an attempted L1 did not pass or a verified L0 transaction requires L1. Inspect `kyc_tiers`; from current L0 the guide gives a partial submission of only `dob`, `id_number`, `id_type`; from current L1, collect full L1 information. See November lines 132–136.
- **L2 required:** `crypto_onramp_missing_document_verification` can reflect an L2 failure, a transaction requiring L2 from verified L0/L1, **or a risk-rule identity challenge even below the current tier's amount limit**. Inspect `kyc_tiers`; use `verifyIdentity` for L1/L2, and the guide's partial L1 step before `verifyIdentity` for L0. See November lines 137–144.

- [[source-stripe-crypto-onramp-embedded-components-error-codes#November 2026 Embedded Components onramp REST errors]] — Dated onramp error codes, affected endpoints and remedies.

## November 2026 onramp KYC step-up and failure recovery

The November 7 [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] best-practices guide illustrates collecting name and address for L0, date of birth and identity number/type for L1, or both sets together. Its tier step-up path opens the hosted L2 identity flow only after L1 is verified. The separately documented EU KYC path has its own requirements. [KYC screens](../../raw/stripe-crypto-onramp-kyc-integration-best-practices-2026-11-07.md#L13-L43) · [L2 sequence](../../raw/stripe-crypto-onramp-kyc-integration-best-practices-2026-11-07.md#L219-L237) · [EU guide route](../../raw/stripe-crypto-onramp-kyc-integration-best-practices-2026-11-07.md#L59-L61)

For iOS, Android, and React Native Platform Pay, the guide permits eligible wallet collection before Link authentication. Review optional wallet contacts, collect missing details, and use E.164 for registration phone. Exchange the consented LinkAuthIntent on the backend. Submit only name and address for L0; wallet email and phone serve registration. Poll verification, register or choose the destination wallet, and then create the payment token. If token creation reports an account or KYC region change, collect Platform Pay again and retry token creation with the same authenticated SDK instance. [Platform Pay sequence](../../raw/stripe-crypto-onramp-kyc-integration-best-practices-2026-11-07.md#L45-L61)

### Limits and asynchronous verification

Use `GET /v1/crypto/onramp_transaction_limits` for the customer's current remaining limits. Compare the amount against the selected currency, payment method and settlement speed before confirmation. Recheck after every successful step-up. If no step-up is available, ask for a smaller amount. The guide's HTTP 400 `crypto_onramp_limit_exceeded` path calls for reducing the amount or waiting for reset as the message directs. The separate missing-identity codes route to minimum submission (L0), L1, or L2 respectively. `crypto_onramp_missing_document_verification` can also indicate a risk challenge even within the current tier limit. Poll the relevant tier at `GET /v1/crypto/customers/:id` until `verified` or `rejected`. The guide describes L0/L1 as typically taking a few seconds and L2 review as potentially taking longer. [Limit checks, errors and polling](../../raw/stripe-crypto-onramp-kyc-integration-best-practices-2026-11-07.md#L63-L90)

### Recovery by failed tier

| Rejected tier | Action described by the guide |
| --- | --- |
| L0 | Complete L1, which can supersede failed L0. |
| L1 | After L1 data has been submitted, previously verified L0 no longer permits transacting. Read `verification_errors`, correct the information and resubmit for L1. |
| L2 | A customer with verified L1 can continue within L1 limits. The guide also describes starting a new identity verification session to retry failed document upload. |

These are dated integration scenarios. Allowances remain governed by the returned limit, and the scenarios show no observed purchase. [Verification failure branches](../../raw/stripe-crypto-onramp-kyc-integration-best-practices-2026-11-07.md#L239-L291)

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

- [[raw/stripe-crypto-onramp-kyc-integration-best-practices-2026-12-29|December 29, 2026 · KYC integration best practices]]

- [[raw/stripe-crypto-onramp-kyc-integration-guide-2026-12-29|December 29, 2026 · Integrate the KYC tier system for the Embedded Components onramp]]

- [[raw/stripe-crypto-onramp-kyc-integration-guide-2026-11-07|Embedded Components KYC guide, 2026-11-07]] — new Platform Pay sequencing, identity/error semantics, EU note and risk challenge.
- [[raw/stripe-crypto-onramp-kyc-integration-2026|Embedded Components KYC guide, 2026-05-11]] — earlier KYC sequence and tier/error table.
- [[raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-446e168219-2026-11-07|November 2026 Android EU onramp KYC and wallet ownership]]
- [[raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-32408288dc-2026-11-07|November 2026 iOS EU onramp KYC and wallet ownership]]
- [[raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-59bf2e349f-2026-11-07|November 2026 React Native EU onramp KYC and wallet ownership]]
- [[raw/stripe-crypto-onramp-eu-kyc-integration-guide-variant-2e93c5b6c0-2026-11-07|November 2026 Web EU onramp KYC and wallet ownership]]
- [[raw/stripe-crypto-onramp-kyc-integration-best-practices-2026-11-07|November 2026 KYC integration best practices]]
