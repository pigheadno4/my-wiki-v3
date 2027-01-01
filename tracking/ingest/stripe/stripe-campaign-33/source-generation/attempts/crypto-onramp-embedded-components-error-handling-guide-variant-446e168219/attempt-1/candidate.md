---
title: "Stripe — Crypto Onramp: Embedded Components Integration Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide"
raw_files:
  - "stripe-crypto-onramp-embedded-components-error-handling-guide-variant-446e168219-2026-11-07.md"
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

## November 2026 Android Embedded Components onramp error handling

The November 7 Android [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] troubleshooting guide ties recovery to the specific SDK result and underlying error. Set `merchantDisplayName`, `publishableKey`, and the required callbacks before configuring and building the coordinator as appropriate. Inspect `OnrampConfigurationResult.Failed.error`. If an authorization error clears cached Link account state, run `authorize` again before dependent calls. A missing crypto customer calls for a completed `authorize` or `registerLinkUser` before `createCryptoPaymentToken`. A missing payment method calls for `collectPaymentMethod` again. [Capture, lines 16–42](../../raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-446e168219-2026-11-07.md#L16-L42)

- **Google Pay and Samsung Pay.** If collection used a different onramp merchant of record from the one required by the customer's KYC region, `createCryptoPaymentToken` returns a failed result with `PlatformPayAccountChangedException`. Keep the authenticated coordinator and present the wallet again. Retry token creation only after collection succeeds. Stop if the customer cancels. The call does not present UI automatically, and an accurate `countryHint` can reduce the likelihood of the error without overriding an established KYC region. [Capture, lines 44–48](../../raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-446e168219-2026-11-07.md#L44-L48)
- **Checkout and KYC.** The session client-secret provider calls the backend, which calls Checkout with the session ID and returns `client_secret`. Handle repeat calls for the same session, such as after 3DS. A provider error fails checkout. A separate `PaymentFailedException` indicates terminal PaymentIntent failure. `OnrampVerifyKycInfoResult.UpdateAddress` opens the address-update flow followed by another `verifyKycInfo` call. Keep one coordinator active and call `logOut()` at app logout. Sandbox uses no real transactions or actual identity verification. [Capture, lines 50–71](../../raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-446e168219-2026-11-07.md#L50-L71)
- **Risk and compliance blocks.** Show a generic message for `crypto_onramp_transaction_blocked` and contact Stripe if the block seems incorrect. See the [[source-stripe-crypto-onramp-embedded-components-error-codes#November 2026 Embedded Components onramp REST errors|REST error catalog]] for the separate API code guidance. [Capture, lines 73–83](../../raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-446e168219-2026-11-07.md#L73-L83)

For Android EU Travel Rule wallet ownership, `getWalletOwnershipChallenge` and `submitWalletOwnershipSignature` return typed failures. Register the wallet and request a new challenge for `WalletNotFoundException`. `UnsupportedNetworkException` calls for using an EVM-compatible network or Solana. For an expired challenge, request a fresh challenge and collect a new signature. For an invalid or spent challenge, request a new challenge before resubmitting. For an invalid signature, restart challenge and signing. Otherwise-unmapped structured API errors become `UncategorizedException`. Local failures can surface as `unexpected_error` with the cause in `underlyingError`. [Capture, lines 85–97](../../raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-446e168219-2026-11-07.md#L85-L97)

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
- [[raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-446e168219-2026-11-07|Android Embedded Components onramp error handling]]

## Related raw API references

- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-2026-11-07|November 7 platform variant index]] — navigation only; the linked variant bodies were not captured in this job.
- [Web](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=web)
- [React Native](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=react-native)
- [Android](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=android)
- [iOS](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=ios)
