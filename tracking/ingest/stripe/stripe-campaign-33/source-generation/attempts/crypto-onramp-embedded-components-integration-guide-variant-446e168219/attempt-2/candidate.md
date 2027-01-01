---
title: "Stripe — Crypto Onramp: Embedded Components Integration Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide"
raw_files:
  - "stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md"
  - "stripe-api-crypto-onramp-sessions-checkout-2026-11-07.md"
  - "stripe-crypto-onramp-embedded-components-integration-2026.md"
tags: [stripe, crypto, onramp, embedded-components, headless, link-auth, oauth, web, react-native, android, ios, private-preview]
---

## Overview

The May 2026 capture is the full Embedded Components (headless) onramp integration guide for Web, React Native, Android, and iOS. The November 7 capture of the same base URL is a 16-line **platform variant index** linking to those four platform-specific URLs. It does not contain their current guide bodies. The base-page rendering change alone does not establish deprecation, current feature availability, API changes, or continued eligibility. The implementation details below are dated to the May capture.

## Key takeaways from the May guide

- **Access and geography:** The May guide describes a private preview for US users excluding New York. Onboarding and the required Embedded Components and Link OAuth feature gates, Link payment method, and provisioned OAuth credentials are prerequisites; even sandbox API calls depend on onboarding. These are May qualifications, not a November eligibility check.
- **Platform identity:** Web uses `@stripe/crypto` and `loadCryptoOnrampAndInitialize`; React Native uses `useOnramp`; Android uses `OnrampCoordinator` and a Presenter; iOS uses `CryptoOnrampCoordinator` with the alpha import. Methods in one platform section should not be transferred to another.
- **Authentication and tokens:** A back end creates a `LinkAuthIntent` and exchanges it after customer consent. Subsequent onramp requests use `Stripe-OAuth-Token`. The May token response gives the access token a one-hour life; refresh can return a replacement refresh token, which must be stored securely. The May iOS section separately documents returning-customer seamless sign-in: retain the consented LinkAuthIntent token, exchange it for a `linkAuthTokenClientSecret` through the back end, then call `authenticateUserWithToken(_:) `; invalid tokens fall back to `authorize`. This is not established as a React Native flow by the assigned guide.
- **Conditional identity checks:** Check the CryptoCustomer verification state before collecting KYC and identity documents. Web uses `submitKycInfo` and `verifyDocuments` when needed. React Native uses `attachKycInfo`, `presentKycInfoVerification` to review existing KYC or update only an address, and `verifyIdentity` when required. Android uses `verifyKycInfo`; iOS uses `verifyKYCInfo(updatedAddress:from:)`. The prior summary's `verifyKycAndUpdateAddress()` name is not the React Native method in the May guide.
- **Checkout sequence:** Register a valid customer wallet, collect a payment method, create a payment token, have the back end create a headless `CryptoOnrampSession`, then perform checkout. Supply `source_amount` or `destination_amount`, not both; the May examples require the destination network array to match the singular pinned network when a wallet address is set. For ACH in the May **Web** section, checkout also requires `mandate_data` plus collection of the user's IP address and user agent (old raw line 430). The **React Native, Android, and iOS** sections instead say the API may report `mandate_data` missing; collect acceptance and send it on a later checkout call if required (old raw lines 1423, 2093, 2878).
- **A response can still need action:** The May guide says a checkout HTTP `200` or `202` can include `transaction_details.last_error` while the purchase is incomplete. `action_required` calls for authentication and another checkout call; missing KYC, document verification, or consumer wallet requires the relevant platform step; an expired charged quote needs a back-end refresh. `transaction_limit_reached`, `location_not_supported`, and `transaction_failed` call for the stated limit, regional, or failure handling. These are checkout remedies, not evidence of a completed purchase or onchain delivery.
- **Networks and tests:** The May Web `CryptoNetwork` type lists 13 enum values: bitcoin, ethereum, solana, polygon, stellar, avalanche, base, aptos, optimism, worldchain, xrpl, sui, tempo. This is a type list, not a guarantee that every currency, network, region, account, or mode is enabled. The iOS section has a separate livemode currency-network table. Sandbox uses test keys and no real charges or KYC; mobile SDK calls require trusted-app registration, including in sandbox. Live testing uses live keys, real charges and KYC, and a physical iOS or Android device.

## Headless session Checkout API

The separate [2026-11-07 Checkout API reference](https://docs.stripe.com/api/crypto/onramp_sessions/checkout) documents `POST /v1/crypto/onramp_sessions/:id/checkout` for an existing headless session. It attempts to confirm payment and execute the quote to deliver crypto. Pass the required session ID. The endpoint lists [`mandate_data`](https://docs.stripe.com/api/crypto/onramp_sessions/checkout.md?query=mandate_data) as an optional request object at this surface. The dated May platform guidance above describes the conditions for obtaining and sending ACH acceptance (API lines 5–17, 68–78).

The `2026-10-28.endive` request fixture does not show mandate data or an OAuth header. Its response illustrates `fulfillment_processing` with `livemode: true`; the fixture does not prove a completed delivery or resolve account/OAuth requirements. See [[source-stripe-crypto-onramp-embedded-components]] for the historical setup and expiry context (Checkout API lines 13–66). For the separate `POST /v1/crypto/onramp_sessions/:id/quote` operation, follow [Refresh an executable quote](https://docs.stripe.com/api/crypto/onramp_sessions/quote.md), listed in the Crypto Onramp Sessions family at lines 25–27.

## November 2026 Android Embedded Components onramp

The full November 7 Android guide for [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] documents a private preview. It requires completed onboarding even in sandbox, Embedded Components and Link OAuth enrollment, Link payment enablement, Stripe-provisioned OAuth credentials and trusted-app registration. Bank account collection also requires ACH Direct Debit in the default payment method configuration. Its SDK example pins `com.stripe:crypto-onramp:23.25.1`, requires `ExperimentalCryptoOnramp`, and uses one `OnrampCoordinator` because its internal state is shared. Supply the required callbacks before build, configure before API calls, and use a Material-themed hosting activity for the identity Presenter flow. [Capture, lines 14–148](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L14-L148)

The opening says US users only, excluding New York. The same guide includes EU-specific KYC fields such as `nationalities` and `birthCountry`, card-only collection, EUR source currency, and a US/EU sandbox row for USDC on Ethereum. These are separate statements in the dated capture and leave EU account eligibility or live availability unresolved. [Opening](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L14-L27) · [EU KYC](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L369-L373) · [EU card collection](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L495-L501) · [EU session currency](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L591-L595) · [Sandbox table](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L779-L785)

### Collection, consent, and session creation

- Android SDK 23.22.0 or later can collect Google Pay before `authorize` or `registerLinkUser`; card and bank collection require an authenticated Link session. `countryHint` selects the onramp merchant of record before KYC, defaults the pre-authentication flow to the US when absent, and yields to an established KYC region. Review optional wallet contact data with the customer. Submit only confirmed name and address for L0, and use contact data for registration or UI prefill. After a merchant-of-record mismatch, recollect Google Pay before retrying token creation. [Google Pay sequence, lines 150–208](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L150-L208) · [Wallet contact data, lines 546–573](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L546-L573)
- Before registering a new user, present the approved Link terms disclosure in the app and await the specified customer action. Registration still leads to authorization. The backend creates a LinkAuthIntent requesting `kyc.status:read` and `crypto:ramp`, exchanges it after consent and keeps OAuth tokens server-side. Use `Stripe-OAuth-Token` on subsequent user onramp requests. Denied consent stops the authorization flow. Refresh when a refresh token was issued. `logOut` clears client SDK state. [Registration and consent](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L234-L350) · [Token APIs](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L840-L989)
- Read CryptoCustomer verification status before collecting KYC. After document upload, poll the verification status because L2 is asynchronous. Register or reuse a wallet valid for its network before token creation. The SDK collects a payment method and makes a payment token, and the backend creates the `headless` session with its amount, currencies, destination network and wallet. The request example pins `2026-10-28.endive;crypto_onramp_beta=v2`. [Capture, lines 352–639](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L352-L639)

### Checkout, fulfillment, and testing

Call `performCheckout` on the Presenter. The SDK calls `onrampSessionClientSecretProvider`, which obtains `client_secret` from the backend's Checkout request for the session ID. The callback can run again after a required action such as 3DS. The guide directs Checkout calls through this callback. A direct call might appear successful in sandbox, and the guide requires successful `performCheckout` for completing the documented client flow. For ACH, collect and send acceptance on a later call if the API requests missing `mandate_data`. The client callback covers payment. Track asynchronous delivery with `crypto.onramp_session.updated`, which the guide describes for post-creation status changes only. Watch the transition from `fulfillment_processing` to `fulfillment_complete` for on-chain delivery confirmation. A blocked session becomes `rejected`. [Checkout](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L641-L695) · [Fulfillment](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L991-L997)

The separate informational quote uses the server secret without customer, OAuth token or session. The capture's headless estimate defaults to USD 100 if no amount is provided. Session creation sets the final amount. The sandbox also has a separate USD 100 purchase cap and can return quote-based `destination_crypto_amount` that differs from simulated execution. Live testing uses a physical device, live keys, real charges and KYC. Fee subsidization is mutually exclusive with revenue share in this guide. A within-limit purchase can still require identity step-up. For the documented session-create HTTP 400 with `crypto_onramp_missing_document_verification`, an L0 customer completes L1 first, then L2. Verify L2 before retrying creation. [Quote estimate](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L697-L745) · [Testing and fees](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L787-L838) · [Identity challenge](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07.md#L1039-L1047)

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Android Embedded Components onramp error handling]]
- [[source-stripe-crypto-onramp-kyc-integration#Payment-token and session errors]]

## Detail locators in the May capture

- Web setup, Link authorization, KYC, wallet/payment/session/checkout, errors, and `CryptoNetwork`: old raw lines 8–758.
- React Native `useOnramp`, KYC review/address flow, checkout errors, and device/test conditions: old raw lines 759–1577, especially 1153–1210, 1423–1475, and 1560–1576.
- Android coordinator, KYC, checkout, and troubleshooting: old raw lines 1578–2195, especially 1897–1926 and 2093–2149.
- iOS coordinator, retained-token sign-in, KYC, checkout, currency-network tables, and testing: old raw lines 2196–3038, especially 2425–2444, 2652–2674, 2878–2922, and 2975–3037.
- LinkAuthIntent create, token exchange, and refresh APIs, scopes and response fields: old raw lines 3039–3189.

## Related

- [[stripe-crypto-onramp]] — concept and related onramp source routes.
- [[source-stripe-crypto-onramp-embedded-components]] — Embedded Components quickstart.
- The May capture and November index do not establish account-specific gates, current platform API signatures, a successful live checkout, final onchain delivery, or current regional/currency eligibility.

## Raw Sources

- [[raw/stripe-api-crypto-onramp-sessions-checkout-2026-11-07|2026-11-07 Checkout a CryptoOnrampSession API reference]]
- [[raw/stripe-crypto-onramp-embedded-components-integration-2026|May 2026 full Web, React Native, Android, and iOS guide]]
- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-446e168219-2026-11-07|Android Embedded Components onramp integration guide]]

## Related raw API references

- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-2026-11-07|November 7 platform variant index]] — navigation only; the linked variant bodies were not captured in this job.
- [Web](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=web)
- [React Native](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=react-native)
- [Android](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=android)
- [iOS](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=ios)
