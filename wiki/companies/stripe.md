---
title: "Stripe"
type: company
tags: [stripe, payment-gateway, payment-intents, checkout, subscriptions, elements, webhooks, payment-links]
source_count: 2312
---

## Stripe

Stripe is a global payments infrastructure company providing APIs and SDKs for accepting payments, managing subscriptions, invoicing, and financial automation. It competes directly with PayPal in the payment processing space but targets developers with a code-first integration model.

## Key Products

### Checkout Sessions API (Recommended)

Stripe's recommended API for most payment integrations. Manages the full checkout lifecycle with built-in tax, discounts, shipping, subscriptions, and Adaptive Pricing. Requires significantly less code than Payment Intents.

**3 UI modes**: Stripe-hosted page (redirect), Embedded form, Custom (`ui_mode: "custom"` with Stripe Elements).

Use Payment Intents instead only if you need full checkout state control or plan to build discount/tax/subscription/currency logic yourself.

See [[source-stripe-checkout-sessions]].

### Payment Intents API

The API tour illustrates a PaymentIntent tracking the intent to collect a payment through a simplified flow. It is not a claim that every Stripe payment path uses the same object or that the diagram exhausts its transitions. See [[source-stripe-api-tour]].

The dated API tour says a failed payment **can** be retried by confirming the same PaymentIntent, **usually** with new payment details. It does not make this an unconditional retry obligation or guarantee success. See [[source-stripe-api-tour]].

**Full lifecycle**: `requires_payment_method` → `requires_confirmation` → `requires_action` (3DS) → `processing` → `succeeded`; or `requires_capture` (auth+capture flow).

> [!info] Stripe recommends **Checkout Sessions over Payment Intents** for most integrations — same use cases, less code. Adaptive Pricing only available with Checkout Sessions.

### PaymentMethod

API object representing stored payment credentials (card, bank, wallet). Can be saved for future charges via the SetupIntents API.

### Charge

The dated API tour says **in most cases** confirmation creates a Charge representing a particular attempt to move money; that attempt can succeed or fail. Its simplified diagram is not an exhaustive lifecycle contract. See [[source-stripe-api-tour]].

### Stripe Elements

Drop-in UI components for custom integrations. Enables custom-built checkout flows while Stripe handles PCI compliance and UI rendering.

The `@stripe/stripe-js` npm package is the web loader and TypeScript declaration layer for Stripe.js, not a self-hosted runtime. The retained history covers v8.11.0 on `clover`, the v9.12.1 transition to `dahlia`, and approved deltas through v9.16.0, while preserving standard and deferred `/pure` entrypoints and server-side `null` behavior. V9.13.0 adds Checkout Form promotion-code display control and makes wallet visibility creation-only; v9.14.0 adds updateable wallet contact requirements, embedded Custom Payment Method rendering, a beta Express Checkout CPM surface, and an Embedded Checkout dynamic-shipping deprecation; v9.15.0 adds typed ConfirmationToken metadata and an Elements `buttonBoxShadow` appearance variable. V9.16.0 adds beta Link Signup declarations and Checkout tiered/package pricing response types; typed line-item mocks need new required-but-nullable fields. This does not prove beta eligibility, React exports, or hosted-runtime behavior. See [[source-github-stripe-js]].

`@stripe/react-stripe-js` is the separate React binding layer. Its retained history through `6.10.0` provides standard Elements, provider-specific Checkout Elements and beta Checkout Form hooks, Embedded Checkout, SSR-safe initialization, and typed component lifecycle. Version `6.8.1` makes Checkout Sessions plus `ui_mode: 'elements'` the recommended path for most new custom React checkout pages and modernizes demos to typed TSX and Storybook 10; `6.8.2` adds readiness, submission, error, client-secret, and server-response checks. Those patches preserve the 6.8.x peer range `>=9.5.0 <10.0.0`. Version `6.9.0` raises the Stripe JS minimum to `>=9.10.0 <10.0.0` without changing retained runtime APIs; CI adds minimum-peer checks. Version `6.10.0` adds beta Link Signup wrappers for standard Elements and Checkout Elements, explicitly excluding Checkout Form, and raises the peer floor to `>=9.16.0 <10.0.0`. These separately collected React exports do not independently prove runtime rollout or merchant eligibility. See [[source-github-react-stripe-js]].

`@stripe/stripe-react-native` is the mobile bridge to Stripe's native iOS and Android SDKs. The cumulative source preserves the legacy `0.65.1` capsule, the approved `0.72.0` baseline, and deltas through `0.75.0`. Version `0.72.0` made Link SetupIntent confirmation an explicit post-selection step; `0.73.0` adds private-preview Link configuration, Tempo typing, and corrected nested iOS deferred-capture parsing; `0.74.0` adds per-request iOS Apple Pay network restriction and wraps Stripe Android `23.15.0` plus Stripe iOS `26.6.0`. Its Connect notification banner remains experimental and non-root-exported. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]]. Version `0.75.0` adds Android Samsung Pay for Crypto Onramp, five wallet-verification error types, and native pins Android `23.16.0`/iOS `26.7.0`; Samsung's SDK must be supplied by the app.

React Native `0.76.0` adds authenticated Onramp wallet deletion and advances native pins to Android `23.17.1`/iOS `26.9.0`. Its newly exported Checkout private-preview controller/hook/view are explicitly unimplemented. Earlier 0.75.0 native Checkout was already unavailable; the replacement is not evidence of a usable mobile Checkout flow. Ordinary Intent-based PaymentSheet remains separate. See [[source-github-stripe-react-native]] and [[stripe-react-native-sdk]].

React Native `0.77.0` requires new architecture, migrates Android Google Pay creation to Activity Result handling, adds KYC ID types, and pins Android `23.19.0`/iOS `26.11.0`. Checkout mapper scaffolding does not change the unimplemented public-API boundary. Older versions remain queryable in [[changelog-github-stripe-react-native]].

React Native `0.78.0` defaults native iOS dependency resolution to SPM on RN >=0.75 and requires dynamic frameworks; the wrapper still needs `pod install`. CocoaPods fallback and older RN are deprecated. Checkout controller creation/mutations gain partial native wiring, but presentation/confirmation/server-update and the hook/view remain unimplemented. Native pins: Android `23.20.0`/iOS `26.12.0`. See [[stripe-react-native-sdk]] for migration and platform-specific gaps.

React Native `0.79.0` pins Android `23.21.0`/iOS `26.12.1`, fixes Connect loading appearance and implements the reactive Checkout hook/server-update callback. Presentation, confirmation and the embedded view remain unimplemented; this is partial preview support, not an end-to-end payment flow. See [[source-github-stripe-react-native]].

React Native `0.80.0` adds Financial Connections pre-collected consent in private preview and inline Checkout element rendering. Consent uses a server-issued ID and the buyer's original affirmative-acceptance timestamp in seconds; Stripe may still show consent UI. Inline rendering does not enable the still-unimplemented modal presentation/payment confirmation. Native versions remain Android `23.21.0`/iOS `26.12.1`. See [[stripe-react-native-sdk]] and [[changelog-github-stripe-react-native]].

React Native `0.81.0` adds native private-preview Checkout presentation/confirmation bridges on both platforms, replacing the prior stubs. Presentation resolves after request, not dismissal/selection; confirmation preserves payment status and is not paid-funds proof. CustomerSession request correlation/error handling and Android host/PromiseViewModel wiring address announced crash/loading/presentation fixes without proving every lifecycle case. Financial Connections adds session IDs; Android ConfirmationToken FutureUsage casing/null mapping is corrected. Native pins: Android `23.22.0`, iOS `26.13.0`. Preview access and platform mutation gaps remain; see [[stripe-react-native-sdk]], [[stripe-checkout]] and [[source-github-stripe-react-native]].

React Native `0.82.0` adds a nullable private-preview Checkout Currency Selector when configured and Adaptive Pricing is available. Payment Element generic view props and Checkout-only testEnv/save-opt-in options are removed; iOS email and Android null-shipping updates now bridge natively. Android adds theme-aware icons/default-phone/appearance mapping and lifecycle/font/build fixes. Onramp gains country hint/contact-prefill contracts with contacts distinct from KYC submission; the later raw note's retrospective 0.81.0 attribution is preserved separately from the observed 0.81.0 -> 0.82.0 bridge boundary. Native pins are Android `23.23.0`/iOS `26.14.0`, not the newer native releases. All earlier knowledge remains; source inspection is not device/payment or merchant-access proof. See [[stripe-react-native-sdk]], [[stripe-crypto-onramp]], [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

`stripe-android` is the native Android SDK behind Stripe's prebuilt and low-level mobile payment surfaces. The cumulative source preserves the legacy `23.8.0` capsule and adds the approved `23.13.1` baseline: builder-first PaymentSheet, FlowController, Embedded Payment Element, direct Intent APIs, Google Pay, and specialized Connect, Identity, Financial Connections, Crypto Onramp, messaging, and card-scan modules. A completed SDK result can still represent a processing payment, so fulfillment remains webhook-gated. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

The approved additive `stripe-android@23.24.0` baseline moves the preview ApiConfigurationPreview import to com.stripe.android.core, adds Mondu/Naira bank-transfer/USSD/Wallet declarations with announced PaymentIntent PaymentSheet support, and exposes a library-restricted Onramp KYC delegate. Wallet labels, country autofill and Identity test-mode uploads remain announcement-qualified; eligibility and excluded runtime behavior are not inferred. Earlier platform floors/history and retrospective changelog labels remain preserved in [[source-github-stripe-android]], [[changelog-github-stripe-android]] and [[stripe-android-sdk]].

`stripe-ios` is the native Swift SDK behind Stripe's prebuilt and low-level iOS payment surfaces. The cumulative source preserves the legacy `25.14.0` capsule and adds the approved `26.4.1` baseline: PaymentSheet, FlowController, Embedded Payment Element, CustomerSheet, Apple Pay, low-level Intent and 3DS APIs, and specialized Connect, Identity, Financial Connections, Issuing, and alpha Crypto Onramp modules. The `26.5.0` delta adds private-preview Link billing/appearance configuration and retained selection, presentation, and internal Checkout confirmation changes; alpha Tempo registration is release-note-only evidence. Version 26 requires iOS 15+, and a completed SDK result can still represent a processing payment, so fulfillment remains event-gated. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

`stripe-terminal-ios` is the separate native SDK for card-present checkout and reader control. The retained `StripeTerminal@5.8.0` baseline covers backend-issued ConnectionTokens, reader discovery and connection, Tap to Pay, split and combined payment/SetupIntent flows, in-person refunds, offline forwarding, reader updates, QR methods, and the v5 iOS 15 migration boundary. Manual capture and authoritative reconciliation remain backend responsibilities. The additive `5.8.1` delta records Stripe's offline Tap to Pay/onBehalfOf parameter-preservation fix; proprietary binary behavior is not independently verified. The additive `6.0.0` major requires iOS 16, announces SPM-only future updates (including older-major patches), defaults SDK-side creation to automatic-async capture, and migrates consent configuration, card/Intent models and reader delegates. Refund/MSI/Swish previews remain access-gated; both v5 and v6 branch histories are retained. See [[source-github-stripe-terminal-ios]] and [[changelog-github-stripe-terminal-ios]].

The `stripe-ios@26.6.0` additive baseline adds MB WAY/Bizum PaymentSheet support, private-preview Link error propagation, and alpha wallet deletion. Expanded native Checkout SPI evidence exposes unfinished confirmation-result mapping and wallet/UI actions; it is not a production integration recommendation. Older native SDK history remains in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.7.0` delta adds PaymentSheet's Financial Connections Lite dependency (manual/Carthage embedding required), Link button hiding without disabling Link, autocomplete flag changes and typed Vipps support. Eligibility remains unverified; its outer Checkout code is excluded, so the unfinished finding above remains specific to 26.6.0.

The `26.8.0` additive baseline retains CheckoutController SPI confirmation-result mapping through a bounded supplement, without proving full Apple Pay behavior or general availability. It also adds FPX banks, preserves decline text after 3DS, and exposes private-preview Link permissions and low-level Alipay/Klarna options. Earlier history remains intact in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.9.0` additive baseline adds five payment-method API bindings and broader Checkout SPI polling, result and creation-visibility changes. Polling timeout and client completion are not settlement proof. Current Apple Pay and delegated API internals remain explicit evidence gaps. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]]; older versions remain queryable.

The `26.10.0` delta records announced PaymentSheet support for Naver Pay, Korean cards, PAYCO and SeQura, plus Arabic localization. Retained code changes PaymentIntent-only mandate inference and adds scoped branding, Identity and rendering behavior. Excluded implementation and merchant eligibility remain explicit limits in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.11.0` additive baseline adds Scalapay bindings/support announcements and Checkout SPI no-method/missing-Intent confirmation changes. A timeout can still yield SDK completion with an open session; this is not payment proof. Revised Link visibility documentation and the retrospective Kakao Pay note remain version-qualified in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.13.0` iOS delta adds MoMo/GoPay/ShopeePay bindings and announced PaymentIntent support, with MoMo processing distinct from the other two in client completion. FlowController preserves Checkout updater plumbing; alpha CryptoOnramp adds pre-auth Apple Pay collection, merchant-of-record hint/cache handling and delegated additional KYC. Announced Apple Pay/card-brand/currency fixes and excluded internals remain explicitly qualified; older history is retained in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.14.0` iOS additive baseline adds nine payment-method bindings/support announcements, shared-container presentation, structured display labels and alpha Apple Pay KYC-region revalidation with explicit recollection recovery. New-method processing is not client success; account eligibility, concrete presentation internals and the announced redirect-crash repair remain bounded evidence. Older native history stays in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.15.0` iOS additive baseline records the plural alpha KYC method/result rename, wallet funding-label forwarding, native Identity test-mode placeholder uploads and flow-stable presentation plumbing. The deferred preparation path drops one saved-method Radar helper while ordinary Radar session APIs remain; image substitution does not mean all camera/PII handling stops. Historical attribution and excluded/runtime boundaries remain in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.15.1` iOS additive baseline removes CocoaPods support after its final 26.15.0 release; future updates require SPM or manually linked XCFrameworks. Existing apps do not automatically stop working. It also announces a React Native initialization fix for slow Apple Pay checks and records internal Checkout request/SEPA/challenge and SPI lifecycle changes. Those implementation findings are not public Checkout integration guarantees; all earlier history and evidence limits remain in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.16.0` iOS additive baseline updates internal Checkout confirmation to preserve reported Session state on polling timeout; client completion is not proof of a paid order. Link adds a private-preview bank return URL and announces native OTP/MFA and 3DS interaction support/fixes. SwiftPM uses tools version 6.1 and an optional Identity MediaPipe trait. Prior CocoaPods migration history, announcement limits and exact evidence remain in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.16.1` iOS delta goes beyond the announced card-entry heading: retained Checkout source changes the internal Apple Pay merchant-ID guard and no-method shipping arguments; Link and CustomerSheet adjust customer lookup/reset plumbing. The SPM 3DS target adds a dependency, not verified runtime behavior. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]] for both versions.

The `27.0.0` iOS additive baseline moves the SDK to the Endive API without requiring a server API bump, requires explicit deferred capture mode and main-actor sheet access, changes some load failure paths, and declares Mobile Checkout Elements private preview. SwiftPM users of Identity or CryptoOnramp must enable the Identity trait. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]] for the migration and earlier versions.

The separate SwiftPM mirror baseline, `stripe-ios-spm@26.16.1`, records tools version 6.1, Swift 5 language mode, iOS 15, and the package products and dependency graph. Its manifest matches the same-version main SDK manifest; the mirror baseline does not duplicate native SDK behavior. See [[source-github-stripe-ios-spm]] and [[changelog-github-stripe-ios-spm]].

React Native `0.83.0` adds opt-in private-preview Checkout shipping-address UI and incompatible preview type changes, plus Connect initialization serialization repair and Android keyless-autocomplete deprecation guidance. Presentation resolves before selection/dismissal; native pins are Android 23.24.0/iOS 26.15.0. Ordinary PaymentSheet remains separate and earlier history is preserved in [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

React Native `0.84.0` requires RN >=0.75 and native iOS SPM/dynamic frameworks; legacy SPM opt-outs now error, while the wrapper still needs pod install. It removes public root/type-barrel Checkout preview exports but retains internal implementation, adds internal shipping appearance/Apple Pay hide configuration, repairs Android PaymentSheet callback-kind switching and Connect navigation/CSV export routing. Native pins: Android 23.25.1/iOS 26.15.1. The exact-SHA SPM helper is separately retained; this is not a new public Checkout integration or runtime verification. Earlier versions remain in [[source-github-stripe-react-native]].

React Native `0.85.0` adds Onramp KYC/terms bridges and Celo typing, fixes overlapping iOS Messaging prop updates and moves internal Checkout to Checkout Elements without restoring its public exports. Express Checkout remains a stub. Native pins: Android 23.25.1 / iOS 26.16.0. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

React Native `0.85.1` declares iOS 15.0 and pins Stripe iOS 26.16.1 / Android 23.26.0. It fixes bridge promise settlement and scopes Messaging events per view. Express Checkout rendering is internal and Android-only; Expo web import compatibility is not web payment support. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

### AI Developer and Token-Billing Tooling

At the August `1953b6c` baseline, the `stripe/ai` repository supplies independently versioned LLM token-billing packages, a local bridge to Stripe's remote MCP server, TypeScript and Python agent toolkits, provider-specific agent skills/plugins, and integration benchmarks. At that SHA, token billing is private preview, the Stripe AI SDK proxy does not support tool calling, native token-meter delivery is fire-and-forget, and the agent toolkits require remote MCP availability.

At the November `1bb4869` baseline, the repository focuses on active skills, provider plugins, and benchmarks. It directs agent integrations to hosted Stripe MCP and deprecates the local MCP bridge, both old toolkits, and both LLM token-billing packages without further updates. See [[source-github-ai]] and [[changelog-github-ai]] for the exact-SHA evidence and retained history.

### Operational Data Synchronization

`stripe/sync-engine` is an experimental Stripe-to-Postgres synchronization framework with OpenAPI-driven discovery, resumable backfill, event and webhook live paths, account-qualified records, PostgreSQL projection, and Temporal orchestration. The retained baseline is exact default-branch commit `93321ab`, not a tagged `0.2.5` release. It assumes trusted internal deployment, exposes an unauthenticated internal query endpoint, and redirects active development to a separately owned fork. See [[source-github-sync-engine]] and [[changelog-github-sync-engine]].

### Stripe Apps

`stripe/stripe-apps` provides manifest schemas and examples for embedding custom UI extensions in the Stripe Dashboard. The retained `default-branch@9b14b71` baseline covers standard, local-development, and extension manifests plus a full-page React example. The example is fully mock-backed, its manifest drifts from the retained standard schema, and payment-related permission enums do not establish a live Checkout flow or merchant eligibility. See [[source-github-stripe-apps]], [[changelog-github-stripe-apps]], and [[stripe-apps]].

### Stripe CLI

Latest curated release: `stripe-cli@1.55.15`; all earlier releases preserved. History and limitations: [[source-github-stripe-cli]], [[changelog-github-stripe-cli]].

`stripe-cli@1.50.0` is Stripe's command-line developer and test tool for direct API requests, fixtures, synthetic event triggers, local webhook forwarding, request-log streaming, and account or sandbox contexts. Its embedded trigger payloads are test recipes rather than canonical API lifecycle evidence. The exact `1.50.0` release note adds agent identity metadata to telemetry; it does not establish the rest of the baseline as new in that release. See [[source-github-stripe-cli]], [[changelog-github-stripe-cli]], and [[stripe-cli]].

The additive `1.50.1` ingest adds exact OAuth access-service destination checks, disabled redirects and trusted browser-host checks, attempted old-session revocation on `--new-session`, error categories, raw agent-host telemetry, and internal proxy/Unix-socket routing. It does not establish a new merchant checkout capability. Feedback-command and credential-RPC details remain outside the retained capsule. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

### Link CLI for Agents

`@stripe/link-cli@0.13.0` is a separate consumer-wallet tool for agents, not the merchant developer Stripe CLI. It uses user-approved Link spend requests to issue a virtual card for standard checkout, a one-time Shared Payment Token for Stripe MPP `402` payments, or a merchant-bound Link Pay Token for supported AI-agent steering surfaces. It also exposes read-only financial-insight commands, local and HTTP MCP modes, and credential-file protections. The internal `@stripe/link-sdk` is private, and the retained Web Bot Auth code is not registered as a CLI command. See [[source-github-link-cli]], [[changelog-github-link-cli]], and [[stripe-link-cli]].

### Stripe PHP SDK

Latest additive ingest: `stripe-php@23.1.0`, API `2026-11-18.endive`, PHP 7.4+. Updates the API pin, preserves custom API bases during pagination, and drops keys from serialized clients and clients from serialized notifications. The 22.0.0 Endive migration and earlier v21 evidence remain in [[source-github-stripe-php]] and [[changelog-github-stripe-php]].

`stripe-php@21.2.0` is Stripe's retained server-side PHP SDK baseline, pinned to Stripe API `2026-07-29.dahlia` and requiring PHP 7.2+. It covers Checkout, PaymentIntents, SetupIntents, Payment Links, subscriptions, webhooks and event notifications, and Terminal server operations. Public webhooks still require signature verification; the v21.2.0 `WithoutVerification` helpers are only for previously verified or trusted payloads. See [[source-github-stripe-php]], [[changelog-github-stripe-php]], and [[stripe-php-sdk]].

### Stripe Node SDK

The cumulative Node server SDK evidence preserves v22 through `stripe@22.6.2` and now adds a full `stripe@23.0.0` baseline: Node20+, Endive API `2026-09-30.endive`, selected request-field/API removals, callback-client context binding fix, explicit subscription pause and generated checkout/Billing contracts. V22 webhook guards, request/upload hardening, coercion and idempotency findings remain versioned history. The v23 exact-SHA handler supplement addresses the earlier shallow-copy issue; source tracing is not live routing proof. Webhook zero-tolerance behavior differs between snapshot and thin parsers, and stale retry/pause comments remain flagged. See [[source-github-stripe-node]], [[changelog-github-stripe-node]], [[stripe-node-sdk]] and [[stripe-subscriptions]]. No account or payment-method eligibility is inferred.

### Express Checkout Element

Single component that renders multiple one-click payment buttons (Link, Apple Pay, Google Pay, PayPal, Klarna, Amazon Pay). Buttons are dynamically sorted by customer location. New payment methods activate from the Dashboard — no frontend changes needed. See [[stripe-express-checkout-element]].

### Stripe Checkout

Hosted payment page. Stripe creates the PaymentIntent and handles confirmation, events, and responses.

### Payment Links

Stripe-hosted shareable payment URLs, with no-code Dashboard creation and separate embedded/API integration routes. The captured create guide broadly describes Adaptive Pricing as enabled; the API-only US automatic-surcharge private preview is incompatible with it and excludes subscriptions. Payment-method availability and preview access remain qualified. See [[source-stripe-payment-links]].

> [!warning] Contradiction
> The create guide’s broad Adaptive Pricing wording must retain the separate dated surcharge-preview exception. Link creation, a persistent QR code and checkout completion alone do not establish payment success or settlement; delayed methods require the documented payment confirmation and fulfillment handling. See [[stripe-payment-links]] and [[source-stripe-payment-links]].

**3 sharing surfaces**: direct URL (email/SMS/social), embeddable buy button (`<stripe-buy-button>` web component), QR code (never expires).

**Key customization**: payment limits (`restrictions.completed_sessions.limit`), adjustable quantities, custom fields (text/number/dropdown), address/phone/name collection, Stripe Tax, ToS consent, custom domain (`pay.example.com` instead of `buy.stripe.com`), UTM tracking + `client_reference_id` for reconciliation.

**Supports subscriptions** via recurring price; Smart Retries + reminders apply to subscription links only.

See [[stripe-payment-links]].

### Subscriptions & Invoicing

Recurring billing via Subscription objects. Also supports standalone Invoicing.

### Events & Webhooks

`Event` objects represent activity such as a Charge succeeding or failing. The API tour describes prewritten responses for parts of Checkout and Payment Links, while merchant fulfillment still follows documented payment-outcome handling; a completed Session may precede success for delayed methods. See [[source-stripe-api-tour]] and [[source-stripe-payment-links]].

## Android SDK 23.25.0 Update

The additive `stripe-android@23.25.0` delta adds Touch 'n Go/TrueMoney API declarations and an Onramp card-funding display getter. PaymentSheet method support and address-discard confirmation remain announcement-qualified; eligibility, request routing and UI behavior are not execution-tested. The newer changelog backdates Link email OTP/MFA support to 23.24.0; preserve that attribution without calling it a new 23.25.0 feature. All earlier SDK history remains in [[source-github-stripe-android]], [[changelog-github-stripe-android]] and [[stripe-android-sdk]].

The following `23.25.1` delta announces a Link-return PaymentSheet error-display fix and adds a retained AndroidX WebKit dependency declaration, not a new payment/authentication API. The relevant fix implementation and exact resolved WebKit version remain outside the capsule; all earlier Android history is preserved. [[source-github-stripe-android]] [[changelog-github-stripe-android]]

The `23.25.2` Android delta records Stripe's PaymentSheet warm-up freeze fix announcement and the retained experimental Onramp presenter change: successful configuration is documented and restoration is no longer called by `createPresenter()`. The patch also adjusts Identity build declarations. [[source-github-stripe-android]] [[changelog-github-stripe-android]]

The `23.26.0` Android delta moves PaymentSheet/FlowController's builder API configuration to public preview and preserves beta settings when copying it. Klarna confirmation token options are private-preview declarations and release notes, not source-verified serialization. Bank visibility and PaymentSheet Activity retention fixes remain announcements. [[source-github-stripe-android]] [[changelog-github-stripe-android]]

## API Deprecations

| API | Dated documentation |
| --- | --- |
| Sources API for local payment methods | The April and November 2026 Older APIs captures describe planned removal of acceptance through Sources and direct users to migrate. |
| Sources API for cards and legacy Cards | The November Older APIs overview says Sources card acceptance is deprecated with no then-current shutoff plan. The separate November transition guide describes planned removal and required migration. |
| Charges API | The November Charges guides describe planned removal of card-payment creation and direct new integrations to Checkout or PaymentIntents. Charge reads and refunds have separate documentation. |
| Legacy ACH | The November dedicated legacy ACH guide bars new onboarding, directs new integrations to ACH Direct Debit, and recommends migration for existing integrations. |

See [[source-stripe-legacy-apis]] for exact dates, source discrepancies, and migration routes.

## Core Philosophy

- **Everything is an object** — all activity (balance, subscriptions, payment methods) maps to an API object, even Dashboard actions
- **Objects are state machines** — track process state via `status` field
- **Integrations are cooperating objects** — combine PaymentIntent + PaymentMethod + Charge + Event + Customer etc.

## Integration guide routes

| Path | Who controls flow |
| --- | --- |
| Payment Intents (direct) | Developer |
| Stripe Elements | Developer (UI) + Stripe (PCI) |
| Stripe Checkout | Stripe |
| Payment Links | Stripe (no-code) |
| Subscriptions/Invoicing | Developer + Stripe |

The API tour links five guides—Payment Links, Checkout, Subscriptions, Invoicing and Payment Intents—and describes Elements separately as UI within integrations. The table groups products for orientation; it is not an exhaustive taxonomy. See [[source-stripe-api-tour]].

### Stripe.js 10.2.0 Payment Element layout migration and Checkout actions

The typed `update()` layout no longer accepts `defaultCollapsed` or `paymentMethodLogoPosition` in inline objects; set those at creation. Checkout Elements gains name actions and Contact Details lookup without adding those APIs to Checkout Form. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 10.2.1 Beta Pricing SDK and Canary Islands tax ID

The beta browser Pricing SDK adds typed currency selection, localized price lookup and pricing tokens; Canary Islands NIF enters the Checkout and Tax ID Element unions. See [[stripe-pricing-sdk]] and [[stripe-tax-id-element]]. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 10.3.0 Beta Payment Element field state

The beta Payment Element `fieldchange` declaration exposes field state and nested validation errors, not raw values or payment success. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 10.5.0 Card wallet types and Checkout Form amount summary

Narrows `PaymentMethod.Card.wallet` to a typed nullable object and adds `features.amountSummary.expanded` for Checkout Form creation. The Endive loader remains unchanged; the declarations do not establish hosted rollout. See [[source-github-stripe-js]], [[changelog-github-stripe-js]], [[stripe-wallets]] and [[stripe-checkout]].

### Stripe.js 10.4.0 Billing names and Checkout Sessions Express Checkout availability

Adds optional billing-name types to Payment Element and Checkout Form, and the availability-change overload to Checkout Sessions Express Checkout. The Endive loader remains unchanged. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 10.1.0 Loader and Typed Delta

`@stripe/stripe-js@10.1.0` fixes 10.0.0 shared-loader concurrency by caching the in-flight constructor load including its single retry. Public calls still create separate Stripe instances; payment operations are not retried. Adds accordion trigger normal/selected/hover appearance colors and WeChat Pay direct-confirmation `mobile_web` typing. Endive and runtime/eligibility boundaries remain unchanged. README train table is corrected but its manual Dahlia URL remains stale. See [[source-github-stripe-js]], [[changelog-github-stripe-js]], [[stripe-elements]] and [[stripe-wallets]].

### Stripe.js 10.0.0 Endive Baseline

`@stripe/stripe-js@10.0.0` targets Endive, removes Payment Request Button declarations and explicit mode-based Elements payment-method-list fields, and adds Pay by Bank confirmation/BLIK setup typing. The lower-level PaymentRequest API remains. Its single script-load retry does not retry payment operations; a missing shared in-flight cache creates a version-specific concurrency risk, separate from the standard entrypoint cache. README train guidance is stale. Existing v8/v9 history, source count, eligibility and hosted-runtime boundaries remain. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 9.17.0 Consent Types

`@stripe/stripe-js@9.17.0` adds optional beta pre-collected consent evidence to four Financial Connections/bank-account collection methods. It does not guarantee skipping the consent pane, establish an ACH mandate, or change the loader. See [[source-github-stripe-js]] and [[stripe-ach-direct-debit]].

## React Stripe.js 7.0.1 Update

Fixes wrapper attribution for Embedded Checkout by passing the Stripe instance rather than its ref to registration. Public entrypoints and peer ranges are unchanged. See [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

## React Stripe.js 8.0.0 Disclosure Migration

Version `8.0.0` removes the root `FinancialAccountDisclosure` export in favor of the existing `TreasuryDisclosure`. The replacement's source, Checkout Form forwarding and peer ranges are unchanged from 7.1.0. See [[stripe-financial-account-disclosures]], [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

## React Stripe.js 7.1.0 Update

Adds beta React pricing providers/hooks and Payment Element field state callbacks. Stripe.js peers rise to `>=10.3.0 <11.0.0`; React/React DOM ranges are unchanged. See [[stripe-pricing-sdk]] and [[stripe-elements]]. See [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

## React Stripe.js 7.0.0 Update

The full `@stripe/react-stripe-js@7.0.0` baseline removes the Payment Request Button React wrapper/types/demos and requires Stripe JS `>=10.0.0 <11.0.0`. React/React DOM peers still permit `>=16.8.0 <20.0.0`; React 19 is the development baseline, not the sole allowed consumer version. Standard Elements gains a scoped initialization guard and Checkout hooks retain provider-kind errors. Deprecated `useCheckout()` is still exported despite its stale promised-v7-removal comment; prefer provider-specific hooks. Migration to retained Express Checkout is not just a component rename. Prior history, source count and underlying hosted-runtime/eligibility limits remain intact. See [[source-github-react-stripe-js]], [[changelog-github-react-stripe-js]] and [[stripe-express-checkout-element]].

## React Stripe.js 6.11.0 Update

React binding update: `@stripe/react-stripe-js@6.11.0` improves Checkout initialization-error reporting and separates SDK context from session changes, with memoized hook results. Peer ranges remain unchanged; no automatic retry or new payment capability is added. Earlier release history is retained in [[source-github-react-stripe-js]].

## Sources

The `@stripe/react-stripe-js@6.12.0` delta adds standalone `TreasuryDisclosure` for Financial Accounts, with unchanged checkout code and dependencies. Returned-error callbacks do not cover rejected promises, and the wrapper lacks post-await unmount/race guards. This is not eligibility or compliance proof. See [[stripe-financial-account-disclosures]] and [[source-github-react-stripe-js]].

- [[source-github-stripe-js]] — cumulative `stripe/stripe-js` v8.11.0 through v10.1.0: Endive full baseline, loader concurrency fix, versioned Elements/Checkout/payment contracts and historical evidence
- [[changelog-github-stripe-js]] — package-qualified Stripe JS release history
- [[source-metronome-integrations-tax-integrations-stripe-tax]] — Stripe Tax on Metronome-created Stripe invoices, including customer and product mapping
- [[source-metronome-guides-pricing-packaging-apply-credits-and-commits-manual-payment-gated-commits]] — Stripe product mapping, invoice voiding, and retry boundary for a Metronome-gated commit
- [[source-metronome-guides-customers-billing-manage-customers-schedule-billing-provider-change]] — contract invoice-routing transitions between Stripe, NetSuite, and marketplaces
- [[source-github-stripe-postman]] — Stripe API Postman collection: 107 endpoint groups, 4 versioned collections in public workspace, fork/import setup, 2024-04-15 changelog
- [[source-github-stripe-android]] — cumulative Android SDK through v24.0.0: toolchain and PaymentSheet migration, private previews, and the tagged request-header discrepancy
- [[changelog-github-stripe-android]] — package-qualified Android history through v24.0.0; all v23 and earlier evidence retained
- [[source-github-stripe-ios]] — cumulative SDK through v26.16.1: Checkout confirmation, Apple Pay and shipping, native Link, SwiftPM and historical CocoaPods migration
- [[changelog-github-stripe-ios]] — package-qualified iOS history through v26.16.1; migration, compatibility, release announcements and preserved historical attribution
- [[source-github-stripe-ios-spm]] — SwiftPM distribution and toolchain contract at 26.16.1
- [[changelog-github-stripe-ios-spm]] — package-qualified SwiftPM mirror ledger
- [[source-github-stripe-terminal-ios]] — `StripeTerminal@6.0.0` additive major: SPM, iOS 16, capture/consent/model/delegate migration; v5.8.0/5.8.1 retained
- [[changelog-github-stripe-terminal-ios]] — package-qualified v5/v6 Terminal iOS history, previews and divergent-branch/runtime evidence limits
- [[source-github-stripe-terminal-android]] — `stripeterminal@6.0.0` additive major: capture/consent/models/listeners/build migration; 5.8.0/5.8.1/5.8.2 retained
- [[changelog-github-stripe-terminal-android]] — package-qualified v5/v6 Android Terminal history, UnionPay deltas, migration and runtime/evidence limits
- [[source-github-stripe-react-native]] — cumulative SDK through v0.85.1, including iOS 15 migration, bridge settlement, Messaging, and internal Checkout
- [[changelog-github-stripe-react-native]] — package-qualified release history through v0.85.1, including migrations, release attribution and implementation boundaries
- [[source-github-ai]] — exact-SHA Stripe AI evidence: hosted MCP, active skills/plugins, benchmarks, and historical packages
- [[changelog-github-ai]] — August component baseline and November exact-SHA migration
- [[source-github-stripe-cli]] — additive Stripe CLI history from `1.50.0` through `1.55.15`, including authentication, account grouping, request encoding and tooling evidence boundaries
- [[changelog-github-stripe-cli]] — package-qualified Stripe CLI history through `1.55.15`, retaining baseline and evidence gaps
- [[source-github-link-cli]] — `@stripe/link-cli@0.13.0` agent wallet baseline: virtual cards, SPT/MPP, Link Pay Token, spend requests, MCP, and financial insights
- [[changelog-github-link-cli]] — package-qualified Link CLI baseline and exact `0.13.0` financial-insight and duplicate-request messaging changes
- [[source-github-sync-engine]] — operational Stripe-to-Postgres history from `93321ab` to `559fc8e`: CLI wizard, stricter sync inputs, remote connection errors, and Supabase wrapper boundary
- [[changelog-github-sync-engine]] — commit-qualified Sync Engine baseline and November update, with trust and evidence boundaries
- [[source-github-stripe-apps]] — August manifest and Dashboard UI baseline plus `default-branch@696d0d9` Pizzazz Loyalty routing and tooling delta; example remains mock-backed
- [[changelog-github-stripe-apps]] — commit-qualified Stripe Apps baseline, schema/example drift, and November example delta
- [[source-github-stripe-php]] — cumulative Stripe PHP through `23.1.0`: November Endive, pagination endpoint continuity and client/notification serialization; older versions retained (updated 2026-12-06)
- [[changelog-github-stripe-php]] — package-qualified Stripe PHP history through `23.1.0`, preserving all earlier ingests
- [[source-stripe-billing-benchmarks]] — billing benchmarking: k-NN peer matching, ≥5 subs access, peer eligibility ≥100 subs, 7 metrics benchmarked, percentile display
- [[source-stripe-billing-analytics]] — Stripe Billing's Dashboard analytics guide defines recurring-revenue, subscriber, trial, churn, retention, and usage metrics. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-backdate]] — backdating: classic vs flexible line items, 3 patterns (charge/no-charge/anchor), coupon duration counts from backdate not API call
- [[source-stripe-subscriptions-schedules]] — Stripe's subscription schedules create a subscription or attach to an existing one, then apply sequential phases to automate changes over time. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-billing-taxes-migration]] — The May 13 and November 7, 2026 captures describe two ways to migrate existing [[stripe]] Billing subscriptions to [[stripe-tax]]: automated Dashboard tooling and manual updates through Dashboard or API. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-billing-customer-tax-ids]] — Stripe Billing's customer tax ID guide covers storing, validating, and rendering customer tax IDs. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-billing-taxes-collect]] — The 2026-05-13 capture of this Stripe Billing guide contains two complete variants for recurring-payment tax collection: Stripe Tax, an automated paid product, and manually defined Tax Rates, a free feature. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-subscriptions-third-party]] — Stripe's combined 2026-05-13 guide documents two ways to use Billing subscriptions and invoices with a third-party processor: an own-processor path with custom PaymentMethods and PaymentRecords, and a separate out-of-band invoice path. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-pause-payment]] — Guide to `pause_collection` on a subscription. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-ideal]] — The 2026-11-07 capture of this canonical URL is an index to hosted and Direct API variants, not either variant's instructions. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-twint]] — The May 13, 2026 guide describes three TWINT subscription examples: Stripe-hosted Checkout, Setup Intents API, and Subscriptions API. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-stablecoins]] — The May 13, 2026 full guide covers subscription payments from a customer's crypto wallet through three paths: Stripe-hosted Checkout, Payment Intents API, and Setup Intents API. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-sepa-debit]] — The May 13, 2026 guide documents two SEPA Direct Debit subscription examples: a hosted Checkout page and an advanced web integration. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-acss-debit]] — Stripe's Canadian pre-authorized debit (ACSS/PAD) subscription guide describes server-side Subscription creation and client-side Stripe.js `stripe.confirmAcssDebitPayment` for bank details and mandate acknowledgment. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-naver-pay]] — The 2026-05-13 capture is a full Naver Pay subscription guide with SetupIntents-labeled, Subscriptions API, and Stripe-hosted Checkout variants. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-kakao-pay]] — The 2026-05-13 capture is a full Kakao Pay subscription guide with SetupIntents-labeled, Subscriptions API, and Stripe-hosted Checkout variants. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-kr-card]] — Stripe's 2026-05-13 capture explains three `kr_card` subscription integration variants: SetupIntents, direct Subscriptions API with PaymentIntent confirmation, and a Stripe-hosted Checkout page. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-revolut-pay]] — The May 13, 2026 full guide documents three Revolut Pay subscription paths: SetupIntents API, direct Subscriptions API plus PaymentIntent confirmation, and a Stripe-hosted Checkout page. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-pix]] — The 2026-11-07 capture of this canonical URL is a 15-line navigation index pointing to Stripe-hosted Checkout, Setup Intents API, and Subscriptions API variants. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-paypal]] — Stripe's May 2026 PayPal subscription guide describes two paths: Stripe-hosted Checkout and a Direct API flow using a SetupIntent and PayPal billing agreement. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-klarna]] — The 2026-05-13 Klarna subscription guide contains two paths: Stripe-hosted Checkout, which it recommends for saving Klarna as a payment method, and an advanced Payment Element integration. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-cash-app-pay]] — The 2026-05-13 combined guide describes three Cash App Pay subscription paths: Setup Intents API (save a payment method, then subscribe), Subscriptions API (create and confirm separately), and a Stripe-hosted Checkout page. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-becs-debit]] — Stripe's Australian BECS Direct Debit subscription guide uses a Dashboard Product and recurring Price, a server-created SetupIntent, client-side Australia Bank Account Element and DDR authorization, then a saved default payment method on a customer-configured Account or Customer before server-side subscription creation. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-bank-transfers]] — Bank transfer subscription: send_invoice+customer_balance required, days_until_due, cash balance auto-pay, Accounts v2 path
- [[source-stripe-subscriptions-bacs-debit]] — Stripe's Bacs Direct Debit subscription guide uses Checkout: a client checkout button calls a server endpoint that creates a subscription-mode Checkout Session with at least one recurring Price. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-amazon-pay]] — The 2026-05-13 Stripe guide describes three Amazon Pay subscription paths: Setup Intents API, Payment Intents API, and a Stripe-hosted Checkout page. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-ach-debit]] — ACH subscription setup: 10-day microdeposit window, default PM webhook step, trial SetupIntent flow, Checkout delayed events, 11 test scenarios
- [[source-stripe-subscriptions-payment-methods-setting]] — Stripe's November 7, 2026 guide explains that subscription `payment_settings.payment_method_types` limits the **types allowed** to pay subscription invoices; it does not select a single saved default payment method. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-billing-collection-method]] — Stripe's Billing collection-method guide describes `charge_automatically` and `send_invoice` for invoices and subscriptions. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-invoices]] — Stripe's subscription-invoice guide covers first invoices, renewals, saved-default payment-method fallback, draft invoice changes, voiding, and metadata propagation. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-billing-ios-sdk]] — BillingSDK for iOS integration. May describes the private preview. November covers Customer Sessions, buy controls, entitlements and the portal.
- [[source-stripe-subscriptions-prebilling]] — Prebilling uses `billing_schedules` on a subscription to invoice licensed-price items for future service periods when creating or updating the subscription. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-pause]] — The November 7 Stripe guide describes true subscription pause: `POST /v1/subscriptions/:id/pause` suspends service delivery and new invoice generation without canceling the subscription. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-cancel]] — Stripe's [[stripe-subscriptions-cancel]] guide covers manual immediate and period-end cancellation, custom cancel dates, subscription schedules, and configured dispute-triggered cancellation. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-pending-updates]] — Stripe's pending updates normally defer an invoice-generating subscription change until payment succeeds. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-prorations]] — Stripe's same-URL May and November 2026 guides explain proration invoice items for subscription changes, discount treatment, credit calculation in classic versus flexible billing mode, preview, and `proration_behavior`. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-change-price]] — Stripe's Subscriptions API guide describes changing a subscription item's price to upgrade or downgrade an existing subscription. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-modify]] — Modify subscriptions hub: billing-related vs non-billing updates, discount+proration mixed-call behavior, pending updates
- [[source-stripe-billing-entitlements]] — As documented in Stripe's 2026-05-13 Dashboard and API guide, Stripe Entitlements maps internal product features to Stripe Products and tracks customer entitlements through subscriptions. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-products-prices]] — Product and Price models, price constraints, Dashboard copy behavior and dated implementation examples.
- [[source-stripe-payment-records]] — Payment Records for external attempts and outcomes, with dated preview, Orchestration and refund-recording boundaries.
- [[source-stripe-payment-methods]] — PaymentMethod, Intent and Charge roles, customer action, notification timing, reuse and dated API qualifications.
- [[source-stripe-checkout-sessions]] — The April and November 2026 Stripe overviews recommend the Checkout Sessions API for most payments integrations. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-payment-intents]] — PaymentIntents and SetupIntents lifecycle, status and cancellation. See the November full lifecycle and asynchronous capture guides and dated API-version conditions.
- [[source-stripe-api-tour]] — Conceptual tour of how Stripe API objects cooperate across payment integrations, including an illustrative PaymentIntent path and the roles of PaymentMethod, Charge, and Event. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-legacy-apis]] — Legacy Charges, Tokens and Sources APIs with dated Sources migration and checkable shutdown guidance.
- [[source-stripe-glossary]] — Dated Stripe terminology reference. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-building-with-ai]] — AI developer tools: MCP server, agent skills (npx/Claude Code/Cursor), AI coding platforms, plain text docs, VS Code AI assistant
- [[source-stripe-accept-a-payment]] — Stripe integration choices. The November Accept a Payment base page links variants, and the separate full November Online Payments overview compares the documented UI and API paths.
- [[source-stripe-payment-links]] — Payment Links provide shareable URLs for Stripe-hosted checkout pages. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-build-payments-page]] — Build a payments page: Checkout Page vs Elements comparison, feature matrix, hosting modes, maintenance tradeoffs
- [[source-stripe-checkout-quickstart]] — This entry routes two Stripe Checkout quickstarts: the **Stripe-hosted redirect** guide captured at this canonical URL on 2026-04-20 and 2026-11-07, and a separately captured **embedded page** guide from 2026-04-20. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-checkout-form]] — Checkout form (custom path): single iframe, 100+ methods, built-in returning UI, Appearance API, 2 layouts (single-page + multi-step)
- [[source-stripe-how-checkout-works]] — The April 20, 2026 full guide captured hosted page, embedded page, and Checkout Elements bodies: their Checkout Session lifecycles, 26-row Hosted feature table, mixed carts, saving, expiration, webhooks, and agentic checkout. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-appearance]] — The full guide captured on 2026-04-20 describes Dashboard branding defaults and per-Checkout Session `branding_settings` for its Hosted page and Embedded page variants. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-card-brands]] — Card brand blocking: brands_blocked param, 4 brands (discover_global_network covers Discover/Diners/JCB/UnionPay/Elo), filters Link/Apple Pay/Google Pay/saved PMs
- [[source-stripe-checkout-product-images]] — Product images: products.create images param, inline price_data.product_data, drives conversion
- [[source-stripe-checkout-shipping]] — Charge for shipping: ShippingRate API, shipping_options, delivery estimates, shipping tax, payment mode only
- [[source-stripe-checkout-taxes]] — Collect taxes: automatic_tax param, new/existing customer flows, Accounts v2 + Customers v1, customer_update, wallet constraints
- [[source-stripe-checkout-manual-tax-rates]] — Manual Tax Rates: TaxRate API, fixed + dynamic rates, 30-country list, wallet constraints, Dashboard reporting exports
- [[source-stripe-checkout-custom-shipping-options]] — Historical April 2026 Embedded Checkout shipping callback and related line-item guide. Stripe.js 9.14.0 deprecates `onShippingDetailsChange`; retain the historical pattern for version-specific maintenance and verify a current replacement before new implementation. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-checkout-custom-components]] — Custom fields (3 types), custom text (4 placements), ToS consent, payment method reuse agreement, localization, Dashboard policies
- [[source-stripe-checkout-build-subscriptions]] — Full subscription integration: product/price setup, Checkout Session, webhook provisioning, customer portal, flexible billing mode
- [[source-stripe-checkout-dashboard-payment-methods]] — Dashboard payment methods: migration guide, Apple Pay/Google Pay defaults, delayed notification PM webhook pattern, test table
- [[source-stripe-adaptive-pricing]] — Adaptive Pricing: 150+ countries, 20 local PMs, presentment_details, 0% merchant / 2–4% customer fee, restrictions, refunds
- [[source-stripe-checkout-discounts]] — Discounts: Coupon API, session apply, promotion codes, restriction params, uniqueness rules, lifecycle
- [[source-stripe-checkout-optional-items]] — Optional items: optional_items API, adjustable_quantity, cross-sells, limitations table
- [[source-stripe-checkout-save-and-reuse]] — Setup mode: session creation, SetupIntent retrieval, off-session charging, 402 handling
- [[source-stripe-checkout-save-during-payment]] — Save during payment: setup_future_usage vs payment_method_save, allow_redisplay, customer_creation, PM removal, GDPR note
- [[source-stripe-checkout-fulfillment]] — Fulfill orders: dual-trigger pattern, fulfill_checkout function, webhook handler, delayed PMs, landing page config
- [[source-stripe-checkout-receipts]] — Receipts + paid invoices: automatic setup, branding, invoice_creation param, invoice_data hash, delayed PM behavior, localization
- [[source-stripe-checkout-custom-success-page]] — Redirect behavior: hosted success page, embedded return page + session status, redirect_on_completion (3 modes), onComplete callback
- [[source-stripe-checkout-abandoned-carts]] — Abandoned cart recovery: consent + after_expiration.recovery, checkout.session.expired, recovery URL, anti-spam, conversion tracking
- [[source-stripe-checkout-conversion-funnel]] — GA4 conversion funnel: gtag instrumentation, begin_checkout event, Measurement Protocol, client ID linking
- [[source-stripe-checkout-embedded-analytics]] — Embedded analytics (private preview): onAnalyticsEvent, 6 event types, client_metadata, failureReason, TypeScript types
- [[source-stripe-elements-advanced-payments]] — Checkout Sessions vs Payment Intents for Elements: feature matrix, IC+ scenarios, integration effort comparison
- [[source-stripe-checkout-elements-quickstart]] — Checkout Elements quickstart: CheckoutElementsProvider, useCheckout hook, 4 elements, return page, Adaptive Pricing, Stripe Tax
- [[source-stripe-payment-intents-quickstart]] — Payment Intents quickstart: Elements wiring, confirmPayment, return page status, Stripe Tax, email receipts, off-session charging
- [[source-stripe-web-elements-overview]] — Stripe Elements overview: 7 elements, Checkout Sessions vs Payment Intents API comparison, features
- [[source-stripe-payment-element]] — Payment Element: layout (3 options), Appearance API, 8 options, element combining, 17 auto-handled error codes
- [[source-stripe-payment-element-best-practices]] — Payment Element best practices: LLM instruction, HTML confirm pattern, 7-item + 5-item checklists
- [[source-stripe-payment-element-vs-card-element]] — Payment Element vs Card Element: 7 comparison tables, Card Element legacy status, migration guide
- [[source-stripe-payment-element-migration]] — Payment Element migration: CardElement → PaymentElement (PI + SI paths), 11 Elements options, elements.submit() pattern
- [[source-stripe-payment-element-migration-ewcs]] — Payment Element migration to Checkout Sessions (recommended): one-time + future paths, 12 session options, actions.confirm()
- [[source-stripe-express-checkout-element]] — The Express Checkout Element presents one-click buttons for six built-in methods: Link, Apple Pay, Google Pay, PayPal, Klarna, and Amazon Pay. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-express-checkout-element-accept-payment]] — The 2026-04-21 capture is a combined Express Checkout Element integration guide for Checkout Sessions API and Payment Intents API. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-express-checkout-element-migration]] — The guide captured on 2026-04-21 describes migration from the **Payment Request Button Element** (PRB) to the **Express Checkout Element** (ECE) using the Payment Intents API. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-address-element]] — Address Element: shipping/billing modes, PaymentIntent field routing, autocomplete (26 countries), Link autofill, combining with other elements
- [[source-stripe-currency-selector-element]] — The Currency Selector Element is an embeddable UI toggle for presenting Adaptive Pricing currency options to customers. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-link-authentication-element]] — Link Authentication Element: dual-purpose email + Link auth, onChange event, defaultValues prefill, combining with other elements
- [[source-stripe-payment-method-messaging-element]] — The Payment Method Messaging Element is a web Stripe UI component that displays localized information about available buy now, pay later (BNPL) plans on product, cart, and payment pages. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-tax-id-element]] — The Tax ID Element is an embeddable UI component for collecting customer business tax IDs for tax calculation and invoice display. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-checkout-sessions-vs-payment-intents]] — Checkout Sessions vs Payment Intents: 11-row feature matrix, session expiration, webhook lifecycle, Adaptive Pricing exclusivity
- [[source-stripe-payment-element-design-integration]] — Payment Element design. Compare the dated choices for creating intents and confirming on the client or server.
- [[source-stripe-payment-element-custom-payment-methods]] — Web Payment Element custom payment methods. See dated creation, confirmation, reporting and platform qualifications.
- [[source-stripe-payment-element-customize-payment-methods]] — Stripe's November 7, 2026 Payment Element guide covers **four** display controls: enabled methods, ordering, card brand/funding filters, and accordion count. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-migrate-payment-methods-dashboard]] — The April 21, 2026 capture contains separate Checkout Sessions (embedded-components) and Payment Intents (Elements) migration guides under this URL. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-collect-addresses]] — Collect addresses: Checkout Sessions vs Payment Intents API diff, syncAddressCheckbox, getValue(), blockPoBox, autocomplete with own Maps key + CSP
- [[source-stripe-payment-element-billing-details]] — Control billing details: auto/never/if_required modes, never requires manual injection at confirm, if_required trade-offs (network fees, auth rate)
- [[source-stripe-charge-shipping]] — The 2026-04-21 guide covers two distinct API paths. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-build-subscriptions-elements]] — The 2026-04-21 capture at this URL contains **two distinct web subscription integrations** using Elements: Checkout Sessions API with embedded components and a lower-level Payment Intents API route. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-checkout-dynamic-shipping]] — The April 21, 2026 full guide documents a beta Checkout Sessions `ui_mode: 'elements'` path for address-based server updates to shipping details and options. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-dynamic-line-items]] — The 2026-04-21 full guide demonstrates a subscription interval toggle in Checkout Sessions with `ui_mode: "elements"`: the client requests a server update, the server changes the Session's line items, and `runServerUpdate` refreshes the client Session. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-dynamic-trials]] — Dynamic trial durations (private preview): trial_period_days/trial_end mutual exclusion, removal rules, subscription mode only
- [[source-stripe-checkout-dynamic-discounts]] — Dynamic discounts (private preview): permissions.update_discounts=server_only, inline coupon_data, remove via [], loyalty/cart/promo use cases
- [[source-stripe-checkout-dynamic-amounts]] — The April 21, 2026 full guide describes two dated paths for changing totals while a customer changes selections: Checkout Sessions with client `runServerUpdate` and server `line_items`/`price_data`, and PaymentIntents with server `paymentIntents.update({ amount })` followed by client refresh. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-adjustable-quantities]] — The full 2026-04-21 guide describes quantity adjustment for Checkout Session line items. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-update-customer]] — April/November 2026 guide to attaching a Customer to an existing Checkout Session during checkout. The November guide marks preview access; an access request or registration does not establish entitlement. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-checkout-add-discounts]] — The 2026-04-21 and 2026-11-07 captures document coupons and customer-facing promotion codes for discounts in Checkout Sessions with the Elements UI. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-checkout-collect-taxes]] — The April 21, 2026 full guide covers custom Elements tax collection through Checkout Sessions and Payment Intents. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-redeem-credits]] — Access-gated Checkout Session credits overview for applying store credit or prepaid gift card amounts. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-checkout-local-currency]] — Local currency hub: Adaptive Pricing vs FX Quotes API vs Manual currency prices (FX Quotes and Manual not yet ingested)
- [[source-stripe-adaptive-pricing-elements]] — Stripe's April and November 2026 guides describe Adaptive Pricing for Checkout Sessions with Elements: Stripe chooses a relevant presentment currency, calculates a localized price, and handles conversion. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-fx-quotes-api]] — Stripe offers the FX Quotes API as a **preview** service to retrieve live exchange-rate information or extended rate quotes for currency pairs. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-manual-currency-prices]] — Manual multi-currency pricing lets merchants set exact amounts for additional currencies with `Price.currency_options` and pass that Price to a Checkout Session. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-payment-element-saved-pms]] — Saved PMs: allow_redisplay values, CVC re-collection, subscription removal warning, unspecified legacy PMs, consent override
- [[source-stripe-save-during-payment-elements]] — Save during payment: both API paths, CustomerSession setup for PI, setup_future_usage vs payment_method_save_usage, Bancontact→SEPA conversion
- [[source-stripe-save-and-reuse-elements]] — Save without payment: CS mode=setup + Setup Intents, confirmSetup, retrieveSetupIntent, Apple Pay MPANs, Radar note, Link prefill
- [[source-stripe-email-receipts]] — Email receipts: CS (invoice_creation, invoice_data) vs PI (receipt_email additional, no invoices, no browser locale), Charge update rule
- [[source-stripe-checkout-manual-approval]] — Manual approval (CS only): server-side fraud/inventory/PM checks before finalizing, compatible with dynamic line items
- [[source-stripe-auth-and-capture]] — Authorization and capture windows, including up to 30 days for named JPY card networks on Japan-based accounts, partial capture and expiry.
- [[source-stripe-checkout-elements-beta-changelog]] — Dated migration history for the Elements with Checkout Sessions API beta, covering `custom_checkout_beta_*` through Basil and Clover. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-payments-overview]] — In-app payments. See the dated UI paths, payment outcome handling and Android-only NFC tap-to-add scope.
- [[source-stripe-inapp-payment-sheet]] — Payment Sheet. Dated documentation and November 2026 changes.
- [[source-stripe-inapp-custom-payment-methods]] — Mobile custom payment methods. See dated platform-specific handlers and reporting. The FlowController cancellation example applies to Android.
- [[source-stripe-inapp-appearance-api]] — Mobile Appearance API: fonts/colors/shapes/primary button across iOS/Android/RN, dark mode patterns, font name conventions (7 images)
- [[source-stripe-inapp-finalize-payments-server]] — Server finalization for in-app payments. Compare the dated ConfirmationToken flow, wallet configuration and CustomerSession setup across platforms.
- [[source-stripe-inapp-save-during-payment]] — Saving during a mobile payment. See the dated supported-method scope, applicable consent and redisplay requirements, and off-session reuse.
- [[source-stripe-inapp-set-up-future-payments]] — Mobile setup (no initial charge): SetupIntent supports card/Bancontact/iDEAL/Link/SEPA/Sofort/US bank, setupIntentClientSecret, FlowController
- [[source-stripe-inapp-filter-card-brands]] — PaymentSheet card-brand filters. See dated platform wallet, client filtering and server confirmation scope.
- [[source-stripe-inapp-payment-element]] — Mobile Payment Element: embeds in app screen (vs Payment Sheet full-screen), radio/checkmark/floating layouts, inline wallets
- [[source-stripe-inapp-accept-payment-embedded]] — Embedded Payment Element mobile integration. See dated platform flows, saving and redisplay, and the separate per-method configuration preview.
- [[source-stripe-inapp-embedded-appearance-api]] — Embedded Appearance API: selectedBorderWidth, 4 row styles, flatWithDisclosure requires immediateAction, per-style separators/colors
- [[source-stripe-inapp-embedded-custom-payment-methods]] — Custom payment methods in Embedded Payment Element. See the dated platform handlers, result reporting and example differences.
- [[source-stripe-inapp-embedded-filter-card-brands]] — Mobile Embedded Payment Element card-brand filters. See the April guide, retained iOS 26.11.0 type aliases and wallet behavior by platform.
- [[source-stripe-inapp-address-element]] — Mobile Address Element. See the April platform-specific PaymentSheet, Payment Element and Link pairings and the November platform selector.
- [[source-stripe-inapp-collect-addresses]] — Mobile Address Element integration. The guide compares platform-specific collection, requirements, address prefill and payment handoff.
- [[source-stripe-inapp-payment-method-messaging-element]] — Mobile payment-method messaging. Compare April iOS and Android guidance, November platform navigation and separately dated React Native preview scope.
- [[source-stripe-inapp-display-bnpl-messaging]] — Display BNPL Messaging — Mobile Integration Guide. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-inapp-ios-android-purchases]] — Stripe's April 22, 2026 mobile digital-goods overview is a short **US-scoped navigation page**. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-digital-goods-checkout]] — Stripe's 2026-11-07 capture describes a US iOS digital-goods and subscription app-to-web Checkout path: model credits with Products and Prices, use a customer-configured Account (Accounts v2) or Customer (Customers v1), open Checkout in Safari, return through a Universal Link, and update server-owned entitlements from payment events. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-digital-goods-payment-links]] — The April and November 2026 captures describe an iOS digital-goods and subscription path that opens a **Stripe-hosted Payment Link page in Safari** and returns to the app through a universal link. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-digital-goods-custom-checkout]] — The April and November 2026 captures describe an **iOS app-to-web subscription checkout**: the app opens the merchant's own Elements/Payment Element checkout page in Safari, then uses a universal link to return to the app. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-digital-goods-customer-portal]] — Guide for **managing** iOS digital-goods subscriptions through a Stripe-hosted customer portal opened from the app in Safari. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-customer-sheet]] — CustomerSheet (Payment Method Settings Sheet): app settings PM management, CustomerSession+SetupIntent endpoints, iOS UIKit/SwiftUI/Android/RN, ACH optional
- [[source-stripe-inapp-migrate-confirmation-tokens]] — Mobile ConfirmationToken migration. See the April examples for conditional context and optional saved-card CVC and the November platform selector.
- [[source-stripe-inapp-without-card-auth]] — Basic mobile card acceptance. See the dated geographic scope and the distinction between an authentication-required error and an integration that handles customer actions.
- [[source-stripe-inapp-save-card-without-auth]] — Basic mobile card saving. The dated guide distinguishes Customer attachment, future use and later on-session or off-session confirmation.
- [[source-stripe-inapp-upgrade-to-handle-actions]] — Basic mobile card integration upgrade. The dated guide explains manual confirmation, required customer action, reconfirmation and a conflicting historical sandbox row.
- [[source-stripe-managed-payments-overview]] — Stripe Managed Payments as merchant of record. See the dated merchant eligibility, tax coverage and hosted, embedded and mobile Checkout scope.
- [[source-stripe-managed-payments-eligibility]] — Managed Payments eligibility. The November capture lists 37 merchant locations and describes conditional Stripe refund authority within 60 days.
- [[source-stripe-managed-payments-tax-compliance]] — Managed Payments tax coverage and exceptions. See seller and buyer scope and the no-additional-fee rule for automatic Stripe Tax calculation on these transactions.
- [[source-stripe-managed-payments-how-it-works]] — How Managed Payments Works. Dated documentation and November 2026 changes.
- [[source-stripe-managed-payments-changelog]] — Managed Payments release history. See the dated Pay Invoice rollout, future-usage support, eligibility counts and new-subscription migration scope.
- [[source-stripe-managed-payments-setup]] — Managed Payments Checkout setup. See the dated product eligibility, consent, tax behavior and webhook requirements.
- [[source-stripe-managed-payments-update-checkout]] — Update a Checkout Integration to Use Managed Payments. Dated documentation and November 2026 changes.
- [[source-stripe-managed-payments-mobile]] — Managed Payments for digital goods in mobile apps. See the dated storefront, hosted Checkout, and external purchase flow guidance.
- [[source-stripe-managed-payments-payment-links]] — Use Payment Links with Managed Payments. Dated documentation and November 2026 changes.
- [[source-stripe-recurring-payments-overview]] — Recurring payment models and November installment schedules, with dated Checkout, Billing and network scope.
- [[source-stripe-terminal-overview]] — Stripe Terminal integration options, including the dated November no-code route and its eligibility boundaries.

- [[source-stripe-terminal-additional-payment-methods]] — Terminal QR payment methods and dated smart-reader API evidence.

- [[source-stripe-terminal-collect-tips]] — Terminal tipping: on-reader (reader-prompted, wide country support) vs on-receipt (US only, tip added at capture); mandatory tips in original amount
- [[source-stripe-terminal-on-receipt-tipping]] — US on-receipt tipping through overcapture, including the iOS and Android SDK 6.0.0 manual-capture requirement.
- [[source-stripe-terminal-on-reader-tipping]] — On-reader tipping with dated reader-market availability, capture and amount conditions.
- [[source-stripe-terminal-save-payment-details]] — Save payment details: generated_card for online reuse, off-session charging, card fingerprints, compliance requirements
- [[source-stripe-terminal-save-directly]] — Terminal payment-detail saving with SetupIntents, dated card and platform limits and November variant navigation.
- [[source-stripe-terminal-save-after-payment]] — Terminal payment-detail saving after payment, dated generated-card caveats and November variant navigation.
- [[source-stripe-terminal-incremental-authorizations]] — Terminal incremental authorization eligibility, version-specific manual capture and scoped UnionPay preview.
- [[source-stripe-terminal-extended-authorizations]] — Terminal extended capture windows, eligibility, actual capture deadline and version-specific manual capture.
- [[source-stripe-terminal-regional]] — Regional Terminal guidance and the dated Basil Interac capture migration.

- [[source-stripe-terminal-refunds]] — Terminal cancellation and refund routes, with dated Interac and amount-unit requirements.
- [[source-stripe-terminal-receipts]] — Terminal receipts, test-key handling and confirmation and capture timing.
- [[source-stripe-terminal-display-cart]] — Terminal cart display, clearing and pre-dip scope by integration, with November variant navigation.
- [[source-stripe-terminal-collect-inputs]] — Terminal on-screen inputs, device and SDK scope, and November integration-route navigation.
- [[source-stripe-terminal-collect-data]] — Terminal customer data collection, reader and preview limits, retention and November SDK route selection.
- [[source-stripe-terminal-collect-nfc-data]] — Terminal NFC collection preview, compatibility and result scope, with November route selection.
- [[source-stripe-terminal-apps-on-devices]] — Apps on Devices requirements, file-size limits, devkit and device capability qualifications.
- [[source-stripe-terminal-apps-on-devices-build]] — Build and test on Terminal devices, with dated supported versions, devkit and kiosk behavior.
- [[source-stripe-terminal-apps-on-devices-app-review]] — Apps on Devices review and card-data boundaries, with November reviewer setup guidance.
- [[source-stripe-terminal-apps-on-devices-submit]] — App submission, review and deployment status, with separately scoped API preview navigation.
- [[source-stripe-terminal-apps-on-devices-deploy-dashboard]] — Apps on Devices deploy: deploy groups, three entry points, progressive rollout, Alpha/Beta/General best practice
- [[source-stripe-terminal-apps-on-devices-deploy-api]] — Apps on Devices deploy via API (private preview): deploy groups + locations, same behavior as Dashboard
- [[source-stripe-terminal-apps-on-devices-monitor]] — Dashboard app deployment monitoring, with dated status and installation-attempt distinctions.
- [[source-stripe-terminal-apps-on-devices-troubleshooting]] — Terminal app troubleshooting, protected settings, multi-app behavior and Dashboard deployment boundaries.
- [[source-stripe-terminal-order-and-return-readers]] — Terminal hardware ordering, preregistration, returns and dated API preview and country scope.
- [[source-stripe-terminal-warranty-claims]] — Warranty claims: 1-year coverage on readers, Dashboard flow, 48h review, replacement warranty carryover
- [[source-stripe-terminal-register-readers]] — Terminal reader registration, including November Connect delegation and order preregistration.
- [[source-stripe-terminal-locations-and-zones]] — Terminal Locations and zones, reader discovery and dated country and address requirements.
- [[source-stripe-terminal-configurations]] — Terminal configurations and inheritance, with dated Dashboard and API limits and November route selection.
- [[source-stripe-terminal-admin-menu-passcode]] — Terminal admin menu passcode settings, inheritance and timing, with November Dashboard and API navigation.
- [[source-stripe-terminal-splash-screen]] — Terminal splash screen configuration by model and connection path, with November Dashboard and API navigation.
- [[source-stripe-terminal-offline-mode-config]] — Fleet offline configuration, device forwarding and propagation, with November Dashboard and API navigation.
- [[source-stripe-terminal-reboot-time]] — Terminal reboot configuration, timezone and timing, with November Dashboard and API navigation.
- [[source-stripe-terminal-tipping-config]] — Terminal fleet tipping configuration and propagation, with November Dashboard and API navigation.
- [[source-stripe-terminal-wifi-config]] — Terminal fleet Wi-Fi configuration, user selection and credential behavior, with November route navigation.
- [[source-stripe-terminal-cellular-config]] — Terminal fleet cellular setup, dated activation and network scope, with November Dashboard and API navigation.
- [[source-stripe-terminal-monitor-readers]] — Monitor readers: Dashboard readers list, smart reader health/connectivity details, 30-day event log (public preview)

- [[source-stripe-terminal-testing]] — Terminal test stages, simulated readers and dated test-helper API guidance.

- [[source-stripe-terminal-js-sdk-reference]] — Terminal JavaScript SDK methods and errors, with November smart-reader registration scope.
- [[source-stripe-terminal-mobile-readers]] — Terminal mobile-reader lineup and dated market and Chipper support guidance.
- [[source-stripe-terminal-bbpos-wisepad3]] — WisePad 3 availability, firmware, localization and region-specific key and configuration evidence.
- [[source-stripe-terminal-stripe-m2]] — Stripe Reader M2 connection and status indications, with dated firmware and setup discrepancies.
- [[source-stripe-terminal-smart-readers]] — Terminal smart-reader availability and integration modes, including the November T600 and dated S710 lists.
- [[source-stripe-terminal-s700-s710]] — S700 and S710 specs, device capabilities, regional firmware and separate changelog evidence.
- [[source-stripe-terminal-bbpos-wisepos-e]] — WisePOS E setup scope and dated firmware and market tables, with qualified tipping support.
- [[source-stripe-terminal-tap-to-pay]] — Tap to Pay device setup and the dated Stripe onboarding link for iPhone.

- [[source-stripe-terminal-tap-to-pay-readers]] — Tap to Pay reader market lists and platform-specific MPoC statements as documented in November 2026.
- [[source-stripe-terminal-sdk-migration-guide]] — Historical Terminal SDK v5 migration guidance and November v6 iOS and Android route selection.
- [[source-stripe-terminal-sdk-v4-migration-guide]] — Historical Terminal SDK v4 consent, reconnect and SDK migration details, with November platform navigation.
- [[source-stripe-terminal-sdk-v3-migration-guide]] — Historical Terminal SDK v3 behavior by platform, with November iOS and Android navigation.
- [[source-stripe-terminal-deployment-checklist]] — Deployment checklist: 10 items (ConnectionToken, capture, receipts, reconcile, Chipper updates, registration, Locations, reader UI, SDK, passcode)
- [[source-stripe-terminal-reader-product-sheets]] — Reader product sheets index: S700/S710/M2/BBPOS/Verifone PDF specs and operating info
- [[source-stripe-payment-methods-overview]] — Payment-method categories and separately dated merchant, customer, currency and integration-surface tables.
- [[source-stripe-payment-method-integration-options]] — Checkout, Elements and other payment surfaces, with dynamic and manual method selection and dated API limits.
- [[source-stripe-automatic-payment-methods]] — Aug 2023 API change: dynamic payment methods as default, allow_redirects option, 3 server-side confirmation paths
- [[source-stripe-cards]] — Stripe's cards guide covers bank-linked debit and credit cards entered at online checkout, brand capability by Stripe account country and customer country, possible additional authentication, and regional card rules. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-cit-mit]] — CIT/MIT: definitions, MIT compliance requirements, card brand change blocks MIT, Card Account Updater event
- [[source-stripe-how-cards-work]] — Stripe explains an online card payment as **format check → possible customer authentication → bank authorization hold → capture**. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-card-product-codes]] — Card product codes: brand_product field, Visa 41 + Mastercard 200+ codes, test card PMs
- [[source-stripe-cartes-bancaires]] — Stripe's **2026-05-01 full capture** describes Cartes Bancaires (CB), France's local card network. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-mastercard-tlid]] — Mastercard TLID: 2026 requirement (Jun 2 retain, Oct 23 send with MIT), 22-char identifier, Stripe auto-handles
- [[source-stripe-eftpos-australia]] — eftpos is Australia's local debit card network. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-co-badged-cards-compliance]] — The 2026-05-01 Stripe guide explains cardholder network choice for co-badged cards, including regional applicability, Stripe integration variants, Connect merchant-of-record conditions, and test examples. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-installments]] — Installments index: Mastercard Installments (4×), Mexico meses sin intereses, Japan 分割払い
- [[source-stripe-jp-installments]] — Stripe's May 1 and November 7, 2026 captures describe Japanese credit-card installments (分割払い): the customer splits a purchase over billing statements while the card issuer extends credit and collects installments. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-jp-installments-accept-payment]] — The full guide captured **2026-05-01** describes Japan installment card payments through Checkout, Payment Element, Direct Payment Intents API, Invoices, and Payment Links, with sandbox card examples. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-mastercard-installments]] — Mastercard Installments. Compare separately dated customer and Stripe-account locations, prohibited business categories and availability for recurring payments.
- [[source-stripe-mx-installments]] — Mexico meses sin intereses. Compare dated consumer card eligibility, available installment terms and issuer lists.
- [[source-stripe-mx-installments-accept-payment]] — Accept Meses Sin Intereses Card Payments. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-balance-pay]] — Pay with Stripe Balance: Connect subscriptions only, Accounts V2 preview, T+0/T+1 settlement, insufficient_funds handling, consent required
- [[source-stripe-stablecoin-payments]] — Dated stablecoin and network support, business eligibility, USD settlement, refunds and product availability.
- [[source-stripe-accept-stablecoin-payments]] — The May 1, 2026 capture is a detailed, bundled guide for enabling Pay with Crypto and integrating through **six variant routes**: Checkout, Elements with Checkout Sessions API, Elements with Payment Intents API, Direct API, iOS, and Android. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-crypto-deposit-mode]] — Crypto deposit mode: API-only, USDC Tempo/Base/Solana, exact amount, auto-capture, access required
- [[source-stripe-bank-debits]] — Stripe describes bank debits as mandate-authorized pulls from a customer's bank account for one-time or recurring purchases. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-ach-direct-debit]] — ACH Direct Debit is a reusable, delayed-notification, nonguaranteed debit from a customer's US bank account, presented in USD. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-ach-accept-payment]] — The guide captured 2026-05-02 at this URL covers ACH Direct Debit through Checkout, Elements with the Checkout Sessions API, Elements with the Payment Intents API, Direct API, iOS, Android, React Native, and Webview. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-ach-set-up-payment]] — The 2026-11-07 base-URL capture is a variant index for Checkout, Elements, iOS, Android, and React Native. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-ach-migration]] — Stripe's 2026-05-02 and 2026-11-07 captures say merchants creating legacy ACH Direct Debit payments must migrate to the Payment Intents API or Checkout Sessions API. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-ach-migrate-bank-accounts]] — The 2026-05-02 guide at this canonical URL explains how to reuse existing ACH `BankAccount` objects collected through Stripe's Tokens API with Checkout Sessions or the Payment Intents API. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-ach-migrate-from-processor]] — ACH migrate from another processor: Stripe-managed vs self-service, verification skip, raw bank details SetupIntent
- [[source-stripe-twint]] — TWINT: Switzerland mobile payment, CHF/5000 CHF max, mobile redirect + QR code flows, disputes, refunds, onboarding requirements, Connect
- [[source-stripe-twint-accept-payment]] — TWINT integration: Checkout + Direct API (confirmTwintPayment), redirect flow, save-during-payment
- [[source-stripe-twint-save-during-payment]] — TWINT save during payment: setup_future_usage, off-session charging, return_url not required for saved method
- [[source-stripe-twint-set-up-future-payments]] — TWINT setup-only (no payment): SetupIntent via Checkout/Elements/Direct API, confirmTwintSetup, mandate_data
- [[source-stripe-wero]] — Wero wallet, with dated business and customer locations, app or QR authorization, capture and refund conditions.
- [[source-stripe-wero-accept-payment]] — Wero acceptance across Checkout, Elements and Direct API, with scoped return parameters and status handling.
- [[source-stripe-usage-based-billing-how-it-works]] — This guide explains **basic usage-based billing with Stripe Billing Meters**: its four-part lifecycle and six core objects. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-usage-based-billing-use-cases]] — Usage-based pricing models: pay-as-you-go, flat fee+overages (v1 only), credit-based
- [[source-stripe-usage-based-billing-payg]] — Dated basic Billing Meters pay-as-you-go workflow. The November guide recommends Metronome for new usage-based integrations, while existing Billing Meters integrations need not migrate; it does not establish account access. (S02 reviewed update, 2026-11-09.)
- [[source-stripe-usage-based-billing-flat-fee-overages]] — End-to-end Hypernian example for a flat fee plus overages: a sum meter, graduated metered price with the first 1,000 units included, separate $100 monthly licensed price, and both prices on one subscription. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-usage-based-billing-credits]] — Dated basic Billing Meters and Credit Grants pricing guide, with invoice-time credit application and scoped Account/Customer examples. November recommends Metronome for new integrations without deprecating existing Billing Meters or proving account access. (S02 reviewed update, 2026-11-09.)
- [[source-stripe-usage-based-billing-recording-usage]] — Stripe's dated recording-usage hub for basic [[stripe-usage-based-billing|Billing Meters]] explains how existing Billing Meters users record customer usage and routes to the API, Dashboard CSV, and Amazon S3 guides. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-usage-based-billing-meters-configure]] — Meter config attributes, Raw vs Pre-aggregated ingestion, immutability, Meter Event Adjustment API
- [[source-stripe-usage-based-billing-recording-usage-api]] — Stripe's May 5 and November 7, 2026 captures of this API guide explain recording usage for [[stripe]] Billing Meters. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-usage-based-billing-recording-usage-dashboard]] — Dashboard ingestion: manual input + CSV upload (5 MB limit, field schema, error file workflow)
- [[source-stripe-usage-based-billing-recording-usage-s3]] — Stripe's May 5 and November 7, 2026 captures of the same guide describe bulk meter-event ingestion from Amazon S3 through a Stripe Dashboard connector. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-usage-based-billing-configure-grace-period]] — The May 5 and November 7, 2026 same-URL guides describe a configurable invoice **finalization** grace period. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-usage-based-billing-credits-overview]] — Stripe describes Credit Grants for prepaid or promotional billing credits allocated to a customer for usage-based merchant offerings. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-usage-based-billing-credits-setup]] — Billing credits setup: create grant, price-level scoping via billable_items, funding flow
- [[source-stripe-usage-based-billing-monitor-usage-alerts]] — UBB monitoring: usage alerts vs billing thresholds, limits and constraints
- [[source-stripe-usage-based-billing-alerts-setup]] — Usage-alert setup and the November 2026 Billing Alerts Create, Activate and Archive references. See the distinct request examples and lifecycle limits.
- [[source-stripe-usage-based-billing-thresholds-setup]] — Billing thresholds: monetary + usage APIs, reset_billing_cycle_anchor, volume tiers negative line item edge case
- [[source-stripe-usage-based-billing-manage-setup]] — UBB management: transform_quantity, mid-cycle price updates, backdated subscriptions, cancellation
- [[source-stripe-bank-transfers]] — Stripe's bank transfer overview describes a push-payment method. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-bank-transfers-accept-payment]] — Stripe's November 7, 2026 capture of this URL is a variant index. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-customer-balance]] — Stripe distinguishes a customer's cash balance, a per-currency reconciliation layer for bank transfers, from an invoice balance, a liability offset for future invoices. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-customer-balance-reconciliation]] — Stripe documents how incoming bank transfer funds in a customer's cash balance are applied to incomplete PaymentIntents and open invoices. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-customer-balance-funding-instructions]] — This guide shows how to give a customer bank-transfer funding details before their first payment **without creating a PaymentIntent**. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-bank-transfers-vban]] — VBAN permanence, allocation triggers, best practices, per-region daily/lifetime limits
- [[source-stripe-bank-transfers-refunds]] — The November 7, 2026 full guide and the older capture describe three destinations or origins: refund a bank-transfer payment to the customer's bank, refund that payment to the customer's **cash balance**, or return available customer cash balance to the customer's bank. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-fr-meal-vouchers]] — France Titres-Restaurant (Meal Vouchers). Dated documentation and November 2026 changes.
- [[source-stripe-fr-meal-vouchers-accept-payment]] — French meal voucher acceptance. Compare May SIRET handling with November preview PaymentLocations, confirmation and benefit details.
- [[source-stripe-fr-meal-vouchers-connect]] — Connect for French meal vouchers. See the dated location and SIRET onboarding requirements, confirmation-time identification and fee routing.
- [[source-stripe-fr-meal-vouchers-check-balance]] — Check French Meal Vouchers Balances. Dated documentation and November 2026 changes.
- [[source-stripe-fr-meal-vouchers-save-payment]] — Save a French Meal Voucher Payment Method. Dated documentation and November 2026 changes.
- [[source-stripe-fr-meal-vouchers-setup-restaurant]] — French meal voucher SIRET setup. Compare dated Dashboard and Connect paths, location checks and the Dashboard immutability scope.
- [[source-stripe-bnpl-overview]] — November 2026 BNPL overview: eleven product rows versus ten API rows, method-specific support and dated conflicts. Its immediate/full merchant-payment wording does not establish bank payout; the Klarna overview instead specifies acceptance credit minus fees and standard payout timing. See [[source-stripe-klarna]]. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-affirm]] — Stripe describes Affirm as a single-use, domestic B2C buy now, pay later method. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-affirm-accept-payment]] — The detailed guide captured on May 6, 2026 describes four Affirm web/API integration variants: Checkout (hosted or embedded), Checkout Sessions API with Elements, Payment Intents API with Elements, and Direct API. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-affirm-messaging]] — Legacy affirmMessage Element (deprecated); Payment Method Messaging Element is recommended
- [[source-stripe-afterpay-clearpay]] — Afterpay (Clearpay in the UK) is a single-use buy now, pay later method. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-afterpay-clearpay-accept-payment]] — Stripe's Afterpay/Clearpay acceptance guide. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-afterpay-clearpay-messaging]] — Legacy afterpayClearpayMessage Element (deprecated); auto-localizes Clearpay for UK
- [[source-stripe-alma]] — Stripe's Alma overview describes a single-use buy now, pay later method for eligible European B2C purchases. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-alma-accept-payment]] — The 2026-11-07 capture of Stripe's Alma acceptance guide is a variant index. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-billie]] — Billie is a **B2B, single-use, Pay in 30** buy now, pay later method. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-billie-accept-payment]] — The May 6, 2026 full guide describes integrating Billie's single-use, business Pay by Invoice method across hosted Checkout, Checkout Sessions with Elements, Payment Intents with Elements, Direct API, iOS, and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-klarna]] — Stripe's Klarna payment-method overview covers customer payment options, geographic and amount conditions, cross-border presentment, refunds, Connect, and country filtering. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-klarna-accept-payment]] — May 6, 2026 Klarna acceptance guide for Stripe, with Checkout, Elements, Direct API, iOS, Android, and React Native variants. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-klarna-set-up-future-payments]] — The 2026-05-06 full Stripe guide describes saving a Klarna PaymentMethod for later subscription renewals or on-demand purchases. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-klarna-best-practices]] — Stripe's May and November 2026 Klarna best-practices guides recommend early Express Checkout Element placement, product-page Payment Method Messaging, relevant cart line items, and optional shipping and billing data. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-klarna-compliance]] — This Stripe page records Klarna network eligibility, marketing, termination and merchant duties. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-klarna-disputes]] — Stripe guide to Klarna payment disputes: a customer files a complaint or return request in the Klarna app; most cases pass through an inquiry before a chargeback, while some reach chargeback directly. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-klarna-supplementary-data]] — The May 6 and November 7, 2026 captures describe the same Klarna-only public preview for sending industry-specific supplementary purchase data on a PaymentIntent. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-kriya]] — Kriya B2B BNPL for the UK and GBP. The November method page lists Connect support and an early-access request. See the dated payout, dispute and refund terms.
- [[source-stripe-kriya-accept-payment]] — Kriya acceptance. The May guide describes redirects and seven-day manual capture. The November selector lists separate Checkout, Elements and Direct API routes.
- [[source-stripe-mondu]] — Mondu B2B BNPL. Compare dated business and currency coverage, the November Connect label and waitlist, and the dispute filing and evidence terms.
- [[source-stripe-mondu-accept-payment]] — Mondu acceptance. See the dated May checkout, redirect and manual-capture rules and November implementation routes.
- [[source-stripe-payment-on-invoice]] — Payment on invoice: consumer BNPL DE/AT, 14-day terms, risk-based, branded invoice, T+2
- [[source-stripe-scalapay]] — Scalapay BNPL, with dated country and currency support, capture, refund and Connect qualifications.
- [[source-stripe-scalapay-accept-payment]] — Scalapay acceptance, with separate Checkout and Direct API markets, currencies, return and capture requirements.
- [[source-stripe-sequra]] — seQura BNPL, with dated business scope, customer offers, refund windows and product qualifications.
- [[source-stripe-sequra-accept-payment]] — seQura acceptance, with dated Checkout and Direct API coverage, return handling and capture.
- [[source-stripe-sunbit]] — Sunbit BNPL, with dated manual-capture evidence and conflicting payment-method and product matrix entries.
- [[source-stripe-sunbit-accept-payment]] — Sunbit acceptance, with dated Checkout and Direct API guidance, return handling and capture support.
- [[source-stripe-zip]] — Zip BNPL in the US and Australia, with dated product, currency, dispute and capture qualifications.
- [[source-stripe-zip-accept-payment]] — Zip acceptance, with separate Checkout and older Direct API coverage and dated capture and redirect conditions.
- [[source-stripe-real-time-payments]] — Real-time payments: Pay by Bank/PayNow/PayTo/PromptPay/Swish, PayTo standout (SetupIntents)
- [[source-stripe-pay-by-bank]] — Pay by Bank Payments. Dated documentation and November 2026 changes.
- [[source-stripe-pay-by-bank-accept-payment]] — Pay by Bank acceptance. The May guide documents Checkout and Elements and dates the manual statement-descriptor requirement. The November capture links variants.
- [[source-stripe-p24]] — Przelewy24 Payments. Dated documentation and November 2026 changes.
- [[source-stripe-p24-accept-payment]] — Przelewy24 acceptance. The May guide details variant-specific fields and flows. The November selector lists Checkout, Elements and mobile routes.
- [[source-stripe-paynow]] — PayNow QR payments in Singapore, with dated pricing, payout, refund and supported surfaces.
- [[source-stripe-paynow-accept-payment]] — PayNow Checkout and web acceptance, with QR rendering and payment outcome handling.
- [[source-stripe-payto]] — PayTo mandates and AU bank payments, with dated bank support, off-session payments and dispute limits.
- [[source-stripe-pix]] — Pix payments and Pix Automático recurring payments, with separate payer and merchant eligibility, taxes and dispute scope.
- [[source-stripe-pix-accept-payment]] — Pix acceptance, with dated Checkout and Elements modes, tax identifier requirements and QR timing.
- [[source-stripe-pix-save-payment-details]] — Pix future-payment setup and mandates, with scoped Checkout and Direct API paths and outcome events.
- [[source-stripe-pix-automatico]] — Pix Automático mandates, notices, recurring debit timelines and documented retry conditions.
- [[source-stripe-promptpay]] — PromptPay standard Thailand support and separate US-based-account private preview, with dated QR, refund and invoice-surface qualifications.
- [[source-stripe-promptpay-accept-payment]] — PromptPay acceptance with Checkout and web QR confirmation, including channel-specific customer data.
- [[source-stripe-swish]] — Swish mobile and QR payments in Sweden, with dated settlement, refund and product coverage.
- [[source-stripe-swish-accept-payment]] — Swish acceptance, with dated Checkout, Elements, Direct API and mobile variants and QR rules.
- [[source-stripe-upi]] — UPI, with dated geography, authorization, refunds, dispute and recurring mandate limits.
- [[source-stripe-upi-accept-payment]] — UPI acceptance via Checkout and the two Elements API paths, with distinct QR, Session and payment outcomes.
- [[source-stripe-upi-set-up-future-payments]] — UPI future-payment setup, mandate and recurring charge routes, including the separate Direct API path.
- [[source-stripe-upi-autopay]] — UPI AutoPay recurring mandates, authentication, pre-debit notification and currency or product limits.
- [[source-stripe-vouchers]] — Cash vouchers and method-specific payment channels, outcome timing, product support and refund rules.
- [[source-stripe-boleto]] — Stripe describes Boleto as a reusable, regulated Brazil voucher method. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-boleto-accept-payment]] — The 2026-05-07 Boleto guide covers four ways to create and display a Brazil/BRL cash voucher: hosted or embedded Checkout, Elements with the Checkout Sessions API, Elements with the Payment Intents API, and Direct API. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-boleto-subscription]] — May/November 2026 Boleto subscription invoice collection through `send_invoice` or `charge_automatically`, with dated Customer/Account routes. The customer still actively pays each voucher; invoice collection is not cash auto-debit or proof of a successful off-session payment. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-boleto-invoices]] — May/November 2026 Boleto invoice collection, Customer versus customer-configured Account defaults, invoice due date versus voucher expiry, and send/finalize states. Automatic invoice collection still requires the customer to pay the voucher. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-konbini]] — Konbini is a single-use, Japan-domestic JPY cash voucher method for Japan-based businesses and customers. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-konbini-accept-payment]] — Konbini Checkout and Direct API. The May guide documents voucher issuance, later fulfillment, expiry and refunds. The November selector links both routes.
- [[source-stripe-multibanco]] — Multibanco in Portugal. Compare dated voucher confirmation, payout scope, payment amount and refund terms.
- [[source-stripe-multibanco-accept-payment]] — Multibanco acceptance. The May guide documents voucher instructions, expiry and async payment confirmation. The November capture routes to integration variants.
- [[source-stripe-oxxo]] — OXXO cash vouchers for Mexico buyers in MXN. See the dated merchant-location, preview, payment-confirmation, payout and expiry distinctions.
- [[source-stripe-oxxo-accept-payment]] — OXXO acceptance. The May guide documents voucher creation and later cash payment confirmation. The November capture links implementation variants.
- [[source-stripe-wallets]] — Dated wallet matrices by product, geography and payment path, with differences against individual wallet guides.
- [[source-stripe-alipay]] — Stripe describes Alipay as a single-use China-based wallet with more than a billion active users worldwide. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-alipay-accept-payment]] — The detailed 2026-05-07 guide describes a single-use Alipay payment: the customer authenticates through Alipay after a website or app redirect, then returns for a payment-status notification. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-amazon-pay]] — Amazon Pay is a reusable wallet that lets customers check out with information held in their Amazon account. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-amazon-pay-accept-payment]] — The May 7, 2026 full guide describes one-time Amazon Pay acceptance through hosted or embedded Checkout, Payment Element, Direct API, iOS, and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-amazon-pay-set-up-future-payments]] — The May 7, 2026 guide describes saving Amazon Pay details for later charges through hosted Checkout, Direct API, iOS, and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-apple-pay]] — Apple Pay: iOS/RN/Web, Stripe CSR required, domain registration, merchant tokens (iOS 16+), real card test only
- [[source-stripe-apple-pay-best-practices]] — Stripe's Apple Pay best-practices guide covers express checkout placement, moving registration until after purchase, default payment selection, Apple Pay setup prompts, certificate renewal, testing changes, and merchant tokens for recurring transactions. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-apple-pay-cartes-bancaires]] — Cartes Bancaires + Apple Pay: EUR only, iOS one-line config, web automatic
- [[source-stripe-apple-pay-recurring]] — Stripe's May 7, 2026 guide describes the customer-initiated transaction (CIT) that consumes an Apple Pay cryptogram before later off-session merchant-initiated transactions (MITs). [[stripe]] Checkout and Elements automatically apply the guide's best practices; its manual implementation sequence is for API integrations. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-apple-pay-merchant-tokens]] — The May 7 and November 7, 2026 [[stripe]] guide captures describe requesting Apple Pay merchant tokens (MPANs) for future merchant-initiated recurring, automatic-reload or deferred payments. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-apple-pay-disputes-refunds]] — This short [[stripe]] guide covers Apple Pay disputes, liability shift, and refunds. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-cash-app-pay]] — Cash App Pay is a reusable US wallet method funded by a customer's Cash App balance or linked debit card. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-cash-app-pay-accept-payment]] — Stripe Cash App Pay acceptance guide. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-cash-app-pay-set-up-payment]] — Stripe's 2026-05-07 detailed guide describes four Cash App Pay setup variants: Checkout, Direct API, iOS, and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-google-pay]] — The 2026-11-07 base URL capture is a navigation index linking Android, React Native, and Web variants; those variant bodies were not fetched in this job. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-grabpay]] — Stripe describes GrabPay as a single-use Southeast Asian stored-balance wallet. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-grabpay-accept-payment]] — Stripe's archived GrabPay acceptance guide describes five variants: Checkout, Direct API, iOS, Android, and React Native. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-link]] — Link: two PM type paths (link vs card+wallet), Instant Bank Payments exclusive, Thailand/Brazil caveat
- [[source-stripe-mb-way]] — MB WAY in Portugal. Compare dated account, refund and dispute terms and the May statement-descriptor wording.
- [[source-stripe-mb-way-accept-payment]] — MB WAY acceptance. The May guide documents app approval, delayed outcomes and dated configuration. The November capture links implementation variants.
- [[source-stripe-mobilepay]] — MobilePay in Denmark and Finland. Compare dated business locations, Connect activation, capture limits and fees.
- [[source-stripe-mobilepay-accept-payment]] — MobilePay acceptance. See the May authorization, redirect and capture distinctions and the November implementation selector.
- [[source-stripe-paypal]] — PayPal payment method overview and dated eligibility, Checkout, wallet and settlement scope.
- [[source-stripe-paypal-button]] — PayPal button and redirect behavior, with dated Checkout and Express Checkout Element conditions.
- [[source-stripe-paypal-activate]] — PayPal activation, account connections and dated Connect onboarding and recurring-payment qualifications.
- [[source-stripe-paypal-accept-payment]] — PayPal accept-a-payment: 5 platforms, auth windows by settlement type, preferred locale, statement descriptor, payer fields
- [[source-stripe-paypal-set-up-future-payments]] — PayPal future-payment setup, with distinct Checkout, SetupIntent, mandate and customer-action routes.
- [[source-stripe-paypal-settlement]] — PayPal settlement preference: Stripe vs PayPal balance, Dashboard reporting, reconciliation, support ticket to change
- [[source-stripe-paypal-disputes]] — PayPal disputes, evidence and resolution with separately scoped Stripe and PayPal settlement models.
- [[source-stripe-paypal-reconciliation]] — PayPal payout reconciliation via the merchant reference and PayPal transaction identifier.
- [[source-stripe-paypal-import]] — PayPal billing agreement import: billing_agreement_id on SetupIntent, offline mandate, no cancellation webhooks for imported BAIDs
- [[source-stripe-revolut-pay]] — Dated Revolut Pay geographic and currency support, capture, refunds and disputes.
- [[source-stripe-revolut-pay-accept-payment]] — Revolut Pay acceptance across browser and mobile routes, with scoped payment status, capture and test behavior.
- [[source-stripe-revolut-pay-set-up-future-payments]] — Revolut Pay setup, saved-method authorization and separate on-session and off-session customer action.
- [[source-stripe-paypay]] — PayPay Japan and JPY scope, with dated eligibility, refund and Connect documentation differences.
- [[source-stripe-paypay-accept-payment]] — PayPay acceptance across six variant routes, with dated Checkout mode, return and payment-outcome guidance.
- [[source-stripe-satispay]] — Satispay, with dated customer and business locations, capture, recurring guidance and disputes.
- [[source-stripe-satispay-accept-payment]] — Satispay acceptance, with dated variant coverage, confirmation, capture and test limitations.
- [[source-stripe-secure-remote-commerce]] — Dated Click to Pay enrollment and confirmation guidance, with the card payment-method type and nested card.masterpass details.
- [[source-stripe-vipps]] — Vipps wallet, with dated preview, card routing, business requirements, fees and authorization outcomes.
- [[source-stripe-vipps-accept-payment]] — Vipps acceptance, with Checkout, Elements and Direct API examples, authorization timing and capture limits.
- [[source-stripe-wechat-pay]] — WeChat Pay, with dated currency, merchant, integration, refund and Connect qualifications.
- [[source-stripe-wechat-pay-accept-payment]] — WeChat Pay acceptance, with dated Checkout and Direct API QR guidance and separate business-location scope.
- [[source-stripe-local-payment-methods-by-country]] — hub: Nigeria (Naira cards) + South Korea (KakaoPay, local cards), no local entity required
- [[source-stripe-nigeria-payment-methods]] — May/November 2026 Nigerian local-payment overviews: a Nigerian partner acts as merchant of record. November access is invite-only; wallet prose conflicts with its unsupported product/API cells, so the source preserves both rather than inferring availability. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-ng-bank-transfer-accept-payment]] — Nigeria bank transfer. See the May PaymentIntent redirect and fulfillment guidance and the November implementation selector.
- [[source-stripe-ng-card-accept-payment]] — Accept a payment using local cards in Nigeria. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-ng-card-set-up-future-payments]] — Set up future payments with Naira card. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-korea-payment-methods]] — The May 8 and November 7, 2026 Stripe overviews describe KRW payments from South Korean customers through local cards and wallets, using Stripe and a local processor partner without requiring a local South Korean entity. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-kr-card-accept-payment]] — South Korea card acceptance. See the May Direct API disclosure, eligibility and redirect scope and the November selector.
- [[source-stripe-kr-card-set-up-future-payments]] — South Korea card setup and recurring charges. The May guide separates Accounts v2 and Customers v1 and scopes the automatic-capture rule to recurring use. November links variants.
- [[source-stripe-kakao-pay-accept-payment]] — The full 2026-05-08 guide describes one-time Kakao Pay (`kakao_pay`) acceptance through Checkout or a Direct API PaymentIntent, with a redirect to Stripe's local processor partner for authentication and authorization. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-kakao-pay-set-up-future-payments]] — The full guide captured on 2026-05-08 describes saving Kakao Pay (`kakao_pay`) for later payments through Checkout setup mode or a Direct API SetupIntent, and a separate PaymentIntent route for saving during a payment. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-naver-pay-accept-payment]] — One-time Naver Pay acceptance. The May guide covers Checkout, Elements and Direct API. November links variants.
- [[source-stripe-naver-pay-set-up-future-payments]] — Naver Pay setup and recurring charges. The May guide limits recurring capture to automatic and contains a dated currency example discrepancy. November links setup variants.
- [[source-stripe-payco-accept-payment]] — Accept a payment using PAYCO in South Korea. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-custom-payment-methods]] — Custom payment methods, with dated Checkout coverage, platform responsibilities and restrictions.
- [[source-stripe-paypal-custom-payment-method]] — PayPal as CPM: low-code adapter for Checkout, EU→standard PM vs global→CPM adapter decision rule
- [[source-stripe-payment-method-support]] — Dated method-by-country, currency, Stripe product and API support tables, with documented exceptions.
- [[source-stripe-payment-method-connect-support]] — Connect payment-method capabilities, charge types, merchant-of-record rules and dated method-specific exceptions.
- [[source-stripe-pmd-registration]] — May embedded-web domain, iframe and Connect charge-type guidance, with a November Dashboard and API variant selector.
- [[source-stripe-dynamic-payment-methods]] — Dynamic method eligibility, ordering, exclusions and dated migration guidance.
- [[source-stripe-a-b-testing-payment-methods]] — Stripe's captured guide describes a no-code Dashboard experiment that offers selected payment methods to treatment traffic and compares outcomes with control traffic. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-payment-method-rules]] — Conditional amount and location rules, with product limitations and separate Connect enablement scope.
- [[source-stripe-payment-method-configurations]] — PaymentMethodConfiguration identifiers, surface-specific setup and dated wallet defaults.
- [[source-stripe-link-payment-methods]] — Dated payment methods offered within Link, with customer, business and configuration conditions.
- [[source-stripe-instant-bank-payments]] — Instant Bank Payments. Compare dated dynamic amount limits, settlement conditions, bank returns and the mobile documentation discrepancy.
- [[source-stripe-klarna-on-link]] — Klarna on Link. Compare the dated eligibility, buyer flow and Stripe-balance and payout wording.
- [[source-stripe-pix-on-link]] — Pix on Link for BRL payments. Compare the November USD-equivalent range, the May minimum and dated US eligibility and non-US preview scope.
- [[source-stripe-stablecoins-on-link]] — Stablecoins on Link for eligible one-time, on-session USD payments. See dated merchant and buyer eligibility, payment limits and completed USD balance settlement.
- [[source-stripe-upi-on-link]] — UPI on Link. The November INR range starts at the USD 0.50 equivalent and is capped at INR 100,000. See the dated May minimum and eligibility qualifications.
- [[source-stripe-checkout-link]] — Link in Checkout. See the dated dynamic and manual setup examples, embedded domain registration, Connect and sandbox scope.
- [[source-stripe-elements-link]] — Link with Web Elements. Dated documentation and November 2026 changes.
- [[source-stripe-express-checkout-link]] — Link in Express Checkout Element. The guide names six built-in methods and qualifies when eligible buttons appear.
- [[source-stripe-payment-element-link]] — Link in web Payment Element. See dated email collection, accelerated signup, domain registration and funding scope.
- [[source-stripe-payment-request-button-link]] — Historical Link integration for Payment Request Button. See the versioned Endive cutoff and the dedicated migration paths.
- [[source-stripe-card-element-link]] — Adding Link to existing Card Element integrations. See typical field dimensions, Connect scope and the separately dated Contact Details Element guidance.
- [[source-stripe-mobile-payment-element-link]] — Link in the Mobile Payment Element. Dated documentation and November 2026 changes.
- [[source-stripe-invoicing-link]] — Link on Stripe-hosted invoices. Enabling Link on the Hosted Invoice Page requires no extra implementation code. See dated account defaults, API overrides and invoice states.
- [[source-stripe-link-payment-integrations]] — Standalone and card-specific Link integration. See the dated routing and request fields, response shapes, pricing and retry conditions.
- [[source-stripe-add-link-elements-integration]] — Custom Link checkout with PaymentIntents. November shows Contact Details Element and CustomerSession redisplay. May retains Link Authentication Element and Ephemeral Key examples.
- [[source-stripe-link-save-and-reuse]] — Link payment method reuse. Compare dated contact and account examples with server confirmation and later off-session use.
- [[source-stripe-payments-optimization]] — The Optimization Dashboard reports **estimated** effects of Authorization Boost features on card-not-present (CNP) payment attempts: recovered payment volume and count, success-rate increase, and network cost savings. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-authorization-boost-ab-test]] — Auth Boost A/B test: 30-day free test, CAU runs on both groups, 12-month cooldown, 37-day results, paid add-on
- [[source-stripe-payments-recommendations]] — The May 8 and November 7, 2026 full captures describe **Payments analytics recommendations** as suggestions shown on the Stripe Dashboard **Acceptance** page to help a business consider revenue or fraud-protection changes. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-3d-secure-authentication-flow]] — Stripe's 3D Secure (3DS) authentication guide covers Web, iOS, Android, and React Native, with automatic and manual triggering, web display, mobile customization, test cases, and conditional fraud-dispute liability shift. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-sca-exemptions]] — The 2026-05-08 and 2026-11-07 captures describe SCA exemptions and Data Only for EEA, Switzerland, and UK card payments. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-standalone-3ds]] — Stripe's standalone 3DS API runs EMV 3D Secure authentication separately from payment authorization. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-3ds-import]] — External 3DS import to PaymentIntents and SetupIntents, with dated availability, exemption and raw-card access conditions.
- [[source-stripe-3ds-sigma-query]] — Sigma authentication_report_attempts: is_final_attempt dedup, auth rate calc, SCA exemption columns
- [[source-stripe-sca-readiness]] — Stripe SCA readiness, with Billing states, mandate handling and issuer and off-session qualifications.
- [[source-stripe-currencies]] — Stripe's supported-currencies guide describes 135+ charge currencies, payment-method/presentment/settlement currencies, API amount formatting, special currency rules, charge minima and maxima, and its EEA card-pricing grouping. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-react-stripejs]] — React Stripe.js Elements and Checkout providers with navigation to the November documentation variants.
- [[source-github-stripe-node]] — cumulative Node SDK through `23.2.0`: November Endive pin, event fetch context, webhook diagnostics and checkout types; older versions retained (updated 2026-12-05)
- [[changelog-github-stripe-node]] — package-qualified Stripe Node history through `23.2.0`, preserving v22 and earlier v23 entries
- [[source-github-react-stripe-js]] — cumulative React Stripe.js through `8.0.0`: TreasuryDisclosure migration, unchanged Stripe.js 10.3.0 peer floor, and retained earlier history
- [[changelog-github-react-stripe-js]] — package-qualified react-stripe-js release history
- [[source-stripe-bizum]] — Bizum is a customer-initiated, real-time payment method for customers in Spain: the customer enters a Bizum-registered phone number and approves the payment in their bank app. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-declines-overview]] — Stripe's May 9 and November 7, 2026 guides distinguish issuer or payment-provider declines, Stripe-blocked payments, and invalid API calls. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-card-declines]] — The May 9 and November 7, 2026 [[stripe]] guide captures explain card-issuer declines, their network and Stripe advice fields, retry guidance, and on-session versus off-session handling. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-decline-codes]] — This is Stripe's decline-code reference for card and local payment method (LPM) failures, captured on May 9 and November 7, 2026. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-network-decline-codes]] — The May 9, 2026 [[stripe]] reference lists raw response codes for seven payment-method groupings: ACH Direct Debit, Australia BECS, Bacs, Cash App Pay, New Zealand BECS, Canadian pre-authorized debit, and SEPA Direct Debit. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-how-disputes-work]] — Stripe's guide to the card dispute lifecycle: early fraud warnings (EFWs) and inquiries before a chargeback, formal dispute timing and fees, issuer decisions, and local payment method differences. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-responding]] — Stripe's November 7, 2026 responding guide covers the Dashboard response window, inquiries, Visa and Mastercard compliance disputes, eligible Visa CE 3.0 and possible 3D Secure liability shift, final evidence submission, fees, and issuer-decided outcomes. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-categories]] — Stripe's dispute category guide maps the listed card, wallet, and Buy now, Pay Later reason codes to category-specific defense guidance. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-reason-codes]] — Stripe's 2026-11-07 guide describes common Visa, Mastercard, and American Express dispute reason codes in seven categories, with possible evidence examples for each code. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-visual-evidence]] — Stripe gives **illustrative, non-exhaustive** evidence-packet examples for seven dispute categories. **Credit not processed** and **Duplicate** explicitly show paired **Approved** and **Denied** packet sections; the other categories give counter-evidence examples without that paired structure. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-best-practices]] — Stripe's November 7, 2026 capture describes evidence organization, estimated win likelihood, dispute-specific page limits and the API page-limit error, authorization and delivery proof, partial refunds, and Visa compelling evidence. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-api]] — Stripe's May 9 and November 7, 2026 guides describe API-based dispute retrieval, evidence updates, listing by a PaymentIntent or Charge, and webhook events. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-visa-ce3]] — API-level details for submitting Visa Compelling Evidence 3.0 (CE 3.0) to fight friendly fraud disputes. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-disputes-visa-compliance]] — Stripe's API guide for identifying, closing, and responding to Visa compliance disputes, called pre-compliance disputes by Visa. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-withdrawals]] — Stripe's guide to cardholder withdrawals of financial chargebacks, evidence after a withdrawal request, refund limits, fees, and late issuer adjustments. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-high-risk-lists]] — MATCH (code 4: >1% MC chargebacks + $5k) and VMSS (code 22: 1000 disputes + 1.8%) criteria, removal rules
- [[source-stripe-disputes-measuring]] — The May 10 and November 7, 2026 captures distinguish dispute activity by dispute date from dispute rate by original charge date, each using successful payments as its denominator. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-monitoring-programs]] — Stripe's dated general monitoring guide adds Visa MERP for Asia Pacific, effective October 2026, alongside VAMP and other programs; this is not authoritative current network-rule or account-status proof. (S02 reviewed update, 2026-11-09.)
- [[source-stripe-disputes-prevention]] — Dispute prevention: resolution (Radar rules, no rate impact), deflection (Verifi/Order Insights), Smart Disputes (AI evidence)
- [[source-stripe-disputes-prevention-how-it-works]] — Stripe's 2026-11-07 guide covers Visa/Verifi Rapid Dispute Resolution (RDR) and Order Insights (OI), and Mastercard/Ethoca Alerts and Consumer Clarity (CC). (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-smart-disputes]] — Smart Disputes uses an AI rules engine to collect, compile, and submit evidence for **eligible card disputes**. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-smart-disputes-setup]] — The 2026-11-07 setup guide describes Smart Disputes enrollment, evidence packet submission choices, data-quality guidance at charge and dispute time, and `smart_disputes.status` packet availability. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-smart-disputes-auto-respond]] — Smart Disputes auto-respond: direct/Connect/connected account config, preference (on/off/inherit) API field
- [[source-stripe-radar-how-it-works]] — Radar tiers and screened payment methods, with dated pricing and risk controls.
- [[source-stripe-radar-optimize-risk-factors]] — Radar risk signals and dated Stripe.js hosting guidance by integration.
- [[source-stripe-radar-sessions]] — Radar Sessions for integration signals, with dated SDK and PaymentIntent creation scopes.
- [[source-stripe-radar-risk-evaluation]] — Risk levels (highest/elevated/normal), 0-99 score, outcome fields, object support, feedback loop, 92%/82%/71% network coverage
- [[source-stripe-radar-custom-fraud-models]] — Custom fraud models, with structured payment metadata and volume review before training, and dated preview access.
- [[source-stripe-radar-customer-evaluation]] — Customer Evaluation API: multi_accounting + account_sharing upfunnel signals, same Customer ID constraint
- [[source-stripe-radar-free-trial-abuse]] — Free trial abuse: blocks high-risk trial starts, auto-detected, Sigma monitoring via rule_decisions table
- [[source-stripe-radar-payg-abuse]] — Radar abuse insights for pay-as-you-go billing, with the November preview Billing Evaluation workflow and historical Payment Evaluation evidence.
- [[source-stripe-radar-bot-abuse]] — Bot score (0-99, Checkout only): anti-scripting enforcement via Dashboard/Sigma/:bot_score: rules
- [[source-stripe-radar-multiprocessor]] — Radar risk evaluation across processors, with separate input conditions for external payments and Stripe-stage evaluations.
- [[source-stripe-radar-issuing]] — Radar for Issuing: IssuingAuthorizationEvaluation API, real-time fraud scoring before authorization decision
- [[source-stripe-radar-risk-settings]] — Radar scores, controls, plan tiers and connected-account direct-charge settings, with dated classic-rule qualifications.
- [[source-stripe-radar-supported-payment-methods]] — Radar payment-method coverage by plan, default controls and the dated Bacs predicate example.
- [[source-stripe-radar-reviews]] — Review queue: Smart Refunds (72% very high), actions, assignments, review.opened/closed webhooks
- [[source-stripe-radar-risk-insights]] — Radar review risk insights and related payments, with dated views and lookup boundaries.
- [[source-stripe-radar-reviews-auth-capture]] — Radar review and capture, including the November Workflows template and separate manual or API capture routes.
- [[source-stripe-radar-lists]] — Radar default and custom list types, dated product entitlement and list limits.
- [[source-stripe-radar-rules]] — Radar transaction and account rules, with dated plan controls, custom rule allocations and shadow mode.
- [[source-stripe-radar-rules-reference]] — Radar rule syntax, operators, precedence and dated account and Treasury rule scope.
- [[source-stripe-radar-rules-supported-attributes]] — Radar attribute families, new score recommendations, Pro and Treasury attributes, and dated predicate discrepancies.
- [[source-stripe-radar-testing]] — Radar sandbox fixtures and live-history rule backtesting, with November payment-method and evaluation coverage.
- [[source-stripe-radar-rules-disputes]] — Radar dispute prevention rules, signup and refund criteria, with the documented threshold discrepancy.
- [[source-stripe-radar-analytics]] — Radar analytics: fraud/dispute/block rate charts, benchmarks, rule match breakdown, 24hr delay
- [[source-stripe-radar-fraud-alerts]] — Fraud alerts: auto-detected attack patterns, email+bell, investigation page, Fraud Teams extra actions
- [[source-stripe-radar-fraud-insights]] — Fraud insights: Insights tab, default filters (risk>65+velocity), pivot chart, drill-down transaction list
- [[source-stripe-radar-for-platforms]] — Radar for Platforms: connected account risk scores (highest≥90%/elevated 50-89%), investigation, reject (7 codes), reserves
- [[source-stripe-radar-account-risk-signals]] — Account risk signals for fraudulent merchants, delinquency and fraudulent websites, with distinct webhook and handling guidance.
- [[source-stripe-disputes-prevention-overview]] — Dispute prevention nav page (links to fraud types, card testing, identify fraud, best practices)
- [[source-stripe-disputes-fraud-types]] — The May 10 and November 7, 2026 captures describe the same online-fraud patterns, actors, possible loss, and prevention ideas. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-card-testing]] — Stripe's card-testing prevention guide describes how stolen or enumerated card details can be tested through card setup or small payments, how to recognize possible attacks, and mitigations for integrations that save cards or make payments. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-identifying-fraud]] — Stripe's guide lists possible payment-fraud indicators and merchant review steps for physical shipping, digital goods, and donations. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-verification]] — The May and November 2026 captures give substantively the same guidance on CVC and address verification. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-prevention-best-practices]] — The May 10 and November 7, 2026 same-URL captures organize dispute and fraud prevention practices into tools for everyone, tools for users of Radar, and developer tools. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-advanced-fraud-detection]] — Stripe's November 7, 2026 guide describes device and activity signals collected through Stripe.js and the iOS and Android SDKs for fraud detection. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-customer-abuse]] — Customer abuse: refund/resale/trial abuse, Sigma refund query, Radar velocity rules for resellers
- [[source-stripe-payouts]] — Payout timing, schedules, currencies and destination requirements, with region and balance conditions.
- [[source-stripe-payouts-reconciliation]] — Payout reconciliation: API flow (BalanceTransactions), expand pattern, manual payout caveat
- [[source-stripe-payouts-trace-ids]] — Payout trace IDs: 3 statuses, 10-day window, unsupported countries, Connect support
- [[source-stripe-payouts-statement-descriptors]] — Payout statement descriptors: 2 levels, precedence (payout>account>STRIPE), bank display caveat
- [[source-stripe-payouts-multicurrency]] — Multi-currency settlement: 10 regions, no FX fees, 1 bank account per currency, minimum balance
- [[source-stripe-payouts-next-day]] — Dated next-day settlement coverage, with the November Dashboard country list, regional eligibility thresholds and historical pricing.
- [[source-stripe-payouts-instant]] — Instant Payout eligibility, balance and fees, with separate dated country, institution and rail lookups.
- [[source-stripe-payouts-start-of-day]] — Customized start of day, with separate direct and Connect scopes, settlement grouping and payout timing.
- [[source-stripe-payouts-minimum-balance]] — Minimum balances for eligible payouts, with country limitations and separate Connect setup.
- [[source-stripe-receipts]] — Stripe receipt delivery, PDF and expiry behavior, test-mode handling and Connect configuration.
- [[source-stripe-refunds]] — Stripe refund lifecycle, corrected bank-detail action, dispute overlap and payment-method scope.
- [[source-stripe-payments-existing-customers]] — Stripe's 2026-11-07 canonical capture identifies charging an existing payment method while the customer is on-session and lists five web variants. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-two-step-confirmation]] — The 2026-11-07 full capture describes a two-step web payment checkout: collect details in the Payment Element before creating a PaymentIntent, create a ConfirmationToken, optionally show a review page or run validation and tax calculation, then create the PaymentIntent on the server and confirm it from the client with the token. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-surcharge]] — The public-preview PaymentIntent surcharge guide describes how merchants, and connected accounts on platforms that set and collect payment fees, can offset some card acceptance costs. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-accept-payment-deferred]] — The 2026-05-11 retained guide describes rendering the Payment Element before creating an Intent, with separate web payment, setup, and subscription variants. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-finalize-payments-server]] — The 2026-11-07 canonical capture describes rendering the Payment Element before creating a PaymentIntent or SetupIntent and confirming the Intent on the server. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-moto]] — MOTO: SCA out-of-scope exemption, PCI compliance required, moto parameter on PI/SI
- [[source-stripe-payments-without-auth]] — Legacy US/CA-only: CardElement + createPaymentMethod, error_on_requires_action=true, synchronous
- [[source-stripe-save-card-without-auth]] — Legacy save card (US/CA): createPaymentMethod→Customer, error_on_requires_action, setup_future_usage=on_session
- [[source-stripe-migrate-basic-card-integration]] — Migrate legacy to auth-handling: remove error_on_requires_action, confirmation_method='manual', handleCardAction
- [[source-stripe-vault-and-forward]] — Dated Vault and Forward processor coverage, token and wallet data, encryption and linked object identifiers.
- [[source-stripe-forwarding-third-party]] — This Stripe guide describes collecting card details with Payment Element, creating a Stripe PaymentMethod on the client, then asking a merchant server to create a ForwardingRequest for a configured third-party processor. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-forwarding-token-vault]] — The 2026-05-11 and 2026-11-07 guides describe a support-gated path for forwarding card details stored in Stripe's vault from a PaymentMethod to an in-house token vault. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-payment-line-items]] — Payment line items: L2/L3 interchange savings, Klarna/PayPal auth rates, field requirements, MCC eligibility, arithmetic validation
- [[source-stripe-payment-line-items-flexible]] — Payment line items with flexible payments: multicapture aggregation rules, overcapture, incremental auth, partial auth mismatch handling, surcharge
- [[source-stripe-industry-metadata]] — Industry metadata is structured travel and entertainment transaction data passed through the Payment Intents API. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-multicapture]] — Multicapture. Compare dated feature availability, request and final-capture rules, and integration-specific behavior.
- [[source-stripe-overcapture]] — Overcapture. Compare dated availability, network and category limits, authentication constraints and integration-specific behavior.
- [[source-stripe-extended-authorization]] — The May 11, 2026 full guide describes an IC+ online card feature that can extend an uncaptured authorization beyond the usual seven-day online window, up to 30 days under qualifying network and merchant-category rules. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-incremental-authorization]] — Stripe incremental authorization increases the authorized amount on a **confirmed, uncaptured PaymentIntent** before capture. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-partial-authorization]] — Partial Authorization for eligible cards. See dated network, issuer, approval and capture conditions, including the overcapture limit after partial approval.
- [[source-stripe-flexible-features-migration]] — The **2026-05-11 full guide** describes migration of four non-card-present flexible payment scenarios from private beta to general release: incremental authorization, overcapture, extended authorization and multicapture. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-off-session-payments-api]] — Stripe Off-Session Payments API. See the dated consent, version and private-preview boundaries for smart retries and multi-processor routing.
- [[source-stripe-orchestration]] — Stripe Payment Orchestration. Compare dated preview access, rule-based processor routing, retry and payment-method exclusions.
- [[source-stripe-orchestration-route-payments]] — Orchestration: Route Payments to Multiple Processors. Dated documentation and November 2026 changes.
- [[source-stripe-orchestration-rules]] — Payment Orchestration rules. See dated account routing, independent retry selection, and separate sandbox and live rule-set scope.
- [[source-stripe-orchestration-retries]] — Cross-processor retry. See dated authentication and retry-processor compatibility rules, including the separate Stripe-main block-as-decline case.
- [[source-stripe-orchestration-feature-support]] — Payment Orchestration feature matrix. See dated processor, account-override, fallback and wallet limits.
- [[source-stripe-orchestration-wallet-payments]] — Apple Pay and Google Pay routing with Orchestration. See the dated saved-method, authentication and processor compatibility limits.
- [[source-stripe-crypto-onramp]] — The May 11 and November 7, 2026 captures describe [[stripe]]'s fiat-to-crypto onramp, where customers can purchase and exchange crypto through Stripe-hosted, embedded web, or embedded mobile components paths. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-crypto-onramp-stripe-hosted]] — The May 11 and November 7, 2026 captures describe the Stripe-hosted standalone crypto onramp at `crypto.link.com`: platforms redirect users there through either a frontend-generated URL or a backend-created onramp session with a redirect URL. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-crypto-onramp-embedded]] — Embedded onramp: credit/debit/ApplePay/ACH, instant delivery post-KYC, Link for returning users, webhook per status change
- [[source-stripe-crypto-onramp-embedded-quickstart]] — Stripe's [[stripe]] embedded fiat-to-crypto onramp quickstart describes a test-key integration that creates an `OnrampSession` on a server, returns its client secret, and mounts a client-side iframe. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-crypto-onramp-embedded-setup]] — The May 11 and November 7, 2026 captures are an extended embedded onramp setup guide for [[stripe]]'s fiat-to-crypto widget, distinct from the simpler quickstart and from the private-preview headless Embedded Components flow in [[stripe-crypto-onramp]]. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-crypto-onramp-embedded-components]] — The May 2026 headless quickstart remains historical guidance; the November 2026 capture is an Embedded Components hub with a separate quickstart URL and platform/KYC routes. The hub does not renew the older API, preview or eligibility claims. (S02 reviewed update, 2026-11-09.)
- [[source-stripe-crypto-onramp-embedded-components-integration]] — The May 2026 capture is the full Embedded Components (headless) onramp integration guide for Web, React Native, Android, and iOS. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-crypto-onramp-kyc-integration]] — Stripe's Embedded Components onramp KYC guide describes L0/L1/L2 identity tiers, asynchronous verification, CryptoCustomer status checks, and how to respond to token or session errors. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-agentic-commerce-for-sellers]] — Agentic Commerce Suite: catalog feed (v2 API), order fulfillment, order approval + customization hooks, manual capture
- [[source-stripe-agentic-commerce-custom-integration]] — ACS custom integration (third-party processors): reverse API hooks, SPT resolve + credential types, payment recording
- [[source-stripe-mcp-monetize]] — MCP app monetization: Redirect (public) vs Instant Checkout (OpenAI private beta), feature comparison
- [[source-stripe-mcp-accept-payment]] — MCP accept payment: Redirect (Checkout Session) + Instant Checkout (window.openai.requestCheckout + SPT) integration
- [[source-stripe-agentic-commerce-for-agents]] — ACS for agents: OCA lifecycle, SFTP product feeds, RequestedSession checkout, payment methods, next actions, mobile SDK
- [[source-stripe-machine-payments]] — Machine Payments (Frontier): agent-to-API pay-per-use, MPP + x402 protocols, Base/Solana/Tempo, min 0.01 USDC, NY+TX excluded
- [[source-stripe-machine-payments-mpp]] — MPP implementation: mppx library, HTTP 402 middleware, crypto + SPT flows, link-cli testing
- [[source-stripe-machine-payments-mpp-quickstart]] — MPP quickstarts. Compare the dated May Hono example with the November profile-backed guide for card SPTs and Tempo stablecoins.
- [[source-stripe-machine-payments-x402-quickstart]] — x402 Base USDC quickstarts. Compare May deposit-mode payment with November precreated recipients and recording verified on-chain settlement.
- [[source-stripe-machine-payments-x402]] — x402 integration guide: USDC contract addresses for Tempo/Base/Solana, CDP mainnet facilitator
- [[source-stripe-shared-payment-tokens]] — The full 2026-05-12 Stripe guide describes Shared Payment Tokens (SPTs) from both roles: an agent issues a scoped grant of a customer's payment method to a seller, and the seller receives a granted token for payment processing. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-agentic-commerce-product-feed]] — Catalog feed specifications from May and November 2026. See the dated sale-window and fee differences, product replacement rules, and promotion fields.
- [[source-stripe-agentic-commerce-sftp-catalog]] — Agent-side SFTP catalog ingestion from May and November 2026. See the manifest formats, full and delta behavior, and deletion rules.
- [[source-stripe-ucp]] — Universal Commerce Protocol: open standard, 4 capabilities, Stripe as UCP Tech Council member
- [[source-stripe-acp]] — Agentic Commerce Protocol: co-built by Stripe/OpenAI/Meta, 5 capabilities (checkout/cart/payment/auth/orders)
- [[source-stripe-billing-apis]] — Stripe's Billing API overview relates the 11 subscription, billing, payment, customer, and entitlement objects. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-overview]] — Stripe subscription lifecycle guide covering creation, initial and recurring invoices, eight statuses, payment recovery, status resolution, cancellation and access provisioning. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-checkout-subscriptions-quickstart]] — Stripe Billing's hosted [[stripe-checkout]] subscription quickstart demonstrates a product with a recurring Price, a Checkout Session in `subscription` mode, a customer portal, and webhook and entitlement guidance. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-design-integration]] — Stripe's subscriptions design guide helps choose a pricing model, checkout interface, and payment timing, then routes six example combinations to deeper implementation guides. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-build-subscriptions]] — Full subscriptions integration guide: 3 UI paths, billing_mode:flexible, provision access, test payment methods
- [[source-stripe-recurring-pricing-models]] — Flat-rate, per-seat, tiered and usage-based pricing, with separately scoped tier calculations.
- [[source-stripe-flat-rate-pricing]] — Flat-rate subscription setup and price selection, with dated product catalog editability guidance.
- [[source-stripe-per-seat-pricing]] — Per-seat subscription quantity and dated Dashboard start and schedule guidance.
- [[source-stripe-usage-based-pricing]] — Usage-based pricing: fixed fee+overage (licensed+metered prices), pay-as-you-go, credit burndown via billing.creditGrants
- [[source-stripe-tiered-pricing]] — Volume and graduated tiers, with dated licensed and metered pricing examples.
- [[source-stripe-pricing-table]] — The May 12 and November 7, 2026 captures describe a Dashboard-created embeddable subscription pricing table. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-subscriptions-setup-intents]] — SetupIntents for zero-payment subs: auto-created, auth vs authorization failures, doesn't auto-cancel
- [[source-stripe-subscriptions-migration]] — Subscription migration: Zuora/Recurly/Chargebee → toolkit or APIs, PAN import, decision matrix
- [[source-stripe-subscriptions-migration-toolkit]] — Stripe's Dashboard Billing migration toolkit imports subscription data from a third-party, home-grown, or another Stripe account through CSV and creates scheduled Stripe subscriptions. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-migration-api]] — API-based guide for migrating subscriptions from another processor, an in-house system, or an existing Stripe account into Stripe Billing. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-webhooks]] — Stripe's May 12 and November 7, 2026 captures explain subscription event handling, payment and status monitoring, access decisions, invoice finalization, and optional Amazon EventBridge or Azure Event Grid delivery. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-subscriptions-billing-cycle]] — Stripe's billing-cycle guide explains how recurring price intervals and billing-cycle anchors align future renewal dates. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-trial-offers]] — Trial Offers API (preview): 4 use cases, flexible billing required, status behavior, opt-in cancellation, billing anchor
- [[source-stripe-subscriptions-trial-compliance]] — Trial compliance: 7-day reminder emails, statement descriptor 22-char limit + * TRIAL OVER, manual path
- [[source-stripe-subscriptions-free-trials]] — Both the May 12 and November 7, 2026 captures call `trial_end` free-trial periods a **legacy** integration path and recommend Trial Offers for new integrations. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-billing-mode]] — Stripe's subscription billing mode guide documents the `classic` and `flexible` modes, their version-dependent defaults, creation and migration routes, and proration discount display. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-billing-mode-compare]] — Stripe compares classic and flexible subscription billing to help an integration assess a migration. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-mixed-interval]] — The 2026-05-13 combined Stripe guide describes mixed interval subscriptions: one subscription with items that have different prices and billing periods. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-coupons]] — Stripe's subscription-discount guide distinguishes coupons, which define a discount and can be applied by a backend, from customer-facing promotion codes that reference a coupon and inherit its product restrictions. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-bizum-accept-payment]] — Stripe's Bizum acceptance guide. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-metronome-guides-customers-billing-optimize-customer-experience-india-e-mandates]] — Metronome-documented Indian-card flow in which Stripe creates and manages the SetupIntent mandate, reports action-required handling, and owns mandate lifecycle
- [[source-stripe-ach-sec-codes]] — Standard Entry Class (SEC) codes describe how a customer or business authorized an ACH transaction. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-acss-accept-payment]] — The 2026-05-02 guide covers Canadian pre-authorized debit (PAD/ACSS Debit) through Checkout and a Direct API PaymentIntent flow, including mandate options, bank verification, delayed payment status, testing, and target debit dates. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-acss-custom-pad-agreement]] — Guide for businesses considering a custom Canadian PAD mandate agreement for ACSS. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-acss-debit]] — Stripe's Canadian pre-authorized debit (PAD/ACSS) guide covers CA/US business accounts taking bank debits from customers with Canadian accounts, in CAD or USD. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-acss-set-up-payment]] — The retained 2026-05-02 guide explains saving Canadian pre-authorized debit (PAD/ACSS Debit) bank details for later payments through Checkout setup mode or the Direct API SetupIntent flow. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.

- [[source-stripe-au-becs-debit]] — Australia BECS Direct Debit is a reusable, delayed-notification, domestic AUD debit for an Australian business and a customer with an Australian bank account. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-au-becs-accept-payment]] — This Stripe integration guide covers accepting AU BECS Direct Debit payments through Checkout, web Elements with either the Checkout Sessions API or Payment Intents API, iOS, Android, and React Native. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-au-becs-set-up-payment]] — This Stripe guide covers using the Setup Intents API to save AU BECS Direct Debit details and a mandate for future payments. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-sepa-accept-payment]] — SEPA payment acceptance, with dated implementation evidence and November variant routes.
- [[source-stripe-sepa-debit]] — SEPA Direct Debit eligibility, mandates, settlement, refunds, disputes, failures and Connect scope.
- [[source-stripe-sepa-set-up-payment]] — SEPA future-payment setup through Checkout, web Elements and React Native, with dated later-debit test fixtures.
- [[source-stripe-nz-becs-debit]] — New Zealand BECS Direct Debit. Compare dated mandate and notice requirements, delayed payment and settlement, and documented off-session scope.
- [[source-stripe-nz-becs-accept-payment]] — NZ BECS acceptance. See the dated PaymentIntent, mandate and scheduled-debit guidance and November implementation routes.
- [[source-stripe-nz-becs-set-up-payment]] — NZ BECS future-payment setup. See the dated SetupIntent and advance-notice guidance and the separate November product-matrix qualification.
- [[source-stripe-nz-becs-migrate-from-processor]] — NZ BECS migration from another processor. See the dated consent, notification, debit setup and stored payment-method guidance.
- [[source-stripe-bacs-direct-debit]] — Stripe Bacs Direct Debit is a reusable, delayed GBP debit from a customer's UK bank account, authorized by a Direct Debit Instruction (DDI) mandate. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-bacs-accept-payment]] — The May 2, 2026 full guide describes UK-bank-account Bacs Direct Debit payments in GBP through Checkout and web Elements with a PaymentIntent. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-bancontact]] — Stripe's Bancontact overview describes a single-use, customer-authenticated bank redirect for customers in Belgium paying in EUR with a Bancontact card or app linked to a Belgian bank account. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-bancontact-accept-payment]] — Bancontact is a single-use, customer-authenticated payment method in the detailed 2026-05-03 guide. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-bank-redirects]] — Stripe's bank-redirect overview compares product and API support by method. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-blik]] — The November 7, 2026 BLIK overview describes a Polish-customer, PLN bank-debit method in which a customer enters a six-digit bank-app code and approves a bank push notification. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-blik-accept-payment]] — The November 7, 2026 capture of this Stripe URL is a **variant index** for Checkout, Direct API, iOS and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-blik-save-during-payment]] — The detailed 2026-05-03 guide shows how to save a BLIK PaymentMethod while processing a payment, so a later recurring off-session charge need not collect another BLIK code. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-blik-set-up-payment]] — The May 3, 2026 detailed guide describes saving a customer's BLIK PaymentMethod for recurring use through mandate authorization **without an initial payment**. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-eps]] — May/November 2026 EPS method overviews: Austrian EUR payments, eligibility, payment/refund timing, invoice-collection restrictions and captured support conflicts. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-eps-accept-payment]] — Stripe acceptance guide for EPS, an Austrian bank-redirect method. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-fpx]] — The November 7, 2026 FPX overview describes a single-use Malaysian bank redirect for MY customers and MYR domestic payments. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-fpx-accept-payment]] — The May 3, 2026 detailed guide describes FPX Checkout and a legacy Elements `fpxBank` integration, with a short Mobile Payment Element pointer. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-ideal]] — The May 3 and November 7, 2026 full captures describe iDEAL | Wero (formerly iDEAL) as a Netherlands-based, customer-initiated online bank payment method. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-ideal-accept-payment]] — Stripe's archived iDEAL | Wero acceptance guide covers Checkout, iOS, Android, React Native, and web Elements. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-ideal-save-during-payment]] — The 2026-05-03 guide describes saving a customer's IBAN from an initial iDEAL | Wero payment as a generated SEPA Direct Debit PaymentMethod for later payments. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-ideal-set-up-payment]] — The detailed 2026-05-03 guide uses an iDEAL | Wero SetupIntent to collect a mandate and bank details for later SEPA Direct Debit. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.

### November 2026 Stripe documentation

#### Account Sessions

- [[source-stripe-api-account-sessions]] — Account Sessions for Connect embedded components
- [[source-stripe-api-account-sessions-object]] — The Connect Account Session object

#### App Installs

- [[source-stripe-api-apps-installs]] — App Installs API overview
- [[source-stripe-api-apps-installs-create]] — Create a Stripe App install
- [[source-stripe-api-apps-installs-list]] — List Stripe App installs
- [[source-stripe-api-apps-installs-object]] — The App Install object
- [[source-stripe-api-apps-installs-retrieve]] — Retrieve a Stripe App install
- [[source-stripe-api-apps-installs-update]] — Reauthorize a Stripe App install

#### Balance

- [[source-stripe-api-balance]] — Balances API overview
- [[source-stripe-api-balance-balance-object]] — The Balance object

#### Additional Stripe documentation

- [[source-stripe-acceptable-verification-documents]] — Acceptable Verification Documents by Country
- [[source-stripe-account-approvals]] — Two-Party Approvals
- [[source-stripe-accounting-integrations]] — Accounting Integrations and QuickBooks Exports
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — Represent Customers with Accounts v2
- [[source-stripe-ach-deprecated]] — Deprecated ACH Direct Debit with Charges
- [[source-stripe-activity-logs]] — Activity Logs API
- [[source-stripe-agentic-commerce-agents-link-agent-wallet]] — Link Agent Wallet
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-machine-payments]] — Pay Machine-Payment Businesses with Link Agent Wallet
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-oauth]] — Link Agent Wallet OAuth for Hosted Agents
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-use-link-wallet-pay-online]] — Enable Agents to Spend with Link Agent Wallet
- [[source-stripe-agentic-commerce-agents-webmcp]] — WebMCP for Browser Payments
- [[source-stripe-agentic-commerce-monetize-mcp]] — Monetize an MCP Server with MPP
- [[source-stripe-agentic-commerce-protocols-ucp-stripe-payments-handler]] — Payments Handler for UCP
- [[source-stripe-agentic-commerce-sellers-use-cases-booking]] — Service Bookings and Payments from Agents
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-catalog]] — Share Your Retail Catalog with Agents
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout]] — Use Stripe to manage agentic retail checkout
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks]] — Customize agentic retail checkout with hooks
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-orders]] — Handle retail orders from agents
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-how-it-works]] — How Agentic Commerce Suite works for retail
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-ucp]] — Accept Stripe payments in your own UCP checkout
- [[source-stripe-agents-plugin]] — Agent plugins for Stripe
- [[source-stripe-api-includable-response-values]] — Include-dependent response values in API v2
- [[source-stripe-api-v2-overview]] — API v2 overview
- [[source-stripe-api-versions]] — How API versioning works
- [[source-stripe-api-account-reject]] — Reject a connected account
- [[source-stripe-api-account-unreject]] — Unreject a connected account
- [[source-stripe-api-account-links-create]] — Create a Connect Account Link
- [[source-stripe-api-accounts]] — Connect Accounts v1 API overview
- [[source-stripe-api-accounts-create]] — Create a Connect Account with Accounts v1
- [[source-stripe-api-accounts-delete]] — Delete a Connect Account with Accounts v1
- [[source-stripe-api-accounts-object]] — The Connect Accounts v1 Account object
- [[source-stripe-api-accounts-update]] — Update a Connect Account with Accounts v1
- [[source-stripe-api-application-fees]] — Connect Application Fees API overview
- [[source-stripe-api-apps-secret-store-secret-resource]] — The Stripe Apps Secret Store object
- [[source-stripe-api-authentication]] — API authentication
- [[source-stripe-api-balance-transactions-object]] — The Balance Transaction object
- [[source-stripe-api-billing-alert-notifications-object]] — The Billing Alert Notification object

### Stripe API reference

#### Billing Meters and event adjustments

- [[source-stripe-api-billing-meter]] — Billing Meters
- [[source-stripe-api-billing-meter-event-summary-list]] — List Billing Meter Event Summaries
- [[source-stripe-api-billing-meter-event-summary-object]] — Billing Meter Event Summary Object
- [[source-stripe-api-billing-meter-deactivate]] — Deactivate a Billing Meter
- [[source-stripe-api-billing-meter-reactivate]] — Reactivate a Billing Meter

#### Connect capabilities

- [[source-stripe-api-capabilities]] — Account Capabilities Overview
- [[source-stripe-api-capabilities-object]] — Account Capability Object
- [[source-stripe-api-capabilities-update]] — Update an Account Capability

#### Stripe Capital

- [[source-stripe-api-capital-connect-financing-object]] — Capital Financing Offer Object
- [[source-stripe-api-capital-financing-offers-mark-delivered]] — Mark a Financing Offer Delivered
- [[source-stripe-api-capital-financing-summary-object]] — Capital Financing Summary Object

#### Legacy Cards and Charges

- [[source-stripe-api-cards-object]] — Card Object
- [[source-stripe-api-charges-list]] — List Charges
- [[source-stripe-api-charges-object]] — Charge Object

#### Checkout Sessions

- [[source-stripe-api-checkout-sessions-create]] — Create a Checkout Session
- [[source-stripe-api-checkout-sessions-expire]] — Expire a Checkout Session
- [[source-stripe-api-checkout-sessions-object]] — Checkout Session Object
- [[source-stripe-api-checkout-sessions-update]] — Update a Checkout Session

#### Climate Orders and products

- [[source-stripe-api-climate-order]] — Climate Orders Overview
- [[source-stripe-api-climate-order-cancel]] — Cancel a Climate Order
- [[source-stripe-api-climate-order-create]] — Create a Climate Order
- [[source-stripe-api-climate-order-object]] — Climate Order Object
- [[source-stripe-api-climate-order-update]] — Update a Climate Order
- [[source-stripe-api-climate-product-object]] — Climate Product Object

#### Confirmation Tokens

- [[source-stripe-api-confirmation-tokens-test-create]] — Create a Test ConfirmationToken

### Stripe API reference

#### Coupons and Discounts

- [[source-stripe-api-discounts-object]] — Stripe — Discount object

#### Credit Notes

- [[source-stripe-api-credit-notes-create]] — Stripe — Create a Credit Note
- [[source-stripe-api-credit-notes-line-item]] — Stripe — Credit Note Line Item object
- [[source-stripe-api-credit-notes-lines]] — Stripe — Retrieve Credit Note Line Items
- [[source-stripe-api-credit-notes-object]] — Stripe — Credit Note object
- [[source-stripe-api-credit-notes-preview]] — Stripe — Preview a Credit Note
- [[source-stripe-api-credit-notes-preview-lines]] — Stripe — Retrieve Credit Note Preview Line Items

#### Onramp and headless Crypto

- [[source-stripe-api-crypto-onramp-quotes-object]] — Stripe — Crypto Onramp Quote object
- [[source-stripe-api-crypto-onramp-quotes-retrieve]] — Stripe — Retrieve Crypto Onramp Quotes
- [[source-stripe-api-crypto-onramp-sessions-create]] — Stripe — Create a Crypto Onramp Session
- [[source-stripe-api-crypto-onramp-transaction-limits-object]] — Stripe — Crypto Onramp Transaction Limit object
- [[source-stripe-api-crypto-onramp-transaction-limits-retrieve]] — Stripe — Retrieve Onramp Transaction Limits

#### Legacy Customer Bank Accounts

- [[source-stripe-api-customer-bank-accounts-object]] — Stripe — Customer Bank Account object

#### Customer Portal

- [[source-stripe-api-customer-portal-configurations-create]] — Stripe — Create a Customer Portal Configuration
- [[source-stripe-api-customer-portal-configurations-object]] — Stripe — Customer Portal Configuration object
- [[source-stripe-api-customer-portal-configurations-update]] — Stripe — Update a Customer Portal Configuration
- [[source-stripe-api-customer-portal-sessions]] — Stripe — Customer Portal Sessions API
- [[source-stripe-api-customer-portal-sessions-create]] — Stripe — Create a Customer Portal Session

#### Customer Sessions

- [[source-stripe-api-customer-sessions-create]] — Stripe — Create a Customer Session
- [[source-stripe-api-customer-sessions-object]] — Stripe — Customer Session object

#### Customers v1

- [[source-stripe-api-customers-create]] — Stripe — Create a Customer
- [[source-stripe-api-customers-delete]] — Stripe — Delete a Customer
- [[source-stripe-api-customers-list]] — Stripe — List Customers
- [[source-stripe-api-customers-object]] — Stripe — Customer object
- [[source-stripe-api-customers-retrieve]] — Stripe — Retrieve a Customer
- [[source-stripe-api-customers-search]] — Stripe — Search Customers
- [[source-stripe-api-customers-update]] — Stripe — Update a Customer

#### Disputes

- [[source-stripe-api-disputes-close]] — Stripe — Close a Dispute

### Stripe documentation S10

#### api/ephemeral_keys

- [[source-stripe-api-ephemeral-keys-create]] — Stripe — Create an ephemeral key
- [[source-stripe-api-ephemeral-keys-delete]] — Stripe — Immediately invalidate an ephemeral key

#### api/errors

- [[source-stripe-api-errors]] — Stripe — REST API Errors

#### api/events

- [[source-stripe-api-events]] — Stripe — Snapshot Events API overview
- [[source-stripe-api-events-list]] — Stripe — List v1 snapshot events
- [[source-stripe-api-events-object]] — Stripe — v1 Event object
- [[source-stripe-api-events-retrieve]] — Stripe — Retrieve a v1 snapshot event
- [[source-stripe-api-events-types]] — Stripe — Public v1 snapshot event types

#### api/expanding_objects

- [[source-stripe-api-expanding-objects]] — Stripe — Expand API v1 responses

#### api/external_account_bank_accounts

- [[source-stripe-api-external-account-bank-accounts-create]] — Stripe — Create a connected account external bank account
- [[source-stripe-api-external-account-bank-accounts-delete]] — Stripe — Delete a connected account external bank account
- [[source-stripe-api-external-account-bank-accounts-update]] — Stripe — Update a connected account external bank account

#### api/external_account_cards

- [[source-stripe-api-external-account-cards-create]] — Stripe — Create a connected account external card

#### api/fee_refunds

- [[source-stripe-api-fee-refunds-create]] — Stripe — Create an application fee refund

#### api/file_links

- [[source-stripe-api-file-links]] — Stripe — File Links API overview
- [[source-stripe-api-file-links-create]] — Stripe — Create a file link
- [[source-stripe-api-file-links-object]] — Stripe — File Link object
- [[source-stripe-api-file-links-update]] — Stripe — Update or expire a file link

#### api/files

- [[source-stripe-api-files-create]] — Stripe — Create a File
- [[source-stripe-api-files-object]] — Stripe — File object

#### api/financial_connections

- [[source-stripe-api-financial-connections-accounts]] — Stripe — Financial Connections Accounts API overview
- [[source-stripe-api-financial-connections-accounts-disconnect]] — Stripe — Disconnect a Financial Connections Account
- [[source-stripe-api-financial-connections-accounts-list]] — Stripe — List Financial Connections Accounts
- [[source-stripe-api-financial-connections-accounts-object]] — Stripe — Financial Connections Account object
- [[source-stripe-api-financial-connections-accounts-refresh]] — Stripe — Refresh Financial Connections Account data
- [[source-stripe-api-financial-connections-accounts-subscribe]] — Stripe — Subscribe to Financial Connections Account refreshes
- [[source-stripe-api-financial-connections-ownership-list]] — Stripe — List Financial Connections Account owners
- [[source-stripe-api-financial-connections-sessions-create]] — Stripe — Create a Financial Connections Session
- [[source-stripe-api-financial-connections-sessions-object]] — Stripe — Financial Connections Session object
- [[source-stripe-api-financial-connections-transactions-object]] — Stripe — Financial Connections Transaction object

#### api/idempotent_requests

- [[source-stripe-api-idempotent-requests]] — Stripe — API v1 idempotent requests

#### api/identity

- [[source-stripe-api-identity-verification-reports]] — Stripe — Identity Verification Reports API overview
- [[source-stripe-api-identity-verification-reports-list]] — Stripe — List Identity VerificationReports
- [[source-stripe-api-identity-verification-reports-object]] — Stripe — Identity VerificationReport object
- [[source-stripe-api-identity-verification-sessions-cancel]] — Stripe — Cancel an Identity VerificationSession
- [[source-stripe-api-identity-verification-sessions-create]] — Stripe — Create an Identity VerificationSession
- [[source-stripe-api-identity-verification-sessions-list]] — Stripe — List Identity VerificationSessions
- [[source-stripe-api-identity-verification-sessions-object]] — Stripe — Identity VerificationSession object
- [[source-stripe-api-identity-verification-sessions-redact]] — Stripe — Redact an Identity VerificationSession
- [[source-stripe-api-identity-verification-sessions-retrieve]] — Stripe — Retrieve an Identity VerificationSession
- [[source-stripe-api-identity-verification-sessions-update]] — Stripe — Update an Identity VerificationSession

#### api/invoice-line-item

- [[source-stripe-api-invoice-line-item-invoices-remove-lines-bulk]] — Stripe — Bulk remove invoice line items
- [[source-stripe-api-invoice-line-item-object]] — Stripe — Invoice Line Item object

#### api/invoice-payment

- [[source-stripe-api-invoice-payment]] — Stripe — Invoice Payments API overview
- [[source-stripe-api-invoice-payment-list]] — Stripe — List InvoicePayments
- [[source-stripe-api-invoice-payment-object]] — Stripe — InvoicePayment object

#### api/invoice-rendering-template

- [[source-stripe-api-invoice-rendering-template-archive]] — Stripe — Archive an invoice rendering template
- [[source-stripe-api-invoice-rendering-template-object]] — Stripe — Invoice Rendering Template object
- [[source-stripe-api-invoice-rendering-template-retrieve]] — Stripe — Retrieve an invoice rendering template
- [[source-stripe-api-invoice-rendering-template-unarchive]] — Stripe — Unarchive an invoice rendering template

### Stripe documentation S11

#### api/invoiceitems

- [[source-stripe-api-invoiceitems-list]] — Stripe — List Invoice Items
- [[source-stripe-api-invoiceitems-object]] — Stripe — Invoice Item object

#### api/invoices

- [[source-stripe-api-invoices]] — Stripe — Invoices API
- [[source-stripe-api-invoices-attach-payment]] — Stripe — Attach a payment to an Invoice
- [[source-stripe-api-invoices-create]] — Stripe — Create an Invoice
- [[source-stripe-api-invoices-create-preview]] — Stripe — Create a preview invoice
- [[source-stripe-api-invoices-finalize]] — Stripe — Finalize an Invoice
- [[source-stripe-api-invoices-object]] — Stripe — Invoice object
- [[source-stripe-api-invoices-pay]] — Stripe — Pay an Invoice
- [[source-stripe-api-invoices-retrieve]] — Stripe — Retrieve an Invoice
- [[source-stripe-api-invoices-send]] — Stripe — Send an Invoice for manual payment

#### api/issuing

- [[source-stripe-api-issuing-authorizations-approve]] — Stripe Issuing — Approve an authorization (deprecated)
- [[source-stripe-api-issuing-authorizations-decline]] — Stripe Issuing — Decline an authorization (deprecated)
- [[source-stripe-api-issuing-authorizations-list]] — Stripe Issuing — List authorizations
- [[source-stripe-api-issuing-authorizations-object]] — Stripe Issuing — Authorization object
- [[source-stripe-api-issuing-authorizations-test-mode-capture]] — Stripe Issuing — Capture a test-mode authorization
- [[source-stripe-api-issuing-authorizations-test-mode-create]] — Stripe Issuing — Create a test-mode authorization
- [[source-stripe-api-issuing-cardholders-create]] — Stripe Issuing — Create a cardholder
- [[source-stripe-api-issuing-cardholders-object]] — Stripe Issuing — Cardholder object
- [[source-stripe-api-issuing-cardholders-update]] — Stripe Issuing — Update a cardholder
- [[source-stripe-api-issuing-cards]] — Stripe Issuing — Cards API
- [[source-stripe-api-issuing-cards-create]] — Stripe Issuing — Create a card
- [[source-stripe-api-issuing-cards-object]] — Stripe Issuing — Card object
- [[source-stripe-api-issuing-cards-retrieve]] — Stripe Issuing — Retrieve a card
- [[source-stripe-api-issuing-cards-test-mode-return]] — Stripe Issuing — Return a test-mode card
- [[source-stripe-api-issuing-cards-update]] — Stripe Issuing — Update a card
- [[source-stripe-api-issuing-dispute-submit]] — Stripe Issuing — Submit a dispute
- [[source-stripe-api-issuing-disputes]] — Stripe Issuing — Disputes API
- [[source-stripe-api-issuing-disputes-create]] — Stripe Issuing — Create a dispute
- [[source-stripe-api-issuing-disputes-object]] — Stripe Issuing — Dispute object
- [[source-stripe-api-issuing-disputes-update]] — Stripe Issuing — Update a dispute
- [[source-stripe-api-issuing-funding-instructions]] — Stripe Issuing — Funding Instructions API
- [[source-stripe-api-issuing-funding-instructions-create]] — Stripe Issuing — Create funding instructions
- [[source-stripe-api-issuing-funding-instructions-fund]] — Stripe Issuing — Simulate a balance top-up
- [[source-stripe-api-issuing-personalization-designs]] — Stripe Issuing — Personalization Designs API
- [[source-stripe-api-issuing-personalization-designs-create]] — Stripe Issuing — Create a personalization design
- [[source-stripe-api-issuing-personalization-designs-object]] — Stripe Issuing — Personalization Design object
- [[source-stripe-api-issuing-personalization-designs-update]] — Stripe Issuing — Update a personalization design
- [[source-stripe-api-issuing-physical-bundles-object]] — Stripe Issuing — Physical Bundle object
- [[source-stripe-api-issuing-tokens]] — Stripe Issuing — Tokens API
- [[source-stripe-api-issuing-tokens-object]] — Stripe Issuing — Token object
- [[source-stripe-api-issuing-tokens-update]] — Stripe Issuing — Update a token status
- [[source-stripe-api-issuing-transactions]] — Stripe Issuing — Transactions API
- [[source-stripe-api-issuing-transactions-object]] — Stripe Issuing — Transaction object
- [[source-stripe-api-issuing-transactions-test-mode-create-force-capture]] — Stripe Issuing — Create a test-mode force capture
- [[source-stripe-api-issuing-transactions-test-mode-create-unlinked-refund]] — Stripe Issuing — Create a test-mode unlinked refund
- [[source-stripe-api-issuing-transactions-test-mode-refund]] — Stripe Issuing — Refund a test-mode transaction

#### api/mandates

- [[source-stripe-api-mandates-object]] — Stripe — Mandate object

#### api/metadata

- [[source-stripe-api-metadata]] — Stripe — API metadata

#### api/pagination

- [[source-stripe-api-pagination]] — Stripe — API v1 List pagination
- [[source-stripe-api-pagination-auto]] — Stripe — SDK auto-pagination
- [[source-stripe-api-pagination-search]] — Stripe — API v1 Search pagination

#### api/payment-attempt-record

- [[source-stripe-api-payment-attempt-record-object]] — Stripe — Payment Attempt Record object

### Stripe documentation S12

#### api/payment-link

- [[source-stripe-api-payment-link-create]] — Stripe — Create a Payment Link
- [[source-stripe-api-payment-link-object]] — Stripe — Payment Link object

#### api/payment-record

- [[source-stripe-api-payment-record-object]] — Stripe — Payment Record object

#### api/payment_intents

- [[source-stripe-api-payment-intents-cancel]] — Stripe — Cancel a PaymentIntent
- [[source-stripe-api-payment-intents-capture]] — Stripe — Capture a PaymentIntent
- [[source-stripe-api-payment-intents-confirm]] — Stripe — Confirm a PaymentIntent
- [[source-stripe-api-payment-intents-list]] — Stripe — List PaymentIntents
- [[source-stripe-api-payment-intents-object]] — Stripe — PaymentIntent object
- [[source-stripe-api-payment-intents-verify-microdeposits]] — Stripe — Verify microdeposits on a PaymentIntent

#### api/payment_method_configurations

- [[source-stripe-api-payment-method-configurations-object]] — Stripe — Payment Method Configuration object

#### api/payment_methods

- [[source-stripe-api-payment-methods-customer-list]] — Stripe — List a Customer's PaymentMethods
- [[source-stripe-api-payment-methods-list]] — Stripe — List PaymentMethods
- [[source-stripe-api-payment-methods-object]] — Stripe — PaymentMethod object

#### api/payouts

- [[source-stripe-api-payouts-create]] — Stripe — Create a payout
- [[source-stripe-api-payouts-object]] — Stripe — Payout object

#### api/persons

- [[source-stripe-api-persons]] — Stripe — Persons API
- [[source-stripe-api-persons-create]] — Stripe — Create a Person
- [[source-stripe-api-persons-delete]] — Stripe — Delete a Person relationship
- [[source-stripe-api-persons-list]] — Stripe — List Persons
- [[source-stripe-api-persons-object]] — Stripe — The Person object
- [[source-stripe-api-persons-retrieve]] — Stripe — Retrieve a person
- [[source-stripe-api-persons-update]] — Stripe — Update a person

#### api/plans

- [[source-stripe-api-plans-create]] — Stripe — Create a plan
- [[source-stripe-api-plans-list]] — Stripe — List all plans
- [[source-stripe-api-plans-update]] — Stripe — Update a plan

#### api/prices

- [[source-stripe-api-prices-list]] — Stripe — List all prices
- [[source-stripe-api-prices-object]] — Stripe — The Price object

#### api/privacy

- [[source-stripe-api-privacy-redaction-job]] — Stripe — Redaction Jobs API
- [[source-stripe-api-privacy-redaction-job-validation-error-object]] — Stripe — The Redaction Job Validation Error object
- [[source-stripe-api-privacy-redaction-job-cancel]] — Stripe — Cancel a redaction job
- [[source-stripe-api-privacy-redaction-job-create]] — Stripe — Create a redaction job
- [[source-stripe-api-privacy-redaction-job-object]] — Stripe — The Redaction Job object
- [[source-stripe-api-privacy-redaction-job-run]] — Stripe — Run a redaction job
- [[source-stripe-api-privacy-redaction-job-update]] — Stripe — Update a redaction job
- [[source-stripe-api-privacy-redaction-job-validate]] — Stripe — Validate a redaction job

### Stripe documentation S13

#### api/products

- [[source-stripe-api-products-object]] — Stripe — The Product object

#### api/quotes

- [[source-stripe-api-quotes]] — Stripe — Billing Quotes API
- [[source-stripe-api-quotes-accept]] — Stripe — Accept a Billing Quote
- [[source-stripe-api-quotes-create]] — Stripe — Create a Billing Quote
- [[source-stripe-api-quotes-finalize]] — Stripe — Finalize a Billing Quote
- [[source-stripe-api-quotes-line-items-list]] — Stripe — List Billing Quote line items
- [[source-stripe-api-quotes-line-items-upfront-list]] — Stripe — List Billing Quote upfront line items
- [[source-stripe-api-quotes-list]] — Stripe — List Billing Quotes
- [[source-stripe-api-quotes-object]] — Stripe — The Billing Quote object
- [[source-stripe-api-quotes-pdf]] — Stripe — Download a Billing Quote PDF
- [[source-stripe-api-quotes-update]] — Stripe — Update a Billing Quote

#### api/radar

- [[source-stripe-api-radar-early-fraud-warnings-list]] — Stripe — List Radar Early Fraud Warnings

#### api/refunds

- [[source-stripe-api-refunds-object]] — Stripe — The Refund object

#### api/reporting

- [[source-stripe-api-reporting-report-run]] — Stripe — Report Runs API
- [[source-stripe-api-reporting-report-run-create]] — Stripe — Create a Report Run
- [[source-stripe-api-reporting-report-run-object]] — Stripe — The Report Run object
- [[source-stripe-api-reporting-report-type]] — Stripe — Report Types API
- [[source-stripe-api-reporting-report-type-object]] — Stripe — The Report Type object

#### api/reserve

- [[source-stripe-api-reserve-hold-create]] — Stripe — Create a Reserve Hold
- [[source-stripe-api-reserve-hold-list]] — Stripe — List Reserve Holds
- [[source-stripe-api-reserve-hold-object]] — Stripe — The Reserve Hold object
- [[source-stripe-api-reserve-hold-update]] — Stripe — Update a Reserve Hold
- [[source-stripe-api-reserve-plan]] — Stripe — Reserve Plans API
- [[source-stripe-api-reserve-plan-create]] — Stripe — Create a Reserve Plan
- [[source-stripe-api-reserve-plan-disable]] — Stripe — Disable a Reserve Plan
- [[source-stripe-api-reserve-plan-object]] — Stripe — The Reserve Plan object
- [[source-stripe-api-reserve-plan-update]] — Stripe — Update a Reserve Plan
- [[source-stripe-api-reserve-release-create]] — Stripe — Create a Reserve Release
- [[source-stripe-api-reserve-release-object]] — Stripe — The Reserve Release object

#### api/reserves

- [[source-stripe-api-reserves]] — Stripe — Reserves API overview

### Stripe documentation S14

#### api/setup_attempts

- [[source-stripe-api-setup-attempts-object]] — Stripe — SetupAttempt object

#### api/setup_intents

- [[source-stripe-api-setup-intents-confirm]] — Stripe — Confirm a SetupIntent
- [[source-stripe-api-setup-intents-list]] — Stripe — List SetupIntents
- [[source-stripe-api-setup-intents-object]] — Stripe — SetupIntent object
- [[source-stripe-api-setup-intents-verify-microdeposits]] — Stripe — Verify microdeposits on a SetupIntent

#### api/shared-payment

- [[source-stripe-api-shared-payment-granted-token-object]] — Stripe — Shared Payment Granted Token object
- [[source-stripe-api-shared-payment-issued-token-object]] — Stripe — Shared Payment Issued Token object

#### api/sigma

- [[source-stripe-api-sigma-scheduled-queries]] — Stripe — Sigma Scheduled Query Runs
- [[source-stripe-api-sigma-scheduled-queries-object]] — Stripe — Sigma Scheduled Query Run object

#### api/stripe_balance_debit_agreements

- [[source-stripe-api-stripe-balance-debit-agreements]] — Stripe — Stripe Balance Debit Agreements
- [[source-stripe-api-stripe-balance-debit-agreements-create]] — Stripe — Create a Stripe Balance Debit Agreement
- [[source-stripe-api-stripe-balance-debit-agreements-object]] — Stripe — Stripe Balance Debit Agreement object
- [[source-stripe-api-stripe-balance-debit-agreements-revoke]] — Stripe — Revoke a Stripe Balance Debit Agreement

#### api/subscription_items

- [[source-stripe-api-subscription-items-delete]] — Stripe — Delete a Subscription Item
- [[source-stripe-api-subscription-items-object]] — Stripe — Subscription Item object

#### api/subscriptions

- [[source-stripe-api-subscriptions-create]] — Stripe — Create a Subscription
- [[source-stripe-api-subscriptions-list]] — Stripe — List Subscriptions
- [[source-stripe-api-subscriptions-object]] — Stripe — Subscription object
- [[source-stripe-api-subscriptions-update]] — Stripe — Update a Subscription

#### api/tax

- [[source-stripe-api-tax-associations-find]] — Stripe — Find a Tax Association
- [[source-stripe-api-tax-associations-object]] — Stripe — Tax Association object
- [[source-stripe-api-tax-calculations-create]] — Stripe — Create a Tax Calculation
- [[source-stripe-api-tax-calculations-line-items-object]] — Stripe — Tax Calculation Line Item object
- [[source-stripe-api-tax-calculations-object]] — Stripe — Tax Calculation object
- [[source-stripe-api-tax-calculations-retrieve]] — Stripe — Retrieve a Tax Calculation
- [[source-stripe-api-tax-location-create]] — Stripe — Create a Tax Location
- [[source-stripe-api-tax-location-object]] — Stripe — Tax Location object
- [[source-stripe-api-tax-registrations]] — Stripe — Tax Registrations API
- [[source-stripe-api-tax-registrations-create]] — Stripe — Create a Tax Registration
- [[source-stripe-api-tax-registrations-object]] — Stripe — Tax Registration object
- [[source-stripe-api-tax-registrations-update]] — Stripe — Update a Tax Registration
- [[source-stripe-api-tax-settings]] — Stripe — Tax Settings API
- [[source-stripe-api-tax-settings-object]] — Stripe — Tax Settings object
- [[source-stripe-api-tax-settings-update]] — Stripe — Update Tax Settings
- [[source-stripe-api-tax-transactions-create-reversal]] — Stripe — Create a Tax Transaction reversal
- [[source-stripe-api-tax-transactions-line-items-object]] — November 2026 Tax Transaction Line Item Object
- [[source-stripe-api-tax-transactions-object]] — November 2026 Tax Transaction Object

### Stripe documentation S15

#### api/tax_codes

- [[source-stripe-api-tax-codes-list]] — November 2026 List Tax Codes API
- [[source-stripe-api-tax-codes-object]] — November 2026 Tax Code Object

#### api/tax_ids

- [[source-stripe-api-tax-ids]] — November 2026 Tax IDs API Family

#### api/tax_rates

- [[source-stripe-api-tax-rates-object]] — November 2026 Tax Rate Object

#### api/tax_reporting

- [[source-stripe-api-tax-reporting-forms-list]] — November 2026 List Tax Reporting Forms API
- [[source-stripe-api-tax-reporting-forms-object]] — November 2026 Tax Reporting Form Object
- [[source-stripe-api-tax-reporting-forms-pdf]] — November 2026 Download Tax Form PDF API

#### api/terminal

- [[source-stripe-api-terminal-hardware-products-object]] — November 2026 Terminal Hardware Product Object
- [[source-stripe-api-terminal-onboarding-link-object]] — November 2026 Terminal Onboarding Link Object
- [[source-stripe-api-terminal-readers-activate-gift-card]] — November 2026 Activate Gift Card on a Terminal Reader API
- [[source-stripe-api-terminal-readers-cashout-gift-card]] — November 2026 Cash Out Gift Card on a Terminal Reader API
- [[source-stripe-api-terminal-readers-check-gift-card-balance]] — November 2026 Check Gift Card Balance on a Terminal Reader API
- [[source-stripe-api-terminal-readers-object]] — November 2026 Terminal Reader Object
- [[source-stripe-api-terminal-readers-print-content]] — November 2026 Print Content on a Terminal Reader API
- [[source-stripe-api-terminal-readers-reload-gift-card]] — November 2026 Reload Gift Card on a Terminal Reader API

#### api/test_clocks

- [[source-stripe-api-test-clocks]] — November 2026 Billing Test Clocks API Family
- [[source-stripe-api-test-clocks-advance]] — November 2026 Advance Billing Test Clock API
- [[source-stripe-api-test-clocks-create]] — November 2026 Create Billing Test Clock API
- [[source-stripe-api-test-clocks-object]] — November 2026 Billing Test Clock Object

### Stripe documentation S16

#### Tokens API (v1)

- [[source-stripe-api-tokens-create-account]] — November 2026 Create Connect Account Token API
- [[source-stripe-api-tokens-create-bank-account]] — November 2026 Create Bank Account Token API
- [[source-stripe-api-tokens-create-cvc-update]] — November 2026 Create CVC Update Token API
- [[source-stripe-api-tokens-create-person]] — November 2026 Create Connect Person Token API
- [[source-stripe-api-tokens-create-pii]] — November 2026 Create PII Token API

#### Balance Top-ups API (v1)

- [[source-stripe-api-topups]] — November 2026 Balance Top-ups API Family
- [[source-stripe-api-topups-cancel]] — November 2026 Cancel Balance Top-up API
- [[source-stripe-api-topups-create]] — November 2026 Create Balance Top-up API
- [[source-stripe-api-topups-object]] — November 2026 Balance Top-up Object
- [[source-stripe-api-topups-update]] — November 2026 Update Balance Top-up API

#### Connect Transfer Reversals API (v1)

- [[source-stripe-api-transfer-reversals]] — November 2026 Connect Transfer Reversals API Family
- [[source-stripe-api-transfer-reversals-create]] — November 2026 Create a Transfer Reversal API
- [[source-stripe-api-transfer-reversals-list]] — November 2026 List Transfer Reversals API
- [[source-stripe-api-transfer-reversals-object]] — November 2026 Transfer Reversal Object
- [[source-stripe-api-transfer-reversals-update]] — November 2026 Update a Transfer Reversal API

#### Connect Transfers API (v1)

- [[source-stripe-api-transfers]] — November 2026 Connect Transfers API
- [[source-stripe-api-transfers-create]] — November 2026 Create a Connect Transfer API
- [[source-stripe-api-transfers-object]] — November 2026 Connect Transfer Object
- [[source-stripe-api-transfers-update]] — November 2026 Update a Connect Transfer API

#### Treasury Credit Reversals API (v1)

- [[source-stripe-api-treasury-credit-reversals]] — November 2026 Treasury Credit Reversals API
- [[source-stripe-api-treasury-credit-reversals-object]] — November 2026 Treasury CreditReversal Object

#### Treasury Debit Reversals API (v1)

- [[source-stripe-api-treasury-debit-reversals]] — November 2026 Treasury Debit Reversals API
- [[source-stripe-api-treasury-debit-reversals-create]] — November 2026 Create a Treasury DebitReversal API
- [[source-stripe-api-treasury-debit-reversals-list]] — November 2026 List Treasury DebitReversals API
- [[source-stripe-api-treasury-debit-reversals-object]] — November 2026 Treasury DebitReversal Object

#### Treasury Financial Account Features API (v1)

- [[source-stripe-api-treasury-financial-account-features]] — November 2026 Treasury Financial Account Features API
- [[source-stripe-api-treasury-financial-account-features-object]] — November 2026 Treasury FinancialAccount Features Object
- [[source-stripe-api-treasury-financial-account-features-update]] — November 2026 Update Treasury FinancialAccount Features API

#### Treasury Financial Accounts API (v1)

- [[source-stripe-api-treasury-financial-accounts]] — November 2026 Treasury Financial Accounts API
- [[source-stripe-api-treasury-financial-accounts-create]] — November 2026 Create a Treasury FinancialAccount API
- [[source-stripe-api-treasury-financial-accounts-object]] — November 2026 Treasury FinancialAccount Object
- [[source-stripe-api-treasury-financial-accounts-update]] — November 2026 Update a Treasury FinancialAccount API

#### Treasury Inbound Transfers API (v1)

- [[source-stripe-api-treasury-inbound-transfers]] — November 2026 Treasury Inbound Transfers API
- [[source-stripe-api-treasury-inbound-transfers-cancel]] — November 2026 Cancel a Treasury InboundTransfer API
- [[source-stripe-api-treasury-inbound-transfers-create]] — November 2026 Create a Treasury InboundTransfer API
- [[source-stripe-api-treasury-inbound-transfers-object]] — November 2026 Treasury InboundTransfer Object
- [[source-stripe-api-treasury-inbound-transfers-test-mode-fail]] — November 2026 Test-Mode Fail a Treasury InboundTransfer API
- [[source-stripe-api-treasury-inbound-transfers-test-mode-return]] — November 2026 Test-Mode Return a Treasury InboundTransfer API

#### Treasury Outbound Payments API (v1)

- [[source-stripe-api-treasury-outbound-payments]] — November 2026 Treasury Outbound Payments API
- [[source-stripe-api-treasury-outbound-payments-cancel]] — November 2026 Cancel a Treasury OutboundPayment API
- [[source-stripe-api-treasury-outbound-payments-create]] — November 2026 Create a Treasury OutboundPayment API
- [[source-stripe-api-treasury-outbound-payments-object]] — November 2026 Treasury OutboundPayment Object
- [[source-stripe-api-treasury-outbound-payments-test-mode-post]] — November 2026 Test-Mode Post a Treasury OutboundPayment API
- [[source-stripe-api-treasury-outbound-payments-test-mode-return]] — November 2026 Test-Mode Return a Treasury OutboundPayment API
- [[source-stripe-api-treasury-outbound-payments-test-mode-update]] — November 2026 Test-Mode Update a Treasury OutboundPayment API

#### Treasury Outbound Transfers API (v1)

- [[source-stripe-api-treasury-outbound-transfers]] — November 2026 Treasury Outbound Transfers API
- [[source-stripe-api-treasury-outbound-transfers-cancel]] — November 2026 Cancel a Treasury OutboundTransfer API
- [[source-stripe-api-treasury-outbound-transfers-create]] — November 2026 Create a Treasury OutboundTransfer API
- [[source-stripe-api-treasury-outbound-transfers-object]] — November 2026 Treasury OutboundTransfer Object
- [[source-stripe-api-treasury-outbound-transfers-test-mode-post]] — November 2026 Test-Mode Post a Treasury OutboundTransfer API
- [[source-stripe-api-treasury-outbound-transfers-test-mode-return]] — November 2026 Test-Mode Return a Treasury OutboundTransfer API
- [[source-stripe-api-treasury-outbound-transfers-test-mode-update]] — November 2026 Test-Mode Update a Treasury OutboundTransfer API

#### Treasury Received Credits API (v1)

- [[source-stripe-api-treasury-received-credits]] — November 2026 Treasury Received Credits API
- [[source-stripe-api-treasury-received-credits-object]] — November 2026 Treasury ReceivedCredit Object
- [[source-stripe-api-treasury-received-credits-test-mode-create]] — November 2026 Test-Mode Create a Treasury ReceivedCredit API

#### Treasury Received Debits API (v1)

- [[source-stripe-api-treasury-received-debits]] — November 2026 Treasury Received Debits API
- [[source-stripe-api-treasury-received-debits-object]] — November 2026 Treasury ReceivedDebit Object
- [[source-stripe-api-treasury-received-debits-test-mode-create]] — November 2026 Test-Mode Create a Treasury ReceivedDebit API

#### Treasury Transaction Entries API (v1)

- [[source-stripe-api-treasury-transaction-entries]] — November 2026 Treasury Transaction Entries API
- [[source-stripe-api-treasury-transaction-entries-list]] — November 2026 List Treasury TransactionEntries API
- [[source-stripe-api-treasury-transaction-entries-object]] — November 2026 Treasury TransactionEntry Object

#### Treasury Transactions API (v1)

- [[source-stripe-api-treasury-transactions]] — November 2026 Treasury Transactions API
- [[source-stripe-api-treasury-transactions-list]] — November 2026 List Treasury Transactions API
- [[source-stripe-api-treasury-transactions-object]] — November 2026 Treasury Transaction Object

### Stripe documentation S17

#### Core Account Links API (v2)

- [[source-stripe-api-v2-core-account-links-create]] — November 2026 Create an Accounts v2 Account Link API

#### Core Account Tokens API (v2)

- [[source-stripe-api-v2-core-account-tokens-create]] — November 2026 Create an Accounts v2 Account Token API
- [[source-stripe-api-v2-core-account-tokens-object]] — November 2026 Accounts v2 Account Token Object

#### Core Accounts API (v2)

- [[source-stripe-api-v2-core-accounts]] — November 2026 Accounts v2 API
- [[source-stripe-api-v2-core-accounts-close]] — November 2026 Close an Accounts v2 Account API
- [[source-stripe-api-v2-core-accounts-create]] — November 2026 Create an Accounts v2 Account API
- [[source-stripe-api-v2-core-accounts-event-types]] — November 2026 Accounts v2 Thin Event Types
- [[source-stripe-api-v2-core-accounts-list]] — November 2026 List Accounts v2 Accounts API
- [[source-stripe-api-v2-core-accounts-object]] — November 2026 Accounts v2 Account Object
- [[source-stripe-api-v2-core-accounts-retrieve]] — November 2026 Retrieve an Accounts v2 Account API
- [[source-stripe-api-v2-core-accounts-update]] — November 2026 Update an Accounts v2 Account API

#### Core Event Destinations API (v2)

- [[source-stripe-api-v2-core-event-destinations]] — November 2026 Core Event Destinations API
- [[source-stripe-api-v2-core-event-destinations-create]] — November 2026 Create a Core Event Destination API
- [[source-stripe-api-v2-core-event-destinations-event-types]] — November 2026 Core Event Destination Thin Event Types
- [[source-stripe-api-v2-core-event-destinations-list]] — November 2026 List Core Event Destinations API
- [[source-stripe-api-v2-core-event-destinations-object]] — November 2026 Core Event Destination Object
- [[source-stripe-api-v2-core-event-destinations-update]] — November 2026 Update a Core Event Destination API

#### Core Events API (v2)

- [[source-stripe-api-v2-core-events]] — November 2026 Core Events API v2
- [[source-stripe-api-v2-core-events-event-types]] — November 2026 Public Stripe Thin Event Types
- [[source-stripe-api-v2-core-events-list]] — November 2026 Stripe API v2 List Events
- [[source-stripe-api-v2-core-events-object]] — November 2026 Stripe API v2 Event Object
- [[source-stripe-api-v2-core-events-ping]] — November 2026 Ping a Stripe Event Destination
- [[source-stripe-api-v2-core-events-retrieve]] — November 2026 Stripe API v2 Retrieve an Event

#### Core Person Tokens API (v2)

- [[source-stripe-api-v2-core-person-tokens-create]] — November 2026 Create an Account v2 Person Token
- [[source-stripe-api-v2-core-person-tokens-object]] — November 2026 Account v2 Person Token Object

#### Core Account Persons API (v2)

- [[source-stripe-api-v2-core-persons-create]] — November 2026 Create a Person on an Accounts v2 Account
- [[source-stripe-api-v2-core-persons-delete]] — November 2026 Delete an Accounts v2 Person
- [[source-stripe-api-v2-core-persons-list]] — November 2026 List Accounts v2 Persons
- [[source-stripe-api-v2-core-persons-object]] — November 2026 Accounts v2 Person Object
- [[source-stripe-api-v2-core-persons-update]] — November 2026 Update an Accounts v2 Person

#### Money Management Financial Addresses API (v2)

- [[source-stripe-api-v2-money-management-financial-addresses]] — November 2026 Stripe Money Management v2 Financial Addresses
- [[source-stripe-api-v2-money-management-financial-addresses-credit]] — November 2026 Stripe Money Management v2 Financial Address Credit Simulation

#### Money Management Inbound Transfers API (v2)

- [[source-stripe-api-v2-money-management-inbound-transfers]] — November 2026 Stripe Money Management v2 Inbound Transfers
- [[source-stripe-api-v2-money-management-inbound-transfers-create]] — November 2026 Create a Stripe Money Management v2 Inbound Transfer
- [[source-stripe-api-v2-money-management-inbound-transfers-list]] — November 2026 List Stripe Money Management v2 Inbound Transfers
- [[source-stripe-api-v2-money-management-inbound-transfers-object]] — November 2026 Stripe Money Management v2 Inbound Transfer Object

#### Money Management Outbound Payments API (v2)

- [[source-stripe-api-v2-money-management-outbound-payments-cancel]] — November 2026 Cancel a Stripe Money Management v2 Outbound Payment
- [[source-stripe-api-v2-money-management-outbound-payments-create]] — November 2026 Create a Stripe Money Management v2 Outbound Payment
- [[source-stripe-api-v2-money-management-outbound-payments-list]] — November 2026 List Stripe Money Management v2 Outbound Payments
- [[source-stripe-api-v2-money-management-outbound-payments-object]] — November 2026 Stripe Money Management v2 Outbound Payment Object

#### Money Management Received Credits API (v2)

- [[source-stripe-api-v2-money-management-received-credits-list]] — November 2026 List Stripe Money Management v2 Received Credits
- [[source-stripe-api-v2-money-management-received-credits-object]] — November 2026 Stripe Money Management v2 Received Credit Object

#### API versioning and migration

- [[source-stripe-api-versioning]] — November 2026 Stripe API Versioning by Client

#### Webhook Endpoints API (v1)

- [[source-stripe-api-webhook-endpoints-create]] — November 2026 Create a Stripe v1 Webhook Endpoint
- [[source-stripe-api-webhook-endpoints-delete]] — November 2026 Delete a Stripe v1 Webhook Endpoint
- [[source-stripe-api-webhook-endpoints-object]] — November 2026 Stripe v1 Webhook Endpoint Object
- [[source-stripe-api-webhook-endpoints-update]] — November 2026 Update a Stripe v1 Webhook Endpoint

#### Stripe Assistant

- [[source-stripe-assistant]] — November 2026 Stripe Dashboard Assistant

#### Stripe Atlas

- [[source-stripe-atlas]] — November 2026 Stripe Atlas
- [[source-stripe-atlas-83b-election]] — November 2026 Stripe Atlas Section 83(b) Elections
- [[source-stripe-atlas-83b-elections-non-us-founders]] — November 2026 Stripe Atlas Section 83(b) for Non-US Founders
- [[source-stripe-atlas-accept-payments]] — November 2026 Accept Stripe Payments After Atlas Incorporation
- [[source-stripe-atlas-add-cofounder-after-incorporation]] — November 2026 Add a Stripe Atlas Co-founder After Incorporation
- [[source-stripe-atlas-agents]] — November 2026 Prepare a Stripe Atlas Application with an Agent or CLI
- [[source-stripe-atlas-business-taxes]] — November 2026 Stripe Atlas Business Taxes
- [[source-stripe-atlas-company-types]] — November 2026 Stripe Atlas Company Types
- [[source-stripe-atlas-equity-terms]] — November 2026 Stripe Atlas Founder Equity Terms
- [[source-stripe-atlas-fundraise-with-safes]] — November 2026 Fundraise with SAFEs in Stripe Atlas
- [[source-stripe-atlas-incorporation-documents]] — November 2026 Stripe Atlas Incorporation Documents
- [[source-stripe-atlas-indian-founder-guide]] — November 2026 Stripe Atlas Guide for Indian Resident Founders
- [[source-stripe-atlas-payments-business-bank]] — November 2026 Stripe Atlas Business Bank Accounts
- [[source-stripe-atlas-signup]] — November 2026 Incorporate with Stripe Atlas
- [[source-stripe-atlas-singapore-founder-guide]] — November 2026 Stripe Atlas Guide to Incorporating a US Company from Singapore

### Stripe documentation S18

#### Automated testing

- [[source-stripe-automated-testing]] — Stripe Automated Testing Guide
- [[source-stripe-automated-testing-webhooks]] — Stripe Test Webhook Endpoints Guide

#### Bank reconciliation

- [[source-stripe-bank-reconciliation]] — Stripe Bank Reconciliation

#### Batch Jobs API

- [[source-stripe-batch-api]] — Stripe Batch Jobs Overview
- [[source-stripe-batch-api-best-practices]] — Stripe Batch Jobs Best Practices
- [[source-stripe-batch-api-create]] — Stripe Running a Batch Job Guide

#### Billing Automations

- [[source-stripe-billing-automations]] — Stripe Billing Automations

#### Billing Contracts

- [[source-stripe-billing-contracts]] — Stripe Billing Contracts
- [[source-stripe-billing-contracts-automatic-collection]] — Stripe Billing Contracts Automatic Collection

#### Billing customers and balances

- [[source-stripe-billing-customer]] — Stripe Billing Customers

#### Stripe and Metronome

- [[source-stripe-billing-how-metronome-works-with-stripe]] — How Metronome Works with Stripe

#### Multi-entity Billing

- [[source-stripe-billing-multi-entity-business]] — Stripe Billing for a Multi-Entity Business

#### Billing Retention

- [[source-stripe-billing-retention-migrate-from-managed-operations]] — Stripe Billing Retention Migration from Managed Operations
- [[source-stripe-billing-retention-performance]] — Stripe Billing Retention Performance
- [[source-stripe-billing-retention-rules]] — Stripe Billing Retention Rules

#### Billing Revenue Recovery

- [[source-stripe-billing-revenue-recovery-customer-emails]] — Stripe Billing Revenue Recovery Customer Emails
- [[source-stripe-billing-revenue-recovery-recovery-analytics]] — Stripe Billing Revenue Recovery Analytics
- [[source-stripe-billing-revenue-recovery-smart-retries]] — Stripe Billing Revenue Recovery Smart Retries
- [[source-stripe-billing-revenue-recovery-smart-retries-signal]] — Stripe Billing Smart Retries Signal
- [[source-stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure]] — Stripe Pause Subscriptions After Payment Failure

#### Billing Scripts

- [[source-stripe-billing-scripts]] — Stripe Billing Scripts Overview
- [[source-stripe-billing-scripts-author-your-own]] — Stripe Author Your Own Billing Scripts
- [[source-stripe-billing-scripts-configure]] — Stripe Configure Billing Scripts in Dashboard
- [[source-stripe-billing-scripts-customer-balance]] — Stripe Billing Scripts for Subscription Invoice Balances
- [[source-stripe-billing-scripts-discount-calculation]] — Stripe Billing Discount Calculation Extension
- [[source-stripe-billing-scripts-item-handling]] — Stripe Billing Scripts for Subscription Invoice Item Handling
- [[source-stripe-billing-scripts-prorations]] — Stripe Billing Proration Calculation Scripts
- [[source-stripe-billing-scripts-stripe-authored]] — Stripe-Authored Billing Scripts
- [[source-stripe-billing-scripts-stripe-authored-customer-balance]] — Stripe-Authored Customer Balance Scripts for Subscription Invoices
- [[source-stripe-billing-scripts-stripe-authored-discount-calculation]] — Stripe-Authored Discount Calculation Scripts
- [[source-stripe-billing-scripts-stripe-authored-invoice-item-creation-and-routing]] — Stripe-Authored Invoice Item Creation and Routing Scripts
- [[source-stripe-billing-scripts-stripe-authored-proration]] — Stripe-Authored Proration Scripts

#### Building a subscription integration

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions]] — Stripe Build Subscriptions with Elements and Checkout Sessions
- [[source-stripe-billing-subscriptions-build-subscriptions-elements-paymentintents]] — Stripe Build Subscriptions with Elements and Payment Intents
- [[source-stripe-billing-subscriptions-build-subscriptions-android-payment-element]] — Stripe Build Subscriptions with Android Mobile Payment Element

#### Subscription proration and deferral

- [[source-stripe-billing-subscriptions-credit-proration-deferral]] — Stripe — Defer Credit Prorations

#### Subscription lifecycle

- [[source-stripe-billing-subscriptions-manage-fraud]] — Stripe — Reduce Subscription Fraud and Nonpayment Risk
- [[source-stripe-billing-subscriptions-pause-schedules]] — Stripe — Pause and Resume Subscriptions on a Schedule
- [[source-stripe-billing-subscriptions-quantities]] — Stripe — Set Product or Subscription Quantities
- [[source-stripe-billing-subscriptions-sales-led-billing]] — Stripe — Sales-led B2B Billing
- [[source-stripe-billing-subscriptions-script-coupons]] — Stripe — Custom Coupons
- [[source-stripe-billing-subscriptions-service-period-coupons]] — Stripe — Service Period Coupons

#### Subscription payment methods

- [[source-stripe-billing-subscriptions-ng-card-hosted-checkout]] — Stripe — Naira Card Subscriptions with Hosted Checkout
- [[source-stripe-billing-subscriptions-payto-hosted-checkout]] — Stripe — PayTo Subscriptions with Hosted Checkout
- [[source-stripe-billing-subscriptions-payto-setup-intents]] — Stripe — PayTo Subscriptions with Setup Intents

#### Usage-based Billing

- [[source-stripe-billing-subscriptions-usage-based-legacy]] — Stripe — Legacy Usage Records
- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide]] — Stripe — Migrate Legacy Usage Records to Billing Meters
- [[source-stripe-billing-subscriptions-usage-based-legacy-pricing-models]] — Stripe — Model Pricing with Legacy Usage Records
- [[source-stripe-billing-subscriptions-usage-based-legacy-recording-usage]] — Stripe — Record Usage with Legacy Usage Records
- [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade]] — Stripe — Upgrade the SDK While Keeping Legacy Usage Records
- [[source-stripe-billing-subscriptions-usage-based-analytics]] — Stripe — Analyze and Query Meter Usage
- [[source-stripe-billing-subscriptions-usage-based-compare-metronome]] — Stripe — Compare Basic Usage-based Billing and Metronome

#### Stripe and Metronome migration

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration]] — Stripe — Design a Migration to Metronome
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers]] — Stripe — Migrate Existing Customers to Metronome
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration]] — Stripe — Scope a Migration to Metronome

### Stripe documentation S19

#### Metronome setup and deployment

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-set-up]] — Stripe — Set Up Metronome for a Usage-Based Billing Migration
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-test-and-deploy]] — Stripe — Test and Deploy a Migration to Metronome

#### Billing testing and Test Clocks

- [[source-stripe-billing-testing]] — Stripe — Test a Billing Integration
- [[source-stripe-billing-test-subscription-cleanup]] — Stripe — Billing Test Subscription Cleanup
- [[source-stripe-billing-test-clocks-api-advanced-usage]] — Stripe — Advanced Billing Test Clock Simulations

#### Token Billing

- [[source-stripe-billing-token-billing]] — Stripe — Bill for LLM Tokens with Metronome
- [[source-stripe-billing-token-billing-ai-prices]] — Stripe — AI Token Price Catalog for Metronome

#### Extensions and plugins

- [[source-stripe-building-extensions]] — Stripe — Deprecated Legacy Connect Extensions
- [[source-stripe-building-plugins]] — Stripe — Deprecated Legacy Plugins

#### Bundled pricing terms

- [[source-stripe-bundled-pricing-terms]] — Stripe — Foundations, Expansion and Scale Bundled Plan Terms

#### Capital platform and direct financing

- [[source-stripe-capital]] — Stripe — How Stripe Capital Works
- [[source-stripe-capital-api-integration]] — Stripe — Build a Custom Capital Program
- [[source-stripe-capital-connect-integration]] — Stripe — How Capital Affects Connect Integrations
- [[source-stripe-capital-embedded-component-integration]] — Stripe — Capital Embedded Components Integration
- [[source-stripe-capital-getting-started]] — Stripe — Set Up Capital for Platforms
- [[source-stripe-capital-how-capital-for-platforms-works]] — Stripe — How Capital for Platforms Works
- [[source-stripe-capital-import-non-stripe-data]] — Stripe — Import Non-Stripe Data into Capital Underwriting
- [[source-stripe-capital-launch-checklist]] — Stripe — Capital Program Launch Checklist
- [[source-stripe-capital-marketing]] — Stripe — Capital for Platforms Marketing and Offer Notices
- [[source-stripe-capital-mca-marketing-guidelines]] — Stripe — Marketing Capital Merchant Cash Advances
- [[source-stripe-capital-no-code-integration]] — Stripe — Set Up Capital Without Code
- [[source-stripe-capital-promotional-tile]] — Stripe — Capital Promotional Tile
- [[source-stripe-capital-refills]] — Stripe — Capital Refill Financing
- [[source-stripe-capital-regulatory-compliance]] — Stripe — Capital Regulatory Compliance Guidelines
- [[source-stripe-capital-replacements]] — Stripe — Capital Financing Offer Replacements
- [[source-stripe-capital-reporting]] — Stripe — Capital Metrics and Platform Earnings
- [[source-stripe-capital-servicing]] — Stripe — Capital for Platforms Customer Support
- [[source-stripe-capital-testing]] — Stripe — Test Capital for Platforms

#### Stripe API changelog navigation

- [[source-stripe-api-changelog]] — Stripe API Changelog

### Stripe documentation S27

#### changelog

- [[source-stripe-api-v2-reporting-query-runs]] — April 2026 preview Reporting Query Runs API v2

### Stripe documentation S28

#### changelog

- [[source-stripe-api-issuing-settlements-object]] — Stripe Issuing Settlement Mastercard Support

### Stripe documentation S30

#### Checkout guides

- [[source-stripe-checkout-form-quickstart]] — November 2026 Checkout Form quickstart

#### Stripe CLI website reference

- [[source-stripe-cli-reference]] — November 2026 Stripe CLI command reference
- [[source-stripe-cli-login]] — November 2026 Stripe CLI login
- [[source-stripe-cli-projects]] — November 2026 Stripe Projects developer preview
- [[source-stripe-cli-resources-http-commands]] — November 2026 Stripe CLI resource and HTTP commands
- [[source-stripe-cli-webhooks]] — November 2026 Stripe CLI webhook commands

#### Climate guides

- [[source-stripe-climate-commitments]] — November 2026 Climate Commitments
- [[source-stripe-climate-orders-carbon-removal-inventory]] — November 2026 Climate Orders carbon removal inventory
- [[source-stripe-climate-orders-how-it-works]] — November 2026 Climate Orders lifecycle
- [[source-stripe-climate-orders-quickstart]] — November 2026 Climate Orders quickstart

#### Connect guides

- [[source-stripe-connect-1099-k]] — November 2026 Connect 1099-K state filing
- [[source-stripe-connect-1099-misc]] — November 2026 Connect 1099-MISC state filing
- [[source-stripe-connect-1099-nec]] — November 2026 Connect 1099-NEC state filing
- [[source-stripe-connect-account-balances]] — November 2026 Connect account balances
- [[source-stripe-connect-account-debits]] — November 2026 Connect Account Debits
- [[source-stripe-connect-account-emails-config]] — November 2026 Connect account emails
- [[source-stripe-connect-account-tokens]] — November 2026 Connect verification with Account and Person Tokens
- [[source-stripe-connect-accounts-v2-connected-account-configuration]] — November 2026 Accounts v2 connected account configuration
- [[source-stripe-connect-accounts-v2-migrate-integration]] — November 2026 Connect integration migration to Accounts v2
- [[source-stripe-connect-additional-verifications]] — November 2026 Connect additional verification
- [[source-stripe-connect-additional-verifications-identity-document]] — November 2026 Connect identity document verification
- [[source-stripe-connect-api-onboarding]] — November 2026 Connect API onboarding
- [[source-stripe-connect-build-full-embedded-integration]] — November 2026 fully embedded Connect integration
- [[source-stripe-connect-calculation-methods]] — November 2026 Connect 1099 calculation and reconciliation
- [[source-stripe-connect-charges]] — November 2026 Connect charge types

### Stripe documentation S31

#### Connect Dashboard and embedded components

- [[source-stripe-connect-embedded-payments-quickstart]] — November 2026 Connect embedded Payments quickstart
- [[source-stripe-connect-customize-express-dashboard]] — November 2026 Express Dashboard customization
- [[source-stripe-connect-dashboard]] — November 2026 Connect Dashboard status badges and branding
- [[source-stripe-connect-dashboard-change-connected-account-owner]] — November 2026 Connect Dashboard account owner change
- [[source-stripe-connect-dashboard-grow-your-connect-business]] — November 2026 Connect Platform Growth Studio
- [[source-stripe-connect-dashboard-managing-individual-accounts]] — November 2026 Connect Dashboard individual account management
- [[source-stripe-connect-dashboard-onboarding-insights]] — November 2026 Connect Dashboard Onboarding Insights
- [[source-stripe-connect-dashboard-review-actionable-accounts]] — November 2026 Connect actionable account review
- [[source-stripe-connect-dashboard-viewing-all-accounts]] — November 2026 Connect Dashboard connected account list
- [[source-stripe-connect-embedded-appearance-options]] — November 2026 Connect embedded component appearance
- [[source-stripe-connect-embedded-risk]] — November 2026 Connect embedded Managed Risk
- [[source-stripe-connect-embedded-support]] — November 2026 Connect embedded support
- [[source-stripe-connect-express-dashboard]] — November 2026 Express Dashboard
- [[source-stripe-connect-integrate-express-dashboard]] — November 2026 Connect Express Dashboard Login Links

#### Connect verification and onboarding

- [[source-stripe-connect-tax-id-additional-verification]] — November 2026 Connect Tax ID Additional Verification
- [[source-stripe-connect-dashboard-remediation-links]] — November 2026 Connect Dashboard remediation links
- [[source-stripe-connect-embedded-onboarding]] — November 2026 embedded Connect onboarding
- [[source-stripe-connect-handle-verification-updates]] — November 2026 Connect verification updates
- [[source-stripe-connect-handling-api-verification]] — November 2026 Connect API verification handling
- [[source-stripe-connect-hosted-onboarding]] — November 2026 Stripe-hosted Connect onboarding
- [[source-stripe-connect-identity-verification]] — November 2026 Connect identity verification
- [[source-stripe-connect-marketplace-tasks-onboard]] — November 2026 Connect Marketplace onboarding
- [[source-stripe-connect-migrate-from-api-onboarding]] — November 2026 migration from Connect API onboarding
- [[source-stripe-connect-networked-onboarding]] — Stripe Connect networked onboarding

#### Connect charges, transfers and payouts

- [[source-stripe-connect-connected-account-reserves]] — November 2026 connected-account reserves
- [[source-stripe-connect-cost-passthrough]] — November 2026 Connect cost passthrough
- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts]] — November 2026 Connect cross-border and Global Payouts comparison
- [[source-stripe-connect-currencies]] — November 2026 Connect multiple currencies
- [[source-stripe-connect-currencies-fx-quotes-api]] — November 2026 Connect FX Quotes
- [[source-stripe-connect-disputes]] — November 2026 Connect payment disputes
- [[source-stripe-connect-funds-segregation]] — November 2026 Connect funds segregation
- [[source-stripe-connect-instant-payouts]] — November 2026 Connect Instant Payouts
- [[source-stripe-connect-invoices]] — November 2026 Connect invoicing
- [[source-stripe-connect-manage-connected-account-payouts]] — November 2026 managing connected-account payouts
- [[source-stripe-connect-marketplace-tasks-accept-payment-destination-charges]] — November 2026 Marketplace destination charges
- [[source-stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers]] — November 2026 Marketplace separate charges and transfers
- [[source-stripe-connect-marketplace-tasks-app-fees]] — November 2026 Marketplace application fees
- [[source-stripe-connect-marketplace-tasks-payout]] — November 2026 Marketplace payouts
- [[source-stripe-connect-marketplace-tasks-refunds-disputes]] — November 2026 Marketplace refunds and disputes
- [[source-stripe-connect-multi-currency-settlement]] — November 2026 Connect multi-currency settlement

#### Connect tax reporting

- [[source-stripe-connect-correct-tax-forms]] — November 2026 Connect tax form corrections
- [[source-stripe-connect-dashboard-understand-your-connect-business]] — November 2026 Connect Dashboard reporting and metrics
- [[source-stripe-connect-deliver-tax-forms]] — November 2026 Connect tax form delivery
- [[source-stripe-connect-enable-w8-w9-tax-forms]] — November 2026 Connect W-8 and W-9 dashboard collection
- [[source-stripe-connect-express-dashboard-taxes]] — November 2026 Express Dashboard tax form e-delivery
- [[source-stripe-connect-file-tax-forms]] — November 2026 Connect tax form filing
- [[source-stripe-connect-get-started-tax-reporting]] — November 2026 Connect tax reporting setup
- [[source-stripe-connect-identify-forms-missing-information]] — November 2026 Connect tax forms missing information
- [[source-stripe-connect-margin-reports]] — November 2026 Connect Margin Reports
- [[source-stripe-connect-network-cost-passthrough-platforms]] — November 2026 Connect network cost passthrough

#### Connect platforms and marketplaces

- [[source-stripe-connect-custom-accounts]] — November 2026 legacy Custom connected accounts
- [[source-stripe-connect-design-an-integration]] — November 2026 Connect integration design
- [[source-stripe-connect-express-accounts]] — November 2026 legacy Express connected accounts
- [[source-stripe-connect-how-connect-works]] — November 2026 how Connect works
- [[source-stripe-connect-integrate-billing-connect]] — November 2026 Billing with Connect
- [[source-stripe-connect-integration-recommendations]] — November 2026 Connect integration recommendations
- [[source-stripe-connect-interactive-platform-guide]] — November 2026 Connect interactive platform guide
- [[source-stripe-connect-marketplace-quickstart]] — November 2026 Connect Marketplace quickstart
- [[source-stripe-connect-merchant-of-record]] — November 2026 Connect merchant of record
- [[source-stripe-connect-migrate-to-stripe]] — November 2026 Connect migration to Stripe
- [[source-stripe-connect-oauth-reference]] — Stripe Connect OAuth reference
- [[source-stripe-connect-oauth-standard-accounts]] — Stripe OAuth for legacy Standard Connect accounts

### Stripe documentation S32

#### Connect onboarding and account verification

- [[source-stripe-connect-onboarding-quickstart]] — Connect onboarding quickstart choices
- [[source-stripe-connect-required-verification-information]] — Required Connect Verification Information
- [[source-stripe-connect-setting-mcc]] — Set Connect Merchant Category Codes

#### Connect payment and payout operations

- [[source-stripe-connect-payment-links]] — Connect Payment Links
- [[source-stripe-connect-payouts-bank-accounts]] — Connected-account payout destinations
- [[source-stripe-connect-saas-tasks-accept-payment]] — Accept Direct Payments in Connect SaaS
- [[source-stripe-connect-saas-tasks-app-fees]] — Connect SaaS Application Fees
- [[source-stripe-connect-stablecoin-payouts]] — Connect Stablecoin Payouts
- [[source-stripe-connect-subscriptions]] — Create Subscriptions with Stripe Connect

#### Connect platform and SaaS configuration

- [[source-stripe-connect-platform-earnings-report]] — Connect platform earnings report
- [[source-stripe-connect-platform-pricing-tools]] — Connect Platform Pricing Tool
- [[source-stripe-connect-platform-pricing-tools-pricing-groups]] — Connect platform pricing groups
- [[source-stripe-connect-platform-pricing-tools-pricing-schemes]] — Connect platform pricing schemes
- [[source-stripe-connect-platform-pricing-tools-testing]] — Testing Connect platform pricing schemes
- [[source-stripe-connect-risk-management]] — Connect Risk and Liability Management
- [[source-stripe-connect-risk-management-api-managed-risk]] — API-based Managed Risk for Connect
- [[source-stripe-connect-risk-management-best-practices]] — Connect Risk Management Best Practices
- [[source-stripe-connect-risk-management-managed-risk]] — Connect Managed Risk
- [[source-stripe-connect-risk-management-settlement-reserves]] — Connect Settlement Reserves
- [[source-stripe-connect-saas-platforms-and-marketplaces]] — Connect SaaS Platforms and Marketplaces
- [[source-stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents]] — Agentic Selling for Connect SaaS Platforms

#### Connect platform tax operations

- [[source-stripe-connect-platform-tax-reporting]] — Non-US platform tax reporting for Connect
- [[source-stripe-connect-platform-tax-reporting-collection]] — Non-US platform tax data collection
- [[source-stripe-connect-platform-tax-reporting-dashboard]] — Non-US platform tax reporting Dashboard
- [[source-stripe-connect-platform-tax-reporting-delivery]] — Non-US Connect platform tax report delivery
- [[source-stripe-connect-platform-tax-reporting-generate-reports]] — Non-US platform tax report generation
- [[source-stripe-connect-platform-tax-reporting-get-started]] — Non-US platform tax reporting setup
- [[source-stripe-connect-platform-tax-reporting-missing-information]] — Non-US platform tax missing information
- [[source-stripe-connect-platform-tax-reporting-modify]] — Modify Tax Reports (Non-US)
- [[source-stripe-connect-split-tax-forms]] — Split Connect 1099 Tax Forms

#### Connect embedded component capabilities

- [[source-stripe-connect-supported-embedded-components-account-management]] — Connect Embedded Account Management
- [[source-stripe-connect-supported-embedded-components-app-install]] — Connect Embedded App Install
- [[source-stripe-connect-supported-embedded-components-app-viewport]] — Connect Embedded App Viewport
- [[source-stripe-connect-supported-embedded-components-business-profile-management]] — Connect Embedded Business Profile Management
- [[source-stripe-connect-supported-embedded-components-capital-financing-promotion]] — Connect Capital Financing Promotion Component
- [[source-stripe-connect-supported-embedded-components-issuing-cards-list]] — November 2026 Connect embedded Issuing cards list
- [[source-stripe-connect-supported-embedded-components-payment-details]] — November 2026 Connect embedded payment details
- [[source-stripe-connect-supported-embedded-components-payment-method-settings]] — November 2026 Connect embedded payment method settings
- [[source-stripe-connect-supported-embedded-components-product-tax-code-selector]] — November 2026 Connect embedded product tax code selector
- [[source-stripe-connect-supported-embedded-components-reporting-chart]] — November 2026 Connect embedded reporting chart
- [[source-stripe-connect-supported-embedded-components-tax-threshold-monitoring]] — November 2026 Connect embedded tax threshold monitoring
- [[source-stripe-connect-supported-embedded-components-terminal-hardware-shop]] — November 2026 Connect embedded Terminal hardware shop

### Stripe documentation S33

#### Connect testing and requirements

- [[source-stripe-connect-testing]] — November 2026 Connect sandbox testing
- [[source-stripe-connect-upcoming-requirements-updates]] — November 2026 Connect v1 verification requirement programs
- [[source-stripe-connect-update-verified-information]] — November 2026 Connect verified information updates

#### Connect top-ups and account events

- [[source-stripe-connect-top-ups]] — November 2026 Connect balance top-ups
- [[source-stripe-connect-top-ups-with-payment-method]] — November 2026 Connect top-ups with bank account PaymentMethods
- [[source-stripe-connect-webhooks]] — Connect Webhooks

#### Connect tax administration

- [[source-stripe-connect-w8-w9-tax-forms-manage]] — November 2026 managing Connect W-8 and W-9 requests

#### Crypto onramp and identity verification

- [[source-stripe-crypto-onramp-embedded-components-error-codes]] — Crypto Onramp Embedded Components REST Errors
- [[source-stripe-crypto-onramp-fee-subsidization]] — Crypto Onramp Fee Subsidization
- [[source-stripe-crypto-onramp-upgrade-onramp-integration]] — Legacy Crypto Onramp Beta Integration Upgrade

#### Customer Portal, Dashboard and custom objects

- [[source-stripe-custom-objects]] — Stripe Custom Objects Overview
- [[source-stripe-custom-objects-apps-and-workflows]] — Stripe Custom Objects in Apps and Workflows
- [[source-stripe-custom-objects-dashboard]] — Stripe Custom Objects in Dashboard
- [[source-stripe-custom-objects-define]] — Defining Stripe Custom Objects
- [[source-stripe-custom-objects-events]] — Stripe Custom Object Thin Events
- [[source-stripe-custom-objects-get-started]] — Get Started with Stripe Custom Objects
- [[source-stripe-custom-objects-how-it-works]] — Stripe Custom Object Architecture and Compatibility
- [[source-stripe-custom-objects-limitations]] — Stripe Custom Object Limits and Limitations
- [[source-stripe-custom-objects-records]] — Stripe Custom Object Records
- [[source-stripe-custom-objects-search]] — Stripe Custom Object Search v2
- [[source-stripe-custom-objects-use-cases]] — Stripe Custom Object Use and Distribution
- [[source-stripe-custom-objects-versioning]] — Stripe Custom Object Schema Versioning
- [[source-stripe-customer-management]] — Stripe Customer Portal Overview
- [[source-stripe-customer-management-activate-no-code-customer-portal]] — Activate the No-Code Stripe Customer Portal
- [[source-stripe-customer-management-configure-portal]] — Configure Stripe Customer Portal in Dashboard
- [[source-stripe-customer-management-integrate-customer-portal]] — Stripe Customer Portal API Integration
- [[source-stripe-dashboard-basics]] — Stripe Web Dashboard Basics
- [[source-stripe-dashboard-console]] — Stripe Dashboard Console
- [[source-stripe-dashboard-mobile]] — Stripe Dashboard Mobile App
- [[source-stripe-dashboard-search]] — Stripe Dashboard Search

#### Data Pipeline warehouse and storage delivery

- [[source-stripe-data-access-data-in-warehouse]] — Stripe Data Pipeline Warehouse Access
- [[source-stripe-data-access-data-in-warehouse-cloud-storage]] — November 2026 Stripe Data Pipeline Cloud Storage Exports
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage]] — November 2026 Stripe Data Pipeline Delivery to Amazon S3
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage]] — November 2026 Stripe Data Pipeline Delivery to Azure Blob Storage
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-connection]] — November 2026 Stripe Data Pipeline Cloud Storage Connection Troubleshooting
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization]] — November 2026 Stripe Data Pipeline Cloud Storage File Organization
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage]] — November 2026 Stripe Data Pipeline Delivery to Google Cloud Storage
- [[source-stripe-data-access-data-in-warehouse-data-warehouses]] — November 2026 Stripe Data Pipeline Cloud Data Warehouses
- [[source-stripe-data-data-pipeline-data-freshness]] — November 2026 Stripe Data Pipeline Delivery Freshness
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres]] — November 2026 Stripe Data Pipeline Real-time PostgreSQL Sync
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors]] — November 2026 Stripe Data Pipeline PostgreSQL Troubleshooting
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-configure]] — November 2026 Configuring Stripe Data Pipeline PostgreSQL Sync
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-schema]] — November 2026 Stripe Data Pipeline PostgreSQL Sync Schema
- [[source-stripe-data-export-customizations]] — November 2026 Stripe Data Pipeline Export Customizations
- [[source-stripe-data-import-external-data-connectors-apple-app-store]] — November 2026 Stripe Apple App Store Financial Report Connector
- [[source-stripe-data-import-external-data-connectors-google-play]] — November 2026 Stripe Google Play Store External Data Connector
- [[source-stripe-data-import-external-data-connectors-s3]] — November 2026 Stripe Data Management Inbound Amazon S3 Connector

#### Data APIs and Connect analytics

- [[source-stripe-data-analytics]] — November 2026 Stripe Analytics API
- [[source-stripe-data-analytics-supported-metrics]] — November 2026 Stripe Analytics API Supported Metrics
- [[source-stripe-data-api]] — November 2026 Stripe Data API Overview
- [[source-stripe-data-api-query-runs]] — November 2026 Ad-hoc Stripe Data API Query Runs
- [[source-stripe-data-api-reports]] — November 2026 Stripe Data API Reports v2
- [[source-stripe-data-api-schemas]] — November 2026 Stripe Data API Schema Discovery
- [[source-stripe-data-api-search]] — November 2026 Stripe Data API Resource Search
- [[source-stripe-data-connect-analytical-data]] — November 2026 Stripe Connect Analytical Data Overview
- [[source-stripe-data-connect-analytical-data-financial-summary]] — November 2026 Stripe Connect Analytical Financial Summary
- [[source-stripe-data-connect-analytical-data-merchants]] — November 2026 Stripe Connect Analytical Merchants Data
- [[source-stripe-data-connect-analytical-data-payments]] — November 2026 Stripe Connect Analytical Payments Data

#### Sigma and Dashboard data analysis

- [[source-stripe-data-analyze-with-ai]] — November 2026 Analyzing Stripe Data with AI
- [[source-stripe-data-data-freshness]] — November 2026 Stripe Sigma Data Freshness
- [[source-stripe-data-how-sigma-works]] — November 2026 How Stripe Sigma Works in Dashboard
- [[source-stripe-data-migrate-queries]] — November 2026 Stripe Sigma Query Migration
- [[source-stripe-data-privy-analytical-data]] — November 2026 Stripe Privy Analytical Data
- [[source-stripe-data-query-all-fees-data]] — November 2026 Querying Stripe Itemized Fees Data
- [[source-stripe-data-query-billing-data]] — November 2026 Querying Stripe Billing Data with Sigma
- [[source-stripe-data-query-connect-data]] — November 2026 Querying Stripe Connect Data

### Stripe documentation S34

#### Sigma queries and data schemas

- [[source-stripe-data-query-disputes-and-fraud-data]] — Stripe — Query disputes and fraud data
- [[source-stripe-data-query-issuing-data]] — Stripe — Query card issuing data
- [[source-stripe-data-query-tax-data]] — Stripe — Query tax data
- [[source-stripe-data-query-transactions]] — Stripe — Query transactional data
- [[source-stripe-data-schedule-queries]] — Stripe — Schedule Sigma queries
- [[source-stripe-data-sigma-organizations]] — Stripe — Query organization accounts with Sigma
- [[source-stripe-data-write-queries]] — Stripe — Write Sigma queries

#### Developer tools and API behavior

- [[source-stripe-directory]] — Stripe Directory

#### Disputes and fraud prevention

- [[source-stripe-disputes-arbitration]] — Stripe — Manage disputes through pre-arbitration and arbitration

#### Events and webhook delivery

- [[source-stripe-event-destinations-eventbridge]] — Stripe — Send events to Amazon EventBridge
- [[source-stripe-event-destinations-eventgrid]] — Stripe — Send events to Azure Event Grid
- [[source-stripe-events-how-events-work]] — Stripe — How events work
- [[source-stripe-events-manage-webhook-endpoints]] — Stripe — Manage webhook endpoints
- [[source-stripe-events-set-up-events]] — Stripe — Set up events

#### Workflows and Stripe App extensions

- [[source-stripe-extensibility-terminal-for-pos-partners]] — Stripe Terminal for POS and PMS partners
- [[source-stripe-extensions-custom-actions-build-with-remote-function]] — Stripe Workflows — Build a custom action with a remote function
- [[source-stripe-extensions-custom-actions-build-with-script]] — Stripe Workflows — Build a custom action with a script
- [[source-stripe-extensions-custom-actions-how-custom-actions-work]] — Stripe Workflows — How custom actions work
- [[source-stripe-extensions-handle-errors]] — Stripe — Handle script endpoint fetch errors
- [[source-stripe-extensions-how-extensions-work]] — Stripe — How extensions work
- [[source-stripe-extensions-invoke-endpoints]] — Stripe — Invoke endpoints from a script
- [[source-stripe-extensions-manage-extension-lifecycle]] — Stripe — Deprecate and archive extensions
- [[source-stripe-extensions-scripts-build-prorations-extension]] — Stripe Billing — Create a prorations extension with a script
- [[source-stripe-extensions-scripts-define-config-and-schemas]] — Stripe — Define extension configuration, custom input and output

#### Financial Connections

- [[source-stripe-financial-connections]] — Stripe Financial Connections
- [[source-stripe-financial-connections-ach-direct-debit-payments]] — Stripe Financial Connections for ACH Direct Debit
- [[source-stripe-financial-connections-agents-financial-insights]] — Stripe Financial Connections — Financial insights for agents
- [[source-stripe-financial-connections-balances]] — Stripe Financial Connections — Account balances
- [[source-stripe-financial-connections-deployment-checklist]] — Stripe Financial Connections — Web deployment checklist
- [[source-stripe-financial-connections-fundamentals]] — Stripe Financial Connections Fundamentals
- [[source-stripe-financial-connections-inactive-accounts]] — Stripe Financial Connections Inactive Accounts
- [[source-stripe-financial-connections-ownership]] — Stripe Financial Connections Account Ownership
- [[source-stripe-financial-connections-ownership-match]] — Stripe Financial Connections Ownership Match
- [[source-stripe-financial-connections-pre-collected-consent]] — Stripe Financial Connections Pre-Collected Consent
- [[source-stripe-financial-connections-relink]] — Stripe Financial Connections Relink
- [[source-stripe-financial-connections-relink-api-data-products]] — Stripe Financial Connections Relink for Data Products
- [[source-stripe-financial-connections-relink-api-payments-or-payouts]] — Stripe Financial Connections Relink for Payments or Payouts
- [[source-stripe-financial-connections-relink-hosted]] — Stripe Financial Connections Hosted Relink
- [[source-stripe-financial-connections-testing]] — Stripe Financial Connections Testing
- [[source-stripe-financial-connections-transactions]] — Stripe Financial Connections Transactions
- [[source-stripe-financial-connections-use-cases]] — Stripe Financial Connections Use Cases

#### Accounts and organizations

- [[source-stripe-get-started-account-add-funds]] — Stripe Add Funds to Your Balance
- [[source-stripe-get-started-account-branding]] — Stripe Account Branding
- [[source-stripe-get-started-account-checklist]] — Stripe Account Checklist
- [[source-stripe-get-started-account-email-domain]] — Stripe Customer Email Domain
- [[source-stripe-get-started-account-linked-external-accounts]] — Stripe Dashboard Linked External Accounts
- [[source-stripe-get-started-account-multiple-accounts]] — Stripe Multiple Separate Accounts
- [[source-stripe-get-started-account-orgs]] — Stripe Organizations Overview
- [[source-stripe-get-started-account-orgs-build]] — Stripe Build an Organization
- [[source-stripe-get-started-account-orgs-setup]] — Stripe Supported Organization Setups
- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods]] — Stripe Organization Customer and Payment Method Sharing
- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods-how-sharing-works]] — Stripe Organization Sharing Behavior
- [[source-stripe-get-started-account-orgs-sso]] — Stripe Organization-Level SSO
- [[source-stripe-get-started-account-orgs-sso-consolidation]] — Stripe Organization SSO Consolidation
- [[source-stripe-get-started-account-orgs-team]] — Stripe Organization Team Access
- [[source-stripe-get-started-account-profile]] — Stripe Account Business Profiles
- [[source-stripe-get-started-account-set-up]] — Stripe Account Setup
- [[source-stripe-get-started-account-sso]] — Stripe Account Single Sign-On
- [[source-stripe-get-started-account-sso-entra-id]] — Stripe SSO with Microsoft Entra ID
- [[source-stripe-get-started-account-sso-google-workspace]] — Stripe SSO with Google Workspace

### Stripe documentation S35

#### Account access and onboarding

- [[source-stripe-get-started-account-sso-okta]] — Stripe SSO with Okta
- [[source-stripe-get-started-account-sso-onelogin]] — Stripe SSO with OneLogin
- [[source-stripe-get-started-account-sso-other]] — Stripe SSO with a SAML Identity Provider
- [[source-stripe-get-started-account-sso-scim]] — Stripe SCIM Provisioning
- [[source-stripe-get-started-account-sso-troubleshooting]] — Troubleshoot Stripe SSO
- [[source-stripe-get-started-account-statement-descriptors]] — Stripe Account Statement Descriptors
- [[source-stripe-get-started-account-teams]] — Stripe Account Team Access
- [[source-stripe-get-started-account-teams-custom-roles]] — Stripe Custom Roles Private Preview
- [[source-stripe-get-started-account-teams-roles]] — Stripe Account User Roles
- [[source-stripe-get-started-api-request]] — Stripe First API Request and Key Scope
- [[source-stripe-get-started-checklist-website]] — Stripe Business Website Checklist

#### Payment credential migration

- [[source-stripe-get-started-data-migrations-export-file-formats]] — Stripe Migration Export File Formats
- [[source-stripe-get-started-data-migrations-map-payment-data]] — Stripe Payment Data Migration Mapping
- [[source-stripe-get-started-data-migrations-overview]] — Stripe Payment Data Migration Planning
- [[source-stripe-get-started-data-migrations-pan-export]] — Stripe Payment Data Export
- [[source-stripe-get-started-data-migrations-pan-import]] — Stripe PAN Data Import
- [[source-stripe-get-started-data-migrations-payment-method-imports]] — Stripe Payment Method Imports
- [[source-stripe-get-started-data-migrations-supplementary-data]] — Stripe Supplementary Migration Data

#### Terminal setup guides

- [[source-stripe-get-started-use-cases-in-person-payments]] — Stripe Direct-Retail In-Person Payments

#### Stripe Invoicing guides

- [[source-stripe-get-started-use-cases-invoices]] — Stripe Dashboard Invoicing Use Case
- [[source-stripe-invoicing-ach-direct-debit]] — November 2026 invoicing with ACH Direct Debit
- [[source-stripe-invoicing-apply-payments]] — November 2026 applying payments to a Stripe invoice
- [[source-stripe-invoicing-australia-invoicing]] — November 2026 Stripe invoicing in Australia
- [[source-stripe-invoicing-automatic-collection]] — November 2026 one-off invoice recovery
- [[source-stripe-invoicing-bank-transfer]] — November 2026 bank transfer payments for invoices
- [[source-stripe-invoicing-customize]] — November 2026 Stripe invoice customization
- [[source-stripe-invoicing-dashboard]] — November 2026 Stripe Invoicing in Dashboard
- [[source-stripe-invoicing-dashboard-credit-notes]] — November 2026 Dashboard invoice credit notes
- [[source-stripe-invoicing-dashboard-manage-invoices]] — November 2026 managing Stripe invoices in Dashboard
- [[source-stripe-invoicing-e-invoicing]] — November 2026 Stripe electronic invoicing
- [[source-stripe-invoicing-group-line-items]] — November 2026 invoice line grouping with CEL
- [[source-stripe-invoicing-hosted-invoice-page]] — November 2026 Stripe Hosted Invoice Page
- [[source-stripe-invoicing-hosted-invoice-page-scheduled-payments]] — November 2026 Hosted Invoice Page scheduled payments
- [[source-stripe-invoicing-integration]] — November 2026 manual Stripe Invoicing API integration
- [[source-stripe-invoicing-integration-automatic-advancement-collection]] — November 2026 automatic invoice advancement
- [[source-stripe-invoicing-integration-programmatic-credit-notes]] — November 2026 programmatic Stripe credit notes
- [[source-stripe-invoicing-integration-workflow-transitions]] — Stripe Invoice Workflow Transitions
- [[source-stripe-invoicing-line-item-grouping]] — Stripe Invoice Summary Items
- [[source-stripe-invoicing-multi-currency-customers]] — Stripe Multi-Currency Invoicing
- [[source-stripe-invoicing-no-code-guide]] — Stripe No-Code Invoicing
- [[source-stripe-invoicing-overview]] — Stripe Invoicing Lifecycle Overview
- [[source-stripe-invoicing-partial-payments]] — Stripe Invoice Partial Payments
- [[source-stripe-invoicing-payment-methods]] — Stripe Invoicing Payment Methods
- [[source-stripe-invoicing-send-email]] — Stripe — Send customer emails

#### Global Payouts guides

- [[source-stripe-global-payouts]] — Stripe Global Payouts Overview
- [[source-stripe-global-payouts-manage-payouts]] — Managing Stripe Global Payouts
- [[source-stripe-global-payouts-payout-methods]] — Stripe Global Payout Methods and Limits
- [[source-stripe-global-payouts-recipient-countries]] — Stripe Global Payouts Recipient Countries and Currencies
- [[source-stripe-global-payouts-recipient-creation]] — Stripe Global Payouts Recipient Creation
- [[source-stripe-global-payouts-recipient-requirements]] — Stripe Global Payouts Recipient Requirements
- [[source-stripe-global-payouts-send-money]] — Sending Stripe Global Payouts
- [[source-stripe-global-payouts-send-money-link]] — November 2026 Stripe Global Payouts to Link
- [[source-stripe-global-payouts-send-money-paper-checks]] — November 2026 Global Payouts paper checks
- [[source-stripe-global-payouts-send-money-stablecoins]] — November 2026 Global Payouts with stablecoins
- [[source-stripe-global-payouts-supplemental-pricing-information]] — November 2026 Global Payouts pricing mechanics
- [[source-stripe-global-payouts-tax-reporting]] — November 2026 US tax reporting for Global Payouts
- [[source-stripe-global-payouts-testing]] — November 2026 Stripe Global Payouts testing

#### Stripe monitoring and operations

- [[source-stripe-health-alerts]] — November 2026 Stripe health alerts

#### Stripe Identity guides

- [[source-stripe-identity]] — November 2026 Stripe Identity
- [[source-stripe-identity-access-verification-results]] — November 2026 accessing Stripe Identity verification results
- [[source-stripe-identity-before-going-live]] — November 2026 Stripe Identity production checklist
- [[source-stripe-identity-explaining-identity]] — November 2026 explaining Stripe Identity to customers
- [[source-stripe-identity-handle-verification-outcomes]] — November 2026 Stripe Identity verification outcomes
- [[source-stripe-identity-insights]] — November 2026 Stripe Identity insights
- [[source-stripe-identity-review-tools]] — November 2026 Stripe Identity review tools
- [[source-stripe-identity-use-cases]] — November 2026 Stripe Identity use cases
- [[source-stripe-identity-verification-flows]] — November 2026 Stripe Identity verification flows
- [[source-stripe-identity-verification-sessions]] — November 2026 Identity VerificationSession lifecycle

#### India payment guides

- [[source-stripe-india-accept-international-payments]] — November 2026 Stripe India international payments
- [[source-stripe-india-network-tokenization]] — November 2026 Stripe India network tokenization
- [[source-stripe-india-recurring-payments]] — November 2026 Stripe India recurring payments

### Stripe documentation S36

#### Invoice taxes

- [[source-stripe-invoicing-taxes]] — Stripe invoice taxes and filing currency
- [[source-stripe-invoicing-taxes-account-tax-ids]] — Stripe account tax IDs on invoices
- [[source-stripe-invoicing-taxes-manual-tax-amounts]] — Stripe Billing manual invoice tax amounts
- [[source-stripe-invoicing-taxes-tax-rates]] — Stripe manual Tax Rates on draft invoices

#### Stripe network infrastructure

- [[source-stripe-ips]] — Stripe domains and network address lists

#### Issuing authorization, authentication and risk

- [[source-stripe-issuing-3d-secure]] — Stripe Issuing cardholder authentication with 3D Secure
- [[source-stripe-issuing-controls-authorization-rules]] — Stripe Issuing — Authorization rules
- [[source-stripe-issuing-controls-contact-info-change-alerts]] — Stripe Issuing — Cardholder phone number change alerts
- [[source-stripe-issuing-controls-fraud-challenges]] — Stripe Issuing — Fraud challenges
- [[source-stripe-issuing-controls-issuer-app-authentications]] — Stripe Issuing — Issuer-app authentication
- [[source-stripe-issuing-controls-radar]] — Stripe Issuing — Radar controls and authorization signals
- [[source-stripe-issuing-controls-real-time-authentications]] — Stripe Issuing — Real-time authentications
- [[source-stripe-issuing-controls-real-time-authorizations]] — Stripe Issuing — Real-time authorizations
- [[source-stripe-issuing-controls-real-time-authorizations-direct-webhook-migration]] — Stripe Issuing — Migrate to direct authorization webhook responses
- [[source-stripe-issuing-controls-real-time-authorizations-quickstart]] — Stripe Issuing — Real-time authorizations quickstart
- [[source-stripe-issuing-controls-spending-controls]] — Stripe Issuing — Spending controls
- [[source-stripe-issuing-controls-token-management]] — Stripe Issuing — Network token management
- [[source-stripe-issuing-manage-fraud]] — Stripe Issuing — Manage fraud with Stripe Issuing controls and tools
- [[source-stripe-issuing-purchases-authorizations]] — Stripe Issuing — Issuing authorizations

#### Issuing funding and settlement

- [[source-stripe-issuing-adding-funds-to-your-card-program]] — Stripe Issuing card program funding options
- [[source-stripe-issuing-credit-manage-account-obligations]] — Stripe Issuing — Manage connected-account obligations
- [[source-stripe-issuing-credit-available-credit]] — Stripe Issuing — Available credit and flow of funds
- [[source-stripe-issuing-credit-obligation-adjustments]] — Stripe Issuing — Obligation amounts, transactions, and adjustments
- [[source-stripe-issuing-funding-balance]] — Stripe Issuing — Issuing balance funding
- [[source-stripe-issuing-funding-post-fund]] — Stripe Issuing — Postfund your integration
- [[source-stripe-issuing-funding-post-fund-with-dynamic-reserves]] — Stripe Issuing — Post-fund your integration with Dynamic Reserves

#### Issuing program setup and integrations

- [[source-stripe-issuing-agents]] — Stripe Issuing cards for agents
- [[source-stripe-issuing-agents-mcp]] — Stripe Issuing card creation with MCP
- [[source-stripe-issuing-agents-programmatic-checkout]] — Stripe Issuing programmatic checkout with a Shared Payment Token
- [[source-stripe-issuing-connect]] — Stripe Issuing Connect setup with Accounts v1
- [[source-stripe-issuing-connect-v2]] — Stripe Issuing Connect setup with Accounts v2
- [[source-stripe-issuing-connect-funding]] — Stripe Connect funding for connected-account Issuing balances
- [[source-stripe-issuing-connect-inactive-accounts-management]] — Stripe Connect Issuing inactivity offboarding and reactivation
- [[source-stripe-issuing-customer-support]] — Stripe — Customer support for Issuing and Treasury for platforms
- [[source-stripe-issuing-customize-your-program]] — Stripe Issuing — Customize your card program
- [[source-stripe-issuing-elements]] — Stripe Issuing — Using Issuing Elements
- [[source-stripe-issuing-for-your-business]] — Stripe Issuing — Issuing for your own business
- [[source-stripe-issuing-global]] — Stripe Issuing — Use Stripe Issuing in different countries
- [[source-stripe-issuing-how-issuing-works]] — Stripe Issuing — How Issuing works
- [[source-stripe-issuing-integration-guides-b2b-payments]] — Stripe Issuing — B2B payments integration guide
- [[source-stripe-issuing-integration-guides-embedded-finance]] — Stripe Issuing — Embedded Finance integration guide
- [[source-stripe-issuing-integration-guides-fleet]] — Stripe Issuing — Fleet integration guide
- [[source-stripe-issuing-issuing-watchlist]] — Stripe Issuing — Issuing watchlist
- [[source-stripe-issuing-marketing-guidance-europe-uk]] — Stripe Issuing — UK and Europe marketing guidelines
- [[source-stripe-issuing-migration-from-beta]] — Stripe Issuing — Historical beta API migration ending March 1, 2021
- [[source-stripe-issuing-processor-only-integration-guide]] — Stripe Issuing — Integrate processor-only Issuing
- [[source-stripe-issuing-processor-only-issuing]] — Stripe Issuing — Processor-only Issuing
- [[source-stripe-issuing-purchases-atm-usage]] — Stripe Issuing — Use cards at automated teller machines (ATMs)

#### Issuing stablecoin cards

- [[source-stripe-issuing-bridge-stablecoin-cards]] — Stripe Issuing stablecoin-backed cards with Bridge
- [[source-stripe-issuing-bridge-stablecoin-cards-contract-security]] — Stripe Issuing stablecoin card contract architecture and security
- [[source-stripe-issuing-bridge-stablecoin-cards-hold-details]] — Stripe stablecoin-backed Issuing authorization holds for reserves and fees
- [[source-stripe-issuing-bridge-stablecoin-cards-noncustodial-wallets]] — Stripe Issuing non-custodial wallet approvals with Bridge

#### Issuing physical cards and fulfillment

- [[source-stripe-issuing-cards-artwork-templates]] — Stripe Issuing artwork templates and print specifications
- [[source-stripe-issuing-cards-choose-bundle]] — Stripe Issuing standard and custom physical bundles
- [[source-stripe-issuing-cards-physical]] — Stripe Issuing physical cards and launch options
- [[source-stripe-issuing-cards-physical-address-validation]] — Stripe Issuing physical card shipping address validation
- [[source-stripe-issuing-cards-physical-card-bundle-selections]] — Stripe Issuing custom card bundle design selections
- [[source-stripe-issuing-cards-physical-order-custom-bundle]] — Stripe Issuing custom physical bundle ordering
- [[source-stripe-issuing-cards-physical-ship-cards]] — Stripe Issuing physical card shipping and bulk fulfillment
- [[source-stripe-issuing-program-management]] — Stripe Issuing — Program management

#### Issuing cardholders and cards

- [[source-stripe-issuing-cards-create-payment-method]] — Stripe PaymentMethod creation from an Issuing Card
- [[source-stripe-issuing-cards-pin-management]] — Stripe Issuing card PIN management
- [[source-stripe-issuing-cards-virtual]] — Stripe Issuing virtual card creation and credential access
- [[source-stripe-issuing-connect-cardholders-and-cards]] — Stripe Issuing Connect Cardholders and Cards
- [[source-stripe-issuing-connect-cardholders-controls]] — Stripe Issuing Connect Cardholder review and validation controls

#### Issuing consumer credit and compliance

- [[source-stripe-issuing-commercial-compliance]] — Stripe US commercial Issuing and Treasury for platforms compliance guidance
- [[source-stripe-issuing-consumer-compliance]] — Stripe Issuing — Consumer Card Issuing marketing, design, and compliance guidelines
- [[source-stripe-issuing-consumer-issuing]] — Stripe Issuing — Consumer Credit Issuing private-preview overview
- [[source-stripe-issuing-consumer-issuing-data-schema]] — Stripe Issuing — Consumer Credit Issuing data schema
- [[source-stripe-issuing-consumer-issuing-email-configuration]] — Stripe Issuing — Consumer Credit Issuing email configuration
- [[source-stripe-issuing-consumer-issuing-how-it-works]] — Stripe Issuing — How Consumer Credit Issuing works
- [[source-stripe-issuing-consumer-issuing-integrate]] — Stripe Issuing — Integrate Consumer Credit Issuing
- [[source-stripe-issuing-consumer-issuing-onboarding]] — Stripe Issuing — Handle Consumer Credit Issuing onboarding
- [[source-stripe-issuing-consumer-issuing-spv-onboarding]] — Stripe Issuing — Consumer Credit Issuing Special Purpose Vehicle setup
- [[source-stripe-issuing-consumer-issuing-webhooks]] — Stripe Issuing — Consumer Credit Issuing webhook events
- [[source-stripe-issuing-consumer-prepaid-debit-cards]] — Stripe Issuing — Consumer prepaid debit cards
- [[source-stripe-issuing-credit]] — Stripe Issuing — Issuing Credit private-preview overview
- [[source-stripe-issuing-credit-connect-credit-setup]] — Stripe Issuing — Set up credit for connected accounts
- [[source-stripe-issuing-credit-manage-credit-terms]] — Stripe Issuing — Manage connected-account credit terms
- [[source-stripe-issuing-credit-report-credit-decisions-and-manage-aans]] — Stripe Issuing — Report credit decisions and manage adverse action notices
- [[source-stripe-issuing-credit-report-required-regulatory-data-for-credit-decisions]] — Stripe Issuing — Report regulatory data for credit decisions
- [[source-stripe-issuing-credit-test-credit]] — Stripe Issuing — Test an Issuing Credit integration

#### Issuing disputes

- [[source-stripe-issuing-dispute-settlement-details]] — Stripe Issuing — Dispute Settlement Details

### Stripe documentation S37

#### Issuing disputes

- [[source-stripe-issuing-purchases-disputes]] — Stripe Issuing — Dispute captured card transactions
- [[source-stripe-issuing-purchases-disputes-dispute-reasons]] — Stripe Issuing — Dispute reasons and evidence
- [[source-stripe-issuing-purchases-disputes-fraud-liability]] — Stripe Issuing — Platform fraud liability debits
- [[source-stripe-issuing-purchases-disputes-how-to-submit]] — Stripe Issuing — Create, submit and track disputes
- [[source-stripe-issuing-purchases-disputes-provisional-credits]] — Stripe Issuing — UK and EU dispute provisional credits

#### Issuing authorization, authentication and risk

- [[source-stripe-issuing-purchases-transactions]] — Stripe Issuing — Capture, refund and reconcile transactions

#### Issuing funding and settlement

- [[source-stripe-issuing-settlements]] — Stripe Issuing — Direct network settlement and reconciliation

#### Issuing stablecoin cards

- [[source-stripe-issuing-stablecoin-cards]] — Stripe Issuing — Stablecoin-backed card funding and availability
- [[source-stripe-issuing-stablecoin-cards-for-financial-accounts]] — Stripe Issuing — Stablecoin-backed cards for financial accounts
- [[source-stripe-issuing-stablecoin-cards-authorizations]] — Stripe Issuing — Stablecoin card authorizations and webhooks
- [[source-stripe-issuing-stablecoin-cards-funding-strategies]] — Stripe Issuing — Funding strategies for stablecoin-backed cards
- [[source-stripe-issuing-stablecoin-cards-manage]] — Stripe Issuing — Manage a stablecoin-backed card program
- [[source-stripe-issuing-stablecoin-cards-onboarding]] — Stripe Issuing — Onboard and launch a stablecoin-backed card program
- [[source-stripe-issuing-stablecoin-cards-spending-restrictions]] — Stripe Issuing — Stablecoin card spending restrictions
- [[source-stripe-issuing-stablecoin-cards-testing]] — Stripe Issuing — Test stablecoin-backed cards

#### Stripe.js and Checkout client references

- [[source-stripe-js]] — Stripe.js browser reference
- [[source-stripe-js-appendix-payment-response]] — Stripe.js PaymentRequest PaymentResponse
- [[source-stripe-js-appendix-update-details]] — Stripe.js PaymentRequest UpdateDetails
- [[source-stripe-js-confirmation-tokens]] — Stripe.js Confirmation Tokens
- [[source-stripe-js-confirmation-tokens-create-confirmation-token]] — Stripe.js Create a ConfirmationToken with Elements
- [[source-stripe-js-custom-checkout]] — Stripe.js Checkout Sessions browser SDK reference
- [[source-stripe-js-custom-checkout-confirm]] — Stripe.js Confirm the Checkout Session
- [[source-stripe-js-custom-checkout-create-payment-element]] — Stripe.js Create a Payment Element with Checkout Sessions
- [[source-stripe-js-custom-checkout-session-object]] — Stripe.js Custom Checkout Session object
- [[source-stripe-js-custom-checkout-update-business-name]] — Stripe.js Update the Checkout Customer's business name

### Stripe documentation S38

#### Stripe.js browser API references

- [[source-stripe-js-elements-object]] — Stripe.js Elements object
- [[source-stripe-js-elements-object-create-payment-element]] — Stripe.js ordinary Payment Element factory
- [[source-stripe-js-payment-intents]] — Stripe.js browser Payment Intents

- [[source-stripe-ach-nacha-compliance]] — Nacha Compliance for Online Consumer Purchases

### Stripe documentation S39

#### Stripe.js React and SetupIntent references

- [[source-stripe-js-react-stripe-js]] — Stripe.js — React Stripe.js reference
- [[source-stripe-js-setup-intents]] — Stripe.js — Setup Intents

### Stripe documentation S40

#### Stripe.js and SetupIntents

- [[source-stripe-js-setup-intents-confirm-cashapp-setup]] — Confirm a Cash App Pay setup with Stripe.js
- [[source-stripe-js-setup-intents-confirm-ideal-setup]] — Confirm iDEAL setup
- [[source-stripe-js-setup-intents-confirm-klarna-setup]] — Confirm a Klarna setup
- [[source-stripe-js-setup-intents-confirm-paypal-setup]] — Stripe.js — Confirm a PayPal setup
- [[source-stripe-js-setup-intents-confirm-payto-setup]] — Confirm a PayTo setup
- [[source-stripe-js-setup-intents-confirm-sepa-debit-setup]] — Confirm SEPA Debit setup
- [[source-stripe-js-setup-intents-confirm-setup]] — Stripe.js — Confirm a setup
- [[source-stripe-js-setup-intents-confirm-sofort-setup]] — Confirm Sofort setup
- [[source-stripe-js-setup-intents-confirm-twint-setup]] — Stripe.js — Confirm TWINT setup
- [[source-stripe-js-setup-intents-confirm-us-bank-account-setup]] — Confirm an ACH Direct Debit setup
- [[source-stripe-js-setup-intents-verify-microdeposits-for-setup]] — Stripe.js — Verify with micro-deposits for setup

#### API keys and permissions

- [[source-stripe-keys]] — API Keys and Dashboard Key Management
- [[source-stripe-keys-best-practices]] — Best practices for managing secret API keys
- [[source-stripe-keys-managed-api-keys]] — Managed API keys
- [[source-stripe-keys-organization-api-keys]] — Organization API keys
- [[source-stripe-keys-permissions-reference]] — API permissions reference
- [[source-stripe-keys-restricted-api-keys]] — Restricted API keys

#### Developer and platform guides

- [[source-stripe-localization]] — Localization
- [[source-stripe-managed-support]] — Managed Support
- [[source-stripe-mcp]] — Model Context Protocol (MCP) Server for AI Agents
- [[source-stripe-metadata-use-cases]] — Metadata use cases
- [[source-stripe-mobile-android-sources]] — Getting started with Sources in the Android SDK (deprecated)
- [[source-stripe-mobile-ios-sources]] — Getting started with Sources in the iOS SDK (deprecated)
- [[source-stripe-money-management]] — Money management
- [[source-stripe-network-sponsor-reporting]] — Network sponsor reporting
- [[source-stripe-payments]] — Payments Overview

#### Payment methods and account balances

- [[source-stripe-masterpass]] — [Deprecated] Masterpass guide
- [[source-stripe-open-banking]] — Open banking support
- [[source-stripe-payment-links-post-payment]] — After a payment link payment
- [[source-stripe-payments-ach-direct-debit-blocked-bank-accounts]] — Blocked bank accounts
- [[source-stripe-payments-aeon-pay]] — AEON Pay payments
- [[source-stripe-payments-au-pay]] — au PAY payments
- [[source-stripe-payments-bacs-debit-email-customization]] — Bacs Direct Debit email notification requirements
- [[source-stripe-payments-bacs-debit-export-data]] — Export Bacs data from Stripe
- [[source-stripe-payments-bacs-debit-mandate-collection-requirements]] — Requirements for online Bacs Direct Debit mandate collection
- [[source-stripe-payments-bacs-debit-save-bank-details]] — Save Bacs Direct Debit bank details
- [[source-stripe-payments-balances]] — Balances and settlement time
- [[source-stripe-payments-blik-recurring-payments]] — BLIK recurring payments

#### No-code workflows

- [[source-stripe-no-code]] — No-code options for using Stripe
- [[source-stripe-no-code-customer-portal]] — Set up the no-code customer portal
- [[source-stripe-no-code-get-started]] — Design a no-code integration
- [[source-stripe-no-code-in-person]] — Accept in-person payments without writing code
- [[source-stripe-no-code-invoices]] — Use invoices without code
- [[source-stripe-no-code-payment-links]] — Create Payment Links
- [[source-stripe-no-code-payout]] — Pay Out to People Without Code
- [[source-stripe-no-code-quotes]] — Send quotes
- [[source-stripe-no-code-subscriptions]] — Create and Manage Subscriptions Without Code

#### Partner Ecosystem

- [[source-stripe-partners]] — Partner Ecosystem
- [[source-stripe-partners-apps]] — Apps partners
- [[source-stripe-partners-payment-methods]] — Payment method partners
- [[source-stripe-partners-platforms]] — SaaS platform partners
- [[source-stripe-partners-services]] — Services partners
- [[source-stripe-partners-training-and-certification]] — Certification and training for partners

#### Authentication

- [[source-stripe-payments-3d-secure]] — 3D Secure authentication
- [[source-stripe-payments-3d-secure-data-only]] — Data Only 3D Secure
- [[source-stripe-payments-3d-secure-japan-exemptions]] — Japan 3DS mandate exemptions
- [[source-stripe-payments-3d-secure-standalone-3d-secure-3ri]] — Authenticate without cardholder present (3RI)

#### Checkout and payment integrations

- [[source-stripe-payments-accept-a-payment-intent-first]] — Create a PaymentIntent before collecting payment details
- [[source-stripe-payments-accept-a-payment-variant-66e2b44856]] — Accept a Payment with a Full Embedded Checkout Page
- [[source-stripe-payments-accept-a-payment-variant-4a413a7044]] — Accept a Payment with the Payment Element and Checkout Sessions
- [[source-stripe-payments-accept-a-payment-variant-28eac89300]] — Accept a Payment with PaymentSheet for Android
- [[source-stripe-payments-accept-a-payment-variant-ddefdc6c31]] — Accept a Payment with PaymentSheet on iOS
- [[source-stripe-payments-accept-a-payment-variant-bd83b80120]] — Accept a Payment with React Native PaymentSheet
- [[source-stripe-payments-advanced-collect-names]] — Collect customer names with Checkout Elements
- [[source-stripe-payments-advanced-surcharge]] — Collect automatic surcharges with Checkout Sessions and the Payment Element
- [[source-stripe-payments-build-a-two-step-confirmation-legacy]] — Build Two-Step Confirmation (Legacy)
- [[source-stripe-payments-card-element]] — Card Element quickstart (deprecated)
- [[source-stripe-payments-cards-save-and-reuse]] — Save a card and charge it later
- [[source-stripe-payments-checkout-studio]] — Checkout studio

#### Payments analytics

- [[source-stripe-payments-analytics]] — Payments analytics
- [[source-stripe-payments-analytics-acceptance]] — Acceptance analytics
- [[source-stripe-payments-analytics-authentication]] — Authentication analytics
- [[source-stripe-payments-analytics-disputes]] — Disputes analytics
- [[source-stripe-payments-analytics-payment-methods]] — Payment methods analytics

### Stripe documentation S41

#### Checkout and subscriptions

- [[source-stripe-payments-checkout-client]] — Deprecated client-only Checkout for one-time payments
- [[source-stripe-payments-checkout-cross-sells]] — Cross-sells in Checkout
- [[source-stripe-payments-checkout-fee-coverage]] — Let donors help cover processing fees
- [[source-stripe-payments-checkout-metronome-credit-purchases]] — Sell prepaid usage credits with Checkout
- [[source-stripe-payments-checkout-migrating-prices]] — Checkout prices migration guide
- [[source-stripe-payments-checkout-migration]] — Checkout migration guide
- [[source-stripe-payments-checkout-multi-page-checkout]] — Build a multi-page checkout
- [[source-stripe-payments-checkout-subscriptions-update-payment-details]] — Update subscription payment details with Checkout
- [[source-stripe-payments-checkout-surcharge-automatic-surcharge]] — Collect automatic surcharges with Checkout Sessions
- [[source-stripe-payments-checkout-trial-offers]] — Use Trial Offers with Checkout

#### Currencies and bank transfers

- [[source-stripe-payments-currencies-settlement-payouts]] — Settle in additional currencies
- [[source-stripe-payments-customer-balance-ach-ct-automigration]] — Deprecated automatic migration from ACH Credit Transfers to Bank Transfers
- [[source-stripe-payments-customer-balance-direct-sepa-ct-sources-migration]] — Deprecated direct SEPA Credit Transfer migration to EUR bank transfers
- [[source-stripe-payments-customer-balance-direct-sources-migration]] — Deprecated direct ACH Credit Transfers migration to USD bank transfers
- [[source-stripe-payments-customer-balance-invoicing-migration]] — Migrating from ACH Credit Transfers to USD bank transfers with Invoicing or Billing (deprecated)
- [[source-stripe-payments-customer-balance-invoicing-sepa-ct-migration]] — Migrate from SEPA Credit Transfers to EUR bank transfers with Invoicing or Billing
- [[source-stripe-payments-customer-balance-migrating-from-sepa-credit-transfer]] — Deprecated migration from Sources-based SEPA Credit Transfer to EUR bank transfers
- [[source-stripe-payments-customer-balance-migrating-from-sources]] — Migrating Sources-based ACH Credit Transfers to USD Bank Transfers (deprecated)
- [[source-stripe-payments-customer-balance-sepa-ct-connect-migration]] — Deprecated EUR Bank Transfers migration guide for Standard Connect accounts
- [[source-stripe-payments-customer-balance-standard-connect-migration]] — Deprecated Standard Connect migration from ACH Credit Transfers to USD Bank Transfers

#### Payment methods

- [[source-stripe-payments-d-barai]] — d-Barai payments and early access
- [[source-stripe-payments-giropay]] — giropay payments (deprecated)
- [[source-stripe-payments-gopay]] — GoPay payments
- [[source-stripe-payments-link-instant-bank-payments-disputed-payments]] — Disputed Instant Bank Payments
- [[source-stripe-payments-meal-vouchers-fr-meal-vouchers-set-up-restaurant-api]] — Set up a restaurant for French meal vouchers with the Payment Locations API
- [[source-stripe-payments-merpay]] — Merpay payments and early access

#### Authentication and integration guides

- [[source-stripe-payments-electronic-commerce-indicator]] — Electronic Commerce Indicator on Card Payments
- [[source-stripe-payments-elements-build-a-payment-page]] — Build a payment page with multiple Elements
- [[source-stripe-payments-external-payment-methods]] — External payment methods in the Payment Element (deprecated)
- [[source-stripe-payments-flexible-payments]] — Flexible payment scenarios

#### Gift cards

- [[source-stripe-payments-gift-cards]] — Gift card payments
- [[source-stripe-payments-gift-cards-decline-codes]] — Gift card decline codes
- [[source-stripe-payments-gift-cards-operations]] — Non-payment operations for gift cards

#### Machine payments

- [[source-stripe-payments-machine-mpp-collect-customer-information]] — Collect customer information for machine payments
- [[source-stripe-payments-machine-mpp-sessions]] — Accept streaming payments with MPP sessions on Tempo

### Stripe documentation S42

#### Mobile payments

- [[source-stripe-payments-mobile-embedded-tap-to-add]] — Tap to Add Your Card for Payment Element
- [[source-stripe-payments-mobile-migrating-to-mobile-payment-element-from-basic-integration]] — Migrate from the Basic Integration to the Payment Sheet
- [[source-stripe-payments-mobile-quickstart]] — Build a mobile checkout with PaymentIntents and PaymentSheet
- [[source-stripe-payments-mobile-tap-to-add]] — Tap to Add Your Card for Payment Sheet

#### Payment methods

- [[source-stripe-payments-momo]] — MoMo payments
- [[source-stripe-payments-mx-bank-transfers]] — Mexico bank transfer payments
- [[source-stripe-payments-payto-use-au-becs-customer-details-to-set-up-payto-agreements]] — Use existing AU BECS customer details to set up PayTo agreements
- [[source-stripe-payments-qris]] — QRIS payments
- [[source-stripe-payments-rakuten-pay]] — Rakuten Pay payments and early access
- [[source-stripe-payments-sofort-replace]] — Remove and replace SOFORT in your integration
- [[source-stripe-payments-sources-credit-transfers]] — Credit transfers through the deprecated Sources API
- [[source-stripe-payments-unionpay]] — UnionPay card payments and Apple Pay on the web

#### Payment integrations

- [[source-stripe-payments-payment-methods-migrate-from-legacy-cards-sources]] — Migrate card payments from the legacy Cards or Sources APIs

#### Payouts, reporting and integration planning

- [[source-stripe-plan-integration-get-started-reporting-reconciliation]] — Reporting and reconciliation
- [[source-stripe-plan-integration-get-started-server-side-integration]] — Server-side integration

#### Privacy and redaction

- [[source-stripe-privacy-deletion-requests]] — Handling customer deletion requests
- [[source-stripe-privacy-redaction]] — Redact personal data
- [[source-stripe-privacy-redaction-integration]] — Redaction API integration guide
- [[source-stripe-privacy-redaction-example]] — Complete a redaction job

#### Projects and provisioning

- [[source-stripe-projects-facilitator-countries]] — Projects facilitator countries and indirect tax responsibilities
- [[source-stripe-projects-provider-intake]] — Provider intake for Stripe Projects
- [[source-stripe-projects-templates]] — Create a build template
- [[source-stripe-provisioning]] — Integrate the Provisioning API into your platform

#### Products, integration guides and quotes

- [[source-stripe-quotes]] — How quotes work
- [[source-stripe-quotes-clone]] — Renegotiate a quote

#### Radar

- [[source-stripe-radar-account-farming]] — Radar account farming prevention
- [[source-stripe-radar-account-fraud-prevention]] — Radar account fraud prevention for Connect platforms
- [[source-stripe-radar-account-security-events]] — Radar account security event reporting
- [[source-stripe-radar-customer-abuse-prevention]] — Radar customer abuse prevention
- [[source-stripe-radar-customer-account-activity]] — Radar customer account activity
- [[source-stripe-radar-customer-labeling]] — Radar Customer Labeling
- [[source-stripe-radar-customer-risk]] — Radar customer risk
- [[source-stripe-radar-payment-delinquency-exposure]] — Radar payment delinquency exposure
- [[source-stripe-radar-refund-abuse]] — Radar refund abuse prevention

### Stripe documentation S43

#### API operations

- [[source-stripe-rate-limits]] — API rate limits, concurrency and read allocations
- [[source-stripe-release-phases]] — Product release phases
- [[source-stripe-search]] — API Search query language and limitations

#### Financial reports and analytics

- [[source-stripe-reports-activity-breakdown]] — Activity breakdown
- [[source-stripe-reports-all-fees]] — Fees report
- [[source-stripe-reports-api]] — How the Reports API works
- [[source-stripe-reports-balance]] — Balance summary report
- [[source-stripe-reports-balance-transaction-types]] — Balance transaction types
- [[source-stripe-reports-marketing-analytics]] — Marketing analytics
- [[source-stripe-reports-metadata]] — Create custom columns using metadata
- [[source-stripe-reports-multiple-accounts]] — Reports for multiple accounts
- [[source-stripe-reports-options]] — Financial report configuration options
- [[source-stripe-reports-payout-reconciliation]] — Payout reconciliation report
- [[source-stripe-reports-report-types-balance]] — Balance report parameters and CSV schemas
- [[source-stripe-reports-report-types-commerce]] — Commerce report
- [[source-stripe-reports-report-types-connect]] — Connect financial report types and CSV reconciliation
- [[source-stripe-reports-report-types-fees]] — Fees report schema and parameters
- [[source-stripe-reports-report-types-financial-accounts]] — Financial account report
- [[source-stripe-reports-report-types-payout-reconciliation]] — Payout reconciliation report schemas and parameters
- [[source-stripe-reports-report-types-tax]] — Tax report parameters and CSV schemas
- [[source-stripe-reports-reporting-categories]] — Reporting categories and types
- [[source-stripe-reports-reserves]] — Reserve releases report
- [[source-stripe-reports-select-a-report]] — How to select a financial report
- [[source-stripe-reports-v2-api]] — Deprecated Reports API v2 guide
- [[source-stripe-reports-v2-api-supported-reports]] — Deprecated v2 Reporting API supported reports

#### Revenue Recognition methods and settings

- [[source-stripe-revenue-recognition-activity-logs]] — Review Revenue Recognition activity
- [[source-stripe-revenue-recognition-api]] — Revenue Recognition API
- [[source-stripe-revenue-recognition-chart-of-accounts]] — Revenue Recognition chart of accounts mapping
- [[source-stripe-revenue-recognition-chart-of-accounts-bulk-account-mappings]] — Bulk account mapping
- [[source-stripe-revenue-recognition-connect]] — Revenue Recognition for Connect platforms
- [[source-stripe-revenue-recognition-connect-charges-transfers]] — Revenue Recognition for separate charges and transfers
- [[source-stripe-revenue-recognition-connect-destination-charges]] — Revenue Recognition for destination charges
- [[source-stripe-revenue-recognition-connect-direct-charges]] — Revenue Recognition for Connect direct charges
- [[source-stripe-revenue-recognition-data-freshness]] — Revenue Recognition data freshness
- [[source-stripe-revenue-recognition-data-reconciliation]] — Reconcile your balance with Revenue Recognition
- [[source-stripe-revenue-recognition-get-started]] — Getting started with Revenue Recognition
- [[source-stripe-revenue-recognition-invite-accountant]] — Invite your accountant to Revenue Recognition
- [[source-stripe-revenue-recognition-methodology]] — How Revenue Recognition works
- [[source-stripe-revenue-recognition-methodology-bank-transfers]] — Revenue Recognition with bank transfers
- [[source-stripe-revenue-recognition-methodology-multi-currency]] — Revenue Recognition with multiple currencies
- [[source-stripe-revenue-recognition-methodology-refunds-and-disputes]] — Revenue Recognition with refunds and disputes
- [[source-stripe-revenue-recognition-methodology-subscriptions-and-invoicing]] — Revenue Recognition with subscriptions and invoicing
- [[source-stripe-revenue-recognition-overrides]] — Revenue Recognition transaction overrides
- [[source-stripe-revenue-recognition-performance-obligations-api]] — Revenue Recognition Performance Obligations API
- [[source-stripe-revenue-recognition-revenue-settings]] — Revenue Recognition settings
- [[source-stripe-revenue-recognition-revenue-settings-accounting-period-control]] — Revenue Recognition accounting period control
- [[source-stripe-revenue-recognition-revenue-settings-examples]] — Revenue Recognition settings examples
- [[source-stripe-revenue-recognition-rules]] — Revenue Recognition rules
- [[source-stripe-revenue-recognition-rules-create-a-rule]] — Create a Revenue Recognition rule
- [[source-stripe-revenue-recognition-standalone-selling-price]] — Standalone selling prices

#### Revenue Recognition data imports

- [[source-stripe-revenue-recognition-data-import]] — Revenue Recognition data import
- [[source-stripe-revenue-recognition-data-import-apple-app-store]] — Apple App Store connector for Revenue Recognition
- [[source-stripe-revenue-recognition-data-import-error-handling]] — Revenue Recognition data import error handling
- [[source-stripe-revenue-recognition-data-import-examples]] — Revenue Recognition data import examples
- [[source-stripe-revenue-recognition-data-import-google-play]] — Connector for Google Play in Revenue Recognition
- [[source-stripe-revenue-recognition-data-import-manage-imported-data]] — Manage imported data in Revenue Recognition

#### Revenue Recognition examples

- [[source-stripe-revenue-recognition-examples]] — Revenue Recognition examples
- [[source-stripe-revenue-recognition-examples-contra]] — Revenue Recognition contra examples
- [[source-stripe-revenue-recognition-examples-credit-notes]] — Revenue Recognition credit note examples
- [[source-stripe-revenue-recognition-examples-currency]] — Revenue Recognition FX and currency examples
- [[source-stripe-revenue-recognition-examples-exclusion]] — Revenue Recognition exclusion examples
- [[source-stripe-revenue-recognition-examples-other-examples]] — Revenue Recognition examples for external payments, refunds and fees
- [[source-stripe-revenue-recognition-examples-subscriptions]] — Revenue recognition for subscriptions
- [[source-stripe-revenue-recognition-examples-tax]] — Revenue Recognition tax examples

#### Revenue Recognition reports

- [[source-stripe-revenue-recognition-reports]] — Revenue Recognition reports
- [[source-stripe-revenue-recognition-reports-accounts-receivable-aging]] — Accounts receivable aging
- [[source-stripe-revenue-recognition-reports-activity-breakdown]] — Revenue Recognition activity breakdown and AR aging drilldown
- [[source-stripe-revenue-recognition-reports-audit-numbers]] — Audit your numbers in Revenue Recognition
- [[source-stripe-revenue-recognition-reports-balance-sheet]] — Revenue Recognition balance sheet
- [[source-stripe-revenue-recognition-reports-debits-and-credits]] — Revenue Recognition debits and credits report
- [[source-stripe-revenue-recognition-reports-income-statement]] — Revenue Recognition income statement
- [[source-stripe-revenue-recognition-reports-period-summary]] — Revenue Recognition period summary
- [[source-stripe-revenue-recognition-reports-sigma-and-sdp]] — Revenue Recognition reports in Sigma and SDP
- [[source-stripe-revenue-recognition-reports-trial-balance]] — Revenue Recognition trial balance
- [[source-stripe-revenue-recognition-reports-waterfall]] — Revenue waterfall

#### Sandboxes

- [[source-stripe-sandboxes]] — Sandboxes
- [[source-stripe-sandboxes-claimable-sandboxes]] — Create claimable sandboxes for app-building platform users
- [[source-stripe-sandboxes-dashboard-manage]] — Manage sandboxes in the Dashboard
- [[source-stripe-sandboxes-dashboard-manage-access]] — Manage sandbox API keys and access
- [[source-stripe-sandboxes-dashboard-organizations]] — Manage organization sandboxes in the Dashboard
- [[source-stripe-sandboxes-dashboard-sandbox-settings]] — Sandbox settings

#### SDKs and versioning

- [[source-stripe-sdks]] — SDKs and API versioning
- [[source-stripe-sdks-community]] — Community SDKs
- [[source-stripe-sdks-ios]] — iOS SDK payment UI options
- [[source-stripe-sdks-mobile-sdk-versioning]] — Mobile SDK versioning and support policy
- [[source-stripe-sdks-react-native]] — React Native SDK payment UI options
- [[source-stripe-sdks-server-side]] — Introduction to server-side SDKs
- [[source-stripe-sdks-stripejs-esmodule]] — ES Module Stripe.js SDK installation and initialization
- [[source-stripe-sdks-stripejs-testing-assistant]] — Stripe.js testing assistant
- [[source-stripe-sdks-stripejs-versioning]] — Stripe.js versioning and support policy
- [[source-stripe-sdks-versioning]] — How SDK versioning works

### Stripe documentation S44

#### Security, identity, risk and agent tools

- [[source-stripe-security]] — Security at Stripe
- [[source-stripe-security-guide]] — Integration security guide
- [[source-stripe-security-python-client-pgp-key]] — Python client library PGP key
- [[source-stripe-service-principals]] — Service principals
- [[source-stripe-signals]] — Signals
- [[source-stripe-skills]] — Skills for agents

#### Legacy payment methods with Sources

- [[source-stripe-sources-alipay]] — Alipay payments with Sources
- [[source-stripe-sources-bancontact]] — Bancontact payments with Sources
- [[source-stripe-sources-best-practices]] — Best practices for using Sources (deprecated)
- [[source-stripe-sources-connect]] — Connect platforms using the Sources API (deprecated)
- [[source-stripe-sources-customers]] — Sources and customers (deprecated)
- [[source-stripe-sources-giropay]] — Deprecated giropay payments with Sources
- [[source-stripe-sources-ideal]] — iDEAL payments with Sources
- [[source-stripe-sources-multibanco]] — Multibanco payments with Sources (deprecated)
- [[source-stripe-sources-p24]] — Deprecated Przelewy24 payments with Sources
- [[source-stripe-sources-sepa-credit-transfer]] — SEPA Credit Transfer payments with Sources (deprecated)
- [[source-stripe-sources-sepa-debit]] — SEPA Direct Debit payments with Sources
- [[source-stripe-sources-wechat-pay]] — WeChat Pay payments with Sources (deprecated)

#### Stablecoins and crypto

- [[source-stripe-stablecoins]] — Stablecoins and crypto
- [[source-stripe-stablecoins-availability]] — Supported stablecoin and crypto assets and networks
- [[source-stripe-stablecoins-concepts]] — Key stablecoin concepts
- [[source-stripe-stablecoins-ecosystem]] — Stablecoin ecosystem
- [[source-stripe-stablecoins-ecosystem-bridge]] — Stablecoin orchestration with Bridge
- [[source-stripe-stablecoins-ecosystem-ousd]] — Open USD (OUSD)
- [[source-stripe-stablecoins-ecosystem-privy]] — Wallet infrastructure with Privy
- [[source-stripe-stablecoins-ecosystem-tempo]] — Tempo blockchain for stablecoin payments
- [[source-stripe-stablecoins-hold]] — Hold and manage stablecoins
- [[source-stripe-stablecoins-use-cases]] — Stablecoin use cases

#### Standalone fee reporting

- [[source-stripe-standalone-fees]] — Standalone fees and reconciliation

#### Stripe Apps development and distribution

- [[source-stripe-apps]] — Apps overview and distribution options
- [[source-stripe-apps-analytics]] — App analytics for public marketplace apps
- [[source-stripe-apps-api-authentication]] — API authentication methods for Stripe Apps
- [[source-stripe-apps-api-authentication-managed-api-keys]] — Managed API keys for app developers
- [[source-stripe-apps-api-authentication-oauth]] — OAuth 2.0 authentication for Stripe Apps
- [[source-stripe-apps-api-authentication-rak]] — Restricted API key authentication for Stripe Apps
- [[source-stripe-apps-build-backend]] — Add server-side logic to Stripe Apps
- [[source-stripe-apps-create-app]] — Getting started with Stripe Apps
- [[source-stripe-apps-distribution-options]] — Apps distribution options

#### Stripe Apps views and UI components

- [[source-stripe-apps-app-settings]] — Add an app settings page
- [[source-stripe-apps-build-ui]] — Build a UI for Stripe Apps
- [[source-stripe-apps-component-hierarchy-constraints]] — Apps component hierarchy constraints
- [[source-stripe-apps-component-prop-validation]] — Component prop validation
- [[source-stripe-apps-components]] — Apps UI components
- [[source-stripe-apps-deep-links]] — Add deep links to Dashboard apps
- [[source-stripe-apps-design]] — Design your app

#### Embedded Stripe Apps

- [[source-stripe-apps-embedded-apps]] — Embedded Stripe Apps integration guide
- [[source-stripe-apps-embedded-apps-accounting-integrations]] — Embedded accounting software integrations for QuickBooks Online and Xero

### Stripe documentation S45

#### Stripe Apps development and distribution

- [[source-stripe-apps-embedded-apps-marketing-integrations]] — Embedded marketing integrations with Mailchimp
- [[source-stripe-apps-enable-local-network-access]] — Enable local network access for app preview
- [[source-stripe-apps-enable-sandbox-support]] — Enable sandbox support for your public app
- [[source-stripe-apps-events]] — Apps webhook events and local testing
- [[source-stripe-apps-handling-modes]] — Handling app installation modes and sandbox webhooks
- [[source-stripe-apps-how-stripe-apps-work]] — How Stripe Apps work
- [[source-stripe-apps-install-links]] — Using install links for public apps
- [[source-stripe-apps-migrate-connect-extension]] — Migrate a Connect extension to Stripe Apps
- [[source-stripe-apps-plugins-decide-migration]] — Migrating a plugin to Stripe Apps or Stripe Connect
- [[source-stripe-apps-plugins-oauth]] — Migrate a plugin to an OAuth 2.0 app
- [[source-stripe-apps-plugins-rak]] — Migrate a plugin to a restricted API key app
- [[source-stripe-apps-post-install-actions]] — Enable post-install actions and configurations
- [[source-stripe-apps-promote-app]] — Promote your app
- [[source-stripe-apps-publish-app]] — How to publish an app to the Stripe App Marketplace
- [[source-stripe-apps-reference-app-manifest]] — App manifest reference
- [[source-stripe-apps-reference-cli]] — Apps CLI reference
- [[source-stripe-apps-reference-permissions]] — Apps permissions reference
- [[source-stripe-apps-review-requirements]] — Apps quality requirements for Marketplace review
- [[source-stripe-apps-store-secrets]] — Store secret credentials and tokens in your app
- [[source-stripe-apps-test-app]] — External testing for public apps
- [[source-stripe-apps-upload-install-app]] — Upload and install your Stripe App
- [[source-stripe-apps-versions-and-releases]] — Managing app versions and releases

#### Stripe Apps views and UI extensions

- [[source-stripe-apps-experimental-ui-components]] — Experimental UI components
- [[source-stripe-apps-how-ui-extensions-work]] — How UI extensions work
- [[source-stripe-apps-in-app-analytics]] — In-app analytics and error monitoring
- [[source-stripe-apps-next-ui-components]] — Next generation UI components
- [[source-stripe-apps-onboarding]] — App onboarding in the Dashboard
- [[source-stripe-apps-pkce-oauth-flow]] — Add PKCE OAuth authorization flows to a Dashboard UI extension
- [[source-stripe-apps-reference-extensions-sdk-api]] — UI Extension SDK API reference
- [[source-stripe-apps-reference-viewports]] — Apps Dashboard viewports reference
- [[source-stripe-apps-route-descriptors]] — Navigate within the Dashboard using route descriptors
- [[source-stripe-apps-routing]] — Routing in full-page apps
- [[source-stripe-apps-style]] — Style your app
- [[source-stripe-apps-ui-extension-developer-tools]] — UI extension developer tools
- [[source-stripe-apps-ui-testing]] — Apps UI testing
- [[source-stripe-apps-upgrade-stripes-ui-extension-sdk]] — Upgrading the UI Extension SDK
- [[source-stripe-apps-using-roles-in-ui-extensions]] — Using roles in UI extensions

#### Stripe Apps interface patterns

- [[source-stripe-apps-patterns-action-buttons]] — Action buttons for Stripe Apps
- [[source-stripe-apps-patterns-additional-context]] — Additional context before sign-in for Stripe Apps
- [[source-stripe-apps-patterns-back-link]] — Back links for Stripe Apps
- [[source-stripe-apps-patterns-chart-layout]] — Chart layout for Stripe Apps
- [[source-stripe-apps-patterns-communicating-state]] — Communicating state for Stripe Apps
- [[source-stripe-apps-patterns-demo]] — Demo content for Stripe Apps
- [[source-stripe-apps-patterns-empty-state]] — Empty states for Stripe Apps
- [[source-stripe-apps-patterns-filter-controls]] — Filter controls for table rows
- [[source-stripe-apps-patterns-full-page-apps]] — Full-page apps
- [[source-stripe-apps-patterns-lists]] — Lists for Stripe Apps
- [[source-stripe-apps-patterns-loading]] — Loading patterns for Stripe Apps
- [[source-stripe-apps-patterns-onboarding-experience]] — Onboarding for Stripe Apps
- [[source-stripe-apps-patterns-progress-stepping]] — Progress stepping for Stripe Apps
- [[source-stripe-apps-patterns-redirects]] — Return users to the Dashboard after an external flow
- [[source-stripe-apps-patterns-settings-signin]] — Settings page sign-in for Stripe Apps
- [[source-stripe-apps-patterns-sign-in]] — Sign-in template for Stripe Apps
- [[source-stripe-apps-patterns-sign-out]] — Sign out for Stripe Apps
- [[source-stripe-apps-patterns-waiting-screens]] — Waiting screens for Stripe Apps

#### Developer tools, payments and reporting

- [[source-stripe-fee-credits]] — Fee credits
- [[source-stripe-reports]] — Reporting overview
- [[source-stripe-vscode]] — Visual Studio Code extension
- [[source-stripe-stripebot-crawler]] — The Stripebot web crawler
- [[source-stripe-strong-customer-authentication-connect-platforms]] — SCA migration guide for Connect platforms

#### Stripe Tax calculation, registration and filing

- [[source-stripe-tax]] — Tax compliance and payment integrations
- [[source-stripe-tax-address-resolution]] — Resolve tax addresses
- [[source-stripe-tax-ai]] — Tax for AI
- [[source-stripe-tax-calculating]] — Calculate tax
- [[source-stripe-tax-calculating-adaptive-pricing]] — Adaptive Pricing and Stripe Tax
- [[source-stripe-tax-connect]] — Using Stripe Tax with Connect
- [[source-stripe-tax-customer-locations]] — Collect customer addresses for tax calculation
- [[source-stripe-tax-digital-products]] — Tax for digital products
- [[source-stripe-tax-exemptions]] — Customer tax exemptions by jurisdiction and date
- [[source-stripe-tax-file-with-stripe]] — US sales tax filing with TaxJar
- [[source-stripe-tax-file-with-stripe-outside-us]] — Automated tax filing outside the US
- [[source-stripe-tax-file-with-taxually]] — File with Taxually
- [[source-stripe-tax-filing]] — Tax filing and remittance
- [[source-stripe-tax-how-tax-works]] — How Stripe Tax works
- [[source-stripe-tax-imports]] — Import external transactions into Stripe Tax
- [[source-stripe-tax-location-sales]] — Tax location-based sales
- [[source-stripe-tax-manual-rules-fallback]] — Manual rules as a fallback for automatic tax
- [[source-stripe-tax-monitoring]] — Tax registration threshold monitoring
- [[source-stripe-tax-off-stripe]] — Collect tax on off-Stripe payments
- [[source-stripe-tax-optional-tax-location-integration-guide]] — Tax in-person sales at a specific location

#### Stripe Tax with Checkout

- [[source-stripe-tax-checkout]] — Collect tax with Checkout
- [[source-stripe-tax-checkout-automatic-tax-default]] — Enable tax by default for Checkout Sessions
- [[source-stripe-tax-checkout-elements]] — Collect tax with Elements
- [[source-stripe-tax-checkout-page]] — Automatically collect tax with the Checkout page
- [[source-stripe-tax-checkout-tax-ids]] — Collect customer tax IDs with Checkout

#### Stripe Tax with Invoicing

- [[source-stripe-tax-invoicing-automatic-tax-default]] — Enable tax by default for invoices
- [[source-stripe-tax-invoicing-refunds]] — Refunds and credit notes on taxed invoices
- [[source-stripe-tax-invoicing-tax-ids]] — Account and customer tax IDs with Invoicing

#### Stripe Tax with Payment Intents

- [[source-stripe-tax-payment-intent]] — Tax with PaymentIntents
- [[source-stripe-tax-payment-intent-custom]] — Custom Tax API with PaymentIntents
- [[source-stripe-tax-payment-intent-simplified]] — Basic Tax API integration with PaymentIntents
- [[source-stripe-tax-payment-intent-tax-ids]] — Collect customer tax IDs with Payment Intents

### Stripe documentation S46

#### Stripe Tax settings, reports and transactions

- [[source-stripe-tax-payment-links]] — Automatically collect tax on Payment Links
- [[source-stripe-tax-physical-goods]] — Tax for physical goods
- [[source-stripe-tax-products-prices-tax-codes-tax-behavior]] — Specify product tax codes and tax behavior
- [[source-stripe-tax-registering]] — Register for sales tax, VAT, and GST
- [[source-stripe-tax-remittance]] — How tax remittance works
- [[source-stripe-tax-reports]] — Tax reporting
- [[source-stripe-tax-reports-choosing-a-report]] — Choosing a tax report
- [[source-stripe-tax-reports-tax-amounts]] — How tax amounts work
- [[source-stripe-tax-set-up]] — Set up Stripe Tax
- [[source-stripe-tax-ship-from-address]] — Tax ship-from addresses
- [[source-stripe-tax-standalone-tax-api]] — Standalone Tax APIs

#### Stripe Tax and subscriptions

- [[source-stripe-tax-subscription-schedules-automatic-tax-default]] — Enable tax by default for subscription schedules
- [[source-stripe-tax-subscriptions-automatic-tax-default]] — Enable tax by default for subscriptions
- [[source-stripe-tax-subscriptions-pricing-plans-tax-codes-behavior]] — Tax codes and tax behavior on Billing Meters pricing plans
- [[source-stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior]] — Specify tax codes and behavior on rate cards
- [[source-stripe-tax-subscriptions-rate-cards]] — Collect tax on usage-based rate card subscriptions

#### Regional Stripe Tax coverage

- [[source-stripe-tax-supported-countries]] — Tax supported countries
- [[source-stripe-tax-supported-countries-africa]] — Tax in Africa
- [[source-stripe-tax-supported-countries-asia-pacific]] — Tax in Asia Pacific
- [[source-stripe-tax-supported-countries-canada]] — Tax in Canada
- [[source-stripe-tax-supported-countries-europe]] — Tax in Europe outside the EU
- [[source-stripe-tax-supported-countries-european-union]] — Tax in the European Union
- [[source-stripe-tax-supported-countries-latin-america-and-caribbean]] — Tax in Latin America and the Caribbean
- [[source-stripe-tax-supported-countries-united-states]] — Collect tax in the United States

#### Tax codes, platform integrations and registration

- [[source-stripe-tax-tax-codes]] — Product tax codes
- [[source-stripe-tax-tax-customizations]] — Tax customizations
- [[source-stripe-tax-tax-for-marketplaces]] — Tax for marketplaces
- [[source-stripe-tax-tax-for-platforms]] — Tax for software platforms
- [[source-stripe-tax-tax-rates]] — Manual tax rates, reporting and legacy migration
- [[source-stripe-tax-testing]] — Testing Stripe Tax
- [[source-stripe-tax-third-party-apps]] — Use Avalara or Anrok to calculate tax
- [[source-stripe-tax-third-party-apps-agentic-commerce]] — Third-party tax for agentic commerce
- [[source-stripe-tax-third-party-apps-supported-integrations]] — Tax calculation providers by integration and feature
- [[source-stripe-tax-use-stripe-to-register-outside-united-states]] — Use Stripe to register for tax outside the United States
- [[source-stripe-tax-use-stripe-to-register-united-states]] — US sales tax registration through Stripe
- [[source-stripe-tax-use-taxually-to-register]] — Register outside the US with Taxually
- [[source-stripe-tax-zero-tax]] — Zero tax amounts and reverse charges

#### Terminal integration and payment features

- [[source-stripe-terminal-features-gift-cards]] — Accept gift card payments with Terminal
- [[source-stripe-terminal-features-locale-config]] — Terminal API error message localization
- [[source-stripe-terminal-features-multicapture]] — Terminal multicapture for card-present payments
- [[source-stripe-terminal-features-operate-offline-network-transitions]] — Network transitions on cellular readers
- [[source-stripe-terminal-features-operate-offline-test-offline]] — Test offline payments
- [[source-stripe-terminal-features-print-content]] — Terminal embedded printing on the Verifone V660p
- [[source-stripe-terminal-features-saving-payment-details-tap-on-consumer-device]] — Save payment details with Tap on consumer device

#### Terminal fleet management

- [[source-stripe-terminal-fleet-organization-deployments]] — Terminal app deployments across an organization

#### Terminal payments and ready-made apps

- [[source-stripe-terminal-payments-ready-made-apps]] — Terminal ready-made apps for in-person payments
- [[source-stripe-terminal-payments-ready-made-apps-connect]] — Use standalone mode with Connect
- [[source-stripe-terminal-payments-ready-made-apps-customization]] — Terminal ready-made app customization

#### Terminal readers and accessories

- [[source-stripe-terminal-payments-setup-reader-bbpos-chipper2xbt]] — Terminal BBPOS Chipper 2X BT setup
- [[source-stripe-terminal-payments-setup-reader-stripe-reader-t600]] — Reader T600 setup
- [[source-stripe-terminal-payments-stripe-reader-t600-accessories]] — Reader T600 accessories

#### Existing guides referenced in S46

- [[source-stripe-terminal-design-custom-pos]] — Stripe Terminal: Design a Custom POS Integration
- [[source-stripe-terminal-example-applications]] — Stripe Terminal: Example Applications
- [[source-stripe-terminal-connect]] — Stripe Terminal: Use Terminal with Connect
- [[source-stripe-terminal-moto]] — Stripe Terminal: Mail Order and Telephone Order (MOTO) Payments
- [[source-stripe-terminal-moto-payments]] — Stripe Terminal: Process MOTO Payments (All SDK Platforms)
- [[source-stripe-terminal-moto-save-card]] — Stripe Terminal: Save a Card with MOTO for Future Payments
- [[source-stripe-terminal-offline-collect-card-payments]] — Stripe Terminal: Collect Card Payments While Offline
- [[source-stripe-terminal-offline-payments]] — Stripe Terminal: Accept Offline Payments
- [[source-stripe-terminal-network-requirements]] — Stripe Terminal: Terminal Network Requirements
- [[source-stripe-terminal-how-it-works]] — Stripe Terminal: How It Works
- [[source-stripe-terminal-collect-card-payment]] — Stripe Terminal: Collect Card Payments (All Platforms)
- [[source-stripe-terminal-global-availability]] — Stripe Terminal: Global Availability
- [[source-stripe-terminal-connect-reader]] — Stripe Terminal: Connect to a Reader (All Platforms)
- [[source-stripe-terminal-setup-integration]] — Stripe Terminal: Set Up Your Integration (All SDK Platforms)
- [[source-stripe-terminal-select-reader]] — Stripe Terminal: Select Your Reader
- [[source-stripe-terminal-setup-wisepad3]] — Stripe Terminal: Set Up BBPOS WisePad 3
- [[source-stripe-terminal-setup-wisepos-e]] — Stripe Terminal: Set Up BBPOS WisePOS E
- [[source-stripe-terminal-setup-m425]] — Stripe Terminal: Set Up Verifone M425
- [[source-stripe-terminal-setup-p630]] — Stripe Terminal: Set Up Verifone P630
- [[source-stripe-terminal-setup-reader-m2]] — Stripe Terminal: Set Up Stripe Reader M2
- [[source-stripe-terminal-setup-reader-s700-s710]] — Stripe Terminal: Set Up Stripe Reader S700/S710
- [[source-stripe-terminal-setup-ux700]] — Stripe Terminal: Set Up Verifone UX700
- [[source-stripe-terminal-setup-v660p]] — Stripe Terminal: Set Up Verifone V660p
- [[source-stripe-terminal-setup-verifone]] — Stripe Terminal: Set Up Verifone Readers
- [[source-stripe-terminal-s700-s710-accessories]] — Stripe Terminal: Stripe Reader S700/S710 Accessories

### Stripe documentation S47

#### Terminal readers, SDKs and integration testing

- [[source-stripe-terminal-quickstart]] — Terminal quickstart for accepting in-person payments
- [[source-stripe-terminal-readers-bbpos-chipper2xbt]] — BBPOS Chipper 2X BT reader diagnostics and software releases
- [[source-stripe-terminal-readers-reference-m425]] — Troubleshoot the Verifone M425
- [[source-stripe-terminal-readers-reference-p630]] — Troubleshoot the Verifone P630
- [[source-stripe-terminal-readers-reference-ux700]] — Verifone UX700 troubleshooting and reader software
- [[source-stripe-terminal-readers-reference-v660p]] — Troubleshoot the Verifone V660p
- [[source-stripe-terminal-readers-stripe-reader-t600]] — Reader T600 product reference
- [[source-stripe-terminal-references-sdk-versioning]] — Terminal SDK versioning and support
- [[source-stripe-terminal-unattended-readers]] — Terminal unattended readers

#### Terraform provider

- [[source-stripe-terraform-install]] — Install the Terraform provider
- [[source-stripe-terraform-resources]] — Terraform provider supported resources

#### Testing, TLS and API changes

- [[source-stripe-testing]] — Testing payment integrations
- [[source-stripe-testing-use-cases]] — Testing use cases
- [[source-stripe-testing-overview]] — Test your integration
- [[source-stripe-tls-certificates]] — TLS certificates
- [[source-stripe-transfer-payout-split]] — Transfer and Payout Split for API Version 2017-04-06

#### Treasury for businesses

- [[source-stripe-treasury]] — Treasury
- [[source-stripe-treasury-add-funds]] — Fund your financial account
- [[source-stripe-treasury-agents]] — Treasury for agents
- [[source-stripe-treasury-balance-rewards]] — Treasury fee credits
- [[source-stripe-treasury-cards]] — Create and manage Treasury cards
- [[source-stripe-treasury-cashback]] — Cashback on card spend
- [[source-stripe-treasury-convert-funds]] — Convert funds
- [[source-stripe-treasury-direct-debits]] — Direct debits from a Treasury financial account
- [[source-stripe-treasury-savings]] — Earn interest with a savings financial account
- [[source-stripe-treasury-send-instant-transfers]] — Send money to other financial accounts
- [[source-stripe-treasury-stablecoins]] — Stablecoins in Treasury
- [[source-stripe-treasury-store-funds]] — Store funds

#### Treasury for platforms and connected accounts

- [[source-stripe-treasury-connect]] — Treasury for platforms
- [[source-stripe-treasury-connect-account-management-connected-accounts]] — Connected account financial accounts
- [[source-stripe-treasury-connect-account-management-financial-accounts]] — Financial accounts for connected accounts
- [[source-stripe-treasury-connect-build-an-integration]] — Build an integration with Treasury for platforms
- [[source-stripe-treasury-connect-disclosure-component]] — Treasury disclosure component
- [[source-stripe-treasury-connect-examples-closed-loop-respend-wallet]] — Marketplace closed-loop respend wallet
- [[source-stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules]] — Cross-border payouts and automatic transfer rules
- [[source-stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion]] — Create a multi-currency Financial Account
- [[source-stripe-treasury-connect-examples-multi-financial-accounts]] — Multiple financial accounts and external funding
- [[source-stripe-treasury-connect-fraud-guide]] — Manage fraud in Treasury for platforms and Issuing
- [[source-stripe-treasury-connect-handle-complaints]] — Handling complaints for Treasury for platforms and Issuing
- [[source-stripe-treasury-connect-how-treasury-for-platforms-works]] — How Treasury for platforms works

#### Legacy Treasury v1 accounts and features

- [[source-stripe-treasury-connect-legacy-v1]] — Treasury for platforms — legacy v1
- [[source-stripe-treasury-connect-legacy-v1-access]] — Get started with API access to Treasury for platforms (legacy v1)
- [[source-stripe-treasury-connect-legacy-v1-account-management-accounts-structure]] — Treasury for platforms legacy v1 account structure
- [[source-stripe-treasury-connect-legacy-v1-account-management-connected-accounts]] — Working with connected accounts in Treasury for platforms legacy v1
- [[source-stripe-treasury-connect-legacy-v1-account-management-financial-account-features]] — Treasury for platforms legacy v1 financial account features
- [[source-stripe-treasury-connect-legacy-v1-account-management-financial-accounts]] — Working with financial accounts in legacy Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-account-management-issuing-cards]] — Working with Issuing cards in Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-account-management-platform-financial-account]] — Platform financial accounts in legacy Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-account-management-supportability]] — Treasury for platforms legacy v1 connected account supportability
- [[source-stripe-treasury-connect-legacy-v1-account-management-working-with-balances-and-transactions]] — Working with balances and transactions in Treasury for platforms legacy v1
- [[source-stripe-treasury-connect-legacy-v1-cash-rewards]] — Platform cash rewards for legacy Treasury v1

#### Legacy Treasury v1 examples, support and compliance

- [[source-stripe-treasury-connect-legacy-v1-examples-financial-accounts]] — Legacy Treasury for platforms v1 and Issuing financial account and card setup
- [[source-stripe-treasury-connect-legacy-v1-examples-fraud-guide]] — Treasury for platforms fraud guide (legacy v1)
- [[source-stripe-treasury-connect-legacy-v1-examples-moving-money]] — Moving money with Treasury for platforms legacy v1
- [[source-stripe-treasury-connect-legacy-v1-examples-onboarding-guide]] — Treasury for platforms legacy v1 connected account onboarding guide
- [[source-stripe-treasury-connect-legacy-v1-examples-sample-app]] — Issuing and Treasury for platforms sample app
- [[source-stripe-treasury-connect-legacy-v1-examples-webhooks]] — Webhooks for Issuing and Treasury for platforms (legacy v1)
- [[source-stripe-treasury-connect-legacy-v1-fifth-third]] — Integrate with Fifth Third Bank
- [[source-stripe-treasury-connect-legacy-v1-fifth-third-get-started]] — Treasury for platforms legacy v1 with Fifth Third Bank
- [[source-stripe-treasury-connect-legacy-v1-handling-complaints]] — Handling complaints for Treasury for platforms (legacy v1) and Issuing
- [[source-stripe-treasury-connect-legacy-v1-how-financial-accounts-for-platforms-works]] — How Treasury for platforms works (legacy v1)
- [[source-stripe-treasury-connect-legacy-v1-marketing-financial-accounts]] — Treasury for platforms messaging for legacy v1

#### Legacy Treasury v1 money movement and migration

- [[source-stripe-treasury-connect-legacy-v1-money-movement-timelines]] — Treasury for platforms v1 money movement timelines
- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-credit-reversals]] — Moving money using CreditReversal objects
- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-inbound-transfers]] — Treasury for platforms legacy v1 inbound transfers
- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-received-credits]] — Moving money into financial accounts with ReceivedCredit objects
- [[source-stripe-treasury-connect-legacy-v1-moving-money-moving-money-into-financial-accounts]] — Moving money into financial accounts with Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-moving-money-moving-money-out]] — Moving money out of Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-moving-money-noc-sec-handling]] — ACH NOC and SEC handling for Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-debit-reversals]] — Moving money using DebitReversal objects
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-payments]] — Moving money using OutboundPayment objects in legacy Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-transfers]] — Moving money using OutboundTransfer objects
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-received-debits]] — Moving money using ReceivedDebit objects
- [[source-stripe-treasury-connect-legacy-v1-moving-money-payouts]] — Treasury for platforms v1 payouts and platform top-ups
- [[source-stripe-treasury-connect-legacy-v1-moving-money-regulatory-receipts]] — Treasury for platforms v1 regulatory receipts
- [[source-stripe-treasury-connect-legacy-v1-moving-money-working-with-bankaccount-objects]] — Working with SetupIntents, PaymentMethods, and BankAccounts in Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-requirements]] — Treasury for platforms requirements for legacy v1
- [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-manage-external-recipients]] — Manage external recipients using v2 APIs with legacy Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments]] — Using v2 OutboundPayments with legacy Treasury for platforms v1

#### Treasury for platforms transactions, payments and embedded finance

- [[source-stripe-treasury-connect-marketing]] — Treasury for platforms messaging
- [[source-stripe-treasury-connect-money-movement-timelines]] — Treasury for platforms money movement timelines
- [[source-stripe-treasury-connect-moving-money-fund-a-financial-account]] — Fund a financial account
- [[source-stripe-treasury-connect-moving-money-out-of-outbound-payments]] — Treasury for platforms v2 payments to third parties and separately owned financial accounts
- [[source-stripe-treasury-connect-moving-money-out-of-outbound-transfers]] — Treasury for platforms v2 outbound transfers between same-owner accounts
- [[source-stripe-treasury-connect-moving-money-received-debits]] — Received debits for Treasury for platforms v2
- [[source-stripe-treasury-connect-onboard-with-card-creator]] — Enable financial account-funded Issuing
- [[source-stripe-treasury-connect-prebuilt-embedded-finance]] — Prebuilt embedded finance
- [[source-stripe-treasury-connect-prebuilt-embedded-finance-aff]] — Administrative facilitation fee
- [[source-stripe-treasury-connect-requirements]] — Treasury for platforms requirements
- [[source-stripe-treasury-connect-transactions-statements]] — Treasury monthly financial account statements
- [[source-stripe-treasury-connect-transactions-working-with-transactions]] — Working with Transactions in Treasury for platforms v2

#### Existing guides referenced in S47

- [[source-stripe-terminal-verifone-accessories]] — Stripe Terminal: Verifone Accessories

### Stripe documentation S48

#### Treasury for businesses

- [[source-stripe-treasury-transfer]] — Transfer funds between accounts you own
- [[source-stripe-treasury-yc-offer]] — Treasury offer for YC companies

#### Stripe integrations

- [[source-stripe-use-stripe-apps]] — Use apps from Stripe

#### Adobe Commerce and Magento Open Source

- [[source-stripe-use-stripe-apps-adobe-commerce]] — Plugins for Adobe Commerce and Magento Open Source
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-add-additional-metadata]] — Add additional metadata to Adobe Commerce payments
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-add-custom-events]] — Add custom webhook events in Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-disable-express-checkout-payment-methods]] — Disable specific shipping methods in Express Checkout modals
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-enable-manual-capture]] — Enable manual capture in Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-external-payment-methods]] — Add external payment methods to the Adobe Commerce payment form
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-hide-terms]] — Hide payment method terms in the Adobe Commerce PaymentElement
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-style-payment-element]] — Style the payment form at the checkout
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees]] — Calculating tax on custom fees in Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-test-specific-method]] — Test why a specific payment method doesn't appear
- [[source-stripe-use-stripe-apps-adobe-commerce-payments]] — Payments, Billing, and Tax plugin for Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-admin]] — Using the Adobe Commerce admin panel
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-configuration]] — Configure the Stripe Plugin for Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-custom-storefront]] — Build a custom storefront for Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-fraud-disputes]] — Manage fraud and disputes in Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-install]] — Installing, upgrading and uninstalling the payments module for Adobe Commerce (Magento 2)
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-subscriptions]] — Use Stripe Billing to enable subscriptions for Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-tax]] — Automating tax calculation and reporting with the Adobe Commerce payments plugin
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-troubleshooting]] — Troubleshooting the Adobe Commerce payments plugin
- [[source-stripe-use-stripe-apps-adobe-commerce-standalone-tax]] — Standalone Tax Plugin for Adobe Commerce

#### Aptos One

- [[source-stripe-use-stripe-apps-aptos-aptos-one-app-settings]] — App settings and navigation for Aptos One
- [[source-stripe-use-stripe-apps-aptos-aptos-one-configuration]] — Configure the Payment Sidecar app for Aptos One
- [[source-stripe-use-stripe-apps-aptos-aptos-one-installation]] — Installing the Stripe app for Aptos One
- [[source-stripe-use-stripe-apps-aptos-aptos-one-overview]] — App for Aptos One (Payment Sidecar)

#### BigCommerce

- [[source-stripe-use-stripe-apps-bigcommerce]] — Tax for BigCommerce

#### Cegid

- [[source-stripe-use-stripe-apps-cegid-configuration]] — Configure the Stripe app for Cegid Y2 Back Office
- [[source-stripe-use-stripe-apps-cegid-installation]] — Installing the Stripe app for Cegid
- [[source-stripe-use-stripe-apps-cegid-overview]] — App for Cegid
- [[source-stripe-use-stripe-apps-cegid-troubleshooting]] — Troubleshooting the Stripe app for Cegid

#### commercetools

- [[source-stripe-use-stripe-apps-commercetools-connect]] — Apps for Commercetools Connect
- [[source-stripe-use-stripe-apps-commercetools-connect-install-and-configure]] — Install and configure the Commercetools Composable Commerce connector
- [[source-stripe-use-stripe-apps-commercetools-connect-install-and-configure-checkout]] — Install and configure the Stripe Payment app for Commercetools Checkout
- [[source-stripe-use-stripe-apps-commercetools-connect-use-subscriptions]] — Using Stripe Billing for Commercetools subscriptions

#### Guidewire

- [[source-stripe-use-stripe-apps-guidewire]] — Accelerator apps for Guidewire BillingCenter and ClaimCenter

#### Mirakl marketplaces

- [[source-stripe-use-stripe-apps-mirakl]] — App for Mirakl marketplaces
- [[source-stripe-use-stripe-apps-mirakl-configuration]] — Configure the Mirakl app
- [[source-stripe-use-stripe-apps-mirakl-install]] — Install the Mirakl app
- [[source-stripe-use-stripe-apps-mirakl-onboarding-sellers]] — Onboard sellers for Mirakl marketplaces
- [[source-stripe-use-stripe-apps-mirakl-payments]] — Payments and payouts using the Mirakl app
- [[source-stripe-use-stripe-apps-mirakl-reference]] — Mirakl connector scheduled jobs and notifications

#### NetSuite payments and accounting

- [[source-stripe-use-stripe-apps-netsuite-auto-pay-setup]] — Set up the NetSuite Auto Pay workflow
- [[source-stripe-use-stripe-apps-netsuite-configure-app]] — Configure and test the Full Connector for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-configure-taxes]] — Configure taxes with Stripe and NetSuite
- [[source-stripe-use-stripe-apps-netsuite-credit-notes-credit-memos]] — Credit notes and NetSuite credit memos
- [[source-stripe-use-stripe-apps-netsuite-custom-payment-application]] — Custom payment application with the Stripe Connector for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-customer-payment-page]] — NetSuite customer payment page
- [[source-stripe-use-stripe-apps-netsuite-customer-payment-page-setup]] — Set up the NetSuite Customer Payment Page
- [[source-stripe-use-stripe-apps-netsuite-deposit-automation]] — Deposit automation in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-error-resolution]] — Troubleshoot the Connector for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-field-mappings]] — Connector for NetSuite field mappings
- [[source-stripe-use-stripe-apps-netsuite-fields-references]] — NetSuite fields and record references

#### NetSuite invoice collection

- [[source-stripe-use-stripe-apps-netsuite-invoice-automation]] — Billing and Invoicing automation with NetSuite
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-installation]] — Install the NetSuite connector invoice payment link
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-overview]] — NetSuite invoice payment link
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-payment-method-rules]] — Payment method rules for NetSuite invoice payment links
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-page]] — NetSuite invoice payment page

#### SuiteSync migration

- [[source-stripe-use-stripe-apps-netsuite-migration-get-started]] — Migrate from SuiteSync to the Stripe Connector for NetSuite

#### NetSuite setup and workflows

- [[source-stripe-use-stripe-apps-netsuite-multiple-currencies]] — Multiple currencies with Stripe and NetSuite
- [[source-stripe-use-stripe-apps-netsuite-multiple-subsidiaries]] — Multiple NetSuite subsidiaries
- [[source-stripe-use-stripe-apps-netsuite-netsuite-initiated-refunds-setup]] — Set up the NetSuite-Initiated Refunds workflow
- [[source-stripe-use-stripe-apps-netsuite-onboarding]] — Prepare for NetSuite connector onboarding
- [[source-stripe-use-stripe-apps-netsuite-overview]] — Connector for NetSuite overview
- [[source-stripe-use-stripe-apps-netsuite-paid-out-of-band-setup]] — Set up the Paid Out of Band workflow in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-payment-linker-setup]] — Payment Linker workflow setup for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-revenue-recognition]] — Revenue recognition with the NetSuite connector
- [[source-stripe-use-stripe-apps-netsuite-setup-invoice-automation]] — Set up invoice automation in Stripe Connector for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-setup-netsuite-initiated-payments]] — Set up NetSuite-initiated payment workflows
- [[source-stripe-use-stripe-apps-netsuite-setup-stripe-initiated-payments]] — Set up Stripe-initiated payments in Stripe Connector for NetSuite

#### Stripe activity in NetSuite

- [[source-stripe-use-stripe-apps-netsuite-stripe-charges-netsuite]] — Charges in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-connect-netsuite]] — Connect reconciliation in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-connector-add-ons]] — Install and configure the Stripe Connector Add-ons bundle for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-customers-netsuite]] — Customers and customer balances in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-disputes-netsuite]] — Disputes in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-invoices-netsuite]] — Invoices in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-payouts-netsuite]] — Payouts in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-prices-coupons-netsuite]] — Prices and coupons in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-refunds-netsuite]] — Refunds in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-sync-data]] — Sync Stripe data to NetSuite

#### Oracle OPERA

- [[source-stripe-use-stripe-apps-oracle-opera-configuration]] — Configure the app for Oracle Opera
- [[source-stripe-use-stripe-apps-oracle-opera-installation]] — Install the app for Oracle Opera
- [[source-stripe-use-stripe-apps-oracle-opera-overview]] — App for Oracle Opera
- [[source-stripe-use-stripe-apps-oracle-opera-troubleshooting]] — Troubleshooting the app for Oracle Opera
- [[source-stripe-use-stripe-apps-oracle-opera-web-interface]] — Access and administer the Oracle Opera app web interface

#### Oracle Simphony

- [[source-stripe-use-stripe-apps-oracle-simphony-configuration]] — Configure the app for Oracle Simphony
- [[source-stripe-use-stripe-apps-oracle-simphony-installation]] — Oracle Simphony and Pay at Table app installation
- [[source-stripe-use-stripe-apps-oracle-simphony-overview]] — App for Oracle Simphony
- [[source-stripe-use-stripe-apps-oracle-simphony-web-interface]] — Oracle Simphony app web interface

### Stripe documentation S49

#### Oracle Xstore

- [[source-stripe-use-stripe-apps-oracle-xstore-installation]] — Oracle Xstore app installation
- [[source-stripe-use-stripe-apps-oracle-xstore-overview]] — App for Oracle Xstore
- [[source-stripe-use-stripe-apps-oracle-xstore-web-interface]] — Oracle Xstore app web interface

#### PrestaShop

- [[source-stripe-use-stripe-apps-prestashop]] — Module for PrestaShop
- [[source-stripe-use-stripe-apps-prestashop-configuration]] — Install and configure the Stripe module for PrestaShop

#### Salesforce Billing and extensions

- [[source-stripe-use-stripe-apps-salesforce-billing-extension]] — Salesforce Billing Extension
- [[source-stripe-use-stripe-apps-salesforce-billing-extension-configuration]] — Salesforce Billing Extension configuration
- [[source-stripe-use-stripe-apps-salesforce-billing-extension-install]] — Install the Salesforce Billing Extension
- [[source-stripe-use-stripe-apps-salesforce-billing-bestpractices]] — Best practices for using Stripe with Salesforce Billing
- [[source-stripe-use-stripe-apps-salesforce-billing-configuration]] — Configure the Stripe app for Salesforce Billing

#### Salesforce B2C Commerce Cloud

- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud]] — App for Salesforce B2C Commerce Cloud
- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud-component-overview]] — Salesforce B2C Commerce Shopfront cartridge component overview
- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud-implementation-guide]] — Salesforce B2C Commerce implementation guide
- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud-testing]] — Testing the Salesforce B2C Commerce Cloud SFRA integration
- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud-user-guide]] — Salesforce Commerce Cloud cartridge user guide

#### Salesforce Order Management

- [[source-stripe-use-stripe-apps-salesforce-order-management]] — App for Salesforce Order Management
- [[source-stripe-use-stripe-apps-salesforce-order-management-installation]] — Install the Stripe app for Salesforce Order Management
- [[source-stripe-use-stripe-apps-salesforce-order-management-overview]] — How the App for Salesforce Order Management works
- [[source-stripe-use-stripe-apps-salesforce-order-management-testing]] — Testing the app for Salesforce Order Management

#### SAP Digital Payments

- [[source-stripe-use-stripe-apps-sap-digital-payments]] — Adapter for SAP Digital Payments add-on

#### Shopify

- [[source-stripe-use-stripe-apps-shopify]] — Tax for Shopify
- [[source-stripe-use-stripe-apps-shopify-subscriptions]] — Subscriptions for Shopify

#### Shopware 6

- [[source-stripe-use-stripe-apps-shopware6]] — App for Shopware 6
- [[source-stripe-use-stripe-apps-shopware6-configuration]] — Install and configure the Stripe app for Shopware 6
- [[source-stripe-use-stripe-apps-shopware6-user-guide]] — Shopware 6 app user guide

#### Salesforce Platform

- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-configuration]] — App for Salesforce Platform configuration
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-configure-events]] — Configuring events in the app for Salesforce Platform
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-installation-guide]] — App for Salesforce Platform installation
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-overview]] — App for Salesforce Platform overview
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-agnostic]] — Salesforce Platform AgnosticInvocable examples
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-invocations]] — Salesforce Platform app invocation examples

#### Stripe Billing Flows Extension

- [[source-stripe-use-stripe-apps-stripe-billing-flows-extension]] — Billing Flows Extension for Salesforce Platform
- [[source-stripe-use-stripe-apps-stripe-billing-flows-extension-configuration]] — Billing Flows Extension configuration for Salesforce
- [[source-stripe-use-stripe-apps-stripe-billing-flows-extension-install]] — Install the Billing Flows Extension for Salesforce Platform

#### Workflows for Slack

- [[source-stripe-use-stripe-apps-stripe-workflows-slack]] — Workflows for Slack

#### WooCommerce

- [[source-stripe-use-stripe-apps-woocommerce]] — Tax Extension for WooCommerce
- [[source-stripe-use-stripe-apps-woocommerce-configuration]] — Installing and configuring the Stripe Tax Extension for WooCommerce
- [[source-stripe-use-stripe-apps-woocommerce-troubleshooting]] — Testing and troubleshooting the Stripe Tax Extension for WooCommerce

#### Stripe Verified

- [[source-stripe-verified]] — Verified enrollment and tier benefits
- [[source-stripe-verified-verified-for-platforms]] — Verified for platforms

#### Visa Checkout

- [[source-stripe-visa-checkout]] — Visa Checkout deprecation and historical web integration

#### Webhooks

- [[source-stripe-webhooks]] — Receive events in your webhook endpoint
- [[source-stripe-webhooks-migrate-snapshot-to-thin-events]] — Migrate from snapshot events to thin events
- [[source-stripe-webhooks-quickstart]] — Set up and deploy a webhook
- [[source-stripe-webhooks-versioning]] — Handle webhook versioning

#### Workbench

- [[source-stripe-workbench-event-destinations]] — Manage event destinations in Workbench
- [[source-stripe-workbench-guides]] — Workbench use cases
- [[source-stripe-workbench-health]] — Workbench health alerts and insights
- [[source-stripe-workbench-overview]] — How Workbench works
- [[source-stripe-workbench-shell]] — Shell and API Explorer

#### Workflows

- [[source-stripe-workflows]] — Workflows overview
- [[source-stripe-workflows-custom-actions]] — Custom actions in Workflows
- [[source-stripe-workflows-define-workflows]] — How Workflows work
- [[source-stripe-workflows-loops]] — Loop over collections
- [[source-stripe-workflows-set-up]] — Set up workflows
- [[source-stripe-workflows-triggers]] — Trigger workflows
- [[source-stripe-workflows-use-cases]] — Workflows use cases

#### Workload Identity Federation

- [[source-stripe-workload-identity-federation]] — Workload Identity Federation
- [[source-stripe-workload-identity-federation-aws]] — Workload Identity Federation with AWS
- [[source-stripe-workload-identity-federation-google-cloud]] — Workload Identity Federation with Google Cloud

#### Training Scenarios

- [[source-stripe-worksheets]] — Training Scenarios

## [2026-11-08] Stripe S01 documentation curation

The approved S01 update revises 48 existing Billing/subscription source summaries and 31 existing concepts. Thirty-two November captures provide factual evidence; sixteen variant indexes remain navigation only while older functional guidance stays dated. No source pages were added. Start with [[stripe-subscriptions]], [[source-stripe-billing-apis]], [[source-stripe-subscriptions-migration-toolkit]], and [[stripe-usage-based-billing]].

## [2026-11-09] Stripe S02 documentation curation

The approved update revises 86 existing source summaries from 91 reviewed contributions and audits 29 existing concepts. New factual evidence and navigation-only captures stay distinct; historical raw references and dated qualifications remain. No source pages were added. See [[source-stripe-payment-links]], [[stripe-inapp-payments]], [[stripe-declines]] and [[stripe-crypto-onramp]].

## [2026-11-15] Stripe S03 documentation curation

The approved S03 update revises 98 existing source summaries from 97 raw contributions and audits 45 existing concepts. Fifty-four November captures provide factual evidence; 43 variant indexes remain navigation only while earlier functional guidance stays dated. No source pages were added and the recorded source count is unchanged. Start with [[stripe-bank-redirects]], [[stripe-bnpl]], [[stripe-checkout]], and [[stripe-customer-balance]].
