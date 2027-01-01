---
title: "Stripe — Crypto Onramp: Embedded Components Integration Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide"
raw_files:
  - "stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md"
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

## November 2026 iOS Embedded Components onramp

The November 7 native iOS [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] guide requires private-preview onboarding even in sandbox. It lists feature gates, Link enablement, provisioned OAuth credentials and trusted-app registration, plus ACH enablement if collecting bank accounts. It shows the `CryptoOnrampAlpha` SPI import and a single active `CryptoOnrampCoordinator` with a publishable key. The opening says US users only, excluding New York. Separate EU passages add KYC fields such as `nationalities` and `birthCountry`, card-only collection, EUR source currency, and a US/EU sandbox row for USDC on Ethereum. The capture leaves broader EU availability unresolved. [Prerequisites and launch wording](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L14-L27) · [Native SDK setup](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L38-L89) · [EU KYC](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L297-L301) · [EU payment selection](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L404-L410) · [Session currency](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L536-L540) · [Sandbox table](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L724-L730)

### Apple Pay and Link consent

- With iOS SDK 26.14.0 or later, Apple Pay collection can precede `authorize` or `registerLinkUser`. Card and bank collection require an authenticated Link session. `countryHint` selects the onramp merchant before KYC and defaults the pre-authentication collection to the US if absent. An established KYC region takes precedence. The hint leaves the separate Apple Pay request merchant country in place. Review optional wallet contacts with the customer. Submit confirmed first name, last name and address for L0. Email and phone serve registration or UI prefill. If pre-auth collection later yields `PaymentMethodKYCRegionChangedError` during token creation, collect Apple Pay again successfully before retrying. [Apple Pay order](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L114-L152) · [Wallet contact fields](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L508-L521) · [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 iOS Embedded Components onramp error handling|Native error and recovery]]
- Put links to the Link Terms and Privacy Policy and the approved registration disclosure in the app. Call `registerLinkUser` after the customer takes the disclosed action. For both new and existing Link users, the backend creates a LinkAuthIntent and the app calls `authorize(linkAuthIntentId:from:)`. After consent, the backend retrieves tokens with the requested `kyc.status:read` and `crypto:ramp` scopes, keeps the tokens on the backend, and uses the access token in `Stripe-OAuth-Token`. Refresh if issued, and clear local SDK state with `logOut()` at logout. [Registration and consent](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L175-L269) · [Token storage and refresh](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L841-L934)
- Inspect the CryptoCustomer verification state. The app can submit KYC with `attachKYCInfo(info:)` or review existing information with `verifyKYCInfo(updatedAddress:from:)`. For identity verification, `verifyIdentity(from:)` submits documents and the backend checks the asynchronous result. Register or reuse a wallet valid for its network before creating the payment token. [KYC and wallet](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L280-L408)

### Checkout and delivery

Create the headless session on the backend. The direct REST example pins `2026-10-28.endive;crypto_onramp_beta=v2`. Supply one amount direction, `source_amount` or `destination_amount`. If supplying `wallet_address`, set `destination_networks[]` to match the pinned `destination_network`. For the cited within-tier HTTP 400 `crypto_onramp_missing_document_verification` scenario, an L0 customer goes through L1 then L2. Check verified L2 status before retrying session creation. [Session creation](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L536-L585) · [Identity challenge](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L984-L992)

The checkout view controller conforms to `STPAuthenticationContext`. Call `performCheckout(onrampSessionId:authenticationContext:onrampSessionClientSecretProvider:)` with the closure that calls the backend for Checkout and returns its `client_secret`. Allow repeat calls for the same session, for example after 3DS. Direct calls outside the closure can appear successful in sandbox, and the guide requires a successful `performCheckout` result to finalize the client checkout flow. For ACH, collect the mandate and send it on a later call if required by the API. Track asynchronous delivery after payment using `crypto.onramp_session.updated`. The guide says this webhook fires on post-creation changes without a creation event. The server observes the move from `fulfillment_processing` to `fulfillment_complete` for onchain delivery confirmation. A blocked session becomes `rejected`. [Checkout](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L587-L640) · [Delivery webhook](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L936-L942)

The informational headless quote needs only the backend secret, defaults to USD 100 when the amount is omitted, and leaves final pricing to session creation. Sandbox's separate USD 100 purchase limit and potential quote/execution amount difference apply to test mode. Both modes require trusted-app registration. Live testing requires a physical device, live keys, real charges and KYC. The capture instructs iOS engineers running from Xcode to use the production App Attest entitlement. [Price estimate](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L642-L690) · [Testing](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07.md#L732-L777)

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
- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-32408288dc-2026-11-07|iOS Embedded Components onramp integration guide]]

## Related raw API references

- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-2026-11-07|November 7 platform variant index]] — navigation only; the linked variant bodies were not captured in this job.
- [Web](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=web)
- [React Native](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=react-native)
- [Android](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=android)
- [iOS](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=ios)
