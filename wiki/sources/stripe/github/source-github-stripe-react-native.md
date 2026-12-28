---
title: "GitHub: stripe/stripe-react-native"
type: source
date_ingested: 2026-05-13
date_updated: 2026-12-28
original_format: github-repo
raw_files:
  - "github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-12-28-1d9cc66-6e5e3e2a/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-12-28-5b0d41f-bf6f8da0/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-11-29-6e14c2f/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-11-29-7d0ac62/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-11-29-7d0ac62-e11dc93d/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-11-29-33ef1ee-2570577d/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-29-33ef1ee/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-10-29-33ef1ee-3282c040/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-ce9c1bf/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-6bbf9d5/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-fa56337/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-cc20080/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/manifest.json"
  - "github-stripe-react-native.md"
tags: [stripe, react-native, mobile, sdk, payments, payment-sheet, embedded-payment-element, connect, link, crypto-onramp, apple-pay, google-pay, github-repository]
---

## Overview

`stripe/stripe-react-native` publishes `@stripe/stripe-react-native`, Stripe's official React Native bridge to its native iOS and Android payment SDKs. This cumulative page preserves the legacy `0.65.1` manual capsule, the approved `0.72.0` baseline, and subsequent history through `0.88.1`.

Repository: <https://github.com/stripe/stripe-react-native>

## Evidence Boundary

- `0.88.1` (`ed9d165`): delta with focused reading of changed implementation, prior context, notes and cumulative wiki history. Verified 20 assigned paths; 307 current / 307 prior files (0 added, 11 modified, 296 unchanged). Of 33 upstream changes, 11 retained and 22 excluded by policy. Inventories, unchanged content and duplicate diff checked mechanically. No native build or payment test.

- `0.88.0` (`d46b115`): delta with focused reading of changed implementation, prior context, notes and cumulative wiki history. Verified 32 assigned paths; 307 current / 299 prior files (8 added, 15 modified, 284 unchanged). Of 45 upstream changes, 23 retained and 22 excluded by policy. Inventories, unchanged content and duplicate diff checked mechanically. No native build or payment test.

- `0.87.0` (`1d9cc66`): delta with focused reading of changed implementation, prior context, notes, the exact-SHA `OnrampMappers.kt` supplement and cumulative wiki history. Verified 29 assigned paths; 299 current / 299 prior files (0 added, 17 modified, 282 unchanged). Of 106 upstream changes, 17 retained and 89 excluded by policy. Inventories, unchanged content and duplicate diff checked mechanically. No native build or payment test.

- `0.86.0` (`5b0d41f`): approved additive full override with focused reading of changed implementation, prior context, notes, the exact-SHA `stripe_spm.rb` supplement and cumulative wiki history. Verified 311 assigned paths; 299 current / 278 prior files (21 added, 83 modified, 195 unchanged). Of 191 upstream changes, 104 retained and 87 excluded by policy. Inventories, unchanged content and duplicate diff checked mechanically. No native build or payment test.

- `0.85.1` is an approved additive full ingest with focused reading: changed retained code, affected prior code, release notes and cumulative wiki history were reviewed; unchanged source, generated inventories, duplicated diff and older raw changelog were mechanically verified. The full assignment is 287 paths. Both exact-SHA snapshots contain 530 verified files in total (278 current and 252 prior); the current snapshot has 26 added, 50 modified and 202 unchanged paths. The comparison classifies all 127 upstream changes (76 retained, 51 policy exclusions). No native build, device or payment execution.
- `0.85.0` uses approved focused delta reading of changed retained implementation, affected prior code, release notes, both Android Onramp supplements and cumulative wiki history. Current and prior snapshots contain 252 files each (4 added, 33 modified, 4 removed, 215 unchanged across the retained paths). Both inventories and the four supplemental Kotlin files passed size, SHA-256 and Git blob checks. Generated artifacts and unchanged raw changelog history were mechanically verified. This is not a whole-repository read, a native build or a device test.
- `0.84.0` is an approved full additive override with focused reading. All 18 changed retained files were read (new raw changelog block; unchanged history mechanically checked), alongside affected prior code, cumulative wiki context and the approved exact-SHA `stripe_spm.rb` supplement. Current/prior snapshots each retain 252 files, with 18 modified/234 unchanged; all 504 snapshot identities plus the supplement's size/SHA-256/Git blob match. Effective full assignment remains 264 paths. All 45 upstream changes have dispositions (18 retained, 27 policy exclusions); the helper exclusion is separately covered by the attachment. Unchanged source/generated inventories/duplicated diff are mechanically verified, not a semantic whole-repository read. No native build, device or payment execution. Native delegation, excluded tests/examples and historical limitations remain explicit.
- `0.83.0` is an approved full additive override for preview API incompatibilities and broader shipping/lifecycle plumbing. The user approved focused reading: all 27 added/changed retained files (new raw changelog block, unchanged history checked mechanically), affected prior code, release/comparison and cumulative wiki history. Both snapshots pass size/SHA-256/Git blob checks: 252 current/251 prior, one added, 26 modified, 225 unchanged. Full assignment remains 261 paths. All 41 upstream changes have dispositions (27 retained, 14 excluded); empty machine API/gap arrays are not semantic Swift/TypeScript review. Native address-launcher/autocomplete, delegated payment/Checkout internals and excluded examples/tests are not full-file evidence. No fresh read of unchanged source, SDK/device/payment execution or full-repository claim.
- `0.82.0` is a user-approved additive full override for incompatible Checkout preview contracts and broad implementation changes, with a one-release focused-reading exception. All 37 added/changed retained files were read fully, except unchanged cumulative changelog history mechanically verified as authorized; affected prior code, release notes and cumulative wiki history were read. Current/prior capsules retain 251/244 files: seven added, 30 modified, 214 unchanged. All 495 file sizes/SHA-256/Git blob IDs and inventories match; all retained comparison hunks match their old/new files. The expanded full list is 260 paths/2,273,704 bytes. All 81 upstream changes are dispositioned (37 retained, 44 intentional exclusions), with no packet gaps/unclassified changes. Manifests, unchanged source and duplicated diff were checked mechanically, not claimed as a semantic full-repository read. No SDK build/device/payment test.
- `0.81.0` uses explicitly approved additive full mode with focused reading for Checkout payment-behavior and host/credential lifecycle changes. Current/prior capsules retain 244/240 files: four added, 33 modified, 207 unchanged; all 484 hashes/sizes match. Changed implementation/affected prior code, new files and release/comparison evidence reviewed; unchanged expanded inventory/history mechanically checked. All 72 upstream paths have dispositions, not full semantic repository coverage. Native Stripe internals, unretained changed examples and tests are excluded from full-file evidence; no SDK build/device/payment tests. Older knowledge remains intact.
- The `0.75.0` capsule retains 252 public, production, configuration, example, and story files. Tests and fixtures are excluded by policy; stories are retained as useful integration evidence. Complete Android Onramp implementation files are outside the capsule; their changed hunks are available in the comparison, which does not replace full-file evidence for a deep runtime query.
- The TypeScript API delegates payment behavior to native Stripe iOS and Android SDKs through React Native bridges. An exported type or component does not independently prove merchant eligibility, payment-method availability, preview access, or native-runtime behavior.
- The collector first retained `0.72.0`. The older `0.65.1` evidence is a 14-file manual capsule, so this page preserves its findings without claiming an automated, exhaustive `0.65.1--0.72.0` diff.
- Through `0.83.0`, peer ranges were broad (`expo >=46.0.9`; React, React Native, and React Native WebView `*`). At `0.84.0`, React Native becomes `>=0.75.0`; the other ranges remain broad. Applications still need the platform/Expo requirements for their selected release, not merely a satisfiable peer range.
- `useLinkController` is explicitly private preview. Its public source surface is evidence of an available SDK contract, not general production access.

## Grounding Excerpts

> "The Stripe React Native SDK allows you to build delightful payment experiences in your native Android and iOS apps using React Native."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/README.md:1-6`

> "This means the sensitive data is sent directly to Stripe instead of passing through your server."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/README.md:14-16`

> "If you're selling digital products or services within your app ... you must use the app store's in-app purchase APIs."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/README.md:31-33`

> "This API is in private preview and may change without notice."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/src/hooks/useLinkController.tsx:9-17`

> "SetupIntent confirmation is now a separate step."
>
> `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.72.0/2026-07-30/release-notes.md:1-4`

> "Added `billingDetailsCollectionConfiguration` to `LinkController.Configuration` to control which billing fields are collected in the Link sheet."
>
> `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.73.0/2026-09-01/release-notes.md:4`

> "Added `appearance` to `LinkController.Configuration` to customize Link UI colors and styling."
>
> `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.73.0/2026-09-01/release-notes.md:5`

> "Added Tempo network support to Crypto Onramp."
>
> `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.73.0/2026-09-01/release-notes.md:6`

> "Added `supportedNetworks` to the Apple Pay params, which restricts the card networks offered in the Apple Pay sheet."
>
> `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.74.0/2026-09-01/release-notes.md:2`

> "Added Crypto Onramp Samsung Pay configuration, availability checks, payment collection, and example integration."
>
> `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.75.0/2026-09-01/release-notes.md:2`

> "Added typed Crypto Onramp error coverage for wallet ownership verification failures."
>
> `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.75.0/2026-09-01/release-notes.md:3`

> "The Android application must include Samsung Pay SDK 2.22.00 at runtime."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/src/types/Onramp.ts:79`

## Package Status

| Package | Latest ingested release | Exact SHA | Evidence status |
| --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `0.88.1` | `ed9d165c1d08b59d376d0ea921c72e24d9b0d863` | Delta Ingest with focused reading; prior records and supplements retained |

This table reports wiki ingest progress, not the latest version published upstream.

## Architecture and Package Shape

The package exposes CommonJS, ES module, and TypeScript declaration outputs from generated `lib/` paths. The retained source establishes three implementation layers:

1. `src/` owns the public TypeScript hooks, components, functions, types, code-generated native specifications, and Connect wrappers.
2. `android/src/main/` implements the Kotlin bridge over Stripe Android SDK `23.23.0` at `0.82.0`; the prior `0.81.0` pin was `23.22.0`, `0.80.0` used `23.21.0` and earlier pins remain in version history.
3. `ios/` implements the Swift and Objective-C bridge over Stripe iOS SDK `26.14.0` at `0.82.0`; the prior `0.81.0` pin was `26.13.0`, `0.80.0` used `26.12.1`. New architecture is required from 0.77.0; older old-architecture component evidence is historical.

The Android and iOS modules map native result objects and errors back into stable React Native return shapes. Native implementation remains authoritative when TypeScript declarations and platform behavior diverge.

The `0.84.0` pins were Android `23.25.1` and iOS `26.15.1`. At `0.85.0`, Android stayed at `23.25.1` while iOS advanced to `26.16.0`. At `0.85.1` the pins advance to Android `23.26.0` and iOS `26.16.1`. The numbered architecture baseline above remains historical.

## Core Payment Surfaces

### PaymentSheet and Embedded Payment Element

PaymentSheet is the primary prebuilt checkout UI. It supports cards, Apple Pay, Google Pay, saved payment methods, local methods, and automatic native 3DS handling. The API supports PaymentIntent, SetupIntent, and deferred-intent initialization, followed by presentation or explicit confirmation.

`EmbeddedPaymentElement` provides an embeddable payment-method UI with update, confirm, and height/state events rather than a modal sheet. Its native implementations and retained story cover configuration updates and merchant-owned layout.

`CustomerSheet` manages saved payment methods. Its adapter and CustomerSession-provider bridges show that customer data retrieval and mutation cross the JavaScript/native boundary and require the corresponding server-created customer credentials.

### Direct Intent and Bank APIs

The imperative and hook surfaces include:

- `confirmPayment`, `confirmSetupIntent`, and `handleNextAction`;
- PaymentMethod and Token creation;
- Financial Connections collection for PaymentIntents and SetupIntents;
- microdeposit verification;
- `createRadarSession`;
- card-wallet eligibility and push-provisioning operations; and
- historical internal Checkout Session declarations (see the corrected private-preview boundary below; these are not an established working integration).

These client APIs consume client secrets and ephemeral configuration created by a merchant backend. They do not replace server-side Intent, CustomerSession, Checkout Session, or Connect-session creation.

### Checkout Private Preview

**From 0.86.0:** use the root Checkout Elements imports only with private-preview access. The new names, nullable handles, express callbacks and logout semantics are in the version record below.

**Public boundary from 0.84.0 through 0.85.1:** the package root no longer exports the Checkout hook, creator or element views, and the types barrel no longer exports Checkout types. At 0.85.0 the internal naming changes and Express Checkout is a stub. At 0.85.1 internal Android rendering is added, but the public exports are not restored and iOS Express Checkout remains unsupported. The older-version implementation history is not a supported current root-import recipe. Ordinary Intent-based PaymentSheet is separate and remains exported.

The Checkout private preview is separate from ordinary Intent-based PaymentSheet. At 0.78.0 imperative creation/session/mutations become partially bridged; 0.79.0 adds the reactive hook and server-update handshake. Payment presentation, confirmation and the embedded view remain unimplemented through 0.79.0. Platform-specific mutation gaps and earlier stubs remain version-qualified below; this is not a complete merchant-ready Checkout integration.

0.80.0 adds inline native `CheckoutPaymentElementView` rendering for an SDK-owned element. Modal `paymentElement.present` and payment `confirm` remain unimplemented. Treat the staged preview implementation history separately from normal PaymentSheet, and do not equate inline rendering with a complete payment flow.

At 0.81.0 modal presentation and confirmation are natively bridged on both platforms. The detailed boundary below supersedes the old unsupported-call conclusion for this version only; private-preview access, delegated runtime, platform mutation gaps and server fulfillment gates remain.

At 0.82.0 the preview adds an optional Adaptive Pricing Currency Selector, removes generic Payment Element view props and obsolete Checkout-only options, and bridges iOS email/Android null shipping updates. The detailed 0.82.0 section below supersedes those earlier mutation gaps for this version without erasing their historical record. These changes do not imply general availability or web feature parity.

### Platform Pay

`usePlatformPay()` and `PlatformPayButton` provide the unified Apple Pay and Google Pay surface. The legacy platform-specific hooks and buttons were removed in `0.29.0`. Expo applications must configure `merchantIdentifier` for Apple Pay and `enableGooglePay` as needed.

Wallet support remains platform- and configuration-dependent. A wallet API export is not proof that a specific payment method, country, currency, or merchant account is enabled.

Release `0.74.0` adds `supportedNetworks` to iOS Apple Pay parameters. Supplying it restricts the request to those `PKPaymentNetwork` raw values and overrides the default set, including `additionalEnabledNetworks`, for that payment. The native bridge drops strings that cannot be mapped, so integrations should use Apple-documented values and verify the rendered sheet on iOS.

### Link Controller

`useLinkController` is a private-preview standalone Link flow with shared loading state:

1. call `initLinkController`;
2. call `presentLinkController` for payment-method selection; and
3. for a SetupIntent, call `confirmLinkControllerSetupIntent` explicitly after successful presentation.

Release `0.72.0` deliberately separates selection from SetupIntent confirmation. Code written against the earlier auto-confirm behavior must add the explicit third step.

Release `0.73.0` adds two private-preview configuration surfaces: `billingDetailsCollectionConfiguration` controls collection modes for name, phone, email, and address, while `appearance` maps light/dark colors, automatic/light/dark style, primary-button corner radius and height, and preview-only reduced Link branding across Android and iOS. These declarations and bridge mappings do not establish private-preview access.

### Connect Embedded Components

The root entrypoint exports `ConnectComponentsProvider`, `loadConnectAndInitialize`, Connect instance/update types, and embedded components. The retained native code and example establish Account Onboarding support; the accumulated changelog also records Payments and Payouts component availability by `0.69.0`.

Connect integrations require an Account Session or equivalent server-created client secret. The component exports do not establish connected-account eligibility or enabled features.

The exact `0.74.0` SHA also contains an experimental Connect notification banner that reports total and action-required notification counts, follows rendered web-content height, opens requirement tasks full-screen, and routes external links through native browser surfaces. It is marked `@experimental` and is not exported from the retained package root or `connect/Components` barrel. This is implementation evidence, not a supported public root-package API or proof of general availability.

From `0.88.0` the supported import is `ConnectNotificationBanner` at the package root. See the version record for its inline contract and Android Connect migration.

### Crypto Onramp

`useOnramp()` coordinates Link authentication, wallet registration and ownership verification, KYC and compliance identifiers, payment-method collection, crypto payment-token creation, and checkout. Collection can use card, bank account, or Platform Pay according to the selected method and platform parameters.

The `0.66.0--0.70.0` history adds EU compliance identifiers, typed errors, wallet-ownership challenge APIs, and Arbitrum. Release `0.73.0` adds `tempo` to the React Native `CryptoNetwork` enum. These are specialized onramp contracts and should not be inferred from ordinary PaymentSheet support or treated as proof of merchant, country, or currency eligibility.

Release `0.75.0` adds Android Samsung Pay to `useOnramp`: supply `samsungPay.serviceId` in configuration, check `isSamsungPaySupported()`, then call `collectPaymentMethod('SamsungPay', { samsungPay: { currencyCode, amount, orderNumber } })`. Optional configuration includes `merchantId`, `merchantName`, and `allowedCardBrands`; omitted/empty brand lists use SDK defaults. Amount is in minor units, and order number is unique per transaction. The app must enable Onramp and include Samsung Pay SDK `2.22.00` itself. The retained iOS availability bridge resolves `false`.

Five new `onrampErrorType` variants distinguish invalid wallet signatures, expired challenges, invalid challenges, missing wallets, and unsupported networks. Their exact names and integration example are in [[stripe-crypto-onramp]]. Generic error handling remains necessary. The wallet-ownership methods themselves predate this release.

Samsung Pay here is an Onramp collection option, not evidence of support in ordinary PaymentSheet. Successful collection still requires crypto payment-token creation and the existing server/session checkout flow. The retained example hardcodes collection amount `100` and session source amount `10.0`; treat it as a flow demonstration and align production amounts with server pricing.

## Components and Hooks

The root package exports these principal hooks:

| Hook | Responsibility |
| --- | --- |
| `useStripe()` | Memoized access to the broad imperative SDK surface |
| `usePaymentSheet()` | Initialize, present, and confirm PaymentSheet |
| `usePlatformPay()` | Apple Pay and Google Pay support, confirmation, payment-method creation, updates, and dismissal |
| `useConfirmPayment()` / `useConfirmSetupIntent()` | Intent confirmation |
| `useFinancialConnectionsSheet()` | Bank-account collection |
| `useOnramp()` | Crypto onramp coordinator |
| `useLinkController()` | Private-preview standalone Link selection and SetupIntent confirmation |

Principal components include `StripeProvider`, `CardField`, `CardForm`, `AuBECSDebitForm`, `PlatformPayButton`, `AddressSheet`, `CustomerSheet`, `EmbeddedPaymentElement`, `PaymentMethodMessagingElement`, `AddToWalletButton`, `StripeContainer`, and Connect embedded components. Historical internal `CurrencySelectorElement` source through 0.75.0 was a native placeholder and is removed at 0.76.0; it is not a current supported component.

## Platform requirements

From 0.77.0, enable TurboModules/Fabric on Android, iOS and Expo. The older platform requirements below come from wrapper guidance; resolve actual native SDK minimums for the selected dependency versions rather than treating a wrapper declaration as proof of device compatibility.

| Platform | Minimum |
| --- | --- |
| Android | From 0.86.0: API 24, `compileSdkVersion` >=37, target 36. Previously API 23, compile/target 36 and Kotlin 2.x. |
| iOS | 15.0 as of 0.85.1, in both the wrapper README and podspec. The older 13.0 wrapper declaration never proved the pinned native SDK supported 13. |
| Expo | SDK >=58 from 0.86.0. Use `expo install @stripe/stripe-react-native` for the SDK-compatible package. |

The older SDK 36 migration advice concerns Stripe Android 23.x, not the new compile SDK 37 requirement. If an Android app cannot move to SDK 36, the migration guide directs it to pin a package release based on Stripe Android SDK 22.x or earlier. `CardForm` additionally requires a Material Components theme.

Historically, 0.78.0 through 0.83.0 default native iOS dependency resolution to SPM on RN >=0.75 and require dynamic frameworks. The wrapper remains a development pod: still run `pod install`. Configure `use_frameworks! :linkage => :dynamic`, or Expo `expo-build-properties` with `ios.useFrameworks: 'dynamic'`. In those older releases RN <0.75 falls back to CocoaPods, and temporary opt-out uses `$StripeDisableSPM = true` or `disableSPM: true`; both fallback paths are deprecated. Their README directs Identity SDK co-users to opt out until Identity supports SPM. This is historical guidance, not a valid 0.84.0 workaround.

At 0.84.0, RN >=0.75 is mandatory and SPM/dynamic frameworks are required for native Stripe iOS dependencies. Remove both legacy opt-outs: the Expo plugin rejects truthy `disableSPM` before registering project modifications, and the helper rejects `$StripeDisableSPM == true`. Keep `pod install` and `react_native_post_install`; the wrapper still uses a local development pod. Expo precompiled-module users require Expo >=58.0.19 per the migration guide. The removed Identity workaround does not establish that Identity coexistence is fixed. At 0.85.1 the wrapper declares iOS 15, aligning with the native requirement.

## Initialization

```tsx
<StripeProvider publishableKey="pk_..." merchantIdentifier="merchant.com.app">
  {children}
</StripeProvider>

await initStripe({ publishableKey: 'pk_...', merchantIdentifier: 'merchant.com.app' })
```

## Important limitation

For digital goods and services sold inside the app, including subscriptions, in-game currency, premium content, and app unlocking, the repository directs developers to Apple or Google in-app purchase APIs. This Stripe SDK is for scenarios allowed under the applicable app-store rules.

## Version History

### `@stripe/stripe-react-native@0.88.1` - Delta Ingest

**iOS billing prefill:** Tag `v0.88.1`, SHA `ed9d165c1d08b59d376d0ea921c72e24d9b0d863`, released 2026-12-22 22:08:33 UTC. Native pins advance to Android 24.3.0 and iOS 27.2.0. PaymentSheet, Embedded Payment Element and CustomerSheet now cast the default billing address as `[String: Any]` and read each field individually. For example, a null line2 no longer drops the supplied city and postal code. Onramp's `presentKycInfoVerification` likewise accepts mixed address values before normalizing fields. These are input fixes, not new saved-method management, KYC approval or server vaulting support.

**Apple Pay correction found in code, not the release notes:** in 0.88.0 the iOS handler checked for a nested request but passed the entire Apple Pay dictionary to the parser. In 0.88.1 commit `9fd44f4d` changes the shared handler to pass `applePayParams["request"]`. PaymentSheet and Embedded Payment Element both install it. For iOS 16+ the existing `applePay.request.type` selects Recurring, AutomaticReload or MultiMerchant. Keep the nested TypeScript shape. The shared multi-merchant mapper reads each `merchants[].amount` string, not `thresholdAmount`; the latter is still used for automatic reload. Standalone Platform Pay already passed the nested request. This patch does not create subscriptions, guarantee a merchant token or change off-session charging rules.

**Interaction fixes:** iOS inline Connect observes the enclosing scroll gesture and cancels pending WebView touches when a pan begins. Dragging from a banner row should no longer launch its dialog. Android routes `threeDSecureParams.nextButton` styling to `NEXT` instead of `SELECT`. This is presentation, not a change in 3DS challenge policy.

### `@stripe/stripe-react-native@0.88.0` - Delta Ingest

**Connect embedded components:** Tag `v0.88.0`, SHA `d46b1151e030f6d1a45c8625a4fd030b53fdae7b`, released 2026-12-15 22:12:35 UTC. Native dependencies move to Android 24.2.0 and iOS 27.1.0. The package root now exports `ConnectNotificationBanner`. The implementation existed in 0.86.0 and 0.87.0, but the root import is new here. Embed connected-account onboarding requirements and risk interventions inline. Pass `collectionOptions` to scope requirements, use `onNotificationsChange({ total, actionRequired })` for counts and `onContentHeightChange({ height })` for layout in dp (zero for no content). These are account tasks, not buyer payment notifications. The adjacent `dashboardOnly.tsx` helpers explicitly disclaim support.

**Android payout onboarding:** embedded Connect previously requested a bank-account token on both platforms. Android now calls `collectFinancialConnectionsAccounts` and returns the session's accounts even when no token was issued. Kotlin forwards `parsedToken` only when present. A missing session still errors, cancellation has a separate response, and iOS continues using `collectBankAccountToken`. This addresses the linked-account payout step resetting, not a saved payment method or a new tokenization guarantee.

**Return routing:** remove duplicate app registration of the `stripe-connect` scheme. Android's manifest restricts the host to the application ID and the interceptor also checks the scheme and package name before storing the URL. The wrapper sends the native application ID to Connect, clears stale pending redirects and polls for the current Custom Tabs result. Leave other payment and authentication return URLs intact.

**Presentation:** non-inline Connect components use a shared indicator positioned from native content insets, with a fallback timer and handoff to Connect.js. iOS file sharing uses the top presenter and returns failure for an unavailable or transitioning presenter. These changes are confined to Connect and presentation, not a new PaymentSheet integration.

### `@stripe/stripe-react-native@0.87.0` - Delta Ingest

**Onramp filters:** Tag `v0.87.0`, SHA `1d9cc66ac024bb33c418bcb779adf499aa0c1f2d`, released 2026-12-09 01:32:20 UTC. The changelog heading is December 8. Android advances to 24.1.0; iOS stays at 27.0.0. The new optional `useOnramp().configure` properties use the PaymentSheet card-brand type but do not change ordinary PaymentSheet defaults. `linkCardBrandAcceptance` applies to Link passthrough on iOS and Android. The supplemental Android `OnrampMappers.kt` also forwards `googlePayCardBrandAcceptance` independently; filtering is not the Google Pay enabling configuration. Samsung Pay keeps `samsungPay.allowedCardBrands` in configuration, Apple Pay keeps `applePay.supportedNetworks` in `collectPaymentMethod`. These are client-side controls, not server acceptance rules.

**Mapping detail:** Android and iOS recognize visa, mastercard, amex and discover. Omission means all supported brands. For allowed/disallowed lists both drop unknown entries, but Android explicitly returns all when the resulting list is empty. iOS passes the compacted Link list to native code; do not extrapolate Android fallback or assume identical Checkout Session validation.

**Demo versus SDK:** the Onramp example replaces password-based demo login and AsyncStorage with a Link AuthIntent, consent and backend exchange of flow token plus customer ID for a session token. Optional SSO uses Keychain and a fresh Link auth token client secret for returning users. The demo clears unusable credentials and prompts sign-in; logout clears storage before SDK logout. The backend session token is not the crypto payment token. This does not introduce a general saved-card API. The ordinary Apple Pay, Google Pay, SetupIntent, CustomerSheet, deferred and Embedded demos move to backend helpers. Missing Issuing card details hide the demo Add to Wallet button, not the payment button. iOS Connect inline sheets avoid counting the bottom safe area twice.

### `@stripe/stripe-react-native@0.86.0` - Additive Full Ingest

**Upgrade from 0.85.1:** Tag `v0.86.0`, SHA `5b0d41f0f443e14f821d5970700fa0065066b93c`, released 2026-12-02 17:18:02 UTC. React Native >=0.87 (was 0.75), Expo SDK >=58 for Expo apps, Android minSdk 24 / compileSdk >=37 and the new architecture are required. The iOS deployment target remains 15. Native pins jump from Android 23.26.0 / iOS 26.16.1 to 24.0.0 / 27.0.0. The mobile SDKs switch API versions from `2020-08-27` to `2026-09-30.endive`; this does not require changing the backend's API version. Remove the deprecated AddressSheet `googlePlacesApiKey` prop, not address autocomplete.

**Deferred PaymentSheet and Embedded Payment Element:** use `intentConfiguration.mode.type`, no longer the presence of an amount, to select the Intent. For a payment specify amount in minor units, currencyCode and the now-required `captureMethod` matching the server's PaymentIntent (Automatic, AutomaticAsync or Manual). For future use specify `type: 'setup'` and `setupFutureUsage`; this is not a charge. This contract does not require direct client-secret integrations to adopt deferred creation. Mirror the server's fixed `payment_method_types` using `paymentMethodTypes`, or dynamic `allowedPaymentMethodTypes` / `excludedPaymentMethodTypes` for the corresponding server filters. Do not combine the fixed list with the dynamic filters. Do not treat type requirements as a guarantee of identical runtime validation.

**Checkout Sessions (private preview):** the package root restores exports under `createCheckoutElements` and `useCheckoutElements`, with payment, currency selector and express views plus Checkout Elements types. Do not reuse the former `createCheckout` / `useCheckout` imports. Payment Element may be null if unconfigured. Express Checkout now reports wallet availability from the native session; mount its view only for a non-null handle. Apple Pay on iOS, Google Pay on Android and Link depend on configuration and eligibility. Payment Element has its own card brand filter, Apple Pay and Google Pay display options and Link's `walletButtonHidden`. In particular, hiding Apple Pay there does not disable it in Express Checkout; configure the latter separately and provide the merchant identifier.

**Confirmation and returning customers:** JavaScript registers the express result listener by controller before creation and cleans up on failure/destruction. iOS now hosts an SDK-owned, single-mount express view. Android resolves a pending ordinary confirmation first; otherwise an express completion can reach `onResult`. Read completed/canceled/failed and the completed result's `paymentStatus`; do not double-confirm or infer paid funds from completion. Check the server before fulfillment. Show `localizedMessage` or a safe fallback, not the diagnostic message. `clearLocalCustomerData()` on logout clears persisted Checkout authentication, not a Customer's server-side methods. Clearing a selected option is a different operation. Promotion-code operations remain marked internal.

**Build and Connect:** the supplemental Ruby helper selects the `Identity` Swift package trait for the Onramp subspec at pod install. Only Onramp builds need Xcode 26.4+ for that change. Keep dynamic SPM frameworks and the React Native post-install hook. Connect now scopes WebView messages and replies to the intended wrapper document, constrains navigation including popups, and routes external HTTPS, mail, phone and eligible CSV export links separately. The inline notification banner implementation returns, without a package-root export at this tag. The release heading and GitHub publication date differ; the timestamp above is the release record.

### `@stripe/stripe-react-native@0.85.1` - Additive Full Ingest

**Identity and migration:** tag `v0.85.1`, SHA `6e14c2f6294f4872f2ee9f2eb27bebc500f1ee06`, published 2026-11-10 23:18:22 UTC (November 11 in Asia/Shanghai). The README and podspec raise the wrapper iOS deployment target from 13.0 to 15.0. Native pins advance to iOS `26.16.1` and Android `23.26.0`; RN >=0.75, new architecture and native iOS SPM/dynamic linking still apply. The release notes announce the iOS "Add a card" title and Android bank-option visibility/passive CAPTCHA host-lifecycle fixes from the native upgrades; the wrapper evidence does not independently test these behaviors.

**Callback settlement:** both platforms now settle deferred Intent and ConfirmationToken callbacks after forwarding the result. Android also completes Embedded waiters without requiring PaymentSheet initialization; settlement acknowledges delivery, not payment success or guaranteed concurrent isolation. Android's low-level Embedded update now returns `Failed` and directs callers to the hook's update. Invalid Embedded props emit a loading-failure result. CustomerSheet settles adapter replies and avoids double-resolving conflicting initialization; `paymentMethodOrder` is now declared for Android. Android Platform Pay dismissal/update methods settle but remain no-ops there (`false` and an empty map, respectively).

**Messaging:** per-native-view configure and height events replace the shared SDK event. React emits state and retains a supplied failure message/code. Android surfaces configuration and appearance failures rather than allowing them to escape parsing. iOS Fabric keeps the latest pending state and height until its emitter attaches and clears them on reuse. The old undeclared iOS `onLoadComplete` export is removed. Invalid replacement configuration is not shown to clear an already-rendered iOS message.

**Internal Checkout:** Android now bridges a native Express Checkout view with measured height and an Activity-bound presenter. With configuration and a nonempty initial native method list it can return a handle; the mapper handles Google Pay and Link, not Apple Pay. The wrapper still hard-codes unavailable per-wallet fields in its serialized session; it strips the declared JS `onResult` from native configuration, with no matching result dispatch shown in the retained React Native code. iOS rejects Express configuration, and package-root/type-barrel Checkout exports remain absent. The wrapper allows an already-started native confirmation result to return after controller disposal; iOS returns canceled if disposed before the native call. This is not server payment cancellation. Keep fulfillment based on authoritative payment state. Session currency can be absent, and adjustable-quantity entries now use presence plus minimum/maximum rather than an enabled flag.

**3DS, forms and inputs:** iOS passes `threeDSecureParams.timeout` to native authentication timeout in minutes; Android applies `textField` customization. Android forwards card metadata in the inspected creation/confirmation paths and iOS adds it to the CardField-backed params branch. TypeScript adds card metadata and card shipping details declarations. iOS reuses CardForm/AU BECS views for style-only changes; despite the broader notes, the Fabric CardForm bridge drops empty/unknown focus values, so blur delivery is not established. Android CardField clear resets validation; AU BECS borders now use density-independent units. Android Add To Wallet serializes the ephemeral key as JSON rather than Kotlin map text.

**Expo and packaging:** web stand-ins prevent native-spec imports from breaking web-server bundling, including the Expo SDK 58 template described by Stripe. On web, result-style calls may return a `WebUnsupported` error, direct calls throw, and native UI remains unsupported. TypeScript documents platform-specific options; those comments do not create platform parity. The package tightens npm test exclusions and updates its development WebView dependency to `^14.0.1`; the peer range remains broad. Connect omits the legacy injected-object prop on iOS and on Android with parsed WebView versions 13.13.1 or above, keeping the before-content script. Its stricter host check applies only to navigation reaching that branch.

**Grounding excerpts** (relative to the 0.85.1 snapshot): `stripe-react-native.podspec:20`: `s.platforms = { ios: '15.0' }` (spacing condensed); `android/gradle.properties:6`: `StripeSdk_stripeVersion=23.26.0`; `StripeSdkModule.kt:1811`: "not supported on Android; use the hook's update"; `src/checkout/createCheckoutElements.ts:102`: `const { onResult: _onResult, ...configuration } = expressCheckoutElement;`; `src/specs/webUnsupported.ts:23`: `code = 'WebUnsupported';`.

### `@stripe/stripe-react-native@0.85.0` - Delta Ingest

**Identity:** tag `v0.85.0`, SHA `7d0ac623544e4722b315e08c31ca50bae67e6b4d`, published 2026-11-03 21:20:40 UTC (November 4 in Asia/Shanghai). Compared with `0.84.0` at `33ef1ee27ad7b7dc6be86e80b9830ab7daa696ed`. Native iOS advances to `26.16.0`; Android stays at `23.25.1`. The wrapper still declares iOS 13 in its podspec, which does not establish the pinned SDK's deployment minimum or a successfully resolved build. Several iOS PaymentSheet, Embedded and CustomerSheet diffs change SPI imports, not JavaScript behavior.

**Crypto Onramp:** the public `useOnramp()` hook adds `fulfillKycRequirements()` for documents/questionnaires, `presentTermsOfServiceIfNeeded()` for partner terms after Link authentication during onboarding, and `presentTermsAndConditionsIfNeeded()` for transaction terms before checkout. KYC resolves `Submitted`, `PendingVerification` or `NotRequired`; submission is asynchronous, not KYC approval. Terms resolve `Accepted` or `NotRequired`. Both bridges map cancellation to a `Canceled` error result and distinguish failures. The demo invokes these through separate, reauthenticated handlers, not automatic checkout gating.

**Android supplement comparison:** the three Kotlin entry points and callbacks do not exist at 0.84.0. In 0.85.0 a resumed Activity is required, each operation calls the native presenter, and its callback resolves and clears the corresponding stored promise. On iOS the ObjC exports forward to Swift, which requires a publishable key and configured coordinator and presents on the main actor. The new `CryptoNetwork.celo` value is confirmed in TypeScript. Android wallet registration/challenge creation still matches values against the native enum, returning an invalid-network error when no match exists. No Celo-specific native bridge branch, backend eligibility, or working device transaction was established. See [[stripe-crypto-onramp]].

**Internal Checkout Elements:** the factory, hook and types become `createCheckoutElements`, `useCheckoutElements` and `CheckoutElements`; the iOS wrapper switches to the native `CheckoutElementsController`. The package root and types barrel are unchanged. Express Checkout configuration is rejected before native creation, the element handle is null without it, and the inline view throws. Android and iOS session serializers report Apple Pay, Google Pay and Link as hard-coded unavailable placeholders. That is not a wallet availability check and does not disable separate PaymentSheet or Platform Pay integrations.

**iOS Payment Method Messaging:** replacement appearance or configuration cancels the previous create task before validating the replacement. Cancellation checks before and after async creation prevent a superseded result from replacing the message or publishing its completion. Invalid replacement input is not shown to clear an already-rendered message. See [[stripe-payment-method-messaging-element]].

**Connect:** the experimental, non-exported notification-banner wrapper is deleted, along with its task-form, sizing and opt-in in-app external-page wiring. The shared code still recognizes the internal component key, and external links that reach its external-navigation branch use `Linking.openURL`. The separate authenticated web-view method remains. This does not establish any change to hosted Connect component availability.

**Grounding excerpts:** `src/hooks/useOnramp.tsx:393`: "Submission is asynchronous and does not mean verification has completed."; `src/types/Onramp.ts:192`: `celo = 'celo'`; current supplement `OnrampSdkModule.kt:314`: `Lifecycle.State.RESUMED`; `ios/PaymentMethodMessagingElementView.swift:125`: `pendingCreateTask?.cancel()`; `src/components/ExpressCheckoutElementView.tsx:18`: "does not include native support for Express Checkout Element." Paths without a supplement label are within the 0.85.0 snapshot.

### `@stripe/stripe-react-native@0.84.0` - Additive Full Ingest

**Identity:** SHA `33ef1ee27ad7b7dc6be86e80b9830ab7daa696ed`, tag `v0.84.0`; published October 27 23:55:38 UTC / October 28 Asia/Shanghai, notes heading October 27. Native pins advance Android `23.24.0 -> 23.25.1`, iOS `26.15.0 -> 26.15.1`. This does not imply a React Native binding for every native feature.

**Breaking build requirements:** RN peer range becomes `>=0.75.0`; the new-architecture requirement predates this release. Native Stripe iOS CocoaPods resolution is no longer supported: remove the Podfile/Expo SPM opt-outs and enable dynamic frameworks. Expo's top-level plugin throws before registering native modifications when disableSPM is truthy; absent/false removes an older generated flag block. The internal helper that can write the old flag still exists, but is not a supported opt-out through this plugin. Legacy podspec dependency branches remain for ad hoc releases, not a working current fallback.

**Exact-SHA SPM helper supplement:** the separately retained `stripe_spm.rb` rejects the true Ruby opt-out and otherwise enables SPM. It checks dynamic-framework linkage, uses exact native-version packages from the Stripe SPM mirror unless an advanced branch override is configured, validates integration of the Pods package reference, and embeds/signs dynamic Stripe frameworks for normal/archive builds. Conditional Onramp products and idempotent hooks are implementation details, not newly introduced 0.84.0 features merely because this is the first full-file supplement. Preserve `react_native_post_install`; troubleshooting covers missing package references, embed phases and integrity errors. A parseable CocoaPods version below 1.10 is rejected; an unavailable/unparseable version skips that check, not a blanket toolchain compatibility guarantee. Expo precompiled modules require >=58.0.19 per the migration guide. Do not reinstate the removed Identity opt-out or infer resolved Identity compatibility.

**Public Checkout exports removed:** `src/index.tsx` removes useCheckout, createCheckout, CheckoutPaymentElementView and CheckoutCurrencySelectorElementView, while `src/types/index.ts` removes the Checkout type re-export. Their implementation/type files remain and gain `@internal`. This is an incompatible preview public-surface change missed by the empty machine API-change array. Do not recommend deep imports as supported merchant integration; ordinary Intent-based PaymentSheet is not removed. All earlier Checkout implementation findings remain valid for their recorded versions.

**Internal preview behavior:** shipping-address appearance now maps colors, primary-button font/colors/shapes and form insets on Android; iOS maps the shared appearance parser's font/colors/shapes/shadow/insets/button fields. Form font and input shapes are documented iOS-only. Android omitted inset edges use 20dp horizontal, 0 top and 40dp bottom when an inset map is provided; native constructors own other omitted defaults. Type comments describe platform-specific button text/border/height defaults, not independent proof of every native default. iOS applePay.display='never' returns nil before merchant-ID validation; omitted/automatic display still validates the ID when an applePay configuration is supplied, and unsupported display strings throw. The mandate-text default comment changes false to true, but wrappers still set it only when provided; this alone does not date a native default change.

**Android PaymentSheet:** PaymentSheet and custom FlowController now track None / IntentCreation / ConfirmationToken callback kinds and rebuild when kind changes. Builders register callbacks, so reconfiguration alone previously could retain the wrong kind; PaymentSheet unregisters its signal before rebuild. This is source evidence for the registration repair, not device verification or a general exactly-once/concurrent-call guarantee.

**Connect:** only iOS non-click navigation takes the early allow path now; Android external links proceed through allowed-host checks and configured native browser/Linking presentation regardless of navigation type. CSV detection additionally recognizes stripe-data-exports.s3.amazonaws.com and routes matches to native download/share. The older export-domain/subdomain/pathname checks remain, so this is not strict host allowlisting or generic WebView security hardening. No runtime share/browser test was performed.

**Grounding excerpts, all from the 0.84.0 snapshot's files directory:**
- `MIGRATING.md:5`: "React Native 0.75 or later is required."
- `src/plugin/withStripe.ts:52`: `if (props.disableSPM) {`
- `android/src/main/java/com/reactnativestripesdk/PaymentSheetManager.kt:247`: `if (paymentSheet == null || paymentSheetCallbackKind != callbackKind) {`
- `src/connect/EmbeddedComponent.tsx:841`: `if (Platform.OS === 'ios' && navigationType !== 'click') return true;`
- `ios/Checkout/CheckoutConfigurationMapper.swift:331`: `case "never": return nil`

**Scope:** current/prior 252/252 retained files, 18 modified/234 unchanged, plus one immutable supplement; all 505 identities checked. Full assignment 264 paths; all 45 upstream paths dispositioned, no packet gaps/unclassified changes. User-approved focused reading covers changed retained source, affected prior code, supplement and cumulative history, with generated inventories/unchanged content/duplicated diff checked mechanically. Raw changelog retains all 1,307 prior lines with 12 inserted lines. Existing concepts updated before source; source_count and every earlier version block retained. No SDK/device/payment test, automatic collection-policy expansion, commit or push.

### `@stripe/stripe-react-native@0.83.0` - Additive Full Ingest

**Identity:** SHA `0f2889564760efd8f0bff13f2666814053f06dfc`, tag `v0.83.0`; publication 2026-10-21 17:13:22 UTC (October 22 Asia/Shanghai), notes heading October 20. Native pins advance Android `23.23.0 -> 23.24.0`, iOS `26.14.0 -> 26.15.0`. This does not include native iOS 26.15.1 or imply bindings for every native feature.

**Shipping Address Element, private preview:** opt in with `shippingAddressElement: {}` when creating Checkout; optional title/buttonTitle customize its labels. Controller and hook expose a nullable handle, captured from creation configuration. Its `present()` resolves after requesting presentation, not after dismissal, selection or server acceptance. Observe `session.shippingAddress` separately. Android requires a non-finishing resumed ComponentActivity, checks configuration and registers shipping results on its shared Activity-scoped presenter, including recreation via another element. iOS retains `getShippingAddressElement()` only when configured and requires a visible, non-dismissing presenter. Disabled/destroyed lifecycle and bridge error handling remain. This is neither general availability nor a device-tested merchant integration.

**Incompatible Checkout preview types:** payment appearance/row-selection/wallet/Link types move under `Checkout.PaymentElementConfiguration`; selector appearance/colors/shapes/labels move under `Checkout.CurrencySelectorElementConfiguration`. For example, `Checkout.CurrencySelectorElementAppearance` becomes `Checkout.CurrencySelectorElementConfiguration.Appearance`. Checkout's `BillingDetailsCollectionConfiguration` and `paymentElement.billingDetailsCollectionConfiguration` disappear, with the prior iOS address-setting mapper removed. Checkout Apple Pay configuration drops merchantCountryCode and retains optional buttonType; merchant ID still comes from initialization. Do not remove ordinary Intent-based PaymentSheet billing or Platform Pay country settings because these preview-only types changed.

**State/display plumbing:** both session serializers now forward optional `paymentOption.sublabel`, separate from the primary label. Existing mandate HTML is not newly introduced here. Android immediately emits updating when native work starts, without waiting for potentially slow icon serialization; this can carry the last serialized session rather than a newly refreshed one. Android selector color mapping now respects root alwaysLight/alwaysDark before system mode; automatic live theme refresh is not proven. PaymentSheet, Embedded and CustomerSheet only call preferredNetworks when the input list exists, leaving omitted defaults to native; no native default order is inferred.

**Connect fix:** a new `buildInjectedObjectScript` double-stringifies initialization/component data, embeds it as a JS string literal and installs a non-writable/non-configurable `injectedObjectJson` accessor before content load. The original injected-object prop is retained for older Android WebView paths. This supports the announced quote/backslash/backtick startup-hang fix; neither universal WebView-version coverage nor general injection/XSS security is established. No hosted or device execution was performed.

**Other changes:** AddressSheet deprecates the Android googlePlacesApiKey prop without removing it or its forwarding; keyless autocomplete is release/documentation evidence because native address-launcher changes are outside the capsule. PlatformPayButton adds explicit-height documentation/example but no rendering logic change. README adds host-localization setup: iOS app language declarations/CFBundleLocalizations and mixed-localization guidance, versus Android device/per-app language. Gradle adds JVM memory/encoding settings without changing SDK floors. iOS PaymentSheet/Embedded only correct a credential-conflict error string; confirmation-token and mandate behavior already existed and must not be labeled new.

**History/limits:** all 1,295 earlier raw changelog lines are unchanged, with twelve release-block insertions. Earlier wiki sections, preview stubs/limitations and native baselines remain version-qualified. No new cross-company comparison or source-count increase.

**Grounding excerpts** (paths under `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/`):
- `src/types/Checkout.ts:84`: `The promise does not wait for dismissal or report the customer's selection.`
- `src/types/Checkout.ts:154`: `shippingAddressElement?: ShippingAddressElementConfiguration;`
- `src/connect/injectedObjectScript.ts:15`: `const jsonLiteral = JSON.stringify(JSON.stringify(injectedObject));`
- `src/components/AddressSheet.tsx:48`: `@deprecated Omit this prop. Autocomplete now does not require a Google Places API key.`
- `android/src/main/java/com/reactnativestripesdk/checkout/NativeCheckoutControllerInstance.kt:138`: `if (isUpdating && confirmation == null && !destroyed) emit("updating")`

### `@stripe/stripe-react-native@0.82.0` - Additive Full Ingest

**Identity/announcements:** exact SHA `6c2020d4b4c9c2f75c01690df5b084a6c046c585`, tag `v0.82.0`; GitHub release published 2026-10-14 13:40:50 UTC, while the raw changelog heading says 2026-10-13. Notes announce native iOS `26.13.0 -> 26.14.0`, Android `23.22.0 -> 23.23.0`, Android font-underscore validation, immediate PaymentSheet closure after JS reload/Activity recreation and optional-provisioning R8 fixes. The broader Checkout and Onramp findings below come from the retained comparison/code, not solely those notes.

**Checkout currency selector, private preview:** the root exports `CheckoutCurrencySelectorElementView`; controller and hook expose nullable `currencySelectorElement`. Provide `currencySelectorElement: {}` (or appearance settings) in creation configuration to enable it when Adaptive Pricing is available. Android reports availability only when the configuration key exists and the native session supports it; iOS creates the element only for configured/available sessions. This creation-time nullable handle is not universal access or a reactive merchant-capability API. A WeakMap rejects foreign element objects; render only a non-null SDK-owned handle.

The view follows native measured height, starting at 1 and remounting for controller-ID changes. iOS prevents a second mount, listens for session/height changes and detaches on window removal, recycle or destruction. Android obtains the Activity-scoped native presenter, measures Compose content and detaches when removed or its controller is destroyed. No device test establishes every remount/layout case. Appearance maps padding, font/scale, shapes, label content (`automatic`, `currencyCode`, `amount`) and colors. iOS uses dynamic UIColor providers; Android selects a palette from the current system configuration during mapping, so automatic live selector-theme refresh is not established. This is not the zero-height placeholder removed in 0.76.0, ordinary PaymentSheet or proof of web Checkout parity.

**Incompatible preview contracts:** `CheckoutPaymentElementViewProps` no longer extends ViewProps, and the component forwards neither generic props nor caller style. It owns width/height; put layout/accessibility on surrounding views. Checkout-specific `GooglePayConfiguration.testEnv`, `SavePaymentMethodOptInBehavior` and `PaymentElementConfiguration.savePaymentMethodOptInBehavior` are removed. The iOS opt-in mapper is also removed; Android previously had commented/deferred setters for these options, not equivalent supported behavior. Do not infer removal of ordinary PaymentSheet/Platform Pay Google Pay environment settings or a replacement save-consent policy.

**Checkout bridge gaps closed:** iOS now calls `instance.checkout.updateEmail(email)` rather than deliberately rejecting; Android passes nullable shipping addresses directly to the native controller rather than returning its earlier unsupported-clear error. Android also maps default phone, root font/shapes and embedded row appearance (radio/checkmark/disclosure/floating). Existing Session-controlled Android billing collection and narrower iOS address mapping remain. These implementation changes do not prove preview access, backend acceptance, retries or payment success.

**Android images/lifecycle/build:** Embedded Payment Element and Checkout serialize payment-option icons through native `loadIcon(isSystemDarkTheme)`, with the existing five-second timeout/empty-image fallback. Embedded collection observes system-theme changes; Checkout uses the current non-destroyed Activity configuration or application fallback during serialization. A new theme alone is not shown to trigger every Checkout session emission. Application-owned Activity callbacks are unregistered before re-registration and on module invalidation, addressing the announced reload/recreation failure without guaranteeing universal recovery or exactly-once result delivery. The shared font validator accepts alphanumeric characters/underscores and still rejects missing resources. Messaging's font contract is updated too. Optional compile-only provisioning excludes private `play-services-tapandpay` transitively for AGP 9 release lint; the separate R8 `-dontwarn com.stripe.android.pushProvisioning.**` change is hunk-level evidence in an excluded file, not a retained full implementation or executed release build.

**Onramp contacts/hint:** optional `countryHint` helps merchant-of-record selection before an established KYC region, which takes precedence; omit unknown country. Retained iOS configuration forwards it into coordinator creation; Android forwarding is visible only in excluded-mapper hunks. Wallet-return KYC data gains optional email, normalized E.164 phone and rawPhone for Link registration/prefill, not automatic KYC submission. The iOS input mapper still constructs KYC without those contacts. Request Apple Pay contacts through shipping fields and name/address through billing fields; Google Pay email/full billing/phone requirements belong in Onramp configuration. Samsung contact collection uses `collectContactInformation`, documented default false, with Android forwarding shown in hunks. Validate phone before registration; use rawPhone for display/correction only. The fully retained example prefills name/address and address-update forms, preserving missing fields and asking for review; the separate registration-screen prefill is patch-only. Collection is not checkout/KYC completion. See [[stripe-crypto-onramp]].

> [!warning] Contradiction
> This snapshot's changelog inserts the Platform Pay contacts/Samsung note under 0.81.0 retrospectively. The earlier immutable 0.81.0 types/bridges lacked those additions; their observed boundary is the exact 0.81.0 -> 0.82.0 comparison. Preserve both records without asserting the note proves first implementation in 0.81.0. Older unsupported email/null-shipping descriptions remain correct for their named versions, but must not be applied to 0.82.0. See [[stripe-react-native-sdk]] and [[stripe-crypto-onramp]].

**History/limits:** all 1,281 earlier upstream changelog lines remain, with 14 insertions including that retrospective note. Full mode is additive; previous wiki sections/raw references remain. Native pins do not include iOS 26.15.0 or Android 23.24.0, and their newer KYC/label changes cannot be assumed to have React Native bindings. Tests, unretained examples, backend enforcement and delegated SDK internals are not full-file evidence. No supplements, native execution or cross-company comparison were added.

**Grounding excerpts:**

> "This API is in private preview and can change without notice."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/src/types/Checkout.ts:17`

> "to enable the element when Adaptive Pricing is available."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/src/types/Checkout.ts:133`

> `try await instance.checkout.updateEmail(email)`
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/ios/StripeSdkImpl+Checkout.swift:91`

> "Wallet email for Link registration or UI prefill. Not submitted by attachKycInfo."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/src/types/Onramp.ts:254`

> "A Checkout Currency Selector Element can only be mounted once."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/ios/Checkout/CheckoutCurrencySelectorElementContainerView.swift:37`

### `@stripe/stripe-react-native@0.81.0` - Additive Full Ingest

**Private-preview Checkout:** TypeScript replaces notImplemented presentation/confirmation with NativeStripeSdk calls, returning operation values while retaining active-controller checks/error normalization. `paymentElement.present()` resolves after requesting presentation, not after dismissal or selection. Observe session/paymentOption state separately. Android requires a non-finishing resumed ComponentActivity; iOS requires a visible presenter that is not being dismissed. Missing controller/host rejects. Confirmation is guarded per controller against overlapping calls and reports confirming status while pending.

Android waits on the native controller result callback, refreshes serialized session state before returning and resets ready/updating in finally. iOS awaits native confirm in a MainActor Task, updates the session/status and completes its bridge callback. Controller destruction cancels owning Android scope; iOS explicitly cancels the confirmation task and completes its callback with CancellationError. No wrapper confirmation timeout is established, and canceling bridge work is not proof of canceling a server payment.

Both serializers preserve completed/canceled/failed outcomes; completed carries paid/unpaid/noPaymentRequired. Android additionally requires native Session.Status.Complete for a completed result or throws, which becomes a rejected bridge promise. Native failure results resolve with an error object; invocation/lifecycle errors can reject separately. Handle both forms and retain server-state/webhook fulfillment checks. Completed does not mean paid, and no native device payment was tested.

> [!warning] Contradiction
> The 0.80.0 history correctly records throwing modal/confirmation stubs. At this exact 0.81.0 boundary both are replaced by native calls. Preserve that old history but do not use its unsupported-call conclusion for 0.81.0. This does not establish general availability, merchant eligibility or parity with web Checkout. See [[stripe-react-native-sdk]].

**Remaining Checkout gaps/layout:** iOS updateEmail still explicitly throws; Android clearing shipping with a null address remains unsupported. The unchanged reactive hook/server-update machinery retains earlier generation/callback and retry/idempotency limits. Android's inline Compose host posts remeasurement/layout requests when attached; its manager registers topHeightChanged/onHeightChanged and controllerId prop wiring. Source changes do not establish complete layout correctness across devices. New Checkout cart/playground examples are comparison-hunk evidence only, not retained standalone files or tested integration recipes.

**Android PaymentSheet host handling:** configure compares the current FragmentActivity to a weak stored host and clears cached PaymentSheet/FlowController on change, then recreates via configureMode. Initialization and presentation use a host-owned PromiseViewModel; result/option callbacks resolve that captured model. ConfirmPromise remains a separate custom-flow path and result delivery still waits for an Activity. The model stores one mutable Promise and does not clear it in resolve: this is not per-manager/per-call isolation, exactly-once completion or universal automatic recovery. Reconfigure for the current host and regression-test navigation/recreation/overlapping presentation. Native callback machinery remains delegated; no device test validates the release-note fix.

**CustomerSession requests:** The public client-secret provider still returns customerId/clientSecret. JavaScript internally receives requestId, echoes it with credentials, and catches provider rejection into a request-ID/error response. Android keeps UUID-keyed deferred requests, validates nonempty credentials, propagates provider errors, removes completed IDs and invalidates pending requests when CustomerSheet is destroyed. iOS uses a MainActor per-sheet continuation registry, removes before resuming, handles cancellation and invalidates on reinitialization/module teardown. Both return explicit missing/unknown/completed-request-ID bridge errors. Event emitter/spec/Objective-C bindings carry the changed payload and iOS setup/callback dispatch is main-thread gated.

Request IDs correlate responses; they do not authorize customer ownership or prove tenant isolation. The SetupIntent-secret provider and other adapter callbacks retain single-slot handling, outside this specific fix. JavaScript provider errors are forwarded as text, not comprehensively redacted; a never-settling provider has no demonstrated request timeout. Do not generalize the announced crash/loading fix to every callback/teardown scenario.

**Financial Connections and ConfirmationToken:** FinancialConnectionsEvent adds required string financialConnectionsSessionId, forwarded from native events on both platforms; update typed mocks/consumers. Notes announce events after the identifier exists, while native emission timing is delegated. Android ConfirmationToken.setupFutureUsage maps OnSession/OffSession/None (not on_session/off_session/none); Blank and absent values become null, matching the existing TypeScript-facing convention. Existing request-side values remain unchanged. DisplayPixDetails is added to Android generic next-action cases returning null/not requiring that custom handling; this is not a direct JS Pix QR recipe or proof of method eligibility.

**Native pins and history:** Android advances 23.21.0 -> 23.22.0, iOS 26.12.1 -> 26.13.0. This does not include Android 23.23.0, nor prove every new native API has a React Native binding. Existing architecture/SPM requirements remain; Gradle additions are test-only. All 1,264 prior upstream changelog lines remain with 17 insertions. Full ingest adds knowledge rather than replacing older baselines.

**Grounding excerpts:**

> "This API is in private preview and can change without notice."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/src/types/Checkout.ts:16`

> "The promise does not wait for dismissal or report the customer's selection."
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/src/types/Checkout.ts:62`

> `check(confirmation == null) { "Checkout confirmation is already in progress." }`
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/checkout/NativeCheckoutControllerInstance.kt:67`

> `guard let continuation = pending.removeValue(forKey: requestId) else { return false }`
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/ios/CustomerSheet/CustomerSessionRequestRegistry.swift:32`

> `ConfirmPaymentIntentParams.SetupFutureUsage.OnSession -> "OnSession"`
>
> `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/utils/Mappers.kt:1175`

### `@stripe/stripe-react-native@0.80.0` - Delta

**Financial Connections private preview:** `preCollectedConsent` is accepted by account/session collection, bank-account token collection and Intent bank collection on both platforms. Supply the server-created Consent object's ID and Unix-second timestamp captured at affirmative acceptance of the complete Stripe-issued text. Reuse the same timestamp on retries rather than resetting it at launch. Stripe may still show its own consent pane; this does not guarantee consent UI is bypassed or preview access granted.

The bridges map optional consent to native launchers and fail missing/empty ID or nonnumeric timestamp fields within a supplied consent map. Android converts Double to Long; iOS NSNumber to intValue. These are basic shape checks, not comprehensive authenticity, freshness or valid-time enforcement. Omission leaves the ordinary consent path. Session/token collection respects connected-account configuration already present in the bridge.

**Demo flow, patch-only:** The example obtains account holder, issued consent text/locale/expiry and collection session from its demo backend, renders the full text, checks expiry when the buyer presses Agree, captures seconds and launches collection. It clears its overlay before the native sheet and restores the default publishable key when switching back. The configured default merchant lacks preview access. Its custom-secret-in-mobile setup is demo-only and must not be copied into production: keep secret keys on the merchant backend. Server Consent API semantics require separate evidence; demo routes are not public Stripe API endpoints.

**Inline Checkout element:** A WeakMap resolves only SDK-owned elements to controller IDs; unknown objects throw. React starts native height at 1, remounts on controller-ID changes and animates height updates. The iOS UIKit container uses native intrinsic height, permits one mount of an owned element, and detaches on window removal/recycle/destruction. Android Compose measures independent of the React height, obtains a presenter for the current ComponentActivity and releases it when that Activity is destroyed. Controller destruction notifies mounted views to detach on both platforms. Missing native controller/Activity means no attachment; source inspection does not prove all lifecycle recovery cases.

**Remaining limits:** Modal presentation and confirmation still throw; hook/server-update from 0.79.0 and platform-specific mutation gaps persist. Native versions remain Android `23.21.0`/iOS `26.12.1`. No native build, consent authorization or device payment test. Existing knowledge/count retained.

**Grounding:** FinancialConnections.ts:7 states Stripe may still show its consent pane; :16 requires reusing acceptance time on retries; createCheckout.ts:153/:190 retain modal/confirmation stubs; iOS container:35 says one mount only.

### `@stripe/stripe-react-native@0.79.0` - Delta

**Announced updates:** Native pins advance Android `23.20.0 -> 23.21.0`, iOS `26.12.0 -> 26.12.1`. Connect's loading overlay/spinner uses configured background/text colors, with white/black fallback. This changes loading appearance, not merchant-account authorization or payment state.

**Additional Checkout implementation:** `useCheckout` replaces its stub with loading/ready/updating/error/idle lifecycle and native session observation. It destroys controllers on disable/reload/unmount, tracks asynchronous generations, and destroys a late-created stale controller. `getConfiguration` changes do not automatically reload; reload calls the latest function. Initialization errors populate state; explicit reload rejection is retained.

`runServerUpdate` now creates an operation ID, subscribes before starting native work, filters both controller and operation IDs, and invokes the merchant callback once upon native request. It reports callback success/error to native and removes its listener on settlement. Android waits on a deferred completion; iOS waits on a continuation and cancels pending continuations when destroyed. Android scope cancellation also follows destruction. No wrapper callback timeout, backend idempotency or automatic retry is established. Update the session on the merchant backend; the native SDK owns its refresh operation.

**Remaining gaps:** `paymentElement.present` and `confirm` still throw; `CheckoutPaymentElementView` is hash-identical to its stub. iOS email mutation and Android null shipping clearing retain 0.78.0 limits. The hook/handshake implementation is not evidence of complete payment or private-preview access. Android adds MbWayAwaitAuthorization to existing next-action switches; do not infer new merchant enablement. The patch-only SPM helper guards missing TARGET_BUILD_DIR before embedding. Older knowledge/count preserved, no native build or payment test.

**Grounding:** useCheckout.ts:40-41 says changing getConfiguration does not reload automatically; createCheckout.ts:136/:173 retain presentation/confirmation stubs; EmbeddedComponent.tsx:855 sets colorText with black fallback.

### `@stripe/stripe-react-native@0.78.0` - Additive Full Ingest

**SPM migration:** The native Stripe iOS dependency moves to `stripe-ios-spm` with an exact version pin; the React Native wrapper still installs through CocoaPods. The complete new SPM helper is preserved in comparison hunks, outside the standalone capsule. It requires CocoaPods >=1.10 in SPM mode, verifies dynamic linkage/package references/project integrity, conditionally links Onramp, and adds an idempotent app embed/sign phase for dynamic Stripe frameworks. Opting out removes that phase. Expo's `disableSPM` plugin adds/removes its tagged Podfile block. RN <0.75 is deprecated, not immediately hard-rejected by the SPM selector. No install/build was executed.

**Partial Checkout implementation:** `createCheckout` subscribes before native creation, returns observed session/status and stable paymentElement ownership, bridges shipping/promotion/clear operations and destroys its controller/listeners idempotently. Android supports native email updates; iOS explicitly rejects email mutation because its pinned SDK lacks the method. Android null shipping addresses are rejected; iOS delegates the optional address to native. Payment presentation, `runServerUpdate` and `confirm` remain unimplemented, and the hook/view remain hash-identical stubs. Do not infer a complete Checkout flow or preview eligibility from bridge presence.

**Lifecycle/contracts:** JS-generated IDs and per-controller listener filtering replace the old registry/sequence buffer. Android observes session/updating flows and cancels work on destroy/invalidation; iOS observes publishers and checks controller identity after mutation. Session serializers expose status/totals/order items/payment-option details. Item-level amountDetails and adjustableQuantity.enabled replace earlier declared shapes; lastPaymentError, useAutocompleteEndpoints, group amountDetails and item discount are removed. Android payment-option images have a five-second loading timeout and empty-string fallback. These are bounded implementation findings, not cross-platform runtime proof.

**Financial Connections/compatibility:** Adds `no_eligible_accounts` and Android-only `web_browser_unavailable`; Android emits the native error enum's string value. AwaitAuthorization is handled in Android next-action switches, without proving a new method's merchant availability. Native pins advance Android `23.19.0 -> 23.20.0`, iOS `26.11.0 -> 26.12.0`. Older validated knowledge remains intact.

**Grounding:** `MIGRATING.md:7` specifies `use_frameworks! :linkage => :dynamic`; README.md:79 deprecates RN below 0.75; createCheckout.ts:122 is `present: notImplemented,`; iOS StripeSdkImpl+Checkout.swift:91 rejects unsupported email updates.

### `@stripe/stripe-react-native@0.77.0` - Additive Full Ingest

**Architecture migration:** TurboModules/Fabric are now mandatory. Set Android `newArchEnabled=true`, iOS `RCT_NEW_ARCH_ENABLED=1`, and Expo `newArchEnabled: true`. Android build configuration rejects disabled new architecture; the podspec rejects explicit `0` and always installs Core/NewArch. Old iOS view managers and Android legacy codegen sources are removed; Fabric component implementations remain. The event-emitter compatibility layer is for new-architecture RN below 0.80, not restored old-architecture support.

**Android wallet lifecycle:** Google Pay payment-method/token creation moves from AutoResolveHelper/request-code dispatch to `GooglePayRequestLauncher` and the Activity Result API. It re-registers after Activity recreation, destroys request resources after callbacks, and rejects overlapping requests. Successful status with no PaymentData becomes an explicit failure; canceled status remains distinct. PaymentSheet result delivery now waits for a current Activity, with single-run lifecycle cleanup. Retest rotation, background/resume, cancellation and rapid repeated taps; no device test was performed.

**Onramp:** KYC adds optional `idType`: US `social_security_number`, Canada `ca_sin`, Colombia `co_nit`, Philippines `ph_tin`. Documented default and native fallback are SSN; account/region eligibility is not established. The demo resets identifiers when residence changes. Android presenter recreation is announced and visible in changed hunks, but complete Android Onramp implementation remains outside the capsule.

**Checkout scaffolding, not availability:** Both native configuration mappers are added while the public stubs remain hash-identical to 0.76.0. Android uses Session-controlled billing collection, has deferred TODO setters for phone/save opt-in/Google Pay environment and parts of appearance; iOS billing configuration currently maps address only. iOS Apple Pay mapping requires a configured merchant identifier. The mapper contracts do not establish functioning creation, confirmation or rendering.

**Connect:** Internal auth-challenge setter/callback wiring is omitted from public prop types and is explicitly not an authorization boundary. Financial Connections cancellation returns null session/token/error, successful completion without a session yields `UnexpectedError`, and cleanup moves to an idempotent finalizer. These changes come from implementation comparison, not headline notes.

Native pins advance Android `23.17.1 -> 23.19.0`, iOS `26.9.0 -> 26.11.0`. This additive full ingest preserves all older API/history findings. Grounding: `README.md:76` requires new architecture; `src/types/Onramp.ts:250` documents the SSN default; `StripeSdkModule.kt:895` rejects a request already in progress; `src/connect/EmbeddedComponent.tsx:663` reports completion without a session.

### `@stripe/stripe-react-native@0.76.0` - Additive Full Ingest

**Onramp:** `useOnramp().deleteWalletAddress(walletId)` deletes a registered wallet from the authenticated current Link account and resolves an optional error. iOS delegates to the native coordinator; Android result mapping is visible only in comparison hunks. The demo fetches wallet records via its backend, deletes by ID, then removes local entries and resets selected wallet/challenge state when appropriate. Deletion does not transfer cryptocurrency. Backend propagation, idempotency and retry guarantees remain unproven.

**Checkout contract replacement:** The root newly exports `useCheckout`, `createCheckout` and `CheckoutPaymentElementView`; `CheckoutController` owns session, payment element, mutations, confirmation and destruction. `UseOptions` declares `enabled` and `getConfiguration`; creation options require a Session client secret and `returnURL`. The new session model uses `orderSummaryItems`, `totals` and typed lifecycle/payment status, replacing the previous internal session shape. These are declarations, not functioning runtime support at this SHA.

> [!warning] Contradiction
> Earlier source text described Checkout mutations and CurrencySelectorElement as normal payment surfaces. Prior 0.75.0 native Checkout methods already rejected calls as temporarily unavailable, and currency-selector views reported zero height. In 0.76.0 the replacement `useCheckout` explicitly returns error/idle with null session/element and rejects every operation; controller creation and view rendering throw. This corrects the earlier capability inference, not a regression from a proven working Checkout flow. See [[stripe-react-native-sdk]].

The old CurrencySelectorElement/native specification, Checkout bridge methods, `PaymentSheet.CheckoutSetupParams` and Embedded Payment Element Checkout overload are removed. Ordinary Intent-based PaymentSheet and Embedded Payment Element remain separate. Native controller registries generate opaque IDs, advance per-controller event sequence numbers and destroy resources on removal/invalidation; JavaScript event buffering rejects duplicate/out-of-order sequence values. This lifecycle scaffolding does not make Checkout usable.

**Compatibility:** Native dependencies advance Android `23.16.0 -> 23.17.1`, iOS `26.7.0 -> 26.9.0`. The retained migration guide still documents SDK 36 and the older Platform Pay migration. The full ingest adds this broader API/architecture boundary while preserving older knowledge; it used the user's focused-reading exception and hash checks for unchanged evidence, not a full upstream-tree read.

**Grounding:** `src/hooks/useOnramp.tsx:313-314` states "Deletes the given crypto wallet from the current Link account." / "Requires an authenticated Link user."; `src/hooks/useCheckout.ts:5` states "This version of @stripe/stripe-react-native does not include native support for the Checkout private preview."; its line 32 is `status: enabled ? 'error' : 'idle',`. Prior `ios/StripeSdkImpl.swift:41` records temporary Checkout unavailability.

### `@stripe/stripe-react-native@0.75.0`

Adds Android Samsung Pay configuration, readiness checks, collection, and example wiring to Crypto Onramp. Adds five wallet-verification error discriminants to TypeScript and iOS mapping (Android mapping changes are visible in the comparison). Native pins advance Android `23.15.0` to `23.16.0` and iOS `26.6.0` to `26.7.0`. Review exhaustive error/payment-display switches and supply Samsung's runtime SDK before enabling the option. No broad checkout architecture replacement is established by this delta.

### `@stripe/stripe-react-native@0.74.0`

This contained delta adds iOS Apple Pay `supportedNetworks`, which restricts the networks offered for a payment request and overrides the default and additionally enabled sets. The native wrappers advance Stripe iOS from `26.5.0` to `26.6.0` and Stripe Android from `23.14.0` to `23.15.0`.

The same exact SHA contains experimental Connect notification-banner and external-link handling. Because the banner is not exported from the retained package root or Connect component barrel, it is recorded as implementation evidence rather than a generally supported integration surface.

### `@stripe/stripe-react-native@0.73.0`

This contained delta updates Stripe iOS from `26.4.1` to `26.5.0` and Stripe Android from `23.13.1` to `23.14.0`. The private-preview Link Controller gains billing-detail collection configuration and cross-platform appearance mapping, and Crypto Onramp exposes the Tempo network.

The retained implementation diff also corrects iOS deferred-intent parsing: PaymentSheet and Embedded Payment Element now read `captureMethod` from the nested `intentConfiguration.mode` object rather than the top-level object. This implementation-backed correction is not listed in the release note, so it is attributed to the exact `0.72.0--0.73.0` comparison rather than generalized beyond the retained bridge code.

### `@stripe/stripe-react-native@0.72.0`

The exact release updates Stripe iOS from `26.3.0` to `26.4.1`, Stripe Android from `23.12.0` to `23.13.1`, and changes private-preview Link Controller SetupIntent handling from automatic confirmation during presentation to an explicit post-selection confirmation call.

The full baseline also establishes the broader current package architecture and API surface. Those baseline findings must not be attributed solely to the `0.72.0` patch note.

### Accumulated `0.66.0--0.71.0` Milestones

- `0.66.0--0.70.0`: expanded crypto onramp compliance, typed errors, wallet ownership, network support, and payment collection.
- `0.68.0`: changed push-provisioning contracts and added wearable-related support.
- `0.69.0`: recorded Connect Account Onboarding, Payments, and Payouts embedded components as generally available, while standalone Link Controller remained private preview.
- `0.71.0`: added Pay by Bank to direct PaymentIntent and SetupIntent confirmation.

These milestones are synthesized from the retained cumulative changelog. They are not an automated file-by-file comparison against the old manual capsule.

### Legacy `@stripe/stripe-react-native@0.65.1`

The May 2026 manual capsule established PaymentSheet, Platform Pay, CardField/CardForm, AddressSheet, CustomerSheet, Payment Method Messaging, Financial Connections, Radar, Connect, crypto onramp, the app-store purchase boundary, and the Android SDK 36 migration requirement. The `0.72.0` ingest adds to this history rather than replacing it.

## Integration Guidance

- Prefer PaymentSheet for a maintained prebuilt checkout and Embedded Payment Element when the payment-method UI must live inside a merchant-owned layout.
- Keep Intent and session creation on the backend; pass only publishable configuration and client secrets to the mobile app.
- Use `usePlatformPay` rather than removed Apple Pay and Google Pay hooks.
- Treat Link Controller as private preview and implement the explicit `confirmLinkControllerSetupIntent` step for `0.72.0`.
- On `0.73.0`, pass Link billing collection and appearance under `LinkController.Configuration`; do not assume those private-preview fields are enabled for every account.
- For iOS deferred-intent PaymentSheet or Embedded Payment Element flows, place `captureMethod` inside `intentConfiguration.mode`.
- On `0.74.0`, use Apple-documented `PKPaymentNetwork` raw values in `supportedNetworks` and test the resulting iOS sheet; do not expect `additionalEnabledNetworks` to remain additive when the restriction is supplied.
- Before `0.88.0`, do not build against internal notification-banner files. From `0.88.0` use the public Connect banner export and let the Android SDK register its own `stripe-connect` scheme.
- Verify Expo, React Native, native SDK, Android SDK, and iOS deployment compatibility before upgrading.
- Re-test both platforms when the React Native package changes because a patch can update delegated native SDKs without changing the JavaScript integration shape.
- Confirm app-store payment policy for digital goods before choosing Stripe mobile payment APIs.

## Related

- Company: [[stripe]]
- Concept: [[stripe-react-native-sdk]]
- Native dependencies: [[source-github-stripe-ios]], [[source-github-stripe-android]]
- Server-side counterpart: [[stripe-node-sdk]]
- History: [[changelog-github-stripe-react-native]]

## Raw Sources

- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/manifest.json` - 0.88.1 source inventory
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.88.1/2026-12-28/manifest.json` - release identity and adjacent `release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.88.0--0.88.1/comparison.json` - 0.88.0 to 0.88.1 comparison and adjacent diff
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/files/ios/StripeSdkImpl+PaymentSheet.swift` - Apple Pay handler and address mapping
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/files/ios/StripeSdkImpl+Embedded.swift` - shared handler and default billing details
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/files/ios/ApplePayUtils.swift` - request types and merchant token context amounts
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/files/ios/CustomerSheet/CustomerSheetUtils.swift` - CustomerSheet prefill
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/files/ios/StripeSdkImpl.swift` - Onramp KYC input
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/files/ios/ConnectInline/ConnectInlineSheetCoordinator.swift` - scroll gesture handling
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/files/android/src/main/java/com/reactnativestripesdk/utils/Mappers.kt` - 3DS Next button mapping

- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/manifest.json` - 0.88.0 source inventory
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.88.0/2026-12-28/manifest.json` - release identity and adjacent `release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.87.0--0.88.0/comparison.json` - 0.87.0 to 0.88.0 comparison and adjacent diff
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/files/src/index.tsx` - banner export
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/files/src/connect/EmbeddedComponent.tsx` - Financial Connections, return routing and loading
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/files/android/src/main/AndroidManifest.xml` - application-specific host
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/files/android/src/main/java/com/reactnativestripesdk/StripeConnectDeepLinkInterceptorActivity.kt` - host and scheme checks
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/files/android/src/main/java/com/reactnativestripesdk/FinancialConnectionsSheetManager.kt` - optional token mapping
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/files/ios/StripeSdkImpl.swift` - presentation guard

- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/manifest.json` - 0.87.0 source inventory
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.87.0/2026-12-28/manifest.json` - release identity and adjacent `release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.86.0--0.87.0/comparison.json` - 0.86.0 to 0.87.0 comparison and adjacent diff
- `tracking/github/repos/stripe/stripe-react-native/evidence-attachments/github-68faade022304b3b84ba/attachment.json` - work item attachment
- `raw/github/stripe/stripe-react-native/supplements/2026-12-28-1d9cc66-6e5e3e2a/manifest.json` - exact-SHA supplemental inventory
- `raw/github/stripe/stripe-react-native/supplements/2026-12-28-1d9cc66-6e5e3e2a/files/android/src/onramp/java/com/reactnativestripesdk/OnrampMappers.kt` - supplemental implementation
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/files/src/types/Onramp.ts` - filter scopes
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/files/android/src/main/java/com/reactnativestripesdk/PaymentElementConfig.kt` - Android brand fallback
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/files/ios/Mappers.swift` - Link configuration
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/files/ios/StripeSdkImpl+PaymentSheet.swift` - shared brand conversion
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/files/example/src/screens/Onramp/CryptoOnrampFlow.tsx` - demo consent and return flow
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/files/ios/ConnectInline/ConnectInlineSheetViewController.swift` - safe-area handling

- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/manifest.json` - 0.86.0 source inventory
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.86.0/2026-12-28/manifest.json` - release identity and adjacent `release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.85.1--0.86.0/comparison.json` - 0.85.1 to 0.86.0 comparison and adjacent diff
- `tracking/github/repos/stripe/stripe-react-native/evidence-attachments/github-3025e8ca3f885c27dd9d/attachment.json` - work item attachment
- `raw/github/stripe/stripe-react-native/supplements/2026-12-28-5b0d41f-bf6f8da0/manifest.json` - exact-SHA supplemental inventory
- `raw/github/stripe/stripe-react-native/supplements/2026-12-28-5b0d41f-bf6f8da0/files/stripe_spm.rb` - supplemental implementation
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/files/MIGRATING.md` - deferred modes and upgrade floors
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/files/src/types/PaymentSheet.ts` - capture and payment method filter types
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/files/src/index.tsx` - package exports
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/files/src/checkout/createCheckoutElements.ts` - express subscription and lifecycle
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/files/src/types/CheckoutElements.ts` - availability, display and logout contracts
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/files/ios/Checkout/NativeCheckoutControllerInstance.swift` - native confirmation and express events
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/files/android/src/main/java/com/reactnativestripesdk/checkout/NativeCheckoutControllerInstance.kt` - Android result routing
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/files/src/connect/EmbeddedComponent.tsx` - Connect WebView changes

- `raw/github/stripe/stripe-react-native/snapshots/2026-11-29-6e14c2f/manifest.json` - exact 0.85.1 source, including README/podspec and Android Gradle pins
- `raw/github/stripe/stripe-react-native/snapshots/2026-11-29-6e14c2f/files/src/checkout/createCheckoutElements.ts` - Android-only Express Checkout guard, configuration and handle
- `raw/github/stripe/stripe-react-native/snapshots/2026-11-29-6e14c2f/files/src/components/PaymentMethodMessagingElement.tsx` - per-view state and error decoding
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.85.1/2026-11-29/manifest.json` - identity and adjacent release notes
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.85.0--0.85.1/comparison.json` - exact comparison and adjacent narrative/patch
- `raw/github/stripe/stripe-react-native/snapshots/2026-11-29-7d0ac62/manifest.json` - exact 0.85.0 snapshot; see `files/src/hooks/useOnramp.tsx`, `files/src/checkout/createCheckoutElements.ts`, and `files/ios/PaymentMethodMessagingElementView.swift`
- `raw/github/stripe/stripe-react-native/supplements/2026-11-29-7d0ac62-e11dc93d/manifest.json` - current Android Onramp module and result mappers
- `raw/github/stripe/stripe-react-native/supplements/2026-11-29-33ef1ee-2570577d/manifest.json` - prior Android Onramp module and result mappers, used for the exact comparison
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.85.0/2026-11-29/manifest.json` - release identity and adjacent `release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.84.0--0.85.0/comparison.json` - exact comparison and adjacent narrative/patch
- `tracking/github/repos/stripe/stripe-react-native/evidence-attachments/github-6ebdf693e502a471a68c/attachment.json` - canonical current supplement linkage
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-33ef1ee/manifest.json` - 252-file exact-SHA 0.84.0 capsule
- `raw/github/stripe/stripe-react-native/supplements/2026-10-29-33ef1ee-3282c040/manifest.json` - immutable one-file SPM helper supplement
- `raw/github/stripe/stripe-react-native/supplements/2026-10-29-33ef1ee-3282c040/files/stripe_spm.rb` - exact-SHA helper implementation
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.84.0/2026-10-29/manifest.json` - release identity/publication
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.84.0/2026-10-29/release-notes.md` - announced migration/fixes
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.83.0--0.84.0/comparison.json` - adjacent comparison.md/diff.patch; retained old/new source hunks read
- `tracking/github/repos/stripe/stripe-react-native/evidence-attachments/github-e889941d7b5280b9c509/attachment.json` - canonical supplement linkage
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/manifest.json` - 252-file exact-SHA 0.83.0 capsule; unchanged source mechanically checked under approval
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.83.0/2026-10-29/manifest.json` - release identity/publication
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.83.0/2026-10-29/release-notes.md` - announcements
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.82.0--0.83.0/comparison.json` - adjacent comparison.md/diff.patch; retained prior/current hunks read
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/src/types/Checkout.ts` - full preview contract/type migration
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/src/checkout/createCheckout.ts` - full controller/shipping handle; adjacent hook/spec fully read
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/ios/StripeSdkImpl+Checkout.swift` - full shipping/mutation/presentation bridge
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/android/src/main/java/com/reactnativestripesdk/StripeSdkModule.kt` - full native bridge; adjacent Checkout instance/mapper/serializer fully read
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/ios/Checkout/CheckoutConfigurationMapper.swift` - full shipping/configuration mapping; adjacent instance/serializer fully read
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/src/connect/injectedObjectScript.ts` - full new accessor helper
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/src/connect/EmbeddedComponent.tsx` - full injected-data consumer
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/src/components/AddressSheet.tsx` - full deprecated prop/forwarding; PlatformPayButton.tsx fully read for height docs
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/files/README.md` - full requirements/localization; package.json, podspec and gradle.properties fully read
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/manifest.json` - immutable 251-file 0.82.0 capsule; unchanged files/inventory mechanically verified under explicit authorization
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.82.0/2026-10-21/manifest.json` - package-qualified identity and publication timestamp
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.82.0/2026-10-21/release-notes.md` - native upgrades and announced Android fixes
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.81.0--0.82.0/comparison.json` - adjacent comparison.md/diff.patch; old/new retained hunks verified and affected prior code read
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/src/types/Checkout.ts` - complete new preview contract/compatibility removals
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/src/checkout/createCheckout.ts` - complete controller, ownership and nullable selector handle
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/src/hooks/useCheckout.ts` - complete reactive hook/lifecycle
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/src/components/CheckoutCurrencySelectorElementView.tsx` - complete measured selector component; adjacent CheckoutPaymentElementView.tsx removes prop forwarding
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/android/src/main/java/com/reactnativestripesdk/checkout/CheckoutConfigurationMapper.kt` - complete selector/payment appearance/default mapping
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/android/src/main/java/com/reactnativestripesdk/checkout/CheckoutCurrencySelectorElementView.kt` - complete Android lifecycle/measurement; adjacent manager/controller/session serializer also read
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/android/src/main/java/com/reactnativestripesdk/StripeSdkModule.kt` - complete native bridge, null shipping and Application lifecycle registration
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/android/src/main/java/com/reactnativestripesdk/PaymentSheetAppearance.kt` - complete font validator; EmbeddedPaymentElementView.kt and PaymentOptionDisplayDataMapper.kt cover icon selection
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/ios/Checkout/CheckoutConfigurationMapper.swift` - complete configuration and dynamic selector appearance
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/ios/Checkout/CheckoutCurrencySelectorElementContainerView.swift` - complete mount/height/destruction; adjacent native instance and Fabric files also read
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/ios/StripeSdkImpl+Checkout.swift` - complete creation/availability/email/mutations
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/src/types/Onramp.ts` - complete hint/contact/Samsung configuration contracts; useOnramp.tsx documents collection/prefill
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/ios/Mappers.swift` - complete input/output KYC and hint mapping; StripeSdkImpl.swift forwards configuration/collection
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/example/src/screens/Onramp/CryptoOnrampFlow.tsx` - complete retained demo prefill workflow, not production execution proof
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/files/CHANGELOG.md` - changed release/history insertions read; unchanged cumulative history mechanically preserved
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/manifest.json` - exact-SHA 0.81.0 capsule; expanded unchanged inventory mechanically verified
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.81.0/2026-10-14/manifest.json` - package-qualified release/publication identity
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.81.0/2026-10-14/release-notes.md` - complete release announcements
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.80.0--0.81.0/comparison.json` - adjacent comparison.md/diff.patch; retained changes and excluded paths distinguished
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/src/checkout/createCheckout.ts` - controller bridge; prior affected stub/operation block at ce9c1bf
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/src/types/Checkout.ts` - affected contracts/result definitions; unchanged type inventory hash-checked
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/src/components/CustomerSheet.tsx` - complete credential provider listener and public integration context
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/src/types/FinancialConnections.ts` - affected event contract
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/src/specs/NativeStripeSdkModule.ts` - affected native operation/payload signatures
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/src/events.ts` - request-ID event signature
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/checkout/NativeCheckoutControllerInstance.kt` - complete Android controller implementation
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/ios/Checkout/NativeCheckoutControllerInstance.swift` - complete iOS controller and prior affected lifecycle context
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/ios/StripeSdkImpl+Checkout.swift` - complete iOS bridge and remaining email gap
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/StripeSdkModule.kt` - affected creation/confirmation/credential/teardown blocks
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/PaymentSheetManager.kt` - complete affected host/configuration/presentation/result blocks and prior context
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/utils/PromiseViewModel.kt` - complete new single-slot promise store
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/customersheet/ReactNativeCustomerSessionProvider.kt` - complete current/prior credential provider
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/ios/CustomerSheet/CustomerSessionRequestRegistry.swift` - complete new request registry
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/ios/StripeSdkImpl+CustomerSheet.swift` - complete iOS credential/teardown bridge
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/checkout/CheckoutSessionSerializer.kt` - affected confirmation/session/payment-status blocks
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/ios/Checkout/CheckoutSessionSerializer.swift` - affected confirmation/result declarations
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/checkout/CheckoutPaymentElementView.kt` - complete inline view
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/checkout/CheckoutPaymentElementViewManager.kt` - complete view manager
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/android/src/main/java/com/reactnativestripesdk/utils/Mappers.kt` - affected event, next-action and ConfirmationToken mappings
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/ios/Mappers.swift` - affected Financial Connections event mapping
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/files/CHANGELOG.md` - new release block; unchanged history mechanically preserved
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ce9c1bf/manifest.json` - exact-SHA 0.80.0 capsule, 240 retained files
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.80.0/2026-10-04/manifest.json` - release identity
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.80.0/2026-10-04/release-notes.md` - consent private-preview announcement
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.79.0--0.80.0/comparison.json` - comparison identity/dispositions
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.79.0--0.80.0/diff.patch` - changed production/affected prior code, complete new view/spec implementations and demo hunks

- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-6bbf9d5/manifest.json` - exact-SHA 0.79.0 capsule, 234 retained files
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.79.0/2026-10-04/manifest.json` - release identity
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.79.0/2026-10-04/release-notes.md` - native upgrades and Connect appearance fix
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.78.0--0.79.0/comparison.json` - comparison identity/dispositions
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.78.0--0.79.0/diff.patch` - changed production and affected prior code
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-6bbf9d5/files/src/hooks/useCheckout.ts` - complete reactive lifecycle implementation
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-6bbf9d5/files/src/checkout/createCheckout.ts` - complete partial controller bridge
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-6bbf9d5/files/src/checkout/runServerUpdate.ts` - complete added handshake

- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-fa56337/manifest.json` - exact-SHA 0.78.0 capsule, 233 retained files
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.78.0/2026-10-04/manifest.json` - release identity
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.78.0/2026-10-04/release-notes.md` - SPM migration and deprecation
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.77.0--0.78.0/comparison.json` - comparison identity/dispositions
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.77.0--0.78.0/diff.patch` - changed production hunks, complete added native controllers/serializers and SPM helper
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-fa56337/files/MIGRATING.md` - complete migration guide
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-fa56337/files/README.md` - installation and troubleshooting

- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-cc20080/manifest.json` - exact-SHA 0.77.0 capsule, 233 retained files
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.77.0/2026-10-04/manifest.json` - release identity
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.77.0/2026-10-04/release-notes.md` - architecture/KYC/lifecycle changes
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.76.0--0.77.0/comparison.json` - comparison identity/dispositions
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.76.0--0.77.0/diff.patch` - changed production code and affected prior code, including full added mapper/launcher implementations
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-cc20080/files/android/src/main/java/com/reactnativestripesdk/GooglePayRequestLauncher.kt` - complete lifecycle launcher

- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/manifest.json` - 0.76.0 exact-SHA capsule, 247 retained files
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.76.0/2026-10-04/manifest.json` - package-qualified release identity
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.76.0/2026-10-04/release-notes.md` - wallet deletion announcement
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.75.0--0.76.0/comparison.json` - exact comparison identity and dispositions
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.75.0--0.76.0/diff.patch` - changed code and prior Checkout/Onramp evidence
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/files/src/types/Checkout.ts` - complete new preview contract
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/files/src/hooks/useCheckout.ts` - complete unimplemented hook
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/files/src/checkout/createCheckout.ts` - complete unimplemented creation API
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/files/src/components/CheckoutPaymentElementView.tsx` - complete unimplemented view
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/files/MIGRATING.md` - retained migration guidance

- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/manifest.json` — exact-SHA `0.75.0` capsule
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.75.0/2026-09-01/manifest.json` — release identity
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.75.0/2026-09-01/release-notes.md` — release features
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.74.0--0.75.0/comparison.json` — comparison identity
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.74.0--0.75.0/diff.patch` — upstream change hunks including Android setup/bridge changes
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/src/types/Onramp.ts` — Samsung Pay parameters and typed errors
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/src/hooks/useOnramp.tsx` — readiness and collection API
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/ios/OnrampErrors.swift` — error mapping
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/ios/StripeOnrampSdk.mm` — iOS readiness returns false
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/example/src/screens/Onramp/CryptoOnrampFlow.tsx` — sample lifecycle and amount boundary

- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/manifest.json` — exact-SHA `0.74.0` source capsule
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.74.0/2026-09-01/manifest.json` — package-qualified `0.74.0` release record
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.74.0/2026-09-01/release-notes.md` — exact upstream `0.74.0` release note
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.73.0--0.74.0/comparison.json` — exact package comparison manifest
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.73.0--0.74.0/comparison.md` — comparison narrative and evidence disposition
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.73.0--0.74.0/diff.patch` — retained implementation delta
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/files/src/types/PlatformPay.ts` — Apple Pay restriction contract
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/files/ios/ApplePayUtils.swift` — native payment-network mapping
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/files/src/connect/NotificationBanner.tsx` — experimental Connect notification banner
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/manifest.json` — exact-SHA `0.73.0` source capsule
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.73.0/2026-09-01/manifest.json` — package-qualified `0.73.0` release record
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.73.0/2026-09-01/release-notes.md` — exact upstream `0.73.0` release note
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.72.0--0.73.0/comparison.json` — exact package comparison manifest
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.72.0--0.73.0/diff.patch` — retained implementation delta
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/src/types/LinkController.ts` — private-preview Link configuration contract
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/src/types/LinkAppearance.ts` — Link appearance type contract
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/src/types/Onramp.ts` — Crypto Onramp network contract including Tempo
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/ios/StripeSdkImpl+PaymentSheet.swift` — iOS PaymentSheet configuration bridge
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/ios/StripeSdkImpl+Embedded.swift` — iOS Embedded Payment Element configuration bridge
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/manifest.json` — exact-SHA `0.72.0` source capsule
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.72.0/2026-07-30/manifest.json` — package-qualified release record
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.72.0/2026-07-30/release-notes.md` — exact upstream release note
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/README.md` — purpose, capabilities, installation, platform requirements, and app-store boundary
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/package.json` — package entrypoints, version, and peer ranges
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/src/index.tsx` — public TypeScript exports
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/src/functions.ts` — imperative bridge API
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/src/hooks/useLinkController.tsx` — private-preview Link workflow
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/src/hooks/useOnramp.tsx` — crypto onramp coordinator
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/android/src/main/java/com/reactnativestripesdk/StripeSdkModule.kt` — Android native bridge
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/ios/StripeSdkImpl.swift` — iOS native bridge
- `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/CHANGELOG.md` — cumulative upstream package history
- `raw/github-stripe-react-native.md` — legacy `0.65.1` manual capsule pointer
