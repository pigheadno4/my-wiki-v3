---
title: "PayPal Checkout"
type: concept
category: technology
tags: [paypal, checkout, javascript-sdk, orders-api, payment-gateway, venmo]
---

# PayPal Checkout

PayPal Checkout is PayPal's standard e-commerce integration product that allows merchants to accept PayPal, Venmo, and card payments on their websites via a JavaScript SDK and server-side REST API.

## How It Works

PayPal Checkout uses a **two-sided integration**: a client-side JavaScript SDK renders payment buttons and manages the checkout pop-up, while a server-side integration handles order creation and capture via the Orders REST API.

### Integration Architecture

```
Buyer → Merchant Page (JS SDK buttons)
         ↓ createOrder callback
       Merchant Server → POST /v2/checkout/orders → PayPal Orders API
         ↓ Order ID returned
       JS SDK → Launches checkout pop-up
         ↓ Buyer approves
       Merchant Server → POST /v2/checkout/orders/{id}/capture → PayPal Orders API
```

### Key Components

| Component | Role |
|-----------|------|
| PayPal JS SDK | Renders buttons, manages checkout pop-up, fires callbacks |
| `createOrder` callback | Initiates order on merchant server after button click |
| `onApprove` callback | Triggered after buyer approval; merchant captures payment |
| Orders REST API | Server-side order lifecycle (create, capture, authorize) |
| PayPal Server SDK | Language-specific wrappers for the Orders REST API |

The exact `@paypal/paypal-server-sdk@2.3.0` TypeScript baseline wraps Orders v2 alongside Payments v2, Vault v3, Transaction Search v1, and Subscriptions v1. The reviewed `2.4.0` delta adds typed `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` processing instructions to create/confirm request and Order response models. Its Orders controller covers create, get, patch, confirm, authorize, capture, and tracking operations; Sandbox is the default environment and automatic retries are disabled by default. See [[source-github-paypal-typescript-server-sdk]] for the package-qualified boundary and eligibility cautions.

The exact REST-contract baseline at `90e8041` independently defines Orders 2.32 create/get/patch/confirm/authorize/capture/tracking operations and Payments 2.12 authorization, capture, refund, and eligible-method operations. Orders models PayPal, Venmo, cards, Apple Pay, Google Pay, and multiple local methods, but schema presence is not merchant or buyer eligibility evidence. See [[source-github-paypal-rest-api-specifications]].

For a new integration, check the operation in the [PayPal Developer Portal](https://developer.paypal.com/api/rest/) before relying on a field or enum from GitHub. PayPal warns in [[source-github-paypal-rest-api-specifications#Evidence Boundary|the December 10 README update]] that the repository can lag by several versions. Use the pinned schema to reproduce a historical request and the relevant SDK version to check client support.

The exact `paypal/postman-collections` baseline at `7f7240a` adds runnable sequences for PayPal and Expanded Checkout: create and retrieve Orders, confirm card payment sources with and without 3DS, authorize, capture an authorization, and capture an Order. It also demonstrates saved-payment and recurring sequences, but remains example evidence rather than the API-contract or product-availability authority. See [[source-github-postman-collections]].

## Buyer Experience

1. PayPal/Venmo/Card buttons appear on product, cart, or checkout pages
2. Buyer clicks a button → checkout pop-up opens
3. Pop-up shows buyer's default shipping address and shipping options (set by merchant in the Orders API call)
4. Buyer can change shipping address and payment method
5. Buyer confirms and clicks "Complete Purchase"
6. PayPal processes payment server-side

## Button Placement Best Practice

PayPal recommends surfacing buttons at **three points** in the purchase journey:
- Product detail pages
- Cart pages
- Checkout pages

This reduces friction and allows buyers to initiate PayPal Checkout from wherever they prefer.

## Relevant Companies

- [[paypal]] — PayPal company overview

## Error Handling

| Scenario | Handler | Action |
| -------- | ------- | ------ |
| Funding source declined | `onApprove` → `INSTRUMENT_DECLINED` | Call `actions.restart()` — recoverable |
| Other payment error | `onApprove` → other error detail | Show failure message |
| Script/load error | `onError` callback | Redirect to error page |
| Buyer cancels | `onCancel` callback | Return to cart |

## App Switch

PayPal supports deep-linking into the native PayPal mobile app. Requires `appSwitchWhenAvailable: true` on the client and `appSwitchPreference.launchPaypalApp: true` in the server-side `experienceContext`. On return, call `buttons.resume()` if `buttons.hasReturned()`.

## Embedded Mobile WebView Transport

The independent Braintree `PopupBridge@3.1.0` baseline supports compatible PayPal web checkout inside an iOS `WKWebView` by opening popup authentication in `ASWebAuthenticationSession` and returning callback data to the page. It also supplies a merchant return scheme for the retained Braintree Venmo app-switch path.

Android `popup-bridge@5.3.0` provides the parallel browser-switch and deep-link transport for an Android WebView. The host activity must wrap its WebViewClient and explicitly forward return intents to the bridge.

These transports are version-specific. The iOS README lists PayPal SDK v5 as supported and PayPal SDK v6 or later as unsupported; the Android README discusses Braintree Web and historical Checkout.js without establishing current PayPal SDK v6 compatibility. Neither replaces Orders API or Braintree server processing or establishes merchant or buyer eligibility. See [[braintree-popup-bridge]], [[source-github-popup-bridge-ios]], and [[source-github-popup-bridge-android]].

## JS SDK v6 Key Details

- **Script**: `https://www.paypal.com/web-sdk/v6/core` (prod) / `https://www.sandbox.paypal.com/web-sdk/v6/core` (sandbox)
- **clientToken** (older setup-guide scope: vaulting + Fastlane): expires **15 minutes**; bound to domain; generate with `response_type=client_token` + `domains[]` params. Later Basic Apple Pay and ACH Wallet samples also use client tokens; the older list is not exhaustive.
- **8 components in the older setup guide**: paypal-payments, venmo-payments, paypal-guest-payments, paypal-messages, card-fields, fastlane, googlepay-payments, applepay-payments. Later sample/package evidence adds other components.
- **`pageType`**: the older five-value list (checkout, product-details, cart, mini-cart, home) is not exhaustive. Step 2 of the [[source-github-v6-web-sdk-sample-integration|v6 sample guide]] also lists `product-listing` and `search-results` at both `a8cdccf` and `54e132e`.
- **Eligibility**: `findEligibleMethods({currencyCode})` → `.isEligible("paypal"|"paylater"|"credit")`, `.getDetails()` returns `productCode` (Pay Later) / `countryCode` (Credit)
- **Session methods**: `createPayPalOneTimePaymentSession()`, `createPayLaterOneTimePaymentSession()`, `createPayPalCreditOneTimePaymentSession()`
- **Web components**: `<paypal-button>`, `<paypal-pay-later-button>`, `<paypal-credit-button>`
- **Security**: NEVER pass item total from browser; validate order on server before capture

### Loader 11.1.1 and React 10.5.1 Patch Boundary

The September 23, 2026 core patch centralizes own-property reads and extends them to selected legacy/custom/v6 loader options, so inherited configuration values are not accepted at those reads. Explicit own `environment` remains required for v6. This is bounded loader hardening, not evidence of a new payment feature or a complete security guarantee. React 10.5.1 depends on core `^11.1.1` and changes session-field forwarding for 11 local methods; see [[paypal-apm]] for the Pix documentation mismatch and [[source-github-paypal-js]] / [[changelog-github-paypal-js]] for implementation and retained earlier versions.

### Loader 11.2.0 and React 10.5.2 Boundary

The September 28, 2026 releases add automatic retry handling to the core v6 `loadCoreSdkScript()` and extend selected own-property guards into React. An all-error load has one initial attempt plus two retries; an all-timeout load has one initial attempt plus one retry, with a 15-second timeout per attempt. Mixed failures share the attempt counter, so these are not independent additive retry budgets. Retries use exponential backoff with jitter and `paypal-sdk-retry` cache busting. Concurrent loads share a chain by namespace, not by environment or all options; use consistent configuration for a namespace. This retries SDK loading, not order creation or capture.

> [!warning] Contradiction - 11.2.0 retry documentation
> The release notes and raw cumulative changelog describe five retries and a 10-second timeout. The exact collected implementation instead declares two error retries, one timeout retry, and 15 seconds per attempt. Use the implementation for this version-qualified behavior; see [[source-github-paypal-js]] and [[changelog-github-paypal-js]]. No browser or payment test was performed.

React `10.5.2` depends on core `^11.2.0`. Its v6 provider guards environment, debug, namespace, and integration-source reads before forwarding them, and server eligibility guards environment, headers, and payload. Legacy Buttons, Marks, Messages, Card Fields, and Hosted Fields guard namespace selection. These checks reject inherited values at selected reads, not every property or every prototype-pollution attack. The release-note remote-code-execution claim is not independently demonstrated here. This delta adds no saved-payment editing wrapper or new payment-session API; earlier returning-buyer evidence and the independent Braintree sample remain separate.

### Core 11.2.1 and React 10.6.0 Boundary

The October 5, 2026 releases change v6 loading from timeout retries to a 30-second wait per attempt. A timeout rejects without inserting another script: the pending element remains with one shared late-result observer, allowing a later manual call to reuse the request. Explicit script errors still permit two retries with backoff/cache busting. A late successful load updates the element state but does not resolve a promise that already rejected. Namespace-based deduplication and the explicit environment requirement remain; this is SDK loading, not payment-request retry policy. The older `11.2.0` behavior and documentation contradiction remain historical evidence.

React `10.6.0` depends on core `^11.2.1` and adds Venmo vault integration through `/sdk-v6`: `VenmoOneTimePaymentButton`/its hook forwards `savePayment` to session creation, while the new `VenmoSavePaymentButton` and `useVenmoSavePaymentSession` use a setup-token flow without purchase. The latter accepts either lazy `createVaultToken` or eager `vaultSetupToken`; both need `venmo-payments` in the provider. `isPending` represents SDK loading, not an in-progress payment lock. See [[paypal-vault]], [[source-github-paypal-js]] and [[changelog-github-paypal-js]]. This is wrapper/type evidence, not merchant eligibility, native-app support or permanent token persistence, and not a PayPal View/Edit Saved Payment wrapper.

### Core 11.2.2 Missing-Load-Event Boundary

At `f58396a` (release record 2026-10-09 UTC), core `11.2.2` checks the requested namespace before rejecting at the 30-second timeout. If truthy, it invokes the existing load handler to resolve and mark the script resolved even when no load event was observed; otherwise the `11.2.1` pending-element/rejection path remains. This check does not independently verify namespace version or authenticity. Error retry limits, explicit environment, namespace deduplication and payment APIs are unchanged. React remains `10.6.0`; its `^11.2.1` range allows `11.2.2`, but installed resolution requires lockfile/package evidence. Source: [[source-github-paypal-js]]; history: [[changelog-github-paypal-js]]. No browser/payment test performed.

### Core 11.3.0 Token and Loader Boundary

At `21435c2` (released October 20, 2026), `@paypal/paypal-js@11.3.0` adds the v6 `updateClientToken(clientToken): void` declaration. Its contract describes replacing the instance/session client token without another `createInstance()` call, using a token for the same client ID and merchant. It accepts a PayPal JWT or Braintree-wrapped client token and documents a throw for a client-ID-created instance or invalid JWT. This is a TypeScript contract, not implementation of the hosted SDK, automatic refresh scheduling, a payment/vault-token exchange, or a new saved-method editing API.

The loader increases its per-attempt timeout from 30 to 60 seconds. Timeouts still reject without inserting another script; explicit errors retain at most two retries. Namespace lookup now accepts only a string `version` starting with `6`, so a pre-existing v5 namespace cannot satisfy its cached, load-event, retry-delay or timeout-success checks. This is a prefix check, not full version parsing, SDK authenticity verification, or environment isolation. Earlier `11.2.x` behavior and warnings remain version-qualified above.

React stays `10.6.0` with core range `^11.2.1`, which permits `11.3.0` but does not prove an installed upgrade or introduce a React token-refresh wrapper. Source and exact evidence: [[source-github-paypal-js]]; timeline: [[changelog-github-paypal-js]]. No package build, browser or payment execution was performed.

### React 10.6.1 Dependency Boundary

At `03cb21a` (released October 23, 2026; ingested November 2), `@paypal/react-paypal-js@10.6.1` raises its core dependency from `^11.2.1` to `^11.3.0`. All 117 retained React implementation files are unchanged from `10.6.0`; its export map and peer ranges are unchanged too. This raises the minimum allowed core version rather than pinning an exact installed version. The earlier range already permitted `11.3.0`, so an installation that already resolved it need not gain new loader behavior from this React patch. Verify the actual dependency tree and lockfile.

The minimum dependency now includes the already-ingested core token-replacement declaration, 60-second per-attempt loader timeout and v6 namespace check. Those remain core features, not newly implemented React components, automatic token renewal, a new saved-payment editing wrapper or proof of hosted SDK support. Historical package-qualified behavior and contradictions above remain intact. Source: [[source-github-paypal-js]]; timeline: [[changelog-github-paypal-js]]. No package, browser or payment execution was performed.

### Core 12.0.0 and React 11.0.0 Import Migration

At shared commit `9ff5746`, both package roots switch from the v5 surface to v6 and are ESM-only. Use `@paypal/paypal-js` for `loadCoreSdkScript`, `@paypal/react-paypal-js` for v6 providers and buttons, and `@paypal/react-paypal-js/server` for `fetchEligibleMethods`. For v5, import `loadScript`, `PayPalScriptProvider`, and `PayPalButtons` from their respective `/sdk-v5` subpaths, which retain CommonJS builds. Old `/sdk-v6` aliases still resolve to the same targets and are deprecated. These package versions do not migrate a v5 integration to v6 at runtime by themselves.

The existing v6 `VenmoSavePaymentButton` moves to the root import; its setup-token flow is unchanged. This is not proof of new eligibility, native Venmo vaulting, or saved-payment editing. Core improves pending script matching but still keys loaded and in-flight reuse by namespace, so use distinct namespaces when loading multiple environments. See [[source-github-paypal-js]] and [[changelog-github-paypal-js]].

### Core 11.3.1 and React 10.6.2 Patch Boundary

At shared commit `7ffa7e5`, core removes invalid default initializers from optional v6 `start()` declaration parameters; this fixes strict library type checking without changing the documented default. React switches its component return annotations to `React.JSX.Element` for React 19 types. The existing Credit save-payment button delegates to a hook that now calls `createPayPalCreditSavePaymentSession` instead of the generic PayPal save factory. Existing setup-token and callback inputs are unchanged; this is neither a new View/Edit Saved Payment wrapper nor evidence of merchant eligibility or completed server vaulting. See [[source-github-paypal-js]] and [[changelog-github-paypal-js]].

### Historical v6 sample baseline at `b5f2df2`

The `paypal-examples/v6-web-sdk-sample-integration` baseline combines static JavaScript, React/TypeScript, and Node.js examples. The standard PayPal flow fetches a server-owned client ID, checks PayPal, Pay Later, and Credit eligibility separately, starts the selected session with an unresolved create-order promise to preserve browser transient activation, and captures on approval.

The React sample uses `@paypal/react-paypal-js@10.1.0` through `/sdk-v6` and explicitly sets `environment="sandbox"`, matching the v10 requirement below. Its dropdown gates Venmo, Pay Later, and Credit with `useEligibleMethods()` while retaining PayPal and guest card choices. These examples establish integration shape, not merchant or regional eligibility.

### Sample update at `bb23e7c`

The September 17, 2026 sample adds a client-token ACH Wallet flow and server consent/capture route, optional cardholder-name fields in HTML and React, and `auto` presentation in all 46 local-method HTML examples. It declares React wrapper `^10.5.0` and Server SDK `^2.5.0`; these are ranges, not locked installed versions. See [[paypal-ach]], [[paypal-expanded-checkout]], [[paypal-apm]], and [[source-github-v6-web-sdk-sample-integration]].

> [!warning] Contradiction - older client-token scope
> The older setup guide's vaulting/Fastlane-only description is narrower than the retained Basic Apple Pay (`de90a89`) and ACH Wallet (`bb23e7c`) implementations. This corrects the scope of the evidence, not merchant availability or hosted runtime guarantees.

### Direct v6 returning-buyer sample at `a318bcf`

The September 29, 2026 direct-PayPal HTML example adds a preview/edit saved-method element and `createPayPalEditSavedPaymentSession()` initialized from customer/vault context in a browser-safe client token. With `commit: false`, approval records an order ID; Submit Order then captures that order. The editing order omits the vault ID. A separate direct-submit path supplies the vault ID and avoids recapture when Create Order already returns `COMPLETED`. See [[paypal-vault]], [[source-github-v6-web-sdk-sample-integration]] and [[changelog-github-v6-web-sdk-sample-integration]].

This updates the September 27 direct-v6 frontend evidence gap at the sample-code level, not deployed behavior, merchant eligibility or v5 feature parity. It does not add a React saved-method wrapper: the TypeScript one-time sample declares core `^11.2.0` and the React sample declares wrapper `^10.5.2`, but neither implements this new HTML flow. These are dependency ranges, not exact installations or new package releases. Keep the direct Orders API path separate from Braintree's preferred-token/nonce integration.

### Fastlane 3DS and expanded LPM samples at `c4333b4`

The October 30, 2026 direct v6 sample commit, full additive ingested November 3, adds a Fastlane 3DS-before-order example and 24 local-payment-method HTML implementations. Fastlane uses eligibility-conditioned authentication and an enriched single-use token; ineligible cards continue without 3DS, and server-side verification remains a production responsibility. New local methods use eligibility, name/email validation, method-specific extra session data, automatic presentation and the auto-completion instruction, but their success labels do not check final payment status. Existing React, server and saved-payment implementations and package manifests are unchanged. This is sample-code evidence, not current enablement, hosted behavior or new `paypal-js`/React support. Details: [[paypal-fastlane]], [[paypal-apm]], [[source-github-v6-web-sdk-sample-integration]] and [[changelog-github-v6-web-sdk-sample-integration]].

### Direct v6 checkout guide at `54e132e`

The [[source-github-v6-web-sdk-sample-integration|direct v6 sample guide at 54e132e]] distinguishes an async script's global `onload` callback (define it before the script executes) from the module loader `loadCoreSdkScript()` (use its resolved namespace). For this checkout flow, reuse one SDK instance per page and one session per eligible button. Call `start()` directly on click; a network wait first can block the popup. This is sample guidance, not a package release.

The December 30, 2026 [[source-github-v6-web-sdk-sample-integration|sample guide update]] separates the server's order `intent` from the session's `commit`. For the illustrated `CAPTURE` order, Pay Now (`commit: true`) captures on approval; Continue (`commit: false`) retains the order ID for final review and confirmation before capture. Continue does not switch the order to `AUTHORIZE`. The guide still shows one-time Credit checkout. See [[paypal-vault]] for the narrower save-payment example.

> [!warning] Contradiction - capture confirmation in the guide and demo
> Step 5a requests `Prefer: return=representation` and checks the capture status on the server. Only `COMPLETED` warrants marking the order paid; keep `PENDING` open for reconciliation. The unchanged Node capture route requests `return=minimal`, and the HTML example displays success on an HTTP success response without checking capture status. Buyer approval and the demo alert are not proof of payment. See [[source-github-v6-web-sdk-sample-integration]].

### Direct v6 sample callback migration at `a8cdccf`

The December 19, 2026 sample adopts core `^12.0.0` and React `^11.0.0` root imports. For ordinary HTML/TypeScript checkout, put `createOrder` in session creation options and call `start()` immediately in the button click handler. The callback requests a server-created order and returns `{ orderId }`; buyer approval still requires server capture or verification. The save-without-purchase counterpart uses `createVaultSetupToken`, a client token, and `VAULT_WITHOUT_PAYMENT` eligibility. See [[paypal-vault]] and [[source-github-v6-web-sdk-sample-integration]].

The new guides preserve precreated IDs and the explicit second-argument promise as alternatives, not cumulative inputs. For fallback between presentation modes, retain one promise across `start()` attempts; a callback may create another order each time. Do not await a network request before calling `start()`. With `commit: false`, the guide requires a merchant review and final confirmation before capture; redirect flows need separate return handling. This is exact sample guidance, not a new SDK capability or tested payment outcome.

For a Braintree merchant, the v11 React package import can look identical while the server contract differs. The `cd61bc4` example passes amount and currency to the Braintree button and tokenizes approval for a Braintree sale, without a merchant `createOrder` callback. See [[paypal-braintree-integration#Direct PayPal vs Braintree v6 callbacks|the two callback patterns]] and [[source-github-v6-web-sdk-with-braintree-sdk-sample-integration]].

> [!warning] Contradiction - applying the AI Toolkit's React check to v6
> The `89ac03f` [[source-github-ai-toolkit|doctor checklist]] expects `PayPalScriptProvider` for both SDK versions. In [[source-github-paypal-js|React 11.0.0]], direct v6 uses `PayPalProvider` from the package root; `PayPalScriptProvider` is the v5 provider under `/sdk-v5`. The toolkit's warning against passing a function as argument two of `start()` does not rule out a `createOrder` callback in the session options.

> [!warning] Contradiction - RulesHub initialization and order creation
> [[source-github-ruleshub|RulesHub at f46b10a]] alternately requires a client token or allows both credentials. Core 12 and the direct v6 sample accept **one** of `clientId` and `clientToken`. The sample uses a public client ID for ordinary checkout and a server-generated client token for saving. For one-time checkout, the sample puts `createOrder` in session options; the explicit second argument to `start()` in the core 12 declarations is a Promise of `{ orderId }`, not a function. Do not combine those paths.

### Direct v6 sample dependency update at `b724ff9`

The direct sample declares core loader `^11.3.1` in its TypeScript one-time checkout and React wrapper `^10.6.2` in its prebuilt pages. This adopts the package versions documented in [[source-github-paypal-js]] without adding a new checkout, Credit save-payment, or returning-buyer example. See [[source-github-v6-web-sdk-sample-integration]].

### Historical server-side sample at `5409a3b`

The September 2023 `paypal-examples/paypal-sdk-server-side-integration` baseline uses PayPal JS SDK 5.1.x with a Fastify/TypeScript server. The browser sends cart SKU and quantity to the merchant server; the server resolves prices from its own catalog, obtains and caches an OAuth access token, creates the order, and captures or authorizes after approval. Partner examples add `PayPal-Partner-Attribution-Id` and either `PayPal-Auth-Assertion` or a payee merchant ID for connected-merchant calls.

The capture helper generates one `PayPal-Request-Id` and reuses it for a single delayed retry after a 5xx response. The retry drops the original `Prefer` header, however, and Create Order does not generate an idempotency key. Treat this as a historical retry pattern rather than current production-ready code.

> [!warning] Historical sample defects
> The retained sample has several implementation defects: its custom API-base override is broken by operator precedence; the GET-order route validates a query parameter but reads the request body; its non-success path parses the response body twice; the shipping route does not require `shippingAddress`; and discount values are multiplied by 100 while other amount components are not. Preserve these defects when using the sample as version-specific evidence.

### Android reference sample at `d1137d5`

The independently collected native SDK `paypal-android@3.2.0` adds a separate VenmoClient and embedded demo, full additively ingested November 15, 2026. Its flow creates a Venmo order through a server, launches a Chrome Custom Tab using the order ID, parses the return and separately captures server-side. Launch/parsed approval are not settlement; the finish method has no local origin/order-correlation validation and its NoResult handling is narrower than the notes. This updates the Android SDK boundary, not the older independent demo repository, iOS SDK, merchant availability or Braintree account requirements. See [[paypal-android-sdk]], [[source-github-paypal-android]] and [[changelog-github-paypal-android]].

The independent `paypal-examples/paypal-android-sdk-demo-app` baseline uses PayPal Android SDK `2.3.0` with Jetpack Compose. Direct PayPal checkout creates an order through a merchant server, starts the SDK with the `PAYPAL` funding source, restores SDK state after process loss, finishes the return intent, and captures server-side. The separate card flow captures after approval but deliberately omits the required 3DS challenge path.

The app also offers a pre-created hosted Payment Link through a Custom Tab. That return flow is not equivalent to SDK order completion: it updates the UI from the return URI without server-side settlement verification. See [[source-github-paypal-android-sdk-demo-app]].

### Native iOS SDK `3.2.0` Venmo checkout

The independent `paypal-ios@3.2.0` full additive ingest includes the exact-release Venmo module and embedded demo. The app creates a Venmo order through its server, retains `VenmoClient`, starts by order ID and forwards validated return URLs to that same client. Unlike Android's separate launch result, iOS callback/async success waits for a parsed approval return; dismissing the app/browser without a return gives no automatic completion. Return-origin/order correlation and server authorization/capture remain merchant responsibilities. Request-struct routing options are not consumed by this client, and no vault/merchant-eligibility guarantee follows. This does not update the independent older demo repository below. See [[paypal-ios-sdk]], [[source-github-paypal-ios]] and [[changelog-github-paypal-ios]].

### iOS reference sample at `047a50e`

The independent `paypal-examples/paypal-ios-sdk-demo-app` baseline uses SwiftUI and accepts PayPal iOS SDK `>=2.0.0,<3.0.0`; its exact resolved patch is unavailable. Direct PayPal checkout uses `.paypal`, distinguishes cancellation, collects device data, and completes the order through a merchant server. Direct card checkout requests SCA when required, awaits SDK approval, and then completes through the server.

The repository implements no native Venmo, subscription, or webhook callback flow. Its separate Payment Link return trusts `/success` plus an `amt` parameter without validating the host or payment state. See [[source-github-paypal-ios-sdk-demo-app]].

### Historical checkout-components runtime: `4.1.47`

The exact `@paypal/checkout-components@4.1.47` snapshot implements the Zoid-based `paypal-buttons` and `paypal-checkout` components. Its decorated `createOrder` callback must return a nonempty string order ID. The alternative billing-agreement path is mutually exclusive with `createOrder` and requires `vault=true`.

Funding visibility combines server-provided eligibility with layout, platform, branding, and remembered-funding constraints. The historical horizontal layout retains at most two eligible sources. In this v4 runtime, Venmo is mobile-only and cannot be the primary button.

This is historical implementation evidence from 2019, not current availability guidance. Later PayPal product documentation supports both mobile Venmo app switch and desktop QR checkout, so version-specific questions must distinguish the old runtime from the current product.

### checkout-components v5 accumulated runtime: `5.0.425`

The exact `@paypal/checkout-components@5.0.425` source exposes separate interfaces for Buttons, Marks, Card Fields, Payment Fields, Hosted Buttons, Wallet, and Saved Payment Methods. Its protected component surface also includes Checkout, Venmo, and QR Code. This is the accumulated v5 architecture; the exact `5.0.425` patch only forwards bfcache events through post-robot.

The v5 Venmo funding config supports purchase and experiment-gated vault-without-purchase flows. Its implementation distinguishes desktop-web from mobile-web channels and carries native-browser, popup, app-switch, and QR-related state. Product availability and merchant eligibility must still be checked against current documentation.

At `@paypal/checkout-components@5.0.428`, the generic Buttons iframe title changes from `PayPal` to `PayPal Payment Buttons` when no funding source is set, while funding-specific titles remain `PayPal-<fundingSource>`. The changelog identifies this as a duplicate screen-reader-announcement fix. `5.0.429` completely reverts that branch, restoring plain `PayPal` for the generic iframe without documenting the rollback rationale or a replacement mitigation. The iframe remains presentational and no merchant callback, eligibility, or payment API changes are reported. Treat the fix as `5.0.428`-only behavior.

At `@paypal/checkout-components@5.0.432`, a different accessibility approach adds `aria-label="Payment Button"` to the Buttons iframe, retaining the existing funding-qualified `title` and `role="presentation"`. It does not restore the `5.0.428` title branch or change merchant callbacks. The changelog describes a duplicate-announcement fix; actual assistive-technology behavior has not been tested here. The retained `dist/button.js` lacks this label, so the claim is grounded in authored source, not proof of a deployed bundle. Source: [[source-github-paypal-checkout-components]]. This finding is specific to `5.0.432`; later collected releases require their own ingest.

`@paypal/checkout-components@5.0.433` removes that aria-label and restores the entire Buttons component to its `5.0.431` contents. The funding-qualified title and presentation role remain. The changelog explicitly names the revert but provides no rationale or replacement mitigation. The label is therefore `5.0.432`-only evidence, not current behavior at `5.0.433`. See [[changelog-github-paypal-checkout-components]]. No browser/screen-reader test was performed.

At `@paypal/checkout-components@5.0.434`, the checkout child installs a configurable `window.name` accessor. Zoid-shaped names pass silently; other assignments log `checkout_window_name_overwritten` before updating the stored name. This is monitoring, not an origin/authenticity check or a name-blocking control. Old and new values are truncated to 50 characters, not redacted. Setup errors log `checkout_window_name_spy_error`; the setup catch does not cover subsequent setter calls. No merchant API or dependency-range change is established, and the `5.0.433` Buttons aria-label revert remains. Browser/lifecycle behavior was not tested. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

At `@paypal/checkout-components@5.0.435`, new regression tests cover the existing plain PayPal iframe title without a funding source and the `PayPal-venmo` title with Venmo. No authored runtime implementation changes; the generated bundles differ only in scoped-style identifiers under mechanical comparison. This is test coverage, not a new accessibility fix or independently verified screen-reader outcome. The `5.0.433` label revert and `5.0.434` window-name monitoring remain. Source: [[source-github-paypal-checkout-components]]; history: [[changelog-github-paypal-checkout-components]].

At `@paypal/checkout-components@5.0.436`, the eligible Canadian Pay Later product's French label changes from `Payer en 4` to `Payer plus tard`. Later independent Pay in 4/France branches can overwrite it, so this is not a universal French label. The sole authored edit is presentation-only; dependency ranges, merchant callbacks and payment APIs are unchanged in this comparison. Neither the label nor the retained generated bundle proves hosted deployment or merchant eligibility. See [[paypal-pay-later]], [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

### checkout-components `5.0.437` iframe payment permission

The October 9, 2026 release adds an `allow` attribute whose value is `payment` followed by the domain returned by `getPayPalDomain()` to both Buttons and Checkout iframes. Buttons retains its existing `allowpaymentrequest`, funding-qualified title and presentation role. Checkout still prefers a popup when `supportsPopups()` is true and otherwise selects an iframe; the release does not add a merchant-facing way to force an otherwise unsupported mode.

The retained comments explain that Zoid navigates these frames without setting their `src` attribute, so the permission names the PayPal domain explicitly instead of relying on bare `allow="payment"`. The Checkout comment identifies PaymentRequest in iframe fallback as the intended use. The domain helper and Zoid navigation are separately versioned dependencies; their complete implementation and actual browser enforcement were not verified here.

This is internal frame-permission configuration, not a new payment method, React prop, v6 saved-payment feature, eligibility grant or proof that a parent/browser restriction can be bypassed. No merchant API migration or dependency-range change is detected. Authored source establishes the change; the retained generated bundle and assembly history do not prove hosted rollout. Existing accessibility reverts and window-name monitoring remain preserved in [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

### checkout-components `5.0.438` experiment-gated tools permission

The October 19, 2026 release adds optional `isWebMCPEnabled` to the internal experiment type. Buttons iframe configuration appends `; tools *` to its existing origin-qualified payment permission only when `props.experiment?.isWebMCPEnabled` is truthy; absent/false retains the prior attributes. The experiment prop uses `getButtonExperiments()`, which merges external SDK-client first-render experiment data with Venmo eligibility. This establishes conditional permission plumbing, not a new tool implementation, supported merchant configuration recipe, payment method, React API or deployed WebMCP availability. The Checkout component and runtime dependency ranges are unchanged; browser/ancestor policy enforcement was not tested.

> [!warning] Documentation and generated-evidence limits
> The `5.0.438` changelog names only a Webpack fix, omitting the authored experiment change. It calls the dependency a pin, but `devDependencies.webpack` is `^4.47.0`, not an exact version. The retained generated bundle contains neither the flag name nor literal `tools *` and differs beyond scoped-style normalization, so it neither independently confirms this permission branch nor establishes hosted rollout. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]. All earlier permission/accessibility findings remain version-qualified.

### Unreleased checkout-components interaction metadata at `dcd6abf`

The exact `default-branch@dcd6abf` checkpoint (October 28, 2026; full additive ingest November 3) adds a shared logger metadata builder returning `{ maskIP: true }` until its module-local interaction state becomes true. The first `notifyUserInteraction()` call sets a flushing guard, calls external `getLogger().immediateFlush()`, and only in its fulfillment handler marks interaction and relays `hasInteracted: true` to live instances of 13 registered component factories. Repeated notifications are ignored while flushing or after interaction. This state is not reset per order in the retained helper.

Buttons, Card Fields and Saved Payment Methods supply the notification callback; the registered surfaces all gain an optional Boolean query prop, with Card Fields children deriving it from their parent. This is internal cross-frame logging plumbing, not a new merchant callback recipe, consent-management API, React wrapper, saved-method editing flow or payment capability. The child-side DOM event triggers, external logger implementation and server handling of the flag are outside this capsule.

The helper supplies metadata, not IP anonymization itself. Its flush rejection path has no local catch/reset; whether the external logger can reject and what it sends remain unverified. Per-instance relay failures are swallowed, not retried here. This is not a privacy-compliance or hosted-rollout guarantee. The package still declares `5.0.438`, with unchanged dependencies; do not assign this unreleased behavior to the published `5.0.438` release or update the independent SDK assembly/PayPal JS package histories. Earlier warnings and version-qualified behavior remain preserved in [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

### Unreleased Hosted Buttons protected export at `f2c422a`

The exact `default-branch@f2c422a` checkpoint (November 6, 2026; delta ingested November 9) adds `allowIframe` to the Hosted Buttons interface, mirroring the Buttons interface's lazy `protectedExport(_allowIframe)` pattern. The retained comment identifies the missing-export case when only `components=hosted-buttons` is loaded and checkout calls `paypal.allowIframe()` before iframe rendering.

The helper and its protection are unchanged: it is exposed only on a PayPal domain, and the helper itself rejects calls outside that domain. Within its supported context it allows iframe rendering when popups are unsupported or the parent component window is same-domain; otherwise it returns false. This repairs an internal interface omission, not a new merchant-facing iframe API, arbitrary-origin embedding permission, payment method or React/v6 integration. Browser behavior, external dependency implementations and hosted rollout were not tested. The accepted package release remains `5.0.438`; keep this unreleased SHA separate from published release and independent PayPal JS/SDK assembly histories. Earlier knowledge is preserved in [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

### Tagged Checkout Components `5.0.439`

The `5.0.439` tag carries the protected Hosted Buttons `allowIframe` fix and the pre-interaction logger metadata/relay already documented in separate earlier main checkpoints. The tag now grounds both findings at a package version; neither expands arbitrary iframe access, verifies IP anonymization, nor creates a merchant checkout or consent API. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

### Tagged Checkout Components `5.0.440`

The `5.0.440` tag reverts the `5.0.439` masking metadata and interaction relay. It retains the protected Hosted Buttons export and does not change its domain restrictions. Keep the earlier tagged and unreleased checkpoints as historical evidence, not as descriptions of `5.0.440`. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

### Tagged Checkout Components `5.0.441`

Card Fields now passes the internal SDK `disableSetCookie` setting to its child field frames as an optional boolean query parameter. This is plumbing inside the component, not a documented merchant option, evidence that all cookies are disabled, or a change to the separate SDK release assembly. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

### SDK release assembly baseline: `@paypal/sdk-release@5.0.569`

The independent `paypal/paypal-sdk-release` repository records the component bill of materials used to assemble and release the combined PayPal and Braintree browser SDK. Baseline `5.0.569` pins Checkout Components `5.0.428`, Messaging Components `1.94.0`, Apple Pay Components `1.8.2`, Google Pay Components `1.3.5`, SDK Client `4.0.204`, and seven other direct PayPal component packages.

This manifest is release-composition evidence, not merchant eligibility or component-behavior evidence. Its pinned Checkout Components `5.0.428` contains the short-lived screen-reader title fix; `5.0.429` reverted that fix, while `5.0.430` and `5.0.431` add no authored source change. The separately ingested `5.0.432` instead adds an iframe aria-label. See [[source-github-paypal-sdk-release]].

### SDK release assembly update: `@paypal/sdk-release@5.0.570`

The `5.0.569` to `5.0.570` manifest comparison advances Checkout Components `5.0.428` to `5.0.431` and Messaging Components `1.94.0` to `1.95.1`; the other ten direct pins remain unchanged. The retained wrapper, README and workflows are byte-identical. This updates the component bill of materials, not a merchant-facing API or proof of deployed traffic. Component behavior still requires independently version-qualified evidence. Historical assembly `5.0.569` remains valid for its own version. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.571` (after `5.0.570`): All twelve direct component pins remain unchanged; the retained package edit is version-only.  Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.572` (after `5.0.571`): Checkout Components advances `5.0.431` -> `5.0.432`; the other eleven direct pins remain unchanged.  Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.573` (after `5.0.572`): Checkout Components `5.0.432` -> `5.0.433`; Messaging Components `1.95.1` -> `1.96.0`; other ten direct pins unchanged.  Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.574` (after `5.0.573`): Checkout Components `5.0.433` -> `5.0.434`; the other eleven direct pins remain unchanged.  Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.575` (after `5.0.574`): All twelve direct pins remain unchanged; the retained package edit is version-only.  Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.576` (after `5.0.575`): All twelve direct pins remain unchanged; the retained package edit is version-only.  Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.577` (after `5.0.576`): Checkout Components `5.0.434` -> `5.0.435`; Messaging Components `1.96.0` -> `1.97.0`; other ten direct pins unchanged.  Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.578` (after `5.0.577`): Common Components `1.0.60` -> `1.0.61`; the other eleven direct pins remain unchanged. Common Components implementation is absent from this capsule; its behavioral delta requires independent exact-version evidence. Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.579` (after `5.0.578`): Common Components `1.0.61` -> `1.0.62`; Messaging Components `1.97.0` -> `1.98.0`; other ten direct pins unchanged. Common Components behavior requires independent exact-version evidence; Messaging behavior remains owned by [[source-github-paypal-messaging-components]]. Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.580` (after `5.0.579`): Checkout Components `5.0.435` -> `5.0.436`; the other eleven direct pins remain unchanged. Common remains `1.0.62`, Messaging remains `1.98.0`. Composition only; component behavior and deployment are not established by these pins. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.581` (after `5.0.580`): only the retained package version changes; all twelve direct component pins and ten other retained files are unchanged. Checkout remains `5.0.436`, Messaging `1.98.0`, Common `1.0.62`. This does not establish unchanged excluded lockfile/CDN artifacts, new checkout behavior or deployed traffic. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.582` (after `5.0.581`): Checkout Components `5.0.436` -> `5.0.437`, Messaging Components `1.98.0` -> `1.99.0`; other ten direct pins and ten other retained files unchanged. This establishes manifest inclusion, not deployed traffic. Checkout implementation is independently documented in [[source-github-paypal-checkout-components]]; the `1.99.0` Messaging behavior remains unverified until separately collected/ingested under [[source-github-paypal-messaging-components]]. No PayPal JS loader/React package update follows from assembly numbering. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Resolution after the assembly checkpoint (2026-10-15): Messaging `1.99.0` is now independently ingested, documenting prequalification amount forwarding and source-level accessibility/disclaimer changes in [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]]. This closes the earlier collection/ingest gap, not the hosted-rollout or merchant-eligibility boundary.

### SDK release assembly update: `@paypal/sdk-release@5.0.583`

The October 19, 2026 assembly (delta ingested October 25) advances Checkout Components `5.0.437` -> `5.0.438`, Common Components `1.0.62` -> `1.0.63`, Messaging Components `1.99.0` -> `1.99.1`, and SDK Client `4.0.204` -> `4.0.205`. Eight other direct pins and ten other retained files remain unchanged. Only retained `package.json` changes; wrapper/workflows, scripts and engine requirements do not. These pins establish composition, not hosted rollout, eligibility or a merchant migration. Consult independent component evidence before assigning behavior; assembly numbering does not update the PayPal JS loader or React wrapper. Prior assembly history remains above. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

### SDK release assembly update: `@paypal/sdk-release@5.0.584`

At exact SHA `3d4fd1acbe48ca5fffb6900d4f02f20aa96fafb0` (delta ingested November 3, 2026), Messaging Components advances `1.99.1` -> `1.101.0`; the other eleven direct pins remain unchanged, including Checkout `5.0.438`, Common `1.0.63` and SDK Client `4.0.205`. Only retained `package.json` changes; wrapper, workflows and scripts remain unchanged. Component behavior remains independently owned by [[source-github-paypal-messaging-components]], not inferred from the assembly pin.

This manifest does not establish that the unreleased Checkout Components `default-branch@dcd6abf` interaction/masking changes are included. Neither matching package text nor assembly numbering proves inclusion of a later untagged SHA. Excluded lockfile/CDN artifacts, hosted traffic and eligibility remain unverified; earlier assembly and activation-documentation warnings stay intact. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

### SDK release assembly update: `@paypal/sdk-release@5.0.585`

At SHA `84f436cecece9367c3e87a3c172e4b37c6920ffc` (delta ingested November 3, 2026, after `5.0.584`), only the retained package version changes. All twelve direct component pins and ten other retained files are unchanged; Messaging remains `1.101.0` and Checkout remains `5.0.438`. This is not proof that excluded lockfile/CDN contents, deployed traffic or component behavior are unchanged, and does not establish inclusion of untagged Checkout `dcd6abf`. No PayPal JS/React API or merchant migration follows from this version-only retained change. Earlier assembly knowledge stays above. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.586`: Version-only retained change; all 12 direct dependency pins are unchanged, including Checkout Components `5.0.438`. This is composition evidence, not proof of hosted rollout or merchant availability. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.587`: Checkout Components advances from `5.0.438` to `5.0.439`; the other 11 direct pins are unchanged. The independently ingested component tag contains the protected Hosted Buttons helper fix and the temporary buyer-IP masking signal. This is composition evidence, not proof of hosted rollout or merchant availability. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.588`: Checkout Components advances from `5.0.439` to exactly `5.0.440`; the other 11 direct pins are unchanged. The independently ingested component tag reverts the temporary buyer-IP masking signal and retains the protected Hosted Buttons fix. This is composition evidence, not proof of hosted rollout or merchant availability. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

Unreleased assembly `main` at `546918e` pins Checkout Components `5.0.442` in its source manifest. This does not change the tagged `@paypal/sdk-release@5.0.588` pin of `5.0.440` or establish that `5.0.442` shipped. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Unreleased assembly `811d1b3` keeps Checkout Components at `5.0.442` and changes only the SDK Client pin from `4.0.205` to `4.0.206` relative to `546918e`. The wrapper still calls `setupSDK(components)`. The pin alone cannot establish a change to checkout or vaulting behavior in production. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

### When v5 loads after v6: `@paypal/sdk-client@4.0.206`

The v5 bootstrap replaces a selected namespace whose existing version starts with `6.` without calling its destroy hook. It sets the new namespace's version to the running SDK version. Only for `paypal`, and only when `window.__paypal_sdk__.v6` is available, does it also attach that reference as `window.paypal.v6`. It does not copy the previous namespace. A custom namespace gets no automatic v6 alias.

This is one direction of compatibility, not a guarantee for either load order or shared payment sessions. It is separate from the v6 loader's namespace checks in [[source-github-paypal-js]]. For token handling see [[paypal-vault]]; for the exact bootstrap and version history see [[source-github-paypal-sdk-client]] and [[changelog-github-paypal-sdk-client]].

### Historical package evidence: `@paypal/paypal-js@8.4.2`


The exact `8.4.2` package snapshot exposes the v6 loader from the `./sdk-v6` export. Its TypeScript surface requires `clientToken` for `createInstance()` and conditionally adds methods for three declared components: `paypal-payments`, `venmo-payments`, and `paypal-legacy-billing-agreements`. The separately versioned React package appears in the same monorepo snapshot only as repository context; it is not part of the `@paypal/paypal-js@8.4.2` release identity.

This historical surface is narrower than the later v6 product documentation summarized above. Treat package-qualified release evidence as authoritative for version-specific questions and the current product documentation as authoritative for current integrations.

### Version 9 package evidence

The exact `@paypal/paypal-js@9.8.0` surface accepts either `clientId` or `clientToken`, expands conditional instance typing to nine components, and adds `hydrateEligibleMethods()` for pre-fetched eligibility. Its declared components include PayPal, Venmo, guest payments, messages, subscriptions, Card Fields, Apple Pay, Google Pay, and legacy billing agreements.

`@paypal/react-paypal-js@9.3.0` exposes the v6 React API through `@paypal/react-paypal-js/sdk-v6` while retaining the root export for the legacy integration. `PayPalProvider` supports deferred string or Promise credentials, defaults to `paypal-payments`, and can hydrate server-fetched eligibility. Session hooks and prebuilt web-component buttons cover PayPal, Venmo, Pay Later, Credit, guest payments, subscriptions, saved payments, Card Fields, Apple Pay, and Google Pay.

### Version 10 environment requirement

`@paypal/paypal-js@10.0.0` makes `environment` mandatory for the v6 `loadCoreSdkScript()` call. Pass either `environment: "production"` or `environment: "sandbox"` explicitly. The TypeScript declaration requires the property, and runtime validation throws before script loading when it is missing or invalid.

The coordinated `@paypal/react-paypal-js@10.0.0` release makes the same value mandatory on the v6 `PayPalProvider`. A client ID does not select the environment: even a live client ID loads the sandbox host when paired with `environment="sandbox"`. Upgrades from v9 must therefore audit every direct loader call and every v6 React provider before deployment. This focused major-version change does not, by itself, add a payment method or change the legacy root integration.

### Version 10.0.1 and React 10.1.0

`@paypal/paypal-js@10.0.1` augments `HTMLElementTagNameMap` for eight v6 custom elements, so non-React TypeScript code receives typed results from `document.createElement()` and `document.querySelector()`. The declarations cover PayPal, Venmo, Pay Later, Credit, basic-card button/container, PayPal Messages, and Apple's registered button. The v6 Pay Later country-code type also adds Canada.

`@paypal/react-paypal-js@10.1.0` extends the explicit-environment rule to the server-side `useFetchEligibleMethods()` helper. Omitting or passing an invalid environment throws before it selects `api-m.paypal.com` or `api-m.sandbox.paypal.com`; this prevents production server rendering from hydrating a production client with sandbox eligibility.

### Core 10.1.0 and React 10.2.0

`@paypal/paypal-js@10.1.0` reads legacy-loader `environment` and `sdkBaseUrl` settings only from own properties. An inherited `environment="sandbox"` value can no longer change the production-default SDK URL through prototype pollution.

`@paypal/react-paypal-js@10.2.0` renames the server async function to `fetchEligibleMethods()`; `useFetchEligibleMethods()` remains a deprecated alias for migration compatibility. React eligibility hydration now treats the provider's stored `null` payload and an omitted consumer payload as equivalent. The hydrated result is reused only for a no-payload `useEligibleMethods()` call; a supplied payload still requests eligibility for that configuration.

### React 10.2.1 SSR eligibility coordination

`@paypal/react-paypal-js@10.2.1` prevents a no-payload `useEligibleMethods()` effect from racing `PayPalProvider` while it hydrates a server-fetched eligibility response. The provider exposes pending, resolved, or rejected hydration state before child effects run; the no-payload hook waits and reuses the hydrated result. A hook with an explicit payload still fetches immediately because server hydration cannot satisfy that distinct client payload.

For SSR, await `fetchEligibleMethods()` and pass the resolved value, not a Promise, as `eligibleMethodsResponse`. Call `useEligibleMethods()` without a payload to consume it.

### Core 11.0.1 and React 10.4.1

Core `11.0.1` extends own-property environment checks to loader validation: legacy loading ignores inherited environment values, while v6 still requires an explicit own `production` or `sandbox` value. Its one-time PayPal session type now removes the inherited required `onApprove` member before redeclaring it optional, also affecting the Pay Later and PayPal Credit aliases. A supplied callback still returns `Promise<void>`; return or await server capture/authorization work. Optional typing does not imply automatic payment finalization. Source: [[source-github-paypal-js]].

> [!warning] Contradiction
> React `10.4.1` release notes describe `onApprove` as required, but its unchanged button/hook type chain inherits the now-optional core member through dependency `^11.0.1`. Treat this as a documentation/type mismatch, not proof that an in-page checkout can omit finalization. See [[source-github-paypal-js]] and [[changelog-github-paypal-js]] for exact evidence. No runtime or compiler integration test was performed.

### Core 11.1.0 and React 10.5.0

The September 15 release adds required `fundingSource: FundingSource` members to core one-time, save-payment, legacy billing-agreement, and subscription approval-data types. Existing callbacks may ignore the field, but manually constructed typed approval objects and mocks must now provide it. This is distinct from whether the callback itself is optional. The loader implementation is unchanged from `11.0.1`. Source: [[source-github-paypal-js]].

React `10.5.0` depends on core `^11.1.0`, adds the v6 LPM wrappers described in [[paypal-apm]], and adds the optional card name field described in [[paypal-expanded-checkout]]. Its Venmo one-time hook forwards a locally typed, temporary `sandboxSupport: { enabled: true }` flag to session start; this does not establish native SDK support, production availability, or merchant eligibility.

> [!warning] Contradiction - eligibility examples
> Some retained README and hook-comment examples pass REST-style `purchase_units` to the client `useEligibleMethods()` hook, but the exact client type accepts `amount`, `currencyCode`, and `paymentFlow`. The retained LPM stories use `payload: { currencyCode }`. Do not mix client options with server request shapes; [[source-github-paypal-js]] records the mismatch and version-qualified examples. The earlier callback documentation/type warning remains unresolved.

## Payment Failure Webhook Events

- `PAYMENT.CAPTURE.COMPLETED` — successful capture
- `PAYMENT.CAPTURE.DENIED` — failed capture (asynchronous — bank may initially authorize then later decline)

See [[source-paypal-payment-failures]] for the full 19 error codes and recovery patterns.

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-guides-low-code-buy-button]] - 2026-12-26 · Low-code PayPal Buy Button for Business accounts with JavaScript SDK v5 stacked buttons or a script-free HTML button, customer payment methods subject to country and eligibility, unique button IDs and one currency per page
- [[source-paypal-portal-guides-nextjs-checkout]] - 2026-12-26 · One-time PayPal Checkout guide for Next.js 16 App Router and JavaScript SDK v6 using Server Actions to create orders and capture after buyer approval, with an API route needed for Pages Router
- [[source-paypal-portal-guides-node-express]] - 2026-12-26 · PayPal Checkout one-time Sandbox guide for Node.js and Express with JavaScript SDK v6 and the PayPal Server SDK, covering server-side pricing, capture after buyer approval and safeguards before production
- [[source-paypal-portal-guides-node-hono]] - 2026-12-26 · One-time PayPal Checkout Sandbox guide for Node.js and Hono with JavaScript SDK v6, server-side pricing and capture after buyer approval, with conflicting demo currency and Pay Later setup guidance

### Earlier entries

- [[source-paypal-portal-v5-checkout-add-shipping]] - 2026-12-26 · Checkout v5 shipping guide for Orders v2 server-side callbacks with PayPal and Venmo, including the Venmo incompatibility of JS SDK client-side shipping callbacks
- [[source-paypal-portal-v5-checkout-uncaptured-payments]] - 2026-12-26 · Checkout v5 guide to handling missed captures after buyer approval, including the merchant-controlled 3-hour default, server-side reversal webhook and buyer notification when PayPal cancels the order
- [[source-paypal-portal-venmo-test]] - 2026-12-26 · Pay with Venmo sandbox guide for JavaScript SDK button simulation with `buyer-country=US`, mobile app switching and error testing, excluding live desktop QR checkout and subsequent vault purchases
- [[source-braintree-payment-methods-paypal-best-practices]] - Braintree-specific PayPal experience guidance for upstream versus merchant-checkout button placement, User Agreement presentation standards, shipping callbacks, the PayPal review page and the conditional full-height/no-iframe web-view best practice

- [[source-paypal-checkout-getting-started]] — Official getting started guide
- [[source-paypal-checkout-integrate-one-time-payment]] — Full integration guide with frontend + backend code
- [[source-paypal-payment-failures]] — Payment failures: 19 error codes, actions.restart(), async failures, webhook events
- [[source-paypal-js-sdk-v6-setup]] — JS SDK v6 canonical setup: script URLs, clientToken 15min expiry, 8 components, eligibility API, Pay Later/Credit sessions, web components
- [[source-github-paypal-checkout-components]] — historical checkout presentation, callback, funding eligibility, and Venmo runtime evidence
- [[source-github-paypal-sdk-release]] — package-qualified SDK assembly, direct component versions, and release/deployment workflow
- [[source-github-paypal-sdk-client]] - v5 namespace setup, conditional v6 alias and child-window SDK metadata
- [[source-github-paypal-js]] — cumulative package-qualified repository evidence and exact source snapshots
- [[source-github-v6-web-sdk-sample-integration]] — current runnable v6 HTML, React, and Node integration baseline
- [[source-github-paypal-sdk-server-side-integration]] — historical JS SDK 5.1.x client/server sample, partner headers, retries, shipping patches, and retained defects
- [[source-github-paypal-android-sdk-demo-app]] — Android SDK `2.3.0` PayPal/card sample plus separate hosted Payment Link flow
- [[source-github-paypal-ios-sdk-demo-app]] — iOS SDK-compatible SwiftUI PayPal/card sample plus separate hosted Payment Link flow
- [[source-github-popup-bridge-ios]] — Braintree iOS WebView popup transport and Venmo return-scheme evidence
- [[source-github-popup-bridge-android]] — Braintree Android WebView browser-switch and deep-link evidence
- [[paypal-braintree-integration]] — Braintree client-token, nonce, and server-processing boundary for PayPal v6 React flows
- [[source-paypal-security-guidelines]] — Security guidelines: CSP + SRI for SDK; load only from official CDN; validate payment events server-side before fulfilling
- [[source-github-paypal-rest-api-specifications]] — exact-SHA Orders, Payments, Vault, Webhooks, and supporting REST contracts
- [[source-github-postman-collections]] — exact-commit runnable Checkout, saved-payment, subscription, and partner request sequences
