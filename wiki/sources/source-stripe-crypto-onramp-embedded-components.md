---
title: "Stripe — Crypto Onramp: Embedded Components Hub and Historical Headless Quickstart"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded-components"
raw_files:
  - "stripe-crypto-onramp-embedded-components-quickstart-2026-12-29.md"
  - "stripe-crypto-onramp-embedded-components-overview-2026-11-07.md"
  - "stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md"
  - "stripe-api-crypto-consumer-wallets-object-2026-11-07.md"
  - "stripe-api-crypto-onramp-sessions-quote-2026-11-07.md"
  - "stripe-api-crypto-payment-tokens-delete-2026-11-07.md"
  - "stripe-crypto-onramp-embedded-components-2026.md"
tags: [stripe, crypto, onramp, embedded-components, headless, link-auth, oauth, mobile, react-native, private-preview]
---

## December 29, 2026 · Embedded Components onramp quickstart

The December 29, 2026 quickstart pins private-preview server SDKs for a headless Web or React Native onramp and shows how to convert the session’s quote expiry from milliseconds to seconds before checkout. It also documents how to enable the React Native onramp module and checks SDK results before displaying completion.

- Include `crypto_onramp_beta=v2` in `Stripe-Version` on every backend Stripe API request. The guide shows `2026-12-16.endive` and explains that the examples add the flag to the private-preview SDK’s API version. Keep keys out of code and never submit personal information with the public sample test key (lines 123–131, 435–444).
- Web uses `@stripe/crypto` 1.1.3 or a module script with `window.loadCryptoOnrampAndInitialize()`. React Native requires 0.82.0 or later, explicit onramp enablement and dynamic frameworks on iOS. The Expo and bare examples install 0.85.1. Specify the Stripe React Native SDK version explicitly when using Expo because the bundled version can be too old (lines 169–178, 355–399).
- Set the publishable key, authentication return `urlScheme` and Apple Merchant ID for Apple Pay on `StripeProvider`. At component mount, call `configure()` from `useOnramp()` with the onramp configuration for display name and appearance before making onramp API calls (lines 401–411, 1794–1824).
- Create a scoped `LinkAuthIntent` on the server. On a 404 from the app’s intent endpoint, register the Link user and request the intent again. Web uses `authenticate()` and React Native uses `authorize()`. After consent, keep the OAuth access token on the server and send it in `Stripe-OAuth-Token` on subsequent crypto calls. Refresh expired access with the original refresh token, client credentials and scopes (lines 133–143, 181–185, 319–329, 415–417, 1580–1597, 1831–1850).
- Check `CryptoCustomer` for required KYC and identity steps. Check saved wallets and payment tokens before collecting missing information. Web returns the payment token through a callback. React Native calls `createCryptoPaymentToken()` after collection. Create a headless session with the customer ID, payment token, amount, currencies, network and wallet address (lines 145–159, 187–201, 419–433).
- Refresh the executable quote before expiry. Stripe’s onramp Checkout API returns HTTP 400 for an expired quote. The Go app example separately maps Checkout SDK errors to HTTP 500. The backend returns the session `client_secret` through the `performCheckout()` callback for required actions such as 3DS. A completion screen alone does not establish onchain delivery (lines 161–167, 1279–1285, 1650–1667, 1907–1924).

On November 7, 2026, installation commands generally left server versions open and sample comments recommended the latest private-preview SDK. Both platform sections illustrated `2026-03-25.dahlia` (lines 17–168, 383–388, 467–470, 1919–1928). On December 29, 2026, the guide pins private-preview releases, including Node `23.2.0-alpha.3`, illustrates `2026-12-16.endive` in both sections and explains how the SDK supplies the base API version. Both dates require `crypto_onramp_beta=v2` on all backend Stripe API requests. The changed example does not establish withdrawal of the earlier API version (December lines 17–131, 309–317, 441–444, 1930–1939).

November’s Web install was unversioned and its React Native setup began with `StripeProvider`. December adds Web `@stripe/crypto` 1.1.3 and direct module loading, a React Native 0.82.0 minimum, explicit onramp enablement and iOS dynamic frameworks. Expo users must specify the Stripe React Native SDK version to avoid potentially installing an older bundled release. React Native registration changes from positional arguments to an object, and the sample uses the selected network instead of hardcoding `base` (November lines 207–219, 427–443, 1821–1828, 1891, December lines 169–185, 355–417, 1831–1840, 1902).

November’s server examples read `quote.expires_at`. December reads `transaction_details.quote_expiration` in milliseconds and divides by 1,000 for the app’s `quote_expires_at` in seconds. The clients still refresh absent or expired quotes. Web now checks authentication success and Checkout’s `successful` result. React Native checks for registration and Checkout errors before advancing (November lines 580–584, 1583–1588, 1641–1658, 1821–1828, 1896–1913, December lines 555–560, 1591–1597, 1650–1667, 1831–1838, 1907–1924). These edits document sample behavior and setup without establishing a service rollout or completed delivery.

Evidence — [[raw/stripe-crypto-onramp-embedded-components-quickstart-2026-12-29|Embedded Components onramp quickstart, December 29]] · December 29, 2026 lines 17–131 and 203–317 cover server pins and version headers, 133–201 and 319–433 cover OAuth, client setup and checkout, 435–1565 contain server examples, 1566–1925 contain Web and React Native examples, and 1926–2031 contain build dependencies.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This exact URL was a full Embedded Components headless onramp quickstart in the May 11, 2026 capture. The November 7, 2026 capture is instead a navigation hub for an onramp flow native to an app or website, with a distinct [quickstart](https://docs.stripe.com/crypto/onramp/embedded-components-quickstart.md) URL and separate overview, platform integration, KYC, EU KYC, and error-handling routes. A reader seeking the current quickstart should follow that separate route and verify its current contents. The November hub does not restate the May walkthrough or establish that its API calls were removed, that preview status changed, or that any country or account is eligible.

## November 2026 Embedded Components onramp overview

The distinct November 7 [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] overview describes a purchase flow inside the app or website. Customers sign in or register with Link, consent to use of saved payment methods and wallets, and complete missing KYC, payment or wallet details in the app. Returning customers can choose one-click checkout. For this onramp, the overview calls Stripe the merchant of record, says Stripe handles disputes, and states that the platform has no fraud liability. [Customer flow and features](../../raw/stripe-crypto-onramp-embedded-components-overview-2026-11-07.md#L13-L31)

The payment-method row lists credit and debit cards, Apple Pay, Google Pay and US-only ACH as eligible for instant crypto delivery after KYC completion. It says American Express is accepted only in the EU. The product geography row says US and EU countries and excludes New York, and the currencies and networks are a dated list subject to change. The separately captured same-date Web guide opens with US only excluding New York, while it also describes EU KYC, card-only collection, EUR source currency and a US/EU sandbox network row. Keep the two scopes attributed to their captures. Account-level eligibility and successful delivery remain unverified. [Overview features and geography](../../raw/stripe-crypto-onramp-embedded-components-overview-2026-11-07.md#L21-L56) · [Web opening](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L14-L25) · [EU KYC](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L201-L205) · [EU cards](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L284-L290) · [EU currency](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L334-L338) · [Sandbox row](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L745-L751)

The overview describes a LinkAuthIntent created by the backend, client consent, then server-side access-token retrieval and KYC checks. Purchasing requires a payment token and at least one registered wallet. The backend creates the CryptoOnrampSession using the amount, currencies, network and wallet. The overview gives a high-level backend confirm-and-fulfill description and says the client receives session status and a blockchain transaction ID after fulfillment. The [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Web Embedded Components onramp|Web integration guide]] gives the explicit browser `performCheckout` callback contract for calling Checkout and returning the client secret, followed by server webhook tracking of asynchronous onchain delivery. [Overview integration](../../raw/stripe-crypto-onramp-embedded-components-overview-2026-11-07.md#L65-L81) · [Web Checkout](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L390-L427) · [Web fulfillment](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-2e93c5b6c0-2026-11-07.md#L957-L963)

## May 2026 headless quickstart

The retained May guide describes a Link OAuth and custom UI flow, with web `@stripe/crypto`, React Native `@stripe/stripe-react-native`, and linked iOS/Android sample apps. Its code is an illustrative Node server and React client, not an executed onramp transaction or a current SDK contract. The separate May [[source-stripe-crypto-onramp-embedded-components-integration|integration guide]] described Embedded Components as private preview, US only excluding New York, and requiring completed onboarding even in sandbox; those are historical qualifications, not November-verified access rules.

### Server flow in the May guide

1. The May guide requires backend Stripe API requests to carry `Stripe-Version: 2026-03-25.dahlia;crypto_onramp_beta=v2`. Its server creates a `LinkAuthIntent` and, after client consent, exchanges it for an OAuth access token. Store that token on the backend and send it in `Stripe-OAuth-Token` on subsequent crypto API calls; do not expose it to the client. Refresh expired access tokens with the Link token endpoint and client credentials.
2. Retrieve the CryptoCustomer to inspect KYC and verification status; list ConsumerWallets and PaymentTokens to decide whether wallet registration or payment-method collection is needed. These checks and setup steps are gates in the dated guide, not proof that a particular customer passes them.
3. Create a `CryptoOnrampSession` with `ui_mode: headless`, the authorized `crypto_customer_id`, a `payment_token`, amount, currencies, network, and wallet address. Refresh an executable quote before expiry: the guide warns checkout with an expired quote returns HTTP 400.
4. The backend calls the checkout API and returns `client_secret` for the client SDK to handle any required step such as 3DS. A created session, returned secret, or UI completion step does not by itself prove authorization, crypto delivery, or settlement.

### Client flow in the May guide

The narrated client sequence is Link authentication, conditional KYC and identity verification, wallet registration, payment-method collection, then checkout. It calls `authenticate()` with a server-created auth intent and keeps the resulting `crypto_customer_id` on the backend. It rechecks customer status after `submitKycInfo()` or `verifyDocuments()`, registers a wallet with `registerWalletAddress()`, and uses `collectPaymentMethod()` if no stored payment token is available. The example calls `performCheckout(sessionId, fetchClientSecret)` and refreshes an expired quote. The React sample's final “Transaction complete” UI text is sample state, not independently verified payment or delivery.

## November 2026 Embedded Components onramp quickstart

The separate November 7 quickstart illustrates a minimal Web and React Native [[stripe-crypto-onramp#Embedded Components (Headless) Mode|headless onramp]]. Its prose requires the `crypto_onramp_beta=v2` flag for backend Stripe API calls and shows `2026-03-25.dahlia;crypto_onramp_beta=v2`. The Node fixture instead appends the flag to `Stripe.API_VERSION`, and examples such as Ruby use the binding's beta-registration method. Read the version in the prose and the version configuration in each fixture at their respective scopes. [Version guidance](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L163-L169) · [Node configuration](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L465-L474) · [Ruby configuration](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L619-L623)

### Link, identity and payment

Create a scoped LinkAuthIntent on the server. The quickstart treats a 404 from its app endpoint as the no-Link-account branch. Web uses `authenticate(authIntentId, callback)`; React Native uses `authorize(authIntentId)`. The React Native sample advances only after `Consented` and a returned customer ID. Set up React Native with a publishable key and return `urlScheme` in `StripeProvider`, and supply the Apple Merchant ID for Apple Pay. Call the `useOnramp()` configuration method at component mount before onramp API calls. [Web flow](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L215-L223) · [React Native setup and auth](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L427-L447) · [React Native fixture](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L1784-L1839)

The backend exchanges the consented intent and uses the OAuth access token server-side in `Stripe-OAuth-Token`. On expiry the prose says to refresh with the returned refresh token, OAuth client credentials and original scopes. Several code fixtures re-exchange the intent in individual handlers, including the Node customer, wallet and token handlers. This illustrates request assembly separately from the prose's token storage guidance. [OAuth prose](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L171-L181) · [Node handlers](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L496-L550)

Retrieve CryptoCustomer for KYC and identity status, recheck after completing the needed steps, and list wallets and payment tokens before collecting new data. Register a wallet for the chosen network if needed. Web collection passes a `cryptoPaymentToken` to the callback. React Native shows `collectPaymentMethod()` followed by the separate `createCryptoPaymentToken()` call. [Backend checks](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L183-L197) · [Web collection](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L1590-L1623) · [React Native collection](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L1841-L1876)

### Quote expiry and Checkout

Create the session server-side with `ui_mode: headless`, customer, payment token, amount, currencies, destination network and wallet. Keep the server OAuth access token separate from the session `client_secret` returned to the SDK's `performCheckout` callback for actions such as 3DS. Refresh an expired quote through the session quote operation. The prose documents upstream Checkout HTTP 400 on an expired quote. The Go fixture's app wrapper writes HTTP 500 for Checkout SDK errors, which describes its own handler response. The Node fixture sends online mandate acceptance, time, IP and user agent; the separate [[source-stripe-crypto-onramp-embedded-components-integration#Headless session Checkout API|Checkout endpoint reference]] describes its request field scope. The UI examples advance to a completion step and provide no observed payment or onchain delivery. [Checkout and quote prose](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L195-L205) · [Node fixture](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L552-L614) · [Go response wrapper](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L1245-L1284) · [React Native checkout UI](../../raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07.md#L1878-L1914)

## Crypto Consumer Wallet API object

The [2026-11-07 Consumer Wallet object reference](https://docs.stripe.com/api/crypto/consumer_wallets/object) describes a `crypto.consumer_wallet` with an ID, `livemode`, blockchain `network`, `wallet_address`, and a boolean `verified_ownership` indicating whether ownership has been verified. The test-mode Ethereum fixture omits `verified_ownership` and uses an address placeholder. It supplies no default for an omitted field or wallet verification procedure (API lines 9–17, 19–31, 72–76).

The November REST object's network enum includes `celo` and has no `xrpl` entry (API lines 30–70). See the separate historical May Web `CryptoNetwork` type under [[stripe-crypto-onramp#Embedded Components (Headless) Mode]]. The object enum does not establish a Web SDK change, regional support, KYC completion, or eligibility for individual transactions.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 Android EU onramp KYC and wallet ownership]] — Dated Android EU customer verification and wallet ownership.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 Web EU onramp KYC and wallet ownership]] — Dated Web EU customer verification and wallet ownership.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 iOS EU onramp KYC and wallet ownership]] — Dated iOS EU verification and wallet ownership flow.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 React Native EU onramp KYC and wallet ownership]] — Dated React Native EU customer verification and wallet ownership.

## Delete a Crypto Customer Payment Token API

The separate [2026-11-07 Delete API reference](https://docs.stripe.com/api/crypto/payment_tokens/delete) documents `DELETE /v1/crypto/customers/:id/payment_tokens/:payment_token_id`. Both the Crypto Customer ID and its Payment Token ID are required. Success returns an empty object (`{}`). The request fixture uses a secret key and `2026-10-28.endive` (Delete API lines 5–15, 17–32).

The [[raw/stripe-api-crypto-payment-tokens-2026-11-07|Payment Tokens family]] defines the token as a read-only representation of a PaymentMethod for onramp transactions (line 17). The deletion reference concerns that customer-scoped token. It does not establish underlying PaymentMethod deletion or Link OAuth revocation.

## Detail locators

- [[raw/stripe-crypto-onramp-embedded-components-2026|May 11, 2026 full quickstart]]: overview and version header lines 6–28; server OAuth, setup, session, quote and checkout narration lines 30–64; client sequence lines 76–96; Node/React examples lines 103–526.
- The May [[source-stripe-crypto-onramp-embedded-components-integration|integration source]] and its May raw lines 14–24 provide the dated private-preview and US-excluding-New-York context. The November hub does not update those claims.

## Executable quote refresh API

The separate [2026-11-07 Refresh reference](https://docs.stripe.com/api/crypto/onramp_sessions/quote) documents `POST /v1/crypto/onramp_sessions/:id/quote` to refresh an executable quote on an existing session. The required input is the session ID and the return is a `CryptoOnrampSession`. The `2026-10-28.endive` fixture shows `livemode: false`, `status: quote_ready`, fees and no transaction ID. It does not show payment completion or the full state transition (Refresh API lines 5–15, 17–64, 66–73).

The same-date [[raw/stripe-api-crypto-onramp-sessions-object-2026-11-07|Session object reference]] lists `initialized`, `rejected`, `requires_payment`, `fulfillment_processing`, and `fulfillment_complete` at lines 83–84, with no `quote_ready` entry. The two captures leave the broader state contract unresolved. For display estimates before opening the widget, see [[stripe-crypto-onramp#Quotes API]].

## Related

- [[stripe]]; [[stripe-crypto-onramp]]; [[source-stripe-crypto-onramp-embedded-setup]]

## Related raw API references

The following links record the scope of the earlier hub review. Under S33, the November overview, quickstart, and exact platform-specific bodies received their own review. The reviewed summary routes appear below.

The [[raw/stripe-crypto-onramp-embedded-components-2026-11-07|November 7, 2026 same-URL hub]] is navigation only. The linked pages below were not reviewed as factual evidence in this update:

- [Embedded Components overview](https://docs.stripe.com/crypto/onramp/embedded-components-overview.md)
- [Embedded Components quickstart](https://docs.stripe.com/crypto/onramp/embedded-components-quickstart.md)
- [Platform integration guide: Web, React Native, Android, iOS](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md)
- [KYC integration guide](https://docs.stripe.com/crypto/onramp/kyc-integration-guide.md)
- [EU KYC integration guide](https://docs.stripe.com/crypto/onramp/eu-kyc-integration-guide.md) — a content route, not evidence of EU eligibility
- [Error handling guide](https://docs.stripe.com/crypto/onramp/embedded-components-error-handling-guide.md)

- [[raw/stripe-api-crypto-consumer-wallets-list-2026-11-07|List Crypto Customer Consumer Wallets]] — separate endpoint reference

- [[source-stripe-crypto-onramp-embedded-components#November 2026 Embedded Components onramp overview]] — Headless overview, platform paths, requirements and regional scope.

- [[source-stripe-crypto-onramp-embedded-components#November 2026 Embedded Components onramp quickstart]] — November headless quickstart setup and distinct platform navigation.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Android Embedded Components onramp]] — Dated Android coordinator, verification, wallet and checkout guide.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 iOS Embedded Components onramp]] — Dated iOS coordinator, Apple Pay and checkout boundaries.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 React Native Embedded Components onramp]] — Dated React Native authorization, KYC, payments and checkout callbacks.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Web Embedded Components onramp]] — Dated Web authentication, KYC, checkout and fulfillment boundaries.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 Android EU onramp KYC and wallet ownership]] — Dated Android EU customer verification and wallet ownership.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 iOS EU onramp KYC and wallet ownership]] — Dated iOS EU verification and wallet ownership flow.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 React Native EU onramp KYC and wallet ownership]] — Dated React Native EU customer verification and wallet ownership.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 Web EU onramp KYC and wallet ownership]] — Dated Web EU customer verification and wallet ownership.

## Raw Sources

- [[raw/stripe-crypto-onramp-embedded-components-quickstart-2026-12-29|December 29, 2026 · Embedded Components onramp quickstart]]

- [[raw/stripe-api-crypto-consumer-wallets-object-2026-11-07|2026-11-07 Crypto Consumer Wallet object API reference]]
- [[raw/stripe-api-crypto-onramp-sessions-quote-2026-11-07|2026-11-07 Refresh an executable quote API reference]]
- [[raw/stripe-api-crypto-payment-tokens-delete-2026-11-07|2026-11-07 Delete a Crypto Customer Payment Token API reference]]
- [[raw/stripe-crypto-onramp-embedded-components-2026|May 11, 2026 headless quickstart]]
- [[raw/stripe-crypto-onramp-embedded-components-overview-2026-11-07|Embedded Components onramp product overview]]
- [[raw/stripe-crypto-onramp-embedded-components-quickstart-2026-11-07|November 2026 Embedded Components onramp quickstart]]
