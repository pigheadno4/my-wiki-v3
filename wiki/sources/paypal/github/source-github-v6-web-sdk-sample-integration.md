---
title: "GitHub: paypal-examples/v6-web-sdk-sample-integration"
type: source
date_ingested: 2026-04-17
date_updated: 2026-12-30
original_format: github-repo
raw_files:
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-13-b724ff9/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-30-8c60d0d/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-10-04-a318bcf/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-09-19-bb23e7c/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/manifest.json"
  - "github-paypal-v6-samples.md"
tags: [paypal, web-sdk-v6, samples, node-js, react, card-fields, venmo, google-pay, apple-pay, apm, subscriptions, vault, fastlane, github-repository]
---

## Overview

`paypal-examples/v6-web-sdk-sample-integration` is PayPal's runnable sample repository for v6 Web SDK checkout flows. This cumulative page preserves the manually selected April 2026 evidence at commit `dd9ef8a53c71d9d2107ad94c23b73b62f9811258`, the approved full baseline at `default-branch@b5f2df2`, and the contained Apple Pay delta at `default-branch@de90a89` (`de90a89c90b06421ca34241e7162236e2b04fd79`).

Repository: <https://github.com/paypal-examples/v6-web-sdk-sample-integration>

The September 19 collected baseline, `default-branch@bb23e7c` (`bb23e7c63305a872326f43c3d52c5edd53e20b43`, committed September 17, 2026), adds ACH Wallet, optional cardholder-name fields, and local-method automatic presentation. Its commit-qualified findings remain historical reference.

The October 4 locally ingested snapshot is `default-branch@a318bcf` (`a318bcf7cb8a458b180df553ab459db3a5a79586`, committed September 29, collected/ingested October 4, 2026). It adds a direct-PayPal saved-method preview/edit HTML example, customer-aware client-token generation and saved-method order submission. Full additive ingest preserves every earlier baseline; no browser or payment test was performed.

The prior checkpoint `default-branch@c4333b4`, exact SHA `c4333b444368a67ad54fa4786fccb57021c5abdd`, was committed October 30 and collected/ingested November 3, 2026. It adds Fastlane 3DS and 24 local-method HTML examples; all earlier commit-qualified behavior below is preserved. This is not a semantic package release or a live upstream/hosted availability assertion.

The previous checkpoint is `default-branch@8c60d0d`, committed November 11 and ingested November 30, 2026. It changes only the Nequi and PSE HTML examples' Address Line 2 validation.

The latest locally ingested checkpoint, `default-branch@54e132e` (December 30, 2026), expands the checkout and vaulting guides without changing the runnable sample. The December 19 checkpoint `default-branch@a8cdccf` adopted the new v6-default package majors, migrated sample sessions to callbacks and added twelve guides. The December 13 checkpoint `default-branch@b724ff9` was dependency-only.

> [!warning] Contradiction - RulesHub checkout, saving and reuse
> [[source-github-ruleshub|RulesHub at f46b10a]] mixes a function in argument two of `start()`, `data.setupToken` and a void save approval. The `54e132e` guides put creation callbacks in session options or pass an explicit Promise to `start()`. Saving uses `vaultSetupToken` and waits for server exchange and storage. The pack's returning-buyer page also mixes v5 Buttons and a local row ID with a v6 label. The direct v6 example separates editing from paying with an actual vault ID and checks for an already completed order. These are different examples, not changes to the sample commit.

## Change from `a8cdccf` to `54e132e`

**Documentation only.** At `default-branch@54e132e` the [guide index](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/README.md) adds [prerequisites and server endpoints](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/00-before-you-begin.md) and a [go-live checklist](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/08-go-live.md). The other twelve guide files changed. The runnable HTML, React, TypeScript and Node code and dependency declarations did not. This is sample guidance, not a package release, proof of hosted SDK behavior or merchant eligibility.

### Checkout: approval versus payment

The [one-time guide](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/05a-one-time-payment-session.md#L67) illustrates an order priced and captured by the server with `intent: "CAPTURE"`. The session's `commit` controls buyer confirmation, not the API intent. With Pay Now (default `true`), return the capture work from `onApprove` and reject failures. With Continue (`false`), retain the approved ID and capture after the buyer confirms the final amount on the merchant site. Neither mode demonstrates an `AUTHORIZE` integration.

> [!warning] Contradiction - the demo's success alert is not a capture check
> [Step 8](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/08-go-live.md#L19) says "Mark an order as paid only when the capture status is `COMPLETED`." Step 5a asks for `Prefer: return=representation`; keep `PENDING` open and reconcile the outcome, for example via `PAYMENT.CAPTURE.COMPLETED` or `PAYMENT.CAPTURE.DENIED`. The [Node handler](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/server/node/src/routes/ordersRouteHandler.ts#L550) still requests `return=minimal` and forwards the result. The [HTML sample](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/client/components/paypalPayments/oneTimePayment/html/src/recommended/app.js#L69) announces capture after an HTTP success without checking the capture status. See [[paypal-checkout]].

### Save without purchase versus returning-buyer checkout

The [PayPal save session](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/05b-save-payment-session.md#L64) still uses a server-issued browser client token, `VAULT_WITHOUT_PAYMENT` eligibility and a `createVaultSetupToken` callback returning `{ vaultSetupToken }`. On approval the server exchanges that setup token and stores the permanent payment token against the signed-in customer. Resolve the approval promise only after saving succeeds, and reject failures. No purchase occurs.

> [!warning] Contradiction - production storage versus local testing
> [Step 7b at a8cdccf](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/07b-save-payment-complete-example.md#L66) logged the payment and customer IDs. [Step 7b now](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/07b-save-payment-complete-example.md#L65) expects only a status. [Step 8](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/08-go-live.md#L20) says "The payment token is never logged or sent to the page". Yet the unchanged [Node exchange](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/server/node/src/routes/vaultRouteHandler.ts#L91) returns both IDs for local testing and its [database function](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/server/node/src/routes/vaultRouteHandler.ts#L114) is empty. The [HTML demo](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/client/components/paypalPayments/savePayment/html/src/app.js#L42) logs and displays the IDs. Neither its `SUCCESS` nor HTTP 2xx proves storage. Even the revised [guide helper](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/07b-save-payment-complete-example.md#L113) checks only HTTP success: an error status in a 2xx body would be logged, not rejected. See [[paypal-vault]].

The separate [View/Edit sample](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/client/components/paypalPayments/savedPaymentMethods/html/src/app.js#L58) is unchanged. Its [client token](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/server/node/src/routes/authRouteHandler.ts#L37) uses `target_customer_id` or a vault claim (`vault_id`, or `billing_agreement_id` for a `B-` prefix). The edit session uses `commit: false`, omits the vault ID from the popup order and keeps the approved order ID for Submit Order. Direct submission with a vault ID skips recapture if creation already returned `COMPLETED`. No new returning-buyer, Braintree or Venmo flow was added.

> [!info] Evolving - PayPal Credit and redirect coverage
> The [previous save guide](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/05b-save-payment-session.md#L68) listed `createPayPalCreditSavePaymentSession()`. [Step 5](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/05-create-the-payment-session.md#L12) and [5b](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/05b-save-payment-session.md#L7) now list only PayPal for saving. Credit remains in one-time checkout, and [Step 3](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/03-find-eligible-methods.md#L45) still describes Credit's `canBeVaulted` field. This omission neither revokes the [[source-github-paypal-js|React 10.6.2 routing fix]] nor confirms availability. Likewise, [Step 6](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/06-connect-sessions-to-buttons.md#L49) drops the [redirect and autoRedirect row](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/06-connect-sessions-to-buttons.md#L55), but Steps 5a and 5b still exempt redirect from `onApprove`. Neither omission proves runtime removal.

### Initialization and go-live

- [Step 1](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/01-load-the-sdk-script.md) adds the npm loader `loadCoreSdkScript({ environment, dataNamespace })` and points React users to `PayPalProvider`. With an async script tag, define the global callback before the tag runs. [Reuse the SDK instance](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/02-create-the-sdk-instance.md#L23) and one session per eligible button. The [CSS example](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/04-render-eligible-buttons.md#L151) avoids overriding hidden buttons.
- Start directly on click. For [presentation fallback](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/06-connect-sessions-to-buttons.md#L68), reuse one promise across `payment-handler`, `popup`, then `modal`, retrying only recoverable errors. Do not also supply a creation callback. Destroy a one-time session before replacing it.
- Switch both SDK and server environments to live, use the live app's client ID for this checkout or a fresh live client token for this save flow, keep secrets server-side, use HTTPS, and remove debug and sandbox buyer-country overrides. Check cancellation, retry and the no-eligible-method case.

[Snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a8cdccf--54e132e/comparison.md) | [Comparison manifest](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a8cdccf--54e132e/comparison.json) | [Patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a8cdccf--54e132e/diff.patch)

## Change from `b724ff9` to `a8cdccf`

Full additive ingest `github-9501544462f2ba134f6e` at exact SHA `a8cdccf27843fb7202479be63dc4f153f24c2cfb`; prior SHA `b724ff9b6d50de95c60ef94f1178ea585298fa68`. Four upstream commits change 135 paths. Retained snapshot: 328 files / 1,194,991 bytes; 117 modified and 12 added (all guides), 199 unchanged. Focused reading applies to the 655-path packet; both snapshot inventories (644 files), comparison and packet were verified mechanically. All previous commit-qualified knowledge remains. No install, typecheck, browser run or payment execution was performed; the hosted SDK implementation is not collected here.

### Recommended seven-step guide series (twelve files)

The new `docs/paypal-payments/` series contains an index, script loading, instance creation, eligibility, button rendering, session selection, one-time and save-payment variants, connecting buttons, a complete-example index and both complete examples. Begin with the [guide index](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/README.md). Load the environment-specific v6 core script synchronously or wait for async `onload`; custom `data-namespace` isolates the global name. Supply one of browser-safe `clientId` or server-issued `clientToken`, relevant components and optional page type. Check eligibility independently by funding source, purchase amount/currency and payment flow; hydration from a separately obtained result is an advanced alternative. Start buttons hidden, then expose eligible PayPal, Pay Later and Credit; Pay Later product/country and Credit country come from eligibility details. These guide statements are sample integration recommendations, not merchant eligibility assurance.

### One-time checkout: callback-based order creation

Shared options for PayPal, Pay Later and Credit now provide `createOrder` at session creation; call `start()` directly from the click, with default auto presentation. The SDK calls the merchant callback to POST to `/paypal-api/checkout/orders/create-order-for-one-time-payment`; return `{ orderId: id }`. On approval, call the server capture route `/paypal-api/checkout/orders/{orderId}/capture` and verify final payment status. The new [one-time guide](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/05a-one-time-payment-session.md) and [complete example](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/07a-one-time-payment-complete-example.md) show this pattern. `commit: true` defaults to Pay Now with capture on approval; `commit: false` uses Continue and calls for a merchant review of the final amount and buyer confirmation before capture. Shipping callbacks reject unsupported choices and update order totals through the server. Redirect presentation may require separate return processing rather than relying on onApprove.

Three mutually exclusive provisioning paths remain: callback at session construction (recommended), a precreated `orderId` in options (creates even if the buyer never clicks), or an unresolved `paymentSessionPromise` as the second `start()` argument. The [button/session guide](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/06-connect-sessions-to-buttons.md) advises using the latter for presentation fallback, reusing one order promise across attempts; the direct-app-switch and payment-handler samples retain that pattern. Async merchant validation moves into `createOrder`, after the click while the session is starting. Never await network work before `start()` or transient browser activation may expire. Do not treat `start()` resolution as buyer approval or settlement.

### Save without purchase and saved-method checkout

Use a client token and eligibility with `paymentFlow: "VAULT_WITHOUT_PAYMENT"`. The new [save-payment guide](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/05b-save-payment-session.md) lists PayPal and Credit session factories. PayPal's concrete [complete example](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/07b-save-payment-complete-example.md) and sample set `createVaultSetupToken` to create a server setup token at `/paypal-api/vault/create-setup-token-for-paypal-save-payment`, returning `{ vaultSetupToken: id }`. After approval, exchange it at `/paypal-api/vault/payment-token/create` for a permanent token; no purchase is made in this save flow. An eager `vaultSetupToken` or a reused promise remains an alternative. The unchanged vault handler returns/logs payment and customer IDs for local development; its comments explicitly require long-lived payment tokens to remain server-side in production. Its demo persistence and random per-call request ID are not a production idempotency or storage guarantee.

PayPal save-with-purchase and saved-method View/Edit samples also move order creation to session callbacks without introducing a new flow. The saved-method popup keeps `commit: false` and deliberately omits `payment_source.paypal.vault_id` for approval checkout; the sample's separate saved-token order route is distinct. HTML subscriptions migrate to `createSubscription` in session options. Venmo migrates only its existing one-time sample to `createOrder`; the new `paypal-payments` guides do not add a Venmo vault example or establish native SDK or merchant enablement.

### Other sample and server changes

Seventy local-method HTML examples move to callbacks; extra-field flows often validate synchronously before start and revalidate inside the callback. Apple Pay HTML, ACH and guest flows also change session wiring; React mainly moves imports to the root with core range `^12.0.0` in TypeScript and wrapper `^11.0.0` in React. React Apple Pay factors out capability checking and short-circuits on HTTPS first. Node retains PayPal Server SDK `^2.5.0`, updates Express/Zod and extracts reusable validation schemas; auth now validates optional `targetCustomerId` and `vaultId` query strings, preserving existing claim selection. Subscription product input gains Zod validation. These changes do not enforce buyer/order ownership, confirm RDA, or turn sample status labels into settlement checks. Excluded lockfiles and tests were not ingested as retained application code.

[Snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/manifest.json) | [Comparison manifest](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/b724ff9--a8cdccf/comparison.json) | [Patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/b724ff9--a8cdccf/diff.patch)

## Change from `8c60d0d` to `b724ff9`

Approved delta `github-ea8bf46512e444dd845d`, exact SHA `b724ff9b6d50de95c60ef94f1178ea585298fa68` on `main`. All three changed retained manifests and their prior versions were reviewed; 313 unchanged retained files matched by SHA-256. No authored application code changed.

| Sample | Declared change | Grounding in the current manifest |
| --- | --- | --- |
| TypeScript one-time payment | `^11.2.0` to `^11.3.1` | `"@paypal/paypal-js": "^11.3.1"` |
| React prebuilt pages | `^10.5.2` to `^10.6.2` | `"@paypal/react-paypal-js": "^10.6.2"` |
| Node server | `^4.5.4` to `^4.6.6` | `"zod": "^4.6.6"` |

The exact commits' lockfiles corroborate the three endpoint versions, but lockfiles are outside the retained review diff. The React dependency includes the Credit save-payment factory fix documented in [[source-github-paypal-js]]; this commit does not add or exercise that flow. The PayPal Server SDK declaration remains `^2.5.0`. No install, build, or browser/payment execution was performed.

[Snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-13-b724ff9/manifest.json) | [Comparison manifest](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/8c60d0d--b724ff9/comparison.json) | [Patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/8c60d0d--b724ff9/diff.patch)

## Evidence Boundary

- The `de90a89` capsule retains 259 files totaling 864,367 bytes and excludes 11 files totaling 393,130 bytes under reviewed capsule policy. The generated comparison identifies eight retained changes from `b5f2df2`.
- The `bb23e7c` capsule retains 262 files / 877,954 bytes with the same 11 exclusions. Comparison with `de90a89`: three added and 62 modified files; 197 unchanged retained files verified by SHA-256. Under an explicitly approved one-time focused-reading exception, all changed files and prior versions plus affected dependencies were read completely; the entire 532-path full-mode assignment was not semantically reread. Registry and immutable packet remain unchanged.
- The `a318bcf` capsule retains 264 files / 892,436 bytes and excludes 11 files / 397,902 bytes. Comparison with `bb23e7c`: two added and twelve modified retained files, 250 unchanged, no deletion. Full additive mode uses the user's option-1 focused-reading exception: all fourteen changed/current files, twelve prior versions and affected local dependencies read fully; both inventories and all retained hashes checked mechanically. The 537-path full assignment was not semantically reread. Changed excluded test/lockfile paths remain outside the capsule; registry and packet are unchanged.
- The sample demonstrates public integration contracts and orchestration. It does not establish merchant eligibility, regional availability, account enablement, certification, or production behavior.
- No generated comparison connects the legacy `dd9ef8a` selection to `b5f2df2`; the earlier 36-file review is preserved as historical context and the current full baseline was compared manually during ingest.
- Upstream README statements are not treated as stronger than contradictory implementation code.

## Grounding Excerpts

> "make one-time payments with different payment methods like PayPal and Venmo"
>
> `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/README.md:3-7`

> "do not await this async function since it can cause transient activation issues"
>
> `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/client/components/paypalPayments/oneTimePayment/html/src/recommended/app.js:96-101`

> "the order is auto-completed on approval, so no separate capture call is needed"
>
> `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/client/components/localPaymentMethods/README.md:177-182`

> "PayPal recommends storing this value in your database and NOT returning it back to the browser."
>
> `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/server/node/src/routes/vaultRouteHandler.ts:91-96`

> "Awaiting initiatePayerAction here would leave the Google Pay window open on top of (and blocking) the 3DS modal."
>
> `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/client/components/googlepayPayments/threeDSecure/html/src/app.js:102-109`

> "Using a clientToken (instead of a bare clientId) lets the Web SDK derive the merchantId it needs internally from the token itself"
>
> `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/files/client/components/applepayPayments/basicOneTimePayment/html/src/app.js:7-10`

> "The Web SDK drives the entire Apple Pay sheet (merchant validation, payment method selection, and authorization) on your behalf."
>
> `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/files/client/components/applepayPayments/basicOneTimePayment/html/src/app.js:94-97`

> "Apple's own apple-pay-sdk.js script is not required here."
>
> `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/files/client/components/applepayPayments/basicOneTimePayment/html/src/index.html:115-120`

## Architecture Baseline at `b5f2df2`

The repository combines static HTML/JavaScript examples, a React/TypeScript multi-flow application, and a Node.js Express backend. The backend uses `@paypal/paypal-server-sdk`, keeps product prices in a server-owned catalog, validates request bodies with Zod, and generates a fresh `PayPal-Request-Id` UUID for create, capture, subscription, and vault operations.

Browser initialization uses either a public client ID or a browser-safe client token. The client-token route requests `response_type=client_token`; `domains[]` is added when configured because Fastlane requires it. Server API credentials remain in environment variables.

## One-Time Checkout

The recommended PayPal flow initializes `paypal-payments`, calls `findEligibleMethods({ currencyCode: "USD" })`, and separately gates PayPal, Pay Later, and Credit buttons. Each button starts its matching one-time-payment session with `presentationMode: "auto"` and a not-yet-awaited create-order promise so browser transient activation is retained. Approval is followed by server-side capture.

Venmo follows the same create, session-start, approve, and capture shape through `venmo-payments` and `createVenmoOneTimePaymentSession()`. The sample checks `isEligible("venmo")`; repository presence alone does not prove a merchant can offer Venmo.

Advanced PayPal examples retain redirect, direct app switch, payment-handler, asynchronous merchant validation, eligibility hydration, sandboxed iframe, and iframe-controlled redirect patterns. The redirect-in-iframe example disables automatic redirect and delegates top-level navigation to the merchant page.

## Cards, Guest Payments, and Fastlane

At `b5f2df2`, Card Fields exposes separate number, expiry, and CVV components. One-time submission returns `succeeded`, `canceled`, or `failed`; only success proceeds to capture. The 3DS variant creates an order with `SCA_ALWAYS` for sandbox testing. HTML save-without-purchase uses a setup token, submits it through `createCardFieldsSavePaymentSession()`, then upgrades it to a payment token server-side. The React exception and later name field are documented below.

Guest Payments supports click-to-open, automatic on-load, and shipping-callback patterns. Shipping callbacks can reject a non-US address or an unavailable shipping option; adding those callbacks changes presentation behavior to a popup or modal.

Fastlane uses a browser-safe client token, `identity.lookupCustomerByEmail()`, member authentication, saved address selection, and `FastlanePaymentComponent().getPaymentToken()`. The resulting single-use card token is sent to the server and placed in `paymentSource.card.singleUseToken`. The README's `/paypal-api/checkout/orders/create` endpoint is stale; the implementation calls `/paypal-api/checkout/orders/create-order-for-card-with-single-use-token`.

## Vault and Subscriptions

The repository demonstrates both `VAULT_WITH_PAYMENT` and `VAULT_WITHOUT_PAYMENT`:

- PayPal purchase plus vault sets `savePayment: true` in the session and `storeInVault: ON_SUCCESS` on the order.
- HTML PayPal and Card Fields save-without-purchase create a setup token, collect approval, upgrade it to a long-lived payment token, and keep that payment token server-side. Database persistence remains a placeholder; the React card flow does not perform that final token exchange.
- Apple Pay purchase plus vault adds `paymentSource.applePay.attributes.vault.storeInVault: ON_SUCCESS` before confirm and capture.

The subscription example initializes `paypal-subscriptions`, requests `RECURRING_PAYMENT` eligibility, and starts `createPayPalSubscriptionPaymentSession()`. The server uses an existing `PAYPAL_SUBSCRIPTION_PLAN_ID` or creates a sample product and active monthly plan before creating the subscription. This demonstrates the API sequence, not complete subscription lifecycle management.

## Apple Pay and Google Pay

The merchant-driven recommended Apple Pay flow requires both SDKs, device capability, merchant/domain validation, and a matching amount between the Apple payment request and PayPal order. It validates the merchant, confirms the order with Apple's token and contacts, then captures. Its setup README also requires enabling Apple Pay on the PayPal app and registering the HTTPS domain.

At `de90a89`, a separate **Basic Apple Pay** example offers a narrower merchant integration. It initializes `applepay-payments` with a browser-safe client token, checks `isEligible("basic_apple_pay")`, creates `createBasicApplePayOneTimePaymentSession()` with approve/cancel/error callbacks, checks `canMakePayments()`, and calls `start()` with a create-order promise. In this path the PayPal Web SDK drives merchant validation, payment-method selection, and authorization, so the example does not load Apple's separate JavaScript SDK. The merchant server still creates and captures the PayPal order.

The existing recommended and vault examples remain merchant-driven: they load Apple's SDK, create `ApplePaySession`, handle Apple's callbacks, call PayPal merchant validation and order confirmation, and then capture. The Basic addition is therefore an alternative orchestration pattern, not a replacement or proof of eligibility.

Google Pay similarly combines the PayPal and Google SDKs. The 3DS example treats `PAYER_ACTION_REQUIRED` specially: it resolves Google's authorization callback so the Google sheet closes, then invokes `initiatePayerAction({ orderId })`, retrieves the order's authentication result, and captures. The example always captures after authentication; production code may instead gate capture on liability-shift and authentication values.

## Local Payment Methods

At `b5f2df2`, the sample catalog contains 46 local-method implementations spanning wallets, bank methods, vouchers, and pay-later products. Each uses a method-specific component, eligibility key, session constructor, sandbox buyer country, and currency.

Most newer examples send `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and retrieve the completed order after approval. Six retained implementations instead perform an explicit capture: Bancontact, BLIK, EPS, iDEAL, P24, and SEPA.

> [!warning] Contradiction - local-method completion
> The shared README states that local methods are auto-completed and need no separate capture. The six implementations above create without `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` and call the capture route in `onApprove`. Treat completion behavior as method- and implementation-specific until the upstream sample is reconciled.

## React Multi-Flow Application

The `b5f2df2` React capsule declared `@paypal/react-paypal-js@10.1.0`, React 19.2.5, and TypeScript 6.0.2. At `de90a89`, the sample moves to `@paypal/react-paypal-js@^10.4.0`, React/React DOM 19.2.8, TypeScript 6.0.3, and adds `@types/applepayjs@^14.0.9`. Its Apple Pay availability guard now checks the native `ApplePaySession` global with `typeof`, matching the core 11/React 10.4 type migration. `PayPalProvider` continues to use the `/sdk-v6` export with `environment="sandbox"` and loads PayPal, Venmo, Guest Payments, Subscriptions, Card Fields, Messages, Apple Pay, and Google Pay components.

The Node server keeps `@paypal/paypal-server-sdk@^2.4.0`; its `de90a89` package changes are Dotenv and development-tool upgrades, not PayPal API or route behavior changes. The README change only corrects list indentation.

Pages demonstrate product, cart, and checkout routing; stacked and dropdown payment choices; Card Fields; Apple Pay; Google Pay; subscriptions; vault-with-purchase; save-without-purchase; PayPal Messages; and error boundaries. The dropdown gates Venmo, Pay Later, and Credit with `useEligibleMethods()` and always includes PayPal and guest card choices.

The React README contains stale snippets: its provider example omits the required v10 `environment`, names `paypalServerSdk.ts` instead of `paypalServerSdkClient.ts`, and documents a payment-token endpoint that does not match the router. Use the collected implementation for exact calls.

## Change from the April 2026 Review

The earlier review retained 36 selected files. The current baseline expands the evidence to 257 files and adds:

- a full React/TypeScript multi-flow sample;
- Fastlane member and guest flows;
- Google Pay 3DS orchestration;
- Apple Pay purchase-with-vault;
- server-side eligibility, product, subscription, and order-retrieval routes;
- a much larger local-payment-method catalog;
- complete HTML entry points and iframe examples.

Existing core PayPal, Venmo, Card Fields, Apple Pay, Google Pay, Guest Payments, Messages, and subscription examples mostly receive error handling, naming, or supporting-page updates. Server order handling now accepts a validated intent and optional processing instruction and exposes an order-retrieval route.

## Change from `b5f2df2` to `de90a89`

The generated comparison contains eight paths: two added Basic Apple Pay files and six modified navigation, React, typing, documentation, and package-manifest files. No server route or PayPal Server SDK source changed.

- Adds the Basic Apple Pay one-time-payment example and links it from the sample catalog.
- Moves merchant identity input from browser-safe client ID to browser-safe client token for that Basic flow.
- Replaces merchant-driven Apple lifecycle callbacks with PayPal session callbacks and `start()` for the Basic flow; recommended and vault flows remain unchanged.
- Upgrades the React sample from `@paypal/react-paypal-js ^10.1.0` to `^10.4.0`, adds native Apple Pay typings, and corrects the capability guard.
- Updates React, router, Vite, lint, formatting, and Node development dependencies; `@paypal/paypal-server-sdk ^2.4.0` is unchanged.

## Change from `de90a89` to `bb23e7c`

### ACH Wallet: new HTML client and server route

The new `client/components/bankAchPayments/walletPayment/html/` sample initializes `bank-ach-payments` with a browser-safe client token, a UUID client metadata ID and `pageType: "checkout"`. It checks `ach` eligibility with USD, `ONE_TIME_PAYMENT`, and `100.00`; creates `createBankAchWalletPaymentSession({ standardEntryClassCode: "WEB", ... })`; and connects the `bank-ach-wallet-payments` element to a lazy create-order callback:

```js
const createOrderSession = () => createOrder();
walletSession.connect("bank-ach-wallet-payments", createOrderSession);
```

This excerpt assumes the sample's initialized session and server-backed helper. Unlike the older ACH button's `start()` with an order promise, `connect()` receives a callback for later order creation. No React ACH Wallet implementation is introduced.

Approval calls `POST /paypal-api/checkout/orders/:orderId/capture-ach-wallet`. The new handler retrieves the order; returns early on a non-200 GET response; constructs a record with order ID, optional bank name/last digits/account holder, first purchase-unit amount/currency, and server timestamp; calls `storeConsent()`; then captures using `return=minimal` and a fresh request UUID. `.env.sample` now includes ACH Wallet in its `DOMAINS` guidance; the existing auth endpoint conditionally passes `domains[]`.

> [!warning] Contradiction - ACH consent storage and approval enforcement
> The README describes storing consent, but `storeConsent()` only calls `console.log`. The comment says the order must be APPROVED, but the handler does not inspect `orderDetails.status` before capture. A TypeScript assertion accesses optional `bank.achDebit` fields not modeled by the declared response type; it neither validates them nor proves deserialization retains them. This sample is not evidence of durable consent storage, regulatory compliance, or final settlement. See [[paypal-ach]].

The wallet's hardcoded USD 100 eligibility amount also differs from its empty create-order request: the server default catalog cart totals USD 205 (two USD 75 items plus one USD 55 item). This default-cart pattern already exists in the older ACH button. Align eligibility and order amounts when adapting either example. The new README describes US merchants/USD and links a limited-release guide; treat that as snapshot guidance, not verified current enablement.

### Optional cardholder name, including React

HTML recommended, 3DS and save-card examples add and mount `createCardFieldsComponent({ type: "name", placeholder: "Name" })`. The README calls this optional. The two HTML one-time variants replace the example billing postal code `95131` with `countryCode: "US"`; this does not remove postal-code requirements for all integrations.

The React sample declares `@paypal/react-paypal-js ^10.5.0` (previously `^10.4.0`) and imports `PayPalCardNameField` from `/sdk-v6` for both one-time and save-card forms. Field-only excerpt, rendered inside the existing `PayPalCardFieldsProvider` and initialized payment session:

```tsx
import { PayPalCardNameField } from "@paypal/react-paypal-js/sdk-v6";

<PayPalCardNameField
  placeholder="Enter name"
  containerStyles={{ height: "3rem" }}
/>
```

The one-time parent wires validation handlers into that provider. The hook retains required number, expiry and CVV checks and adds this optional-name condition:

```ts
(!fieldsState.name || fieldsState.name.isEmpty || fieldsState.name.isValid)
```

An absent/empty name is accepted; a populated invalid name is not. Validity, empty/notempty, and blur events update the field state. Successful one-time submission is checked through `submitResponse.state === "succeeded"` before a separate server capture. The snippet is not a complete checkout and does not establish payment success.

> [!warning] Contradiction - React save-card completion
> The React save-card page has a bare Card Fields provider without this validation hook. It displays success after setup-token submission, without calling the final payment-token endpoint. The HTML save-card flow does call `/paypal-api/vault/payment-token/create`, but the server's `savePaymentTokenToDatabase()` is empty. This corrects the earlier broad vault description; the React gap was already present at `de90a89`, not introduced by the name field. See [[paypal-vault]].

### Local-method presentation and dependencies

All 46 local-method HTML implementations change `presentationMode: "popup"` to `presentationMode: "auto"`. Session callbacks and completion strategy are unchanged: Bancontact, BLIK, EPS, iDEAL, P24 and SEPA still explicitly capture; the other 40 use order auto-completion plus retrieval. `auto` delegates presentation choice, not proof of browser-specific behavior.

> [!warning] Contradiction - local-method presentation guidance
> The shared README and some comments still describe popup mode, while code requests auto. The independently collected React 10.5.0 LPM wrappers are typed popup-only; do not assume the HTML change updates that package contract. See [[paypal-apm]] and [[source-github-paypal-js]].

The Node sample moves `@paypal/paypal-server-sdk ^2.4.0` to `^2.5.0`, alongside environment/tooling updates. These manifest ranges do not establish exact installed versions or ingest the Server SDK's own release behavior. Existing Apple Pay, Google Pay, PayPal, Venmo, Fastlane and subscription implementation files are unchanged by hash. The externally hosted Web SDK runtime remains outside this snapshot.

### Exact evidence for this update

Paths below are under `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-09-19-bb23e7c/files/`:

- `client/components/bankAchPayments/walletPayment/html/README.md` and `src/recommended/app.js` (session at line 61; `connect()` at line 99), plus its HTML entry point.
- `server/node/src/routes/ordersRouteHandler.ts:533-599` - consent logging and capture; `src/routes/index.ts` - route; `src/productCatalog.ts` - default-cart prices.
- `client/prebuiltPages/react/src/hooks/useCardFieldsValidation.ts:94` - optional-name condition; `src/payments/oneTimePayment/components/PayPalCardFieldsOneTimePayment.tsx` and `src/payments/savePayment/components/PayPalCardFieldsSavePayment.tsx` - field and completion code.
- `client/components/localPaymentMethods/idealPayments/html/src/app.js:98` - representative `auto` option; all 46 changed implementations were read, not inferred from this one example.
- `client/prebuiltPages/react/package.json` and `server/node/package.json` - declared ranges, not lockfile resolutions.

## Change from `bb23e7c` to `a318bcf`

### Direct PayPal saved-method preview and editing

The new `client/components/paypalPayments/savedPaymentMethods/html/src/` page loads the sandbox hosted v6 core and renders `<paypal-saved-payment-methods>`. It obtains a server-generated browser-safe client token and initializes `components: ["paypal-saved-payment-methods", "paypal-messages"]`. After USD eligibility, it checks PayPal eligibility and `canBeVaulted`, exposes the element, and creates `createPayPalEditSavedPaymentSession()` with `commit: false` and approve/cancel/error callbacks. The HTML describes this as a returning-buyer preview/edit pattern; this snapshot establishes the invocation, not hosted UI internals or actual merchant eligibility.

The token route now forwards `targetCustomerId` as `target_customer_id`. Alternatively it forwards `vaultId` in `claims[]`, using `vault_id:<id>` by default or `billing_agreement_id:<id>` when the supplied string starts with `B-`. It still requests `response_type: "client_token"`, conditionally forwards `domains[]`, and keeps API credentials on the server. This direct-PayPal route does not use Braintree GraphQL `preferredPaymentMethodToken` or Braintree payment-method nonces.

Two branches share the new `/paypal-api/checkout/orders/create-order-for-paypal-saved-payment-methods` route:

| Branch | Create Order input | Subsequent action |
| --- | --- | --- |
| Buyer edits/approves through the saved-method session | No vault ID; session resolves context from the client token | `onApprove` stores `data.orderId`; Submit Order captures that same ID |
| Direct submission without an approved order | Vault ID sent as `paymentSource.paypal.vaultId` | Skip capture if Create Order returned `COMPLETED`; otherwise call the capture route |

The editing click creates the order promise without awaiting it before `start({ presentationMode: "auto" }, promise)`, preserving transient activation. `onApprove` does not capture. The submit button is disabled while its handler runs and restored in `finally`. Changing identifier configuration clears the previously approved order ID; the element's click listener is attached once and refers to the latest configured session. Customer-ID-only input can enter the editing path but cannot directly submit before approval because that branch requires a vault ID.

The server adds optional `vaultId` to its shared Zod order schema, calculates the default USD 205 cart from its own catalog, retains CAPTURE as the default intent, accepts optional processing instruction, and uses a fresh request UUID with `return=minimal`. The sample comments say including a vault ID charges during creation; the actual client still checks the returned status. Do not generalize automatic completion to every request, merchant or intent, or interpret edit approval as durable replacement of the stored token.

### Save-payment handoff and development-only identifiers

The existing HTML save-without-purchase flow still creates and approves a setup token, then calls `/paypal-api/vault/payment-token/create`. That server response now includes `paymentTokenId` and `customerId`; the HTML displays them so a developer can enter one in the new page. The server explicitly labels this return as local development only and retains its instruction to keep long-lived tokens server-side in production. `savePaymentTokenToDatabase()` remains empty.

> [!warning] Contradiction - identifier instruction is not enforced
> The new HTML says "enter either the vault ID or the target customer ID below (not both)." Its JavaScript and token endpoint forward both when supplied and permit neither; they do not validate mutual exclusivity. The initialization routine also leaves an earlier visible element/session intact if a later initialization is ineligible or fails. No generation guard prevents overlapping initialization from completing out of order. These are sample-local limitations, not proven hosted SDK defects. See [[paypal-vault]].

> [!warning] Production boundary - ownership, persistence and payment state
> The inspected server installs no customer authentication/ownership middleware before these routes. Supplied customer/vault IDs are not bound to an authenticated application customer, durable storage is absent, and IDs are intentionally displayed/logged for development. The submit handler treats any successful HTTP capture response as "captured" without inspecting individual capture status; after success it clears the approved ID and permits another direct submission. A fresh UUID on every request is not an application-level duplicate-payment guard. Production adaptation needs server-owned identity, payment-state reconciliation and stable retry/idempotency handling; no payment was executed here.

### TypeScript, React and unchanged integration history

The TypeScript one-time PayPal example changes core dependency range `^10.0.1` to `^11.2.0`; Pay Later and Credit button guards become early returns without changing their session-start/capture sequence. ESLint/Unicorn/Prettier/typescript-eslint/Vite ranges advance, and the unnecessary-fetch-options lint rule is disabled. Two iframe examples change `.nvmrc` from Node 20 to 22. The new navigation link points to the static saved-method page.

The React manifest advances wrapper range `^10.5.0` to `^10.5.2`, while every retained React implementation file is hash-identical. Its fully read `App.tsx` still initializes a client-ID-based provider without `paypal-saved-payment-methods` and adds no returning-buyer route. This update is not a new typed/React saved-method integration and does not ingest those packages' release implementations. The unchanged server SDK range remains `^2.5.0`. Existing ACH, card-name, Apple Pay, Google Pay, LPM and subscription implementation history remains qualified by the earlier snapshots.

> [!info] Dated frontend-gap update
> The September 27 analysis had not found a direct-PayPal v6 customer-aware frontend flow in its checked docs/packages. This September 29 HTML sample supplies new direct-PayPal frontend evidence; the older observation is historical, not a permanent runtime limitation. Typed/React parity and tested merchant behavior remain unresolved. See [[analysis-paypal-v5-v6-returning-buyer-frontend-gap]].

### Grounding and exact evidence at `a318bcf`

Paths below are under `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-10-04-a318bcf/files/`:

> `components: ["paypal-saved-payment-methods", "paypal-messages"],`
>
> `client/components/paypalPayments/savedPaymentMethods/html/src/app.js:41`

> `commit: false,`
>
> `client/components/paypalPayments/savedPaymentMethods/html/src/app.js:59`

> `if (createResult.status === "COMPLETED") {`
>
> `client/components/paypalPayments/savedPaymentMethods/html/src/app.js:210`

> `? { target_customer_id: targetCustomerId }`
>
> `server/node/src/routes/authRouteHandler.ts:31`

> `// here is for local testing/development of the saved payment methods`
>
> `server/node/src/routes/vaultRouteHandler.ts:98`

- New saved-method `src/app.js` and `src/index.html`: full client orchestration and identifier instruction.
- `server/node/src/routes/authRouteHandler.ts`, `index.ts`, `ordersRouteHandler.ts`, `vaultRouteHandler.ts`: token context, routing, order construction/capture and development-only vault response.
- `server/node/src/server.ts`, `paypalServerSdkClient.ts`, `productCatalog.ts`: middleware, sandbox client, logging and default cart dependencies.
- `client/components/paypalPayments/savePayment/html/src/app.js`: setup-token exchange and development-ID handoff.
- `client/components/paypalPayments/oneTimePayment/typescript/src/app.ts` and `package.json`, `client/prebuiltPages/react/package.json` and `src/App.tsx`: version-range and frontend-scope boundaries.

## Change from `a318bcf` to `c4333b4`

Approved **full additive** ingestion with focused reading: all 59 selected changed current files, affected prior files and supporting dependencies read fully; unchanged files, generated inventories and duplicated diff verified mechanically. The packet assigns 591 paths / 3,540,368 bytes; this is not a claim to have semantically reread the entire packet or upstream repository. Current snapshot: 316 files / 1,150,559 bytes, with 11 policy exclusions. Path-only comparison: 56 added, four removed, three modified, 257 unchanged. Git-aware comparison identifies four renames, 52 additions and three modifications. Source and packet budget increases preserve selection/exclusion policy and historical hashes; no raw evidence was rewritten.

### Fastlane 3DS Before Order Creation

The original four Fastlane files move byte-identically from `src/` to `src/recommended/`. The new `src/advanced/threeDSecure/` page loads sandbox v6 core, initializes the `fastlane` component using a browser-safe client token and retains email lookup, member authentication, guest fallback and payment-token acquisition. Its SDK instance is available to a new authentication helper. Both member and guest submission pass through that helper before calling the existing single-use-token order route.

1. Create `sdkInstance.createFastlaneThreeDomainSecure()` for each authentication attempt.
2. Call `isEligible()` with the token as `nonce`, USD `205.00`, `threeDSRequested: true` and return/cancel URLs. The fixed amount matches the unchanged server default cart; adapting the cart requires keeping authentication and order amounts aligned.
3. An ineligible result returns the original token. Otherwise, `show()` returns `authenticationState`, optional `liabilityShift` and an enriched nonce.
4. Cancellation stops order creation. Other outcomes proceed only when authentication succeeded and liability shift is `POSSIBLE` or `YES`; the enriched nonce becomes the order token. This is a sample gate, not proof of actual issuer authentication or liability shift.
5. Send the token to `/paypal-api/checkout/orders/create-order-for-card-with-single-use-token`. The unchanged server places it in `paymentSource.card.singleUseToken`; the advanced client displays success only when the order response status is `COMPLETED`.

```js
const threeDomainSecure = sdkInstance.createFastlaneThreeDomainSecure();
// After isEligible() and show(), the sample gates the returned nonce:
const liabilityMayShift =
  liabilityShift === "POSSIBLE" || liabilityShift === "YES";
```

This excerpt requires the sample's initialized instance and surrounding async flow. Ineligible cards continue without 3DS, so it is not mandatory authentication for every card. `threeDSRequested: true` requests a demo challenge, not guaranteed issuer behavior. The README explicitly requires checking the Orders API authentication outcome before production fulfillment; the unchanged server adds no such enforcement. Member profiles without a shipping address still reach a placeholder, and the sample adds no transaction-level duplicate-submit lock. Its README still names the stale `/checkout/orders/create` endpoint. No browser, SDK, issuer or payment execution was performed. See [[paypal-fastlane]].

### Twenty-Four Additional Local-Method Examples

The retained implementation catalog grows from 46 to 70; SPEI was already listed in the prior README but gains an implementation here. All 24 new pages initialize the sandbox SDK with a public client ID, method component, country override and currency-qualified eligibility check. They mount name/email SDK fields, validate, and call `start({ presentationMode: "auto" }, orderPromise)`.

The order-create request sends currency and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, plus a demo cart override for three methods. Additional merchant-collected inputs are merged into the promise result passed to the SDK, not into that order-create JSON. Values in this table are exact sandbox sample inputs, not current merchant eligibility or universal production field requirements.

| New Example | Sandbox Country / Currency | Additional Session Data Beyond SDK Name/Email |
| --- | --- | --- |
| Airtel Kenya | KE / KES | `phone` |
| Airtel Tanzania | TZ / TZS | None |
| Bre-B | CO / COP | None |
| CoDi | MX / MXN | None |
| DiMo | MX / MXN | None |
| HaloPesa | TZ / TZS | None; enlarged demo cart |
| Mercado Pago | BR / BRL | `taxInfo` |
| Mixx by Yas | TZ / TZS | None; enlarged demo cart |
| Naver Pay | KR / KRW | None |
| Nequi | CO / COP | `identification`, `phone`, `billingAddress` |
| Nigeria Banks | NG / NGN | None |
| NuPay | BR / BRL | `phone`, `taxInfo` |
| OPay | NG / NGN | None |
| PagoEfectivo | PE / PEN | `phone`, `identification` |
| Payattitude | NG / NGN | `phone` |
| PesaLink | KE / KES | None |
| PicPay | BR / BRL | None |
| PromptPay QR | TH / THB | None |
| PSE | CO / COP | `bic`, `identification`, `phone`, `billingAddress` |
| QRPH | PH / PHP | None |
| ShopeePay | SG / SGD | `phone` |
| SPEI | MX / MXN | None |
| TrueMoney | TH / THB | `phone` |
| VietQR | VN / VND | None; enlarged demo cart |

Extra-field validation checks trimmed nonempty strings; it does not prove full phone, tax, identity or address validity. Nequi/PSE collect address line 2 but do not require it to be nonempty. HaloPesa and Mixx by Yas send ten units each of the 75 and 55 catalog items, totaling 1,300 in their selected currency. VietQR sends 70 repeated lines of ten 75-unit items, totaling 52,500 VND. The server caps each line's quantity at ten but imposes no array-length/duplicate-SKU constraint here. Minimum-amount comments are sample rationale, not verified current product thresholds; the catalog reuses numeric prices with the requested currency and performs no FX conversion.

> [!warning] Contradiction - new local-method guidance and payment status
> The expanded README still describes popup presentation and name-only validation, but new code requests `auto`, mounts name/email and sometimes requires additional fields. Every new approval handler retrieves the order then displays "Payment successful" without checking returned order/capture status; even retrieval failure is labeled "Transaction successful". The unchanged GET route exposes status and payment data, but clients do not inspect them. Do not use these labels as settlement/fulfillment evidence. No new handler adds transaction-level duplicate-submit protection. Existing six-method explicit-capture and presentation warnings above remain intact. See [[paypal-apm]].

### Unchanged Scope And Exact Evidence

All retained React implementations, server implementations, package manifests and saved-payment examples are unchanged by hash from `a318bcf`. There is no new React Fastlane 3DS page or wrapper, returning-buyer change, dependency migration or separately ingested `paypal-js` release in this boundary. Actual authentication/checkout behavior is delegated to the hosted SDK; sample presence does not establish merchant enablement, regional rollout, certification or production safety.

Grounding at the current snapshot: advanced Fastlane `fastlane.js:8` contains `const threeDomainSecure = sdkInstance.createFastlaneThreeDomainSecure();`; line 48 contains `liabilityShift === "POSSIBLE" || liabilityShift === "YES";`. PSE `app.js:217` contains `bic: extraData.bic,`; NuPay `app.js:197` contains `taxInfo: {`; Bre-B `app.js:109` contains `await checkout.start({ presentationMode: "auto" }, createOrder());`.

Evidence: [snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/manifest.json), [comparison](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a318bcf--c4333b4/comparison.json), [patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a318bcf--c4333b4/diff.patch), [Fastlane 3DS](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/files/client/components/fastlane/html/src/advanced/threeDSecure/fastlane.js), [Fastlane README](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/files/client/components/fastlane/html/README.md), [LPM catalog](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/files/client/components/localPaymentMethods/README.md), [order handlers](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/files/server/node/src/routes/ordersRouteHandler.ts), [product catalog](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/files/server/node/src/productCatalog.ts).

## Change from `c4333b4` to `8c60d0d`

Approved delta with focused reading, exact SHA `8c60d0d0ba7f26f1cb509e7dc66d82da43cf894a` on `main`, ingested November 30, 2026. Both versions of the two changed JavaScript files were read in full; the other 314 retained files matched by hash. The HTML sample catalog and all prior history are unchanged.

At `c4333b4`, the Nequi and PSE validators trimmed Address Line 2 and forwarded it but allowed it to remain empty. At `8c60d0d`, both validators add `if (!addressLine2) errors.push("Address Line 2");` ([Nequi](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-30-8c60d0d/files/client/components/localPaymentMethods/nequiPayments/html/src/app.js), line 163; [PSE](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-30-8c60d0d/files/client/components/localPaymentMethods/psePayments/html/src/app.js), line 165). A blank or whitespace-only value triggers the existing required-fields error before `checkout.validate()`, order creation, or `checkout.start()`. It is a nonempty check, not address verification.

Both examples still pass the field as `billingAddress.addressLine2` in session data, not the order-create JSON. PSE still sends BIC and Nequi does not. No HTML markup, server, React, SDK dependency or payment-completion logic changed. This is not evidence of a new production API or hosted SDK requirement; no browser or payment test was run. See [[paypal-apm]].

[Snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-30-8c60d0d/manifest.json) · [Exact comparison](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/c4333b4--8c60d0d/comparison.md) · [Patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/c4333b4--8c60d0d/diff.patch).

## Related

- Company: [[paypal]]
- Checkout: [[paypal-checkout]]
- ACH: [[paypal-ach]]
- Card fields: [[paypal-expanded-checkout]]
- Local methods: [[paypal-apm]]
- Fastlane: [[paypal-fastlane]]
- Vaulting: [[paypal-vault]]
- Subscriptions: [[paypal-subscriptions]]
- Apple Pay: [[paypal-apple-pay]]
- Google Pay: [[paypal-google-pay]]
- Repository history: [[changelog-github-v6-web-sdk-sample-integration]]

## Raw Sources

- [Current `54e132e` snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/manifest.json) - prerequisites, checkout and vaulting guidance, and go-live checklist.
- [Prior `a8cdccf` snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/manifest.json) - callback migration and original twelve guides.
- [Prior `b724ff9` snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-13-b724ff9/manifest.json) - dependency refresh.
- [Prior `8c60d0d` snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-30-8c60d0d/manifest.json) - Nequi and PSE sample validation delta.
- [Prior `c4333b4` snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/manifest.json) - Fastlane 3DS and 24 new local-method source/HTML pairs; all earlier snapshots retained.
- [PSE fields](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/files/client/components/localPaymentMethods/psePayments/html/src/app.js), [NuPay fields](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/files/client/components/localPaymentMethods/nupayPayments/html/src/app.js), [VietQR cart](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/files/client/components/localPaymentMethods/vietqrPayments/html/src/app.js) - concrete method-specific data and cart contracts.

- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-10-04-a318bcf/manifest.json` - immutable saved-payment-methods update; all earlier snapshots retained
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/bb23e7c--a318bcf/comparison.json` - fourteen retained changes and two excluded changed paths
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/ingest-review-9765a512.md` - approved focused-reading scope, grounding and validation receipt

- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-09-19-bb23e7c/manifest.json` - immutable exact-SHA capsule for ACH Wallet, card-name and LPM presentation update
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/de90a89--bb23e7c/comparison.json` - 65 changed paths, 197 unchanged
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/ingest-review-9b81f89d.md` - user-approved focused-reading exception and operator review record

- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/manifest.json` - immutable exact-SHA snapshot for the Basic Apple Pay delta
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/b5f2df2--de90a89/comparison.json` - generated eight-path comparison
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/files/client/components/applepayPayments/basicOneTimePayment/html/src/app.js` - Basic Apple Pay initialization, eligibility, session, order, and capture orchestration
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/files/client/components/applepayPayments/basicOneTimePayment/html/src/index.html` - Basic flow scripts and UI entry point
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/files/client/prebuiltPages/react/package.json` - React 10.4 and Apple Pay typing dependencies
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/manifest.json` - immutable exact-SHA baseline at `b5f2df209b0bfd10b1a3cde600088ddf21e43523`
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/README.md` - repository scope and setup
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/client/components/localPaymentMethods/README.md` - current local-method catalog and shared guidance
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/client/prebuiltPages/react/README.md` - React application overview and declared versions
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/server/node/src/routes/ordersRouteHandler.ts` - order construction, retrieval, and capture
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/server/node/src/routes/vaultRouteHandler.ts` - setup-token and payment-token flow
- `raw/github-paypal-v6-samples.md` - legacy review pointer at `dd9ef8a53c71d9d2107ad94c23b73b62f9811258`
