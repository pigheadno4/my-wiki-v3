---
title: "Stripe Fiat-to-Crypto Onramp"
type: concept
category: technology
tags: [stripe, crypto, onramp, fiat-to-crypto, kyc, dapp]
---

## Overview

Stripe's fiat-to-crypto onramp enables customers to purchase and exchange cryptocurrencies directly within a merchant's platform or decentralized application (Dapp). Stripe acts as **merchant of record**, assuming full liability for fraud and disputes, handling KYC verifications, regulatory requirements, and sanctions screening.

Customer payment methods, KYC data, and wallet information are saved with Stripe, reducing friction for repeat onramp sessions.

## Integration Modes

| Mode | Dated availability evidence | Use case and guide coverage |
| --- | --- | --- |
| **Stripe-hosted** | May 11, 2026: public preview; application for access | No-code redirect to `crypto.link.com`; amount, currency and network customization |
| **Embedded** (iframe widget) | May 11, 2026: public preview; application for access | Onramp API in a website or mobile webview; branding and parameter customization |
| **Embedded components** (headless SDK) | The May 11 overview described private preview with separate signup. The November 7 and December 29 Android, iOS, React Native and Web guides require onboarding for the private preview even in a sandbox and limit users to the US excluding New York. Separate EU instructions leave actual EU availability unresolved. | The May guide covers Web, React Native, Android and iOS with custom UI through SDK and API. The November hub points to platform guides. The November 7 and December 29 [[source-stripe-crypto-onramp-embedded-components#December 29, 2026 · Embedded Components onramp quickstart|quickstart]] captures both cover Web and React Native. See the [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (React Native)|React Native guide]] for the captured instructions. |

> [!warning] Contradiction
> The May overview assigns preview status separately to each mode. The November 7 overview collapses availability to a single `Public preview` cell and omits the separate mobile signup; the November Embedded Components hub gives navigation, not an access statement. That cell does not prove mobile public-preview access or any account's eligibility. See [[source-stripe-crypto-onramp]].

## Access

To access the onramp, the May and November 2026 overview and Stripe-hosted guides require a Stripe account, an application at `dashboard.stripe.com/crypto-onramp/get-started`, and approval before sandbox/test development. Stripe says it reviews **most** applications within 48 hours, then notifies applicants of approval or a request for more information; neither the timing nor access is established for a particular account. Constructing a frontend redirect URL without a Stripe account is a separate code-path statement and does not waive onramp approval or prove a transaction can complete.

## Stripe-Hosted Currency Snapshot (US + EU, May/November 2026)

ETH, ETH (Base), SOL, POL, MATIC, BTC, AVAX, XLM, USDC (Ethereum/Solana/Polygon/Avalanche/Base/Stellar)

**Geo restrictions in the May and November 2026 Stripe-hosted guides, with available currencies expressly subject to change**:

- XLM, USDC (Stellar/Avalanche/Polygon): not in New York
- ETH (Base), MATIC, AVAX, USDC (Solana/Polygon/Avalanche/Base): not in EU

These document snapshots do not establish current asset, country, or account eligibility.

## Stripe-Hosted: Two Customization Paths

| Path | Requirements | Capability |
| --- | --- | --- |
| Generate redirect URL (frontend) | May 11, 2026 hosted guide: no Stripe account needed to construct the URL; onramp use still requires an account, application and approval, including sandbox access | Light customization; no branding |
| Mint session with redirect URL (backend) | Stripe account + API | Full customization incl. wallet address; branding |

Frontend scripts must load from Stripe domains (`js.stripe.com`, `crypto-js.stripe.com`) — never bundle or self-host (PCI requirement).

Session API: `POST /v1/crypto/onramp_sessions` → `redirect_url`, `client_secret`, `transaction_details`.

## Embedded Integration (dated Node/React and November variants)

The May 11, 2026 quickstart shows Node/Express creating an `OnrampSession` with a custom `Stripe.StripeResource` extension and returning `clientSecret`. Its browser example uses `@stripe/crypto` and `@stripe/stripe-js`, calls `loadStripeOnramp` with the publishable key, then mounts an iframe using the client secret. The client sends sample `transaction_details` (`destination_currency`, `destination_exchange_amount`, `destination_network`); the server separately reads `customer_ip_address` from its request. These are passed sample fields, not a complete schema showing universal requiredness. The shown `usdc`, `13.37`, and `ethereum` values are sandbox examples.

The November 7 capture adds alternative Ruby, Python, PHP, Go, .NET and Java server snippets and a direct browser-script variant. For that script variant, Stripe instructs loading its Stripe.js and crypto-js scripts from Stripe domains, without bundling or self-hosting them. The React package path remains separately documented. `onramp_ui_loaded` means the UI loaded and `onramp_session_updated` reports a session status change; neither alone proves payment finality or crypto delivery. See [[source-stripe-crypto-onramp-embedded-quickstart]].

> [!warning] Contradiction
> Both dated quickstarts call the onramp API limited beta and say official libraries lack built-in endpoint support, while the November page also shows Java `client.v1().crypto().onrampSessions().create(params)` and a .NET `OnrampSessionService`. The May Node custom extension is a historical example; this page does not verify which SDK versions implement those other snippets or merchant access.

- [[source-stripe-api-crypto-onramp-sessions-create]] — 2026-11-07 Create REST reference for widget session setup, geographic rejection and editable versus locked inputs.

- [[source-stripe-crypto-onramp-embedded-setup#November 2026 embedded crypto onramp widget overview]] — Embedded widget use cases, integration surfaces and dated availability.

- [[source-stripe-crypto-onramp-upgrade-onramp-integration#November 2026 legacy crypto onramp beta integration upgrade]] — Dated legacy beta onramp upgrade and separate current session paths.

## Session Lifecycle States

The embedded-widget guide lists `initialized`, `rejected`, `requires_payment`, `fulfillment_processing` and `fulfillment_complete`. `fulfillment_processing` means payment completed **but crypto has not yet been delivered**; `fulfillment_complete` means delivery is confirmed. See [[source-stripe-crypto-onramp-embedded-setup]] for the dated state descriptions.

## Quotes API

The 2026-05-11 and 2026-11-07 [embedded guide captures](https://docs.stripe.com/crypto/onramp/embedded) print `GET /v1/crypto/onramp/quotes`. The 2026-11-07 [Quotes REST family](https://docs.stripe.com/api/crypto/onramp_quotes) lists `GET /v1/crypto/onramp_quotes`. Keep the guide and REST paths source-scoped. See [[source-stripe-crypto-onramp-embedded-setup#Quotes, events and errors]] for provenance and [[source-stripe-api-crypto-onramp-quotes-retrieve]] for the Retrieve reference.

- [[source-stripe-crypto-onramp-embedded-components-error-codes#November 2026 Embedded Components onramp REST errors]] — The November REST error catalog prints the quote endpoints for its no-beta, v1 beta and v2 beta cases.

- [[source-stripe-crypto-onramp-upgrade-onramp-integration#November 2026 legacy crypto onramp beta integration upgrade]] — Dated legacy beta onramp upgrade and separate current session paths.

For estimated conversions, `GET /v1/crypto/onramp_quotes` accepts either `source_amount` or `destination_amount`. The quote example lists network and transaction fees separately. With a destination amount, specify one destination currency and one network. Accounts that joined the pilot before general availability and omit an onramp beta version must use `GET /v1/crypto/onramp/quotes` with `source_exchange_amount` or `destination_exchange_amount`. Responses use the v1 names too. For those accounts, the underscore route returns HTTP 400 with `crypto_onramp_quote_incorrect_route`. See [[source-stripe-crypto-onramp-embedded-setup#December 29, 2026 · Set up an Embedded onramp integration|December 29 guide]].

- [[source-stripe-api-crypto-onramp-quotes-object]] — 2026-11-07 quote object reference for per-network amounts, settlement speed and the network prose/example mismatch.
- [[source-stripe-api-crypto-onramp-quotes-retrieve]] — 2026-11-07 REST Retrieve reference for the underscore endpoint, quote inputs, fee-inclusive totals, settlement speeds, and currency documentation qualifications.

- [[source-stripe-crypto-onramp-fee-subsidization#November 2026 onramp fee subsidization]] — Onramp fee subsidy, quote and checkout scope.

## Sandbox Test Values

OTP: `000000` | SSN: `000000000` | Address line 1: `address_full_match` | Card: `4242424242424242`

## Payment Methods and Delivery

- The [[source-stripe-crypto-onramp-embedded-setup#December 29, 2026 · Embedded onramp|December 29 embedded widget overview]] lists credit and debit cards. Contact Stripe sales to enable Apple Pay. For the separate Web Embedded Components integration, bank account collection requires ACH Direct Debit in the default payment method configuration. For ACH, pass `mandate_data` and collect the user’s IP address and user agent.
- The widget overview describes eligibility for instant delivery after KYC for supported methods. For Web Embedded Components, a successful `performCheckout` confirms the payment step. Confirm on-chain delivery separately when the session reaches `fulfillment_complete`.
- Returning users: faster checkout via [[stripe-link]] consumer account

The widget overview describes webhooks on status changes. For Web Embedded Components, Stripe sends `crypto.onramp_session.updated` for changes after creation. There is no creation event. Track the transition from `fulfillment_processing` to `fulfillment_complete` on the server. A blocked session moves to `rejected`.

The 2026-11-07 Create Session REST reference describes `instant` (default) as delivery when payment is confirmed and `standard` as delivery when payment settles. See [[source-stripe-api-crypto-onramp-sessions-create#Settlement speed]].

## Embedded Components (Headless) Mode

The May 11, 2026 [[source-stripe-crypto-onramp|overview]] and [[source-stripe-crypto-onramp-embedded-components-integration|integration guide]] described Embedded Components as **private preview**; the integration guide scoped it to US users excluding New York, distinct from the embedded iframe's May US/EU scope excluding Hawaii. It describes a custom headless UI, while the May [[source-stripe-crypto-onramp-embedded-components|quickstart]] documents Link OAuth for the authenticated flow. The November 7 same-URL hub instead routes to a distinct quickstart, platform guides and an EU KYC guide; it states no current preview or regional eligibility. The November [[source-stripe-crypto-onramp-kyc-integration|KYC guide]] addresses EU customers' additional identifier and attestation requirements and allows mobile Apple Pay or Google Pay collection before Link authentication, while token creation still requires authentication and minimum identity submission.

> [!warning] Contradiction
> The May integration guide's US-only, excluding-New-York scope and the November KYC guide's EU-customer note leave present regional scope unresolved. The earlier hub review retained the EU KYC link as navigation. The four separately reviewed November platform bodies are linked in this section. Neither source proves EU merchant eligibility, current preview access or a particular account's authorization; check the current variant and account access before applying either dated regional statement.

| | Embedded (iframe) | Embedded Components (headless) |
| --- | --- | --- |
| Auth | Session `client_secret` | Link OAuth → `crypto_customer_id` |
| SDK | `loadStripeOnramp` | `loadCryptoOnrampAndInitialize` |
| API version | Standard | Backend requests require `crypto_onramp_beta=v2` in `Stripe-Version`. The server adds the flag to the private-preview SDK’s API version. The November 7 quickstart example used `2026-03-25.dahlia` and the [[source-stripe-crypto-onramp-embedded-components#December 29, 2026 · Embedded Components onramp quickstart|December 29 quickstart]] uses `2026-12-16.endive`. React Native REST examples changed from `2026-10-28.endive` to `2026-12-16.endive` on the same dates. These examples do not establish a minimum version. |

**Customer setup sequence**: The May 2026 guide depicted auth → KYC → identity verification → wallet → payment method → checkout. For the November 2026 iOS, Android, and React Native **Apple Pay or Google Pay** path, payment-method collection may occur before Link registration/authentication and KYC submission; it is not KYC approval or a purchase. Complete registration or authentication and submit minimum identity information before `createCryptoPaymentToken`. L0/L1 verification is asynchronous: check CryptoCustomer until no verification remains pending before creating an onramp session, which otherwise returns HTTP 400. This KYC guide does not generalize pre-auth collection to other payment methods.

**May Web SDK method examples**: `registerLinkUser()`, `authenticate()`, `submitKycInfo()`, `verifyDocuments()`, `registerWalletAddress()`, `collectPaymentMethod()`, `performCheckout()`. React Native, Android, and iOS use their own platform methods; see the platform locators in [[source-stripe-crypto-onramp-embedded-components-integration]].

**KYC tiers in Embedded Components.** L0 (name/phone/email/address as customer information), L1 (+ DOB/SSN) and L2 (+ photo ID/selfie). For a US customer with rejected L1, check L2 fallback eligibility before collecting KYC again. The December 29 Android, [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (iOS)|iOS]], React Native and [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (web)|Web guides]] allow eligible customers who passed address validation to proceed to identity verification after their first failed L1 attempt. After the L2 flow, retrieve the CryptoCustomer again and confirm verified L2 before retrying session creation. The May 2026 guide required L0 submission before payment-method collection. The November guide permits Apple Pay or Google Pay collection before Link authentication/KYC on iOS, Android and React Native, while registration/authentication plus minimum identity submission are still required before `createCryptoPaymentToken`. Wallet phone/email go to Link registration, not `attachKYCInfo`. KYC name/address go to that API. L0/L1 verification is asynchronous — poll before session creation. When document collection is available and pending verification has finished, use `verifyIdentity` for L2 or `verifyDocuments` on the web. Completing the SDK flow submits documents. The back end must retrieve the CryptoCustomer using `customerId` and wait for the `tier: "l2"` entry in `kyc_tiers` to show `verification_status` of `verified`. A current tier can be pending/rejected and must not be read as verified. A failed L0 can be superseded by completed L1. Session creation returns 400 on pending verification. Minimum-identity, L1 and L2 error codes require their distinct step-up paths. L2 can also be required by risk rules below a tier's amount limit. See [[source-stripe-crypto-onramp-kyc-integration]] and the [[source-stripe-crypto-onramp-kyc-integration#December 29, 2026 · Integrate the KYC tier system for the Embedded Components onramp|December 29 guide]].

> [!warning] Contradiction
> The May L0-before-payment-method rule conflicts with the November mobile Platform Pay sequencing. The November minimum-identity error means missing submission, not necessarily failed L0 verification. Payment-method collection is not token creation, KYC approval, session creation or purchase.

**Session**: `ui_mode: 'headless'` + `crypto_customer_id` + `payment_token`. In the May Web ACH checkout path, pass `mandate_data` and collect the user's IP address and user agent. In the May React Native, Android, and iOS ACH paths, the API may report missing `mandate_data`; collect acceptance and send it on a later checkout call if required. Refresh an expired quote before retrying when indicated.

**Access tokens.** After consent the back end obtains an access token and, when issued, a refresh token. Keep both on the server. Use the access token in `Stripe-OAuth-Token` for onramp requests. The refreshed access token expires in one hour. Store the new refresh token securely for the next refresh.

**May Web `CryptoNetwork` type (13 enum values)**: bitcoin, ethereum, solana, polygon, stellar, avalanche, base, aptos, optimism, worldchain, xrpl, sui, tempo. This list alone does not establish current account, region, mode, or currency-network eligibility; the May iOS livemode table is separate.

`@stripe/stripe-react-native@0.73.0` adds `tempo` to its `CryptoNetwork` enum, providing package-level evidence that the React Native wrapper exposes the network. This does not by itself prove account, country, currency, or production eligibility.

**`performCheckout` last_error codes**: `action_required` (3DS — retry), `missing_kyc`, `missing_document_verification`, `charged_with_expired_quote`, `missing_consumer_wallet` (all retriable); `transaction_limit_reached`, `location_not_supported`, `transaction_failed` (terminal — do not retry).

- [[source-stripe-crypto-onramp-embedded-components#Crypto Consumer Wallet API object]] — 2026-11-07 wallet object reference for address, network, and ownership verification status.
- [[source-stripe-crypto-onramp-embedded-components-integration#Headless session Checkout API]] — 2026-11-07 Checkout REST reference with headless session, mandate field and fulfillment fixture scope.
- [[source-stripe-crypto-onramp-embedded-components#Executable quote refresh API]] — 2026-11-07 REST reference for executable session quote refresh and the scope of its `quote_ready` fixture.
- [[source-stripe-api-crypto-onramp-transaction-limits-object]] — 2026-11-07 limit object reference for currency coverage by prior transaction region and remaining amounts by payment method and speed.
- [[source-stripe-api-crypto-onramp-transaction-limits-retrieve]] — 2026-11-07 Retrieve REST reference for remaining limits, optional query inputs and the versioned request example.
- [[source-stripe-crypto-onramp-embedded-components#Delete a Crypto Customer Payment Token API]] — 2026-11-07 REST deletion reference for customer-scoped onramp Payment Tokens.

- [[source-stripe-crypto-onramp-embedded-components-error-codes#November 2026 Embedded Components onramp REST errors]] — Dated onramp error codes, affected endpoints and remedies.

- [[raw/stripe-crypto-onramp-embedded-components-error-handling-guide-2026-11-07]] — November Embedded Components onramp error handling platform selector.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Android Embedded Components onramp error handling]] — Dated Android onramp error handling and platform-specific recovery.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 React Native Embedded Components onramp error handling]] — Dated React Native onramp error classes and platform-specific recovery.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Web Embedded Components onramp error handling]] — Dated Web onramp errors and platform-specific recovery.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Android Embedded Components onramp]] — Dated Android coordinator, verification, wallet and checkout guide.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 iOS Embedded Components onramp]] — Dated iOS coordinator, Apple Pay and checkout boundaries.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 React Native Embedded Components onramp]] — Dated React Native authorization, KYC, payments and checkout callbacks.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 Web Embedded Components onramp]] — Dated Web authentication, KYC, checkout and fulfillment boundaries.

- [[source-stripe-crypto-onramp-embedded-components#November 2026 Embedded Components onramp overview]] — Headless overview, platform paths, requirements and regional scope.

- [[source-stripe-crypto-onramp-embedded-components#November 2026 Embedded Components onramp quickstart]] — November headless quickstart setup and distinct platform navigation.

- [[raw/stripe-crypto-onramp-eu-kyc-integration-guide-2026-11-07]] — November EU onramp KYC platform selector.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 Android EU onramp KYC and wallet ownership]] — Dated Android EU customer verification and wallet ownership.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 iOS EU onramp KYC and wallet ownership]] — Dated iOS EU verification and wallet ownership flow.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 React Native EU onramp KYC and wallet ownership]] — Dated React Native EU customer verification and wallet ownership.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 Web EU onramp KYC and wallet ownership]] — Dated Web EU customer verification and wallet ownership.

- [[source-stripe-crypto-onramp-fee-subsidization#November 2026 onramp fee subsidization]] — Onramp fee subsidy, quote and checkout scope.

- [[source-stripe-crypto-onramp-kyc-integration#November 2026 onramp KYC step-up and failure recovery]] — Dated onramp KYC outcome checks, retry handling and recovery.

## React Native 0.88.1 iOS KYC Address

`presentKycInfoVerification` accepts an address containing null fields. The bridge no longer requires every value to be a string before calling the per-field KYC mapper. This removes an input-format error, not a verification requirement. See [[source-github-stripe-react-native]].

## React Native 0.87.0 Card Filters and Sign-In

| Onramp payment path | Configure the restriction here |
| --- | --- |
| Link passthrough, iOS and Android | `configure({ ..., linkCardBrandAcceptance })` |
| Google Pay, Android | `configure({ ..., googlePayCardBrandAcceptance })`, separate from enabling Google Pay |
| Samsung Pay, Android | Existing `samsungPay.allowedCardBrands` in configuration |
| Apple Pay, iOS | Existing `applePay.supportedNetworks` at `collectPaymentMethod` time |

For example, `linkCardBrandAcceptance: { filter: PaymentSheet.CardBrandAcceptanceFilter.Allowed, brands: [PaymentSheet.CardBrandCategory.Visa] }` does not restrict Google Pay. The new filters are client-side only and default to all supported brands. Use nonempty, recognized lists: Android's mapper falls back to all if it cannot map any entry; Swift passes the compacted list to native code. Do not assume identical empty-list behavior or rely on these filters for server enforcement.

In the retained demo, Link consent precedes exchange of a flow token and customer ID for a backend session. Optional seamless sign-in stores that session via Keychain and obtains a fresh Link authentication secret on return. This is example orchestration, not payment-method vaulting or a requirement to persist credentials. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## React Native 0.86.0 iOS Onramp Build

The optional `stripe-react-native/Onramp` pod or Expo `includeOnramp` selects StripeCryptoOnramp in Stripe iOS 27.0.0. Use Xcode 26.4+ for this build. With `react_native_post_install`, the exact-tag `stripe_spm.rb` helper enables the Stripe package's `Identity` trait during `pod install` only when the Onramp subspec is present. This is a build dependency, not a new KYC flow or a requirement for every PaymentSheet app. See [[source-github-stripe-react-native]].

## React Native 0.85.0 Additional KYC and Terms

After Link authentication, `useOnramp()` exposes `fulfillKycRequirements()` for additional documents and questionnaire answers, `presentTermsOfServiceIfNeeded()` for partner terms during onboarding, and `presentTermsAndConditionsIfNeeded()` for transaction terms before checkout. KYC returns `Submitted`, `PendingVerification`, or `NotRequired`; **submission does not mean verification has completed**. Terms return `Accepted` or `NotRequired`. Handle cancellation (`Canceled`) separately from failure; the demo's separate handlers do not automatically gate checkout.

Both native bridges implement these methods. Android requires a resumed activity and clears each stored promise after its callback; iOS uses the configured Onramp coordinator on the main actor. The wrapper adds `CryptoNetwork.celo`; Android still delegates string matching to its pinned native SDK, so the enum does not establish end-to-end Celo availability. Both exact-SHA Android supplements and implementation limits are recorded in [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## React Native 0.82.0 Contact Prefill and Country Hint

`Onramp.Configuration.countryHint` accepts an optional merchant-provided ISO alpha-2 country to help merchant-of-record selection before a KYC region is established; the established region takes precedence. The retained iOS configuration mapper forwards it to coordinator creation; Android forwarding appears in comparison hunks, not a complete retained Onramp mapper. This does not establish backend selection rules or eligibility.

Wallet collection may return optional `kycInfo.email`, normalized E.164 `phone` and original `rawPhone`. Request Apple Pay email/phone via `requiredShippingAddressFields`, with name/address via billing contact fields; Google Pay uses `isEmailRequired` and billing-address phone requirements. Samsung contact collection is opt-in via `samsungPay.collectContactInformation` (documented default false). Use phone for registration only after E.164 validation, and rawPhone for display/correction. The iOS KYC input mapper does not submit these three contact fields with `attachKycInfo`. Android contact-return/configuration changes are hunk-level evidence. Collection, contact prefill and KYC submission are distinct operations.

The retained example now prefills name/address and address-update forms, retaining existing fields when a wallet field is absent and asking for review. A separate registration-screen change shows prefill before registration only in comparison hunks; it is not a fully retained/tested integration recipe. Native pins are Android 23.23.0/iOS 26.14.0: do not infer the newer native KYC API or funding-label changes have React Native bindings.

> [!warning] Contradiction
> The 0.82.0 raw changelog retrospectively places the Platform Pay contact-prefill/Samsung note under 0.81.0. The earlier retained 0.81.0 bridge/types lack these additions; the exact 0.81.0 -> 0.82.0 comparison observes them. Preserve both raw attributions, not an unsupported first-release claim. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## React Native 0.75.0 Delta

### React Native 0.77.0 KYC Typing

`KycInfo.idType` accepts `social_security_number` (US SSN), `ca_sin` (Canada SIN), `co_nit` (Colombia NIT), and `ph_tin` (Philippines TIN), with SSN as the documented default. Retained iOS mapping also falls back to SSN for missing/unrecognized strings; Android mappings show the same fallback in comparison hunks. These identifiers do not prove regional merchant access or successful KYC validation. The demo clears the ID number when residence changes and keeps EU-only birthplace/nationality fields separate. Android presenter recreation is a release-note announcement backed by changed hunks, not a full-file or device-tested guarantee. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

### React Native 0.76.0 Wallet Deletion

`useOnramp().deleteWalletAddress(walletId)` deletes a registered wallet from the current Link account and requires an authenticated Link user. Await its `{error?}` result and handle failure before changing local state. The iOS bridge delegates to the native coordinator and maps failure; Android delegation/result handling is visible in comparison hunks, but the complete Android Onramp implementation remains outside the capsule. This is wallet-record deletion, not a crypto transfer or account deletion; propagation, idempotency and retry guarantees are not established.

The retained demo lists wallets through its backend, deletes by ID with its reauthentication wrapper, removes the successful result from local state, and clears selected wallet/challenge state when it matches. That demo retry behavior is not a general SDK retry guarantee. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

`@stripe/stripe-react-native@0.75.0` adds Android Samsung Pay collection through `useOnramp()`. Enable the Onramp module with `StripeSdk_includeOnramp=true`, include Samsung Pay SDK `2.22.00` in the app, and pass `samsungPay.serviceId` to `configure`. Optional fields are `merchantId`, `merchantName`, and `allowedCardBrands`; an omitted or empty brand list uses SDK defaults.

After configuration, call `isSamsungPaySupported()` before offering the option. The retained iOS bridge resolves `false`; Android readiness and setup changes are visible in comparison hunks, while complete Android Onramp implementation files are outside this capsule. This capability is specific to Crypto Onramp and does not establish Samsung Pay support in ordinary PaymentSheet.

```tsx
// Inside a component, after successful Onramp configuration/authentication.
const { isSamsungPaySupported, collectPaymentMethod } = useOnramp();
if (await isSamsungPaySupported()) {
  const result = await collectPaymentMethod('SamsungPay', {
    samsungPay: { currencyCode: 'USD', amount: 100, orderNumber: 'order-123' },
  });
  if (result.error) throw new Error(result.error.message);
  // Continue with token creation and the existing backend/session checkout flow.
}
```

`amount` uses the currency's smallest unit; `orderNumber` must identify the transaction uniquely. Collection alone does not complete checkout. The retained demo uses a fixed collection amount and separately hardcodes its session amount, so it is a flow example rather than a production pricing template.

The release also adds `onrampErrorType` variants `InvalidWalletOwnershipSignatureError`, `WalletOwnershipChallengeExpiredError`, `InvalidWalletOwnershipChallengeError`, `WalletNotFoundError`, and `UnsupportedNetworkError`. Keep generic-error fallback handling and review exhaustive switches. Wallet challenge APIs already existed in `0.70.0`; the new contribution is specific error classification. Native pins advance to Stripe Android `23.16.0` and Stripe iOS `26.7.0`. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

### Android `23.15.0` Samsung Pay Contracts

Native compiled API adds OnrampConfiguration.SamsungPayConfig, samsungPayConfig, samsungPayIsReadyCallback, SamsungPay selection/display types and Available/Unavailable results carrying SamsungPayException. Errors expose a reason, optional native error code and developer/user messages. The release requires the merchant app to supply the Samsung Pay SDK; its version, parameter meanings/defaults and runtime mapping are not established by these declarations because implementation is excluded. This is Crypto Onramp, not ordinary PaymentSheet wallet support. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]]; the React Native integration above has its own evidence/version boundary.

### Android `23.16.0` Wallet Deletion

Experimental `OnrampCoordinator.deleteWalletAddress(walletId: String)` is documented to delete a crypto wallet from the current Link account and requires an authenticated Link user. The retained method delegates to `OnrampInteractor`; compiled signatures expose `OnrampDeleteWalletAddressResult.Completed` and `Failed`, with `Failed.error` as Throwable. Network authorization, deletion propagation, idempotency and retry behavior remain implementation gaps, not inferred guarantees. This concerns registered wallet information, not crypto transfer or account deletion. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

### Android `23.17.0` Module Requirements

The retained Crypto Onramp and Identity Gradle files declare `minSdkVersion 24`; Onramp depends on Identity, which adds MediaPipe Tasks Vision 0.10.35. Guided 3D selfie capture is a release announcement, not a verified flow in the bounded capsule. This does not raise the minimum for every Android payment module. The new changelog labels the API 24 requirement under 23.15.0 retrospectively, absent from the earlier retained builds; exact first implementation release remains unproven. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

### Android `23.18.0` KYC Type Evidence

Compiled API adds `IdType.CanadianSocialInsuranceNumber`, `ColombianTaxIdentificationNumber`, `PhilippinesTaxpayerIdentificationNumber` and `SocialSecurityNumber`, plus `KycInfo.getIdType()` and constructor overloads carrying IdType. Earlier constructors remain present. The inventory does not establish parameter names/defaults, identifier formats, serialization, country eligibility or backend validation; the changed model/request implementations are excluded.

The newer changelog labels these additions under 23.17.1 retrospectively, but the retained 23.17.1 API/notes lacked them. Keep that later label separate from the observed 23.17.1 -> 23.18.0 signature boundary; neither proves the exact first implementation release. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

### Android `23.21.0` Conditional Terms Contracts

Experimental OnrampCoordinator.Presenter adds presentTermsAndConditionsIfNeeded and presentTermsOfServiceIfNeeded. Both document an authenticated Link user; terms and conditions are called before checkout, terms of service during onboarding after authentication. Each delegates to the presenter coordinator and delivers its result through the corresponding OnrampCallbacks hook. Compiled API adds termsAndConditionsCallback/termsOfServiceCallback and OnrampPartnerTermsResult variants Accepted, Cancelled, Failed (Throwable) and NotRequired. These declarations do not establish persistence, version-of-terms matching, retries, enforcement or the complete UI/network flow because those implementations are excluded. Acceptance is not checkout or settlement.

> [!warning] Contradiction
> The 23.21.0 raw changelog moves the KYC addition previously labeled 23.17.1 to 23.18.0 and adds the terms-method note under 23.19.0 retrospectively. The earlier retained API/source lacked these terms methods through 23.20.0; this comparison directly observes their 23.20.0 -> 23.21.0 addition. Preserve both immutable history records and the observed boundary without claiming an exact first implementation release. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

### Android `23.22.0` Wallet Contacts and Pre-Authentication Collection

Release notes announce Google Pay/Samsung Pay collection before Link authentication, while crypto payment-token creation still requires a crypto customer. Wallet collection can return contact-only KycInfo for prefill: email, validated E.164 phone and original rawPhone; these fields are not submitted with KYC. This version-qualified native announcement differs from the older headless setup sequence; collection is not checkout, KYC completion or payment success. The retained coordinator is unchanged, and the changed wallet/interactor/model/request implementations are excluded.

Compiled API directly adds KycInfo contact getters/new constructor overloads (old overloads remain), OnrampConfiguration.countryHint, SamsungPayConfig.collectContactInformation and PlatformPayAccountChangedException with StripeCryptoOnrampError getters. Notes call the error recoverable by repeating wallet collection after an account change; exact detection, defaults, hint validation and error/request mapping are unverified. CryptoNetwork.Celo is newly declared without proving serialized value or eligibility. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]]; do not transfer these findings to a React Native version without bridge evidence.

### Android `23.23.0` Presenter Callback Restoration

OnrampCoordinator now receives OnrampCallbackStore. Builder.build updates it with built callbacks, and createPresenter(activity) calls restore() before building launchers that may synchronously deliver pending results. The prior builder wrote directly to global callback references and the prior createPresenter lacked restoration. The store, lifecycle cleanup and component implementations are excluded, so this is observed caller ordering, not proof of delivery after process death or isolation across coordinators.

The new cumulative changelog labels the reused-coordinator/missing-callback fix under 23.22.0, but the retained 23.22.0 coordinator lacked this code. Preserve the later attribution separately from the observed 23.22.0 -> 23.23.0 boundary. Generated AdditionalKycScreen Compose declarations are added without establishing a new supported merchant KYC API. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

### Android `23.24.0` Restricted KYC and Wallet Labels

Experimental OnrampCoordinator.Presenter adds `fulfillKycRequirements()`, explicitly annotated `@RestrictTo(RestrictTo.Scope.LIBRARY_GROUP)`. Its body delegates to the excluded presenter coordinator; its documentation describes collecting/submitting outstanding KYC requirements and delivery through OnrampCallbacks. This is not a supported general merchant entry point, proof of KYC completion, callback delivery, authentication enforcement or a complete document-upload integration. Generated AdditionalKycScreen Compose declarations are replaced by KycScreen declarations without proving feature removal or a new public UI API. [[source-github-stripe-android]]

Release notes announce Google Pay/Samsung Pay card sublabels including Credit, Debit or Prepaid, with Card fallback. That formatting implementation is excluded, and label text does not prove wallet eligibility, funding authorization or successful checkout. Retained build changes add the moved core ApiConfigurationPreview opt-in; Onramp's API 24 floor remains unchanged. The cumulative changelog moves the older Identity/Onramp floor note from 23.15.0 to 23.17.0; preserve previous attributions separately from the observed retained build boundary. All older native/React Native/iOS findings remain version-qualified in [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

### Android `23.25.0` Card Funding Display Declaration

The compiled `PaymentMethodDisplayData` surface adds `getCardFunding(): CardFunding` alongside its existing label, sublabel, icon and type getters. This is display-model API evidence, not proof of its nullability, default value, parsing/formatting behavior, availability on each wallet or a new funding authorization. The model implementation is excluded and retained OnrampCoordinator/build are unchanged. Keep the `23.24.0` wallet-label announcement separate; no new React Native binding or payment capability is inferred. [[source-github-stripe-android]] [[changelog-github-stripe-android]]

### Android `23.25.2` Presenter Setup

The experimental coordinator now documents calling `configure()` successfully before `createPresenter(activity)`. Unlike the older retained caller, presenter creation no longer calls `callbackStore.restore()`; `Builder.build()` still updates the store with the configured callbacks. This establishes changed ordering at the caller, not whether callbacks are restored elsewhere or how they behave on host recreation. See [[source-github-stripe-android]].

### Android `24.1.0` Outstanding requirements

The experimental presenter exposes `fulfillKycRequirements()` and `OnrampCallbacks.kycCallback`. Handle `Submitted`, `PendingVerification`, `NotRequired`, `Cancelled` and `Failed` separately. Submission is not verified identity or payment success. The React Native hook has its own release history.

> [!warning] Contradiction
> The `24.1.0` changelog lists public KYC under `24.0.0`, but the retained `24.0.0` presenter is still library-restricted. The annotation disappears and the callback and result types enter the retained public API in `24.1.0`. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

### Android `24.2.0` retrospective configuration note

The updated changelog assigns `onramp_not_configured` to `24.1.0` for requests made before `configure`. That release's original notes do not list it. Configure successfully before creating the presenter; the later note does not prove the first runtime version of this error. See [[source-github-stripe-android]].

## iOS `26.13.0` Alpha Delta

This version-qualified native alpha flow is distinct from the older web/headless setup sequence above. `CryptoOnrampCoordinator.collectPaymentMethod(type:from:)` can present Apple Pay before Link authentication: its platform-client resolver now forwards an optional crypto customer ID instead of rejecting an absent one. Card/bank collection still checks verified Link state, and `createCryptoPaymentToken()` still requires a crypto customer ID. Collection creates a payment source; it does not perform checkout or prove payment success.

`create(..., countryHint: nil)` gains an optional merchant-provided ISO alpha-2 country hint. The coordinator forwards it into platform settings and token creation; documentation says it assists merchant-of-record selection before the customer has an established KYC region and is ignored afterward. Successful registration, token authentication and authorization store the customer ID and clear the cached platform API client; logout also clears that cache. The settings/token API implementations are excluded, so exact backend selection, validation and enforcement are not established.

MainActor `fulfillKYCRequirement(from:)` gets Link account information and delegates to an additional-KYC flow. The caller returns submitted, pendingVerification, canceled or notRequired and logs completion only for the first two. Submission/pending verification is not verified KYC or guaranteed transaction eligibility; result definitions, document/UI/network internals remain excluded.

Release-note-only findings describe optional Apple Pay-derived `KycInfo.email`, normalized E.164 `phone` and original `rawPhone`, all for prefill. Normalization uses the billing country when possible; names fall back to shipping values, and a usable name or billing address is still needed (email/phone alone is insufficient). The changed KycInfo model and announced missingLinkSessionKey error implementation are excluded. No general-availability, country eligibility or runtime guarantee follows. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

## iOS `26.14.0` Apple Pay Region Revalidation

The alpha coordinator now retains the original Apple Pay context's publishable key and whether collection began without a crypto customer ID. Before creating a token for that pre-auth selection, it fetches current platform settings using the authenticated customer ID. A different publishable key raises `PaymentMethodKYCRegionChangedError` with code `payment_method_kyc_region_changed` before calling token creation. The same customer ID does not imply the same resolved key.

Recover by successfully calling `collectPaymentMethod(type: .applePay(paymentRequest:), from:)` again, then retry token creation. Do not merely loop token creation with the stale selection. The error guidance recommends a matching countryHint or authenticating before Apple Pay collection. This is a version-qualified native alpha flow, not a general Apple Pay payment failure or merchant-eligibility guarantee.

Attempt identity guards ignore late/mismatched completion callbacks; logout clears selection/cache/attempt metadata and resumes a pending Apple Pay continuation as canceled. Only successful wallet completion promotes the pending selection. The supplement closes the error/mapping/selection evidence gap; settings/token request implementation and backend region-selection rules remain excluded. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 iOS Embedded Components onramp error handling]] — Dated iOS onramp error classes and platform-specific recovery.

- [[source-stripe-crypto-onramp-embedded-components-integration#November 2026 iOS Embedded Components onramp]] — Dated iOS coordinator, Apple Pay and checkout boundaries.

## iOS `26.15.0` Alpha Compatibility and Labels

The native alpha API renames `fulfillKYCRequirement(from:)` to `fulfillKYCRequirements(from:)` and `FulfillKYCRequirementResult` to `FulfillKYCRequirementsResult`. The retained coordinator no longer declares the old method. The supplemental result defines submitted (accepted for asynchronous verification), pendingVerification, canceled and notRequired. Update explicit method/type names, but do not interpret submission or a completed analytics event as completed verification or payment. The delegated document/KYC implementation remains excluded.

Apple Pay preview construction still requires a recognized brand display string and last4. It now forwards `card.funding` to LinkController.formattedCardDetails, which normalizes the value and delegates formatting. Release notes specify Credit/Debit/Prepaid with Card fallback; the final ConsumerPaymentDetails formatter is outside the retained scope. This is display metadata, not funding authorization or merchant eligibility. The 26.14.0 region-recollection contract remains version-qualified history; no new React Native support is inferred from this native update. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

## Relationship to Other Crypto Products

### Android `23.14.0` Evidence

The retained native API signature adds CryptoNetwork.Tempo. Release notes also announce internal preview API-version pinning; the request/network implementation is excluded, so the enum does not prove its serialized value, enabled networks or merchant eligibility. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]] for version-qualified evidence; this is distinct from the React Native wrapper milestone above.

- [[stripe-stablecoin-payments]] — accepting stablecoin payments on Stripe (different from onramp: onramp helps customers *buy* crypto; stablecoin payments lets merchants *accept* crypto)

## Sources

- [[source-github-stripe-ios]] - native 26.13.0 alpha pre-auth Apple Pay, merchant-of-record hint/cache lifecycle and additional-KYC caller; explicit delegated implementation limits
- [[source-github-stripe-android]] - native 23.14.0 Tempo declaration and explicit request-implementation limits

- [[source-stripe-crypto-onramp]] — May and November 2026 overview of Stripe's merchant-of-record role, three onramp modes, dated preview labels, and application requirement
- [[source-stripe-crypto-onramp-stripe-hosted]] — May/November 2026 hosted-onramp guides: application gate, changeable currency/geography list, frontend URL versus backend session path, and dated Dahlia/Endive script examples
- [[source-stripe-crypto-onramp-embedded]] — Earlier embedded overview. For the December 29 widget payment methods and instant-delivery eligibility, see the [[source-stripe-crypto-onramp-embedded-setup#December 29, 2026 · Embedded onramp|updated overview]].
- [[source-stripe-crypto-onramp-embedded-quickstart]] — Embedded quickstart: Node.js server, React client, OnrampSession API, events, dark mode, sandbox test values
- [[source-stripe-crypto-onramp-embedded-setup]] — May and November 2026 public-preview widget setup: states, pre-population, estimated quotes and fee total, mobile flow, webhook/errors and session persistence

> [!warning] Contradiction
> Both dated embedded-widget guides show `client_secret` in a mobile URL path but also forbid putting it in URLs because it exposes wallet-address information. The source does not reconcile the example with its own handling rule; treat the URL pattern as an unresolved conflict, not implementation guidance. See [[source-stripe-crypto-onramp-embedded-setup]].

- [[source-stripe-crypto-onramp-embedded-components]] — May 11, 2026 headless quickstart with Link OAuth, setup and checkout flow; November 7 same-URL hub routes to a distinct quickstart and integration guides
- [[source-stripe-crypto-onramp-embedded-components-integration]] — May 2026 full Embedded Components guide for Web, React Native, Android, and iOS, with platform-specific KYC, checkout errors, and LinkAuthIntent APIs; November 7 base URL is a variant index.
- [[source-stripe-crypto-onramp-kyc-integration]] — May and November 2026 Embedded Components KYC guide: tier status/error interpretation and November's mobile Platform Pay pre-auth collection with later identity gates.
- [[source-github-stripe-react-native]] — React Native Tempo typing in `0.73.0`, plus Samsung Pay Onramp collection and wallet-verification error types in `0.75.0`

## December 2026 documentation

- [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (Android)|Integrate the Embedded Components onramp (Android)]] — December 29, 2026 Android Embedded Components private-preview integration guide covering Link authorization, US L2 fallback, headless checkout and delivery tracking.
- [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (iOS)|Integrate the Embedded Components onramp (iOS)]] — December 29, 2026 iOS Embedded Components onramp guide covering Apple Pay before Link authentication, US L2 fallback checks and checkout through `CryptoOnrampCoordinator`.
- [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (React Native)|Integrate the Embedded Components onramp (React Native)]] — React Native Embedded Components onramp guide, December 29, 2026 — Check US L2 fallback eligibility after rejected L1 and confirm verified L2 before retrying challenged session creation.
- [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (web)|Integrate the Embedded Components onramp (web)]] — December 29, 2026 Web Embedded Components integration guide for Link registration, US L2 fallback, browser checkout and onchain delivery tracking.
- [[source-stripe-crypto-onramp-embedded-components#December 29, 2026 · Embedded Components onramp quickstart|Embedded Components onramp quickstart]] — Embedded Components onramp quickstart for Web and React Native 0.82.0 or later, with private-preview server SDKs and executable quote expiry handling.
- [[source-stripe-crypto-onramp-embedded-setup#December 29, 2026 · Embedded onramp|Embedded onramp]] — December 29, 2026 embedded onramp overview for websites and mobile webviews — payment methods, KYC-dependent delivery eligibility and regional currency restrictions.
- [[source-stripe-crypto-onramp-kyc-integration#December 29, 2026 · KYC integration best practices|KYC integration best practices]] — December 29, 2026 Embedded Components onramp KYC best practices for eligible US L2 fallback after L1 failure and the three-failure L1 retry limit.

- [[source-stripe-crypto-onramp-embedded-setup#December 29, 2026 · Set up an Embedded onramp integration|Set up an Embedded onramp integration]] — Stripe embedded onramp setup guide for creating sessions with private-preview server SDKs, prefilling `kyc_details` and choosing the quote route for legacy pilot accounts.
- [[source-stripe-crypto-onramp-kyc-integration#December 29, 2026 · Integrate the KYC tier system for the Embedded Components onramp|Integrate the KYC tier system for the Embedded Components onramp]] — Embedded Components onramp KYC guide, December 29, 2026 — Check live US L2 fallback eligibility after a failed L1 person check and confirm L2 on CryptoCustomer before retrying the session.

- [[source-stripe-api-crypto-onramp-quotes-object#December 29, 2026 · The Crypto Onramp Quote object|The Crypto Onramp Quote object]] — Stripe Crypto Onramp Quote REST object reference for network-keyed prices, quote timing and `livemode` interpretation.

- [[source-stripe-crypto-onramp-embedded-quickstart#December 29, 2026 · Fiat-to-crypto onramp|Fiat-to-crypto onramp]] — Stripe embedded web onramp quickstart for React or direct scripts, with private-preview server SDKs and beta migration guidance.
- [[source-stripe-crypto-onramp-embedded-components-error-codes#December 29, 2026 · Crypto onramp error codes|Crypto onramp error codes]] — Stripe crypto onramp API error reference for request corrections, Ledger Live SDK removal and checkout retries
- [[source-stripe-crypto-onramp-stripe-hosted#December 29, 2026 · Use the Stripe-hosted onramp|Use the Stripe-hosted onramp]] — Stripe-hosted crypto onramp guide covering frontend `Standalone` prefill limits and backend session redirects per visit, December 29, 2026
