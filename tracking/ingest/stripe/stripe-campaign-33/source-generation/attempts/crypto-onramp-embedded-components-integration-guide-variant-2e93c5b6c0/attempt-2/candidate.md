---
title: "Stripe — Crypto Onramp: Embedded Components Integration Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide"
raw_files:
  - "stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md"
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

## November 2026 Web Embedded Components onramp

The November 7 Web [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] guide requires private-preview onboarding before API calls, including sandbox. It lists feature enrollment, Link enablement, Stripe-provisioned OAuth credentials, private-preview server SDKs, and ACH Direct Debit enablement for US bank collection. Initialize browser `@stripe/crypto` with `loadCryptoOnrampAndInitialize` and a publishable key. The opening says US users only, excluding New York. Separate EU passages add KYC fields such as `nationalities` and `birth_country`, prescribe card-only collection and EUR source currency, and include a US/EU sandbox row for USDC on Ethereum. The capture leaves broader EU and account eligibility unresolved. [Setup](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L14-L60) · [EU KYC](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L201-L205) · [EU collection](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L284-L290) · [EU currency](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L334-L338) · [Sandbox table](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L745-L751)

### Browser and server responsibilities

- Create a LinkAuthIntent on the backend with the provisioned OAuth client ID and scopes `kyc.status:read` and `crypto:ramp`. The Web guide uses this request for Link lookup. Its example treats a 404 as a registration branch, while the API table also lists missing OAuth client lookup as a possible cause. The table lists HTTP 409 for a previously revoked connection. If registration is needed, call `registerLinkUser` with the customer's country of residence before authorization. [Link lookup and registration](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L62-L135) · [Intent API and errors](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L806-L860)
- Browser `authenticate(linkAuthIntentId, onCompletion)` distinguishes success, abandonment and declined consent. Use the returned `crypto_customer_id` after success. If authentication is unnecessary, the callback runs immediately and the integration should skip rendering the returned authentication element. Exchange the consented intent through the backend, keep OAuth tokens server-side, and send the access token in `Stripe-OAuth-Token` for subsequent customer onramp requests. Refresh when a refresh token was issued. [Browser authentication](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L138-L179) · [Token exchange and refresh](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L862-L955)
- Inspect CryptoCustomer verification before collecting KYC. The Web SDK uses `submitKycInfo` and `verifyDocuments`; the backend checks the asynchronous result after upload. A session-create HTTP 400 `crypto_onramp_missing_document_verification` can occur within a tier limit. If the customer is at L0, complete L1, then L2 and retry after verified L2. [KYC](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L182-L253) · [Identity challenge](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L1005-L1013)

The November Web walkthrough passes a single object to `registerLinkUser`, while the SDK reference gives the positional signature `registerLinkUser(email, phone, country, fullName?)`. The walkthrough also compares the awaited `verifyDocuments()` return directly to `'abandoned'`, while the reference documents `Promise<DocumentVerificationResult>` with a `result` field. The capture leaves the callable signature and return shape unresolved. Its separate guidance still calls for checking the asynchronous verification status on the backend. [Registration walkthrough](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L119-L136) · [Registration reference](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L500-L515) · [Verification walkthrough](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L237-L253) · [Verification reference](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L599-L607)

### Session checkout and delivery

Register or reuse a valid wallet and collect a payment method or retrieve an existing token. Browser `collectPaymentMethod` accepts `card` and `us_bank_account` in the described general flow and returns the crypto payment token through its callback. The backend creates the headless session with that token, one purchase amount direction, the chosen network and the network array when a wallet address is supplied. The curl example pins `2026-10-28.endive;crypto_onramp_beta=v2`. [Wallet, payment and session](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L255-L385)

Use browser `performCheckout` and its callback to call the backend, which calls Checkout for the session ID and returns `client_secret`. The callback can be invoked again after an action such as browser 3DS. The guide says a direct backend call can appear successful in sandbox and requires a successful SDK result for client checkout. For ACH, the Web guide requires `mandate_data` and collection of the user's IP address and user agent. The example's success comment describes a UI message. For actual onchain delivery confirmation, use the server's `crypto.onramp_session.updated` webhook. It is documented for post-creation status changes, with no creation event. The session progresses through `initialized`, `requires_payment`, `fulfillment_processing` and `fulfillment_complete`; an onchain confirmation follows checkout, and a blocked session becomes `rejected`. [Web checkout](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L390-L427) · [Delivery webhook](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L957-L965)

The separate informational headless Quotes API uses only the backend secret and defaults to USD 100 with no amount. Session creation sets the final amount. The sandbox separately has a USD 100 purchase cap and may report the quoted crypto amount instead of the amount executed against a hardcoded source. The Web-labeled guide also contains mobile test notes about trusted-app registration, Android emulator images, and physical iOS or Android devices for live SDK tests. Those statements appear in its testing section. [Quotes](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L429-L477) · [Testing](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L753-L798)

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
- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07|Web Embedded Components onramp integration guide]]

## Related raw API references

- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-2026-11-07|November 7 platform variant index]] — navigation only; the linked variant bodies were not captured in this job.
- [Web](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=web)
- [React Native](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=react-native)
- [Android](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=android)
- [iOS](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=ios)
