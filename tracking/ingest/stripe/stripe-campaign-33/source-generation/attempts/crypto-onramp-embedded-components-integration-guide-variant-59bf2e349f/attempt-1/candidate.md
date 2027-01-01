---
title: "Stripe — Crypto Onramp: Embedded Components Integration Guide"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide"
raw_files:
  - "stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md"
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

## November 2026 React Native Embedded Components onramp

The November 7 React Native [[stripe-crypto-onramp#Embedded Components (Headless) Mode|Embedded Components]] guide requires private-preview onboarding before even sandbox API calls. It lists both feature gates, Link, Stripe-provisioned OAuth credentials and trusted-app registration. Enable ACH Direct Debit in the default payment method configuration when collecting bank accounts. It specifies React Native SDK 0.82.0 or later for the documented wallet and checkout flow. The onramp dependency is omitted by default. Opt in through the Android Gradle property, iOS pod or Expo plugin setting, as appropriate. Initialize `StripeProvider` and call `configure` from `useOnramp()` before onramp API calls. [Prerequisites and setup](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L14-L136)

The opening limits availability to US users excluding New York. Separate EU passages add KYC fields such as `nationalities` and `birthCountry`, specify card-only payments and EUR source currency, and include a US/EU sandbox row for USDC on Ethereum. Those passages leave broader EU account and live eligibility unresolved. [Opening](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L14-L27) · [EU KYC](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L447-L451) · [EU cards](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L627-L633) · [EU currency](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L823-L827) · [Sandbox table](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L1049-L1055)

### Platform Pay, Link and identity

Call `collectPaymentMethod('PlatformPay', params)` for Apple Pay or Google Pay, including before registration or authorization in the documented SDK version. Link card and bank collection still require authentication. Check wallet support before presenting it. `countryHint` selects the onramp merchant of record before the KYC region is established and defaults the pre-authentication flow to the US when absent. The established KYC region takes precedence, and the wallet's `merchantCountryCode` has its own setting. Review the optional wallet details and collect missing values. For L0 submit confirmed first name, last name and address. Email and phone serve registration or forms. Wallet collection itself does not charge the customer. Recollect the wallet if token creation reports a Platform Pay account change. [Collection and sequence](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L182-L237) · [Wallet contact fields](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L784-L801) · [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 React Native Embedded Components onramp error handling|React Native error handling]]

Display Link terms, the privacy policy and the approved registration disclosure. Invoke `registerLinkUser` after the customer takes the specified registration action. Both new and returning customers authorize a backend-created LinkAuthIntent requesting `kyc.status:read` and `crypto:ramp`. After consent the backend retrieves the access token, uses it in `Stripe-OAuth-Token`, and keeps OAuth tokens off the client. Check CryptoCustomer verification state. The SDK uses `attachKycInfo` for collection, `presentKycInfoVerification` for review or an address update, and `verifyIdentity` for required documents. The backend polls asynchronous document results. Register or reuse a valid wallet before creating the payment token. [Registration and authorization](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L301-L383) · [KYC](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L402-L584) · [Wallet registration](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L586-L624)

### Checkout, delivery and test scope

Create the headless session on the backend with the payment token, wallet, network and purchase inputs. The client example uses one amount direction, a singular `destinationNetwork` to pin the network, and `destinationNetworks` when `walletAddress` is set. The REST example pins `2026-10-28.endive;crypto_onramp_beta=v2`. An HTTP 400 with `crypto_onramp_missing_document_verification` can still occur within the customer's tier limit; for L0, complete L1 then L2 and retry creation after verified L2. [Session setup](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L799-L883) · [Identity challenge](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L1309-L1317)

Use `performCheckout` and its backend callback to invoke Checkout and return `client_secret`. The callback can repeat for next actions such as 3DS. A direct call outside it can appear successful in sandbox, and the guide requires a successful `performCheckout` result to finalize client checkout. ACH can require collecting and sending `mandate_data` on a later call. The client example shows a success message after payment. For onchain delivery confirmation, use the separate server-side `crypto.onramp_session.updated` webhook to track `fulfillment_processing` → `fulfillment_complete` after checkout. The webhook is sent for status changes after creation, with no event on creation. The session starts at `initialized` and can pass through `requires_payment`; a blocked session becomes `rejected`. [SDK checkout](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L885-L935) · [Delivery webhook](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L1261-L1269)

The separate secret-only quote is informational and defaults to USD 100 if amount is omitted. Both environments require trusted-app registration and the troubleshooting guide checks bundle or package identity and device attestation. An `Unrecognized request URL` 404 may indicate missing onboarding or feature gates. The sandbox permits simulators and caps purchases at USD 100. A quoted crypto amount may differ from simulated execution. Live tests require physical devices, live keys, real charges and real KYC. [Quote](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L937-L985) · [Troubleshooting](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L1001-L1019) · [Testing](../../raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07.md#L1057-L1102)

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
- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-variant-59bf2e349f-2026-11-07|React Native Embedded Components onramp integration guide]]

## Related raw API references

- [[raw/stripe-crypto-onramp-embedded-components-integration-guide-2026-11-07|November 7 platform variant index]] — navigation only; the linked variant bodies were not captured in this job.
- [Web](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=web)
- [React Native](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=react-native)
- [Android](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=android)
- [iOS](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md?platform=ios)
