---
title: "Stripe — Crypto Onramp: Embedded Components Integration Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide"
raw_files:
  - "stripe-crypto-onramp-embedded-components-error-handling-guide-variant-32408288dc-2026-11-07.md"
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

## November 2026 iOS Embedded Components onramp error handling

The iOS troubleshooting capture documents `CryptoOnrampCoordinator.create()` failures, including an invalid publishable key on `STPAPIClient`. Establish a Link session with `registerLinkUser` or `authorize` before session-dependent methods. Reauthorize an expired or missing session. For an existing Link email use `authorize`, and validate phone numbers in E.164 format. Apple Pay collection can run before a Link session exists. Link card or bank collection needs a verified Link session. `createCryptoPaymentToken` requires an existing crypto customer ID and a successfully collected payment source. [Capture, lines 16–43](../../raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-32408288dc-2026-11-07.md#L16-L43)

### Apple Pay collection and KYC region

- **No crypto customer ID at collection.** When Apple Pay was collected before registration or authentication and the coordinator had no crypto customer ID, `createCryptoPaymentToken` revalidates the onramp merchant of record. A mismatch with the customer's KYC region throws `PaymentMethodKYCRegionChangedError` with code `payment_method_kyc_region_changed`. Keep the authenticated coordinator, present Apple Pay again, and retry token creation only after successful collection. Stop on cancellation. An accurate `countryHint` can reduce the chance of this error without overriding an established KYC region.
- **Crypto customer ID already present at collection.** In iOS SDK 26.14.0 this revalidation does not apply. If a later KYC submission changes the region after Apple Pay collection, token creation can instead return `crypto_onramp_invalid_parameter` for `payment_method`. Establish the customer's KYC region before collection for this sequence. That API error can also represent other invalid parameters. See [[stripe-crypto-onramp#iOS `26.14.0` Apple Pay Region Revalidation|the iOS region revalidation summary]].

[Capture, lines 45–51](../../raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-32408288dc-2026-11-07.md#L45-L51)

### Checkout, identity and wallet errors

`CheckoutError.paymentFailed` describes terminal PaymentIntent failure. The guide lists distinct `missingPaymentMethod` and `unexpectedError` cases. When verification returns `.updateAddress`, present the app's address form and call `verifyKYCInfo(updatedAddress:from:)` again. A missing ephemeral key usually points to backend configuration. Keep a single active coordinator and call `logOut()` at app logout. With a sandbox publishable key, the SDK processes no real transactions or actual identity verification. [Capture, lines 53–73](../../raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-32408288dc-2026-11-07.md#L53-L73)

Show a generic message for a risk or compliance block and contact Stripe about a suspected incorrect block. For EU Travel Rule wallet ownership, the iOS challenge and signature methods issue typed errors. Register a missing wallet, use only EVM-compatible networks or Solana for wallet ownership verification, and avoid retrying an unsupported network. Get a new challenge for an expired, invalid, or already used challenge. Expiry explicitly calls for collecting a new signature. Invalid signature calls for restarting the full challenge and signing flow without resubmitting the same signature. Otherwise-unmapped API errors become `UncategorizedError`. Local and app callback errors can retain their type. See the [[source-stripe-crypto-onramp-embedded-components-error-codes#November 2026 Embedded Components onramp REST errors|REST error catalog]] for the separate code-based guidance. [Capture, lines 75–99](../../raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-32408288dc-2026-11-07.md#L75-L99)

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
- [[raw/stripe-crypto-onramp-embedded-components-error-handling-guide-variant-32408288dc-2026-11-07|iOS Embedded Components onramp error handling]]

## Related raw API references

- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-2026-11-07|November 7 platform variant index]] — navigation only; the linked variant bodies were not captured in this job.
- [Web](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=web)
- [React Native](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=react-native)
- [Android](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=android)
- [iOS](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=ios)
