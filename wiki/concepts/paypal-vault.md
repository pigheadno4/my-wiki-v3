---
title: "PayPal Vault (Payment Method Tokens)"
type: concept
category: technology
tags: [paypal, vault, payment-tokens, setup-token, stored-credentials, recurring-payments, subscriptions]
---

# PayPal Vault (Payment Method Tokens)

PayPal's Vault is a tokenization system that stores a buyer's payment method so merchants can charge them later without buyer interaction. It underpins recurring payments, subscriptions, and "save for later" flows.

## APIs Involved

- **Payment Method Tokens v3 API** — creates and manages setup tokens and payment tokens
- **Orders v2 API** — used with a vault ID (`vault_id`) for subsequent merchant-initiated charges

## Braintree PayPal v6 React Paths

`@paypal/react-paypal-js@9.3.0` adds two Braintree-specific consent paths:

- a billing-agreement session for vault-only, recurring, subscription, unscheduled, or installment plans; and
- checkout with vault, which combines a one-time charge and billing-agreement consent.

These paths use `BraintreePayPalProvider`, a Braintree client token, and `paypalCheckoutV6`. Approval data is converted to a payment-method nonce with `tokenizePayment()`, then processed server-side with a Braintree SDK. They are not Payment Method Tokens v3 or Orders v2 vault flows. See [[paypal-braintree-integration]].

At `cd61bc4`, the Braintree React sample uses that nonce for `paymentMethod.create()` when saving without a purchase, or `transaction.sale()` with `storeInVaultOnSuccess: true` when charging and saving. Neither flow sends the nonce to the direct PayPal setup-token exchange. See [[source-github-v6-web-sdk-with-braintree-sdk-sample-integration]] and [[paypal-braintree-integration#Direct PayPal vs Braintree v6 callbacks|the callback comparison]].

## Token Types

| Token | Created by | Lifetime | Purpose |
| ----- | ---------- | -------- | ------- |
| **Setup token** | `POST /v3/vault/setup-tokens` | 3 days | Represents buyer's in-progress consent flow |
| **Payment token** | `POST /v3/vault/payment-tokens` (upgrades setup token) | Persistent | Stored credential used for future charges |

## Flow

This sequence illustrates a Buttons setup-token integration. The Venmo session contract differs by SDK and version.

1. Merchant creates a setup token (with billing plan and `usage_pattern`)
2. Buyer approves via PayPal pop-up (`createVaultSetupToken` JS SDK callback)
3. `onApprove` fires with `data.vaultSetupToken`
4. Merchant upgrades to payment token (`paymentTokensCreate`)
5. Merchant stores the payment token ID (`vault_id`)
6. For each recurring charge: `ordersCreate` with `vault_id` + `stored_credential`

The `paypal/postman-collections` baseline at `7f7240a` preserves both sides of this distinction as runnable sequences. Save-for-later creates a setup token and payment token before using `vault_id`; save-during-purchase puts `attributes.vault.store_in_vault` on the initial Order and later reuses the vaulted method. The examples cover PayPal and card paths, including 3DS card variants, but do not prove merchant eligibility or replace current stored-credential requirements.

### Developer CLI webhook examples at `2124108`

The [[source-github-developer-cli|Developer CLI templates]] separate `CHECKOUT.ORDER.SAVED` (an order) from `VAULT.PAYMENT-TOKEN.CREATED` (a reusable credential). In the latter PayPal wallet example, `resource.id` is the payment token, `resource.customer.id` identifies the customer and `resource.metadata.order_id` links the purchase. The deletion example contains only the token ID and update time in its resource. Neither is a Venmo example. These are test payloads, not a guarantee that every event includes an order ID.

### v6 sample server boundary at `b5f2df2`

The HTML sample implements PayPal and card save-without-purchase by creating a setup token, collecting browser approval, and upgrading it with `VaultController.createPaymentToken()`. The resulting long-lived token is passed to a placeholder database function and deliberately not returned to the browser. Purchase-with-vault examples separately set `storeInVault: ON_SUCCESS` for PayPal and Apple Pay orders.

This is orchestration evidence, not a production token store: `savePaymentTokenToDatabase()` remains unimplemented in the sample.

> [!warning] Contradiction - React save-card success is not durable vaulting
> Review at `default-branch@bb23e7c` narrows the earlier repository-wide description: the React save-card example creates and submits a setup token, then displays success without calling `/paypal-api/vault/payment-token/create`. The HTML card example does make that request, but the shared server still has no implemented database persistence. The React gap already exists at `de90a89`; the new name field does not fix or introduce it. Source: [[source-github-v6-web-sdk-sample-integration]].

### Direct v6 save-payment guidance at `54e132e`

The December 30, 2026 [[source-github-v6-web-sdk-sample-integration|guide update]] keeps the `VAULT_WITHOUT_PAYMENT` callback flow below. The browser receives a client token and passes the approved setup token to the merchant server. Resolve `onApprove` only after the server has exchanged the setup token and stored the permanent token against the signed-in customer. Reject a failed save. This is distinct from editing an existing method or charging it.

> [!warning] Contradiction - production storage versus the runnable demo
> Step 8 says to return only status and never log or expose the payment token. The unchanged Node route still returns `paymentTokenId` and `customerId` for local testing; the HTML demo logs and displays them. Its database helper does nothing, so `SUCCESS` does not prove storage. Even the revised Step 7b logs the status without rejecting a failure conveyed in an HTTP 2xx body. See [[source-github-v6-web-sdk-sample-integration]].

> [!info] Evolving - PayPal Credit save-payment coverage
> Steps 5 and 5b now show only `createPayPalSavePaymentSession`, omitting the `createPayPalCreditSavePaymentSession` entry at `a8cdccf`. This documentation change does not undo the [[source-github-paypal-js|React 10.6.2 Credit routing fix]] or establish runtime removal or merchant eligibility. Step 3 still describes Credit's `canBeVaulted` field. One-time Credit checkout remains in [[paypal-checkout]].

> [!warning] Contradiction - RulesHub save and reuse examples
> The [[source-github-ruleshub|RulesHub v5 upgrade pack at f46b10a]] specifies a void save approval and reads `data.setupToken` in its button snippet. [[source-github-paypal-js|Core 12]] declares `vaultSetupToken` and a Promise-returning approval. Follow the exchange and storage checks above. The pack's returning-buyer example also mixes v5 Buttons with a local row ID in `vault_id`. A database key can identify a buyer's selection to the merchant server, but it is not the permanent PayPal token. See the direct sample's separate edit and submit paths below.

### Direct v6 save-payment callback at `a8cdccf`

The December 19 sample guide recommends a `createVaultSetupToken` callback in `createPayPalSavePaymentSession` (or its Credit counterpart), using client-token authentication and `findEligibleMethods({currencyCode: "USD", paymentFlow: "VAULT_WITHOUT_PAYMENT"})`. Call `start()` directly on click, return `{ vaultSetupToken }` from the callback, and exchange the approved setup token on the server for a permanent payment token. An eager setup token or a single reused promise passed to `start` remains an alternative; use only one provisioning mechanism. The demo returns/logs payment and customer IDs for local testing, whereas production keeps the permanent payment token server-side. The guides address PayPal/Credit, not a new Venmo save-payment example. See [[source-github-v6-web-sdk-sample-integration]].

### Direct v6 returning-buyer sample at `a318bcf`

The September 29, 2026 direct-PayPal sample adds `paypal-saved-payment-methods`, the `<paypal-saved-payment-methods>` element and `createPayPalEditSavedPaymentSession({ commit: false, ... })`. A browser-safe client token carries either `target_customer_id` or `claims[]=vault_id:<id>`; a `B-`-prefixed input selects `billing_agreement_id` instead. These are the sample's token-request rules, not interchangeable Braintree token-generation APIs.

Editing starts with an order that omits the vault ID, records the approved order ID, and captures it on a separate Submit Order action. Direct submission instead includes `paymentSource.paypal.vaultId` and skips another capture if Create Order already returned `COMPLETED`. Customer-ID-only configuration requires approval first because the direct-submit branch requires a vault ID. This is static HTML/JavaScript integration evidence; the React sample only advances its wrapper range to `^10.5.2`, without adding a returning-buyer page. Source: [[source-github-v6-web-sdk-sample-integration]]; history: [[changelog-github-v6-web-sdk-sample-integration]].

> [!warning] Contradiction - identifier instruction is not enforced
> The HTML says to enter either vault ID or customer ID, not both. The client and token route forward both when supplied and also permit neither. The save-payment route now returns token/customer IDs for local development despite the unchanged production warning to keep them server-side. Database persistence remains empty, and the server does not bind supplied identifiers to an authenticated merchant customer. Treat this as a demo, not a production vault store or authorization design. See [[source-github-v6-web-sdk-sample-integration]].

### Unreleased Checkout Components presentation fix at `4d94f89`

The December 19 reviewed main-branch delta adds full-height CSS to saved-payment-methods component and prerender iframes; the parent resize handler and token/session behavior are unchanged. It does not establish a new v6 checkout or vaulting callback, a release beyond `5.0.442`, or hosted deployment. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

### Version 10.0.1 package evidence

`@paypal/paypal-js@10.0.1` adds optional `vaultSetupToken` to the legacy Buttons `OnApproveData` type. Its expanded `createVaultSetupToken` JSDoc covers PayPal and Venmo vault-without-purchase: return a server-created Vault API setup token, using `payment_source.venmo` for Venmo. In these flows, `onApprove` returns `data.vaultSetupToken` while `data.orderID` is empty.

### Version 10.0.3 v6 package evidence

`@paypal/paypal-js@10.0.3` adds a typed v6 Venmo vault-without-payment path to the `venmo-payments` component. `createVenmoSavePaymentSession()` accepts save-session callbacks, and approval returns `{ vaultSetupToken }`. The session's `start()` accepts the existing Venmo `auto`, `popup`, or `modal` presentation options plus an optional promise resolving to `{ vaultSetupToken }`.

This package evidence establishes the public TypeScript contract at `10.0.3`; it does not independently prove production eligibility, account enablement, or runtime behavior owned by `paypal/paypal-checkout-components`.

> [!warning] Venmo setup-token delivery varies
> The [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo-v6|December v6 platform guide]] says `start()` resolves when the setup token exists. Its `onApprove` payload has no `vaultSetupToken` property. Obtain the token as `orderId` or `session.vaultSetupToken`. Keep that guide separate from the package contract above and the [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo|v5 Buttons flow]] with `onApprove({ vaultSetupToken })`.

### React `10.6.0` Venmo vault integration

At the October 5, 2026 shared SHA `cbec2ba`, core `11.2.1` adds optional `savePayment` to one-time Venmo session options, while React `10.6.0` explicitly forwards it when creating that session. The existing one-time button inherits the prop through its hook. This requests vaulting with a purchase; it does not replace server-owned order creation, finalization or vault-result verification.

The new `/sdk-v6` exports `VenmoSavePaymentButton` and `useVenmoSavePaymentSession` wrap the core save-without-purchase contract already present at `10.0.3`. Supply exactly one typed token path: lazy `createVaultToken: () => Promise<{ vaultSetupToken: string }>` is invoked on click and passed as the second `start()` argument, or an eager `vaultSetupToken` initializes the session and `start()` receives presentation options only. Approval returns a setup token, not a permanent payment token or proof of storage. The merchant must perform and verify the appropriate server-side token exchange and customer association.

Load `venmo-payments` under `PayPalProvider`, retain explicit environment and eligibility checks, and handle cancellation/errors. The button waits for hydration and disables on SDK loading/error; `isPending` is not a vault-operation lock. Session creation errors enter hook state, but the click handler does not catch rejected token creation or `session.start()` into that state. Custom-hook consumers must handle rejection, and the prebuilt button has no explicit rejection-catching layer. The locally typed temporary `sandboxSupport` flag is not universal sandbox or account availability evidence. Source: [[source-github-paypal-js]]; release history: [[changelog-github-paypal-js]].

> [!warning] Contradiction - historical Venmo availability guidance
> React `10.6.0` supplies an implemented save-without-purchase wrapper in addition to the older core type. This strengthens repository integration evidence but does not resolve the older product documentation's exclusion or establish deployed runtime and merchant eligibility. Preserve the older warning below; verify the product/account separately before offering this flow.

### checkout-components `5.0.425` runtime evidence

The matching checkout runtime provides a Venmo `VAULT_WITHOUT_PURCHASE` funding flow and a `createVaultSetupToken` prop on its protected Venmo component. The funding path is disabled unless the `venmoVaultWithoutPurchase` experiment is true, and vaultable display state cannot be combined with shipping callbacks for native app-switch or QR flows.

This closes the earlier package-only evidence gap at the source-code level, but it does not resolve merchant availability: both the package and runtime can expose staged or gated contracts. Current product documentation and account eligibility remain required before offering Venmo save-without-purchase.

> [!warning] Contradiction — Venmo save without purchase
> The 2025 Checkout guidance excluded Venmo for purchase later. The [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo-v6|December 26, 2026 v6 Platforms guide]] documents US platforms and marketplaces saving Venmo without a purchase in the seller’s vault. The server exchanges the setup token after payer approval. Live use requires seller onboarding and PayPal vetting. A session declaration in `@paypal/paypal-js@10.0.3` alone cannot confirm account eligibility or runtime behavior.

## `stored_credential` Fields (for subsequent charges via Orders API)

> [!warning] Two separate APIs, two different schemas
> `usage_pattern` belongs to the **Payment Method Tokens v3 API** (setup token creation). The **Orders v2 API** `stored_credential` object uses `payment_type` instead. Mixing them causes `MISSING_REQUIRED_PARAMETER`. Verified against sandbox 2026-04-22.

```json
{
  "payment_initiator": "MERCHANT",
  "payment_type": "RECURRING",
  "usage": "SUBSEQUENT",
  "previous_network_transaction_reference": {
    "id": "<network_txn_id from first capture>",
    "network": "VISA"
  }
}
```

`previous_network_transaction_reference.id` comes from `purchase_units[0].payments.captures[0].network_transaction_reference.id` in the first transaction response. The earlier guidance here required this ID for all subsequent charges. The December 26, 2026 [[source-paypal-portal-expanded-best-practices|Expanded Checkout guide]] distinguishes who processed the first customer-initiated transaction. For PayPal, it prioritizes `previous_transaction_reference` and says retrieval is automatic. For a different processor, it lists `previous_network_transaction_reference` as the second choice (lines 146–156).

## `payment_type` Values (Orders API `stored_credential`)

- `RECURRING` — scheduled recurring charge (subscription)
- `UNSCHEDULED` — merchant-initiated, no fixed schedule
- `ONE_TIME` — single use of stored credential

## `usage_pattern` Values (Payment Method Tokens v3 API only)

- `SUBSCRIPTION_PREPAID` / `SUBSCRIPTION_POSTPAID` — subscription billing plan
- `RECURRING_POSTPAID` — recurring without fixed schedule
- Unscheduled and installment patterns also available

## Server SDK

The exact `@paypal/paypal-server-sdk@2.3.0` baseline uses `VaultController`:

- `vaultController.createSetupToken()` — create a setup token
- `vaultController.createPaymentToken()` — create a payment token from an approved source
- `vaultController.listCustomerPaymentTokens()`, `getPaymentToken()`, and `deletePaymentToken()` — manage customer tokens

Its generated model surface includes PayPal, Venmo, Apple Pay, card, bank, and token request/response shapes. That type coverage does not establish merchant eligibility or regional availability; the package README labels its Vault controller US-only. See [[source-github-paypal-typescript-server-sdk]].

### Exact REST contract baseline at `90e8041`

Payment Method Tokens 3.4 defines create/list/get/delete payment tokens and create/get setup tokens. Its payment-source union includes card, PayPal, Venmo, and Apple Pay; wallet `usage_pattern` belongs to this Vault contract. Orders 2.32 separately uses `stored_credential.payment_type` for subsequent card charges. These schemas confirm contract shape, not rollout or merchant eligibility. See [[source-github-paypal-rest-api-specifications]].

For current vaulting fields, check the [PayPal Developer Portal](https://developer.paypal.com/api/rest/) for the specific operation: Orders v2 for saving during checkout, Payment Method Tokens v3 for setup and token exchange. The [[source-github-paypal-rest-api-specifications#Evidence Boundary|December 10 README update]] warns that GitHub can lag. An unchanged Venmo schema does not settle which flows a seller can use.

## Eligibility

- US buyers and merchants only (for recurring payments module)
- Card vaulting requires **Expanded Checkout approval**; supported in 35 countries (AU, AT, BE, BG, CA, CN, CY, CZ, DK, EE, FI, FR, DE, HK, HU, IE, IT, **JP**, LV, LI, LT, LU, MT, NL, NO, PL, PT, RO, SG, SK, SI, ES, SE, GB, US)
- **Venmo** can be saved during US checkout. The 2025 matrix excluded saving without purchase. The December 26, 2026 platform guides document US purchase-later flows for merchants and platforms through JavaScript SDK v5 and Payment Method Tokens v3, plus a seller-owned v6 flow for platforms and marketplaces. Check live approval, applicable seller onboarding and the deployed runtime. Package types alone do not establish availability.

## Relevant Companies

- [[paypal]] — PayPal company overview

## Android Version 3 Vault Lifecycle

The `3.1.0` delta resolves the `3.0.0` restricted-`TokenType` problem and initializes the demo's `CardClient` before vaulting, retaining that instance for challenge completion. Shopper-session prewarming, explicit finish handling and server-side payment-token exchange remain required. These are code-level fixes, not a reproduced successful vault operation. Source: [[source-github-paypal-android]]; history: [[changelog-github-paypal-android]].

The full `paypal-android@3.0.0` baseline replaces `PayPalWebCheckoutClient` and request objects with `PayPalClient` in `com.paypal.android:paypal-payments`. Prewarm with `createPayPalSession(TokenType.VAULT_ID, userIdentity, urlConfig, userAction)`, then call `vault(activity, setupTokenId, PayPalResultCallback)`. Presentation success is not consent completion: finish the returning intent with `finishVault(intent)`, then exchange the approved setup token server-side. A session is consumed per launch attempt; restoring browser auth state does not restore prewarming.

For purchase-with-vault, the demo sets `ON_SUCCESS` on the merchant-created order, prewarms an `ORDER_ID` session, starts checkout, resolves its return, and completes the order server-side. Its standalone PayPal setup-token sample uses `MERCHANT`, unlike the older `PLATFORM` guide below; choose the merchant model from authoritative server requirements, not by merging the examples. `PayPalUserIdentity.existingPayPalSessionId` identifies a shopper session, not a saved payment credential or authorization for an automatic charge.

The required `TokenType` is library-group restricted at `3.0.0`. The card-vault sample additionally never initializes its nullable client before invoking `vault`; do not copy that wiring. These are exact-version source findings, not sandbox execution results. Source: [[source-github-paypal-android]]; history: [[changelog-github-paypal-android]].

## Save PayPal Wallet (during purchase, Android SDK)

Uses `PayPalWebCheckoutClient` (browser-based web checkout) - not `CardClient`. At `paypal-android@2.3.0`, the older listener examples are version 1 history:

- **Deep link**: requires `deepLinkUrlScheme` (e.g. `"com.myapplication.android"`) for browser return
- **Start**: `start(activity, request, callback)` reports browser-presentation success or failure; the synchronous two-argument overload is deprecated
- **Finish**: `finishStart(intent)` reports `Success`, `Canceled`, `Failure`, or `NoResult`
- **Returning payer**: pass saved `vault.id` as payment source in next Create Order — no `customer.id` in body
- **Create Order payload**: identical to JS SDK PayPal vault (`store_in_vault: ON_SUCCESS`, `usage_type: MERCHANT`, `customer_type: CONSUMER`)
- **APPROVED vs VAULTED** + webhook — check this purchase flow separately from setup-token exchange

## iOS Version 3 Vault Lifecycle

The full additive `paypal-ios@3.2.0` review adds a separate Venmo checkout client, not a Venmo vault API. Its order approval result is not a setup token, permanent saved credential or capture confirmation. Existing PayPal `vault(setupTokenID:completion:)`, session prewarm and server token exchange remain separate; no new Venmo save/returning-buyer capability is inferred from the module. Source/history: [[source-github-paypal-ios]], [[changelog-github-paypal-ios]].

The `3.1.1` delta forwards optional BN code into shopper-session context without changing vault API signatures or server token-exchange requirements. Its cumulative changelog marks `3.0.0` unsupported and points to `3.1.0`; earlier snapshots below remain historical evidence, not recommended integration targets. Source/history: [[source-github-paypal-ios]], [[changelog-github-paypal-ios]].

The full `3.1.0` baseline raises the deployment minimum to iOS 16 and correctly forwards the selected action (`.setupNow` -> `COMMIT`, `.continue` -> `CONTINUE`, `.payNow` -> `PAY`). It removes local installed-app gating and sends an optimistic installed flag for eligibility; the server decision and successful OS Universal Link open still govern app switching, otherwise browser fallback applies. The earlier hardcoded-PAY finding below is specific to `3.0.0`; the documented invalid-action error is still absent. Server token exchange, validated returns and re-prewarming remain necessary. See [[source-github-paypal-ios]].

The full `paypal-ios@3.0.0` baseline replaces the wallet request-object API with `PayPalClient` in `PayPalPayments`. Call `createPayPalSession(sessionType: .vaultWithoutPurchase, userIdentity: ..., urlConfig: ..., userAction: ...)`, create the setup token on the merchant server, then `vault(setupTokenID:completion:)`. An existing shopper-session ID is an identity/session hint, not a permanent payment token. The session task is consumed per launch attempt.

The app-switch return is delivered to `handleReturnURL`; browser approval uses the SDK's authentication callback. `PayPalVaultResult.tokenID` is the approved setup token, not a durable vault credential: exchange it server-side for a payment token and verify the customer association. Purchase-with-vault instead sets `ON_SUCCESS` on the order, uses `.checkout`, and completes the order on the merchant server. The direct-merchant demo retains `usageType: MERCHANT`; older `PLATFORM` guidance below is not silently replaced.

At `3.0.0`, the selected `userAction` is not forwarded into the session request (default `PAY`), and app-switch returns are parsed without host/scheme/order binding inside the handler. Route only validated app callbacks and verify server results; these are static source findings, not reproduced payment outcomes. Sources: [[source-github-paypal-ios]], [[changelog-github-paypal-ios]].

## Save PayPal Wallet (during purchase, iOS SDK)

Uses `PayPalWebCheckoutClient` - same pattern as Android but Swift/SwiftUI. The older product guide below uses the version 1 delegate API; `paypal-ios@2.0.1` uses completion `Result` or async/await instead.

- **Button**: `PayPalButton.Representable()` (SwiftUI)
- **Version 2 result**: `start(request:completion:)` returns `Result<PayPalWebCheckoutResult, CoreSDKError>`; async `start(request:)` is also available
- **Version 1 history**: `PayPalWebCheckoutDelegate` with success, failure, and cancellation callbacks
- **Availability**: 35 countries (unlike iOS card vault which says US only)
- **Returning payer**: `vault.id` as payment source — same as Android
- **Snippet uses `environment: .live`** — may require live environment testing

## Save Cards (during purchase, iOS SDK)

Same server-side payload and `customer.id` returning payer pattern as Android SDK. iOS-specific differences:

- **UI**: SwiftUI `Toggle` (vs Android Compose `Checkbox`)
- **Client**: `CardClient(config: coreConfig)` — no `activity` context needed
- **Version 2 result**: `approveOrder(request:completion:)` returns `Result<CardResult, CoreSDKError>`; async `approveOrder(request:)` is also available
- **Version 1 history**: `CardDelegate` callbacks remain relevant only to 1.x integrations
- **SCA enum**: `.scaAlways` / `.scaWhenRequired` (vs `SCA.SCA_ALWAYS`)

> [!warning] Contradiction — iOS card vault availability
> This page states **US only**, while Android SDK and JS SDK card vaults both support 35 countries. May be a documentation error — verify before assuming geographic restriction.

## Save Cards (during purchase, Android SDK)

Same vault pattern as JS SDK but with Android-specific differences:

- **Returning payer**: `customer.id` passed in `payment_source.card.attributes.customer.id` in Create Order body — not via `target_customer_id` in a token request
- **PCI handling**: `CardClient.approveOrder()` handles card data and PCI compliance; requires `returnUrl` with custom app scheme
- **Version 2 callback**: `approveOrder(request, CardApproveOrderCallback)` returns `Success`, `Failure`, or `AuthorizationRequired`
- **3DS completion**: present the returned challenge, then pass the deep-link intent to `finishApproveOrder(intent)`
- **APPROVED vs VAULTED** + `VAULT.PAYMENT-TOKEN.CREATED` webhook — check this purchase flow separately from setup-token exchange
- **RTAU**: subsequent next step links to real-time account updater

## Save PayPal for Purchase Later (JS SDK)

Uses `window.paypal.Buttons({ createVaultSetupToken, onApprove })` — same Buttons component as checkout but with `createVaultSetupToken` instead of `createOrder`:

- Load SDK with `data-user-id-token`; returning payer: `target_customer_id` in token request
- Setup token: `POST /v3/vault/setup-tokens` with `payment_source.paypal` + `experience_context` (return/cancel URLs required)
- Payer approves in PayPal pop-up → `onApprove({ vaultSetupToken })`
- Server upgrades to payment token: `POST /v3/vault/payment-tokens`
- `merchant-id` param included in SDK script tag for this example

## Save PayPal for Purchase Later (iOS SDK)

Uses `PayPalWebCheckoutClient.vault()` - the same client as web payments:

- **Module**: `PayPalWebPayments`
- **Request**: `PayPalVaultRequest(setupTokenID:)` — no `fundingSource` param
- **Version 2 result**: `vault(_:completion:)` returns `Result<PayPalVaultResult, CoreSDKError>`; async `vault(_:)` is also available
- **Cancellation**: reported as `PayPalError.vaultCanceledError`, not a separate delegate callback
- **Version 1 history**: the older guide uses `PayPalVaultDelegate` via `vaultDelegate`
- **Usage-type discrepancy**: the older guide uses `PLATFORM`, while the `2.0.1` repository demo uses `MERCHANT`
- **`environment: .sandbox`** — unlike iOS card purchase-later which uses `.live`

> [!warning] iOS PayPal vault `usage_type` discrepancy
> The older iOS purchase-later guide sends `PLATFORM`; the `paypal-ios@2.0.1` demo sends `MERCHANT`. This may reflect platform-facilitated versus direct-merchant context or documentation drift. Verify the merchant model before choosing a value.

## Save Cards for Purchase Later (iOS SDK)

Swift equivalent of Android cards purchase-later. Uses `CardClient.vault()`:

- **Installation**: CardPayments framework via SPM (`https://github.com/paypal/paypal-ios/`)
- **Version 2 result**: `vault(_:completion:)` returns `Result<CardVaultResult, CoreSDKError>`; async `vault(_:)` is also available
- **Cancellation**: reported as `CardError.threeDSecureCanceledError` when the 3DS challenge is canceled
- **Version 1 history**: the older guide uses `CardVaultDelegate` callbacks
- **Setup token status**: `CREATED` (same as Android, no payer action for cards)
- **Returning customer**: `customer.id` in setup token request body
- **`environemnt: .live` typo** — same as iOS card during-purchase guide

## Save PayPal for Purchase Later (Android SDK)

Uses `PayPalWebCheckoutClient.vault()` — same client as during-purchase, vault-specific method:

- **Module**: `paypal-web-payments`
- **Request**: `PayPalWebVaultRequest(setupTokenId)`
- **Presentation result**: `vault(activity, request)` returns success or failure for launching the browser challenge
- **Completion result**: `finishVault(intent)` returns `Success`, `Failure`, `Canceled`, or `NoResult`
- **Setup token**: `usage_type: PLATFORM` (vs `MERCHANT` in during-purchase — potential doc inconsistency)
- **Setup token status**: `PAYER_ACTION_REQUIRED` (unlike cards which return `CREATED`)

> [!warning] `usage_type` discrepancy
> Purchase-later Android PayPal uses `PLATFORM`; during-purchase Android and JS SDK purchase-later use `MERCHANT`. May reflect platform-facilitated vs direct merchant payments — verify before deploying.

## Save Cards for Purchase Later (Android SDK)

Uses `CardClient.vault()` — not `approveOrder()`. Key distinctions:

- **Version 2 callback**: `CardVaultCallback` receives `Success`, `Failure`, or `AuthorizationRequired`
- **Challenge completion**: `finishVault(intent)` resolves the returned deep link
- **Setup token status**: `CREATED` (not `PAYER_ACTION_REQUIRED`)
- **Returning customer**: `customer.id` in setup token request body
- **Result**: `CardVaultResult.setupTokenID` → send to server → upgrade to payment token
- **`CoreConfig`** uses `.live` environment in snippet (same pattern as iOS PayPal vault)

## Save PayPal (Payment Method Tokens API — server-side)

Pure server-side; no client SDK. Requires billing agreement / reference transaction approval from account manager.

- **Setup token**: `usage_type: MERCHANT` (not `PLATFORM`); includes `shipping_preference: SET_PROVIDED_ADDRESS` and `payment_method_preference: IMMEDIATE_PAYMENT_REQUIRED` — not seen in other guides
- **`description`** field on PayPal payment source (payer-visible)
- **Setup token expires after 3 days** — explicitly documented
- **Merchant Customer ID** optional field for mapping to internal system
- **`PayPal-Client-Metadata-Id` header** in off-session Orders API request

## Save Cards (Payment Method Tokens API — server-side SAQ D)

Pure server-side; raw card number in setup token request — PCI SAQ D required. Three verification modes:

| Mode | `verification_method` | Status | Notes |
| --- | --- | --- | --- |
| None | (absent) | `APPROVED` | Format check only |
| Smart auth | `SCA_WHEN_REQUIRED` | `APPROVED` | Zero-value auth; minimal hold if unsupported (not auto-voided) |
| 3D Secure | `SCA_WHEN_REQUIRED`/`SCA_ALWAYS` | `PAYER_ACTION_REQUIRED` | Payer redirected; GET setup token after approval for 3DS data |

- **`experience_context`** with `brand_name`/`locale` on card setup token (unusual — typically for PayPal)
- **Off-session charge**: list tokens by `customer_id` → `payment_source.card.vault_id` in Orders API
- **Sandbox AVS/CVV testing**: set Address Line 1 to `AVS_X_NNN` values; set CVV to specific codes (see source)

## Save Cards for Purchase Later (JS SDK)

No purchase transaction — pure vault flow using setup token → payment token:

1. Server: `POST /v3/vault/setup-tokens` with empty `payment_source.card: {}`
2. Client: `createVaultSetupToken` callback (replaces `createOrder` — **cannot coexist**)
3. Payer fills CardFields → SDK updates setup token
4. `onApprove` returns `{ vaultSetupToken }` (+ `liabilityShift` for 3DS)
5. Server: `POST /v3/vault/payment-tokens` → payment token + `customer.id`

**Security**: don't expose token IDs client-side — create separate IDs server-side.

## Save for Purchase Later (off-session)

The December 26, 2026 platform guides cover US Venmo saving without purchase for direct merchants and platforms through [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo|JavaScript SDK v5]] or the [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-payment-tokens-api-venmo|server API]]. The [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo-v6|v6 guide]] covers platforms and marketplaces saving on behalf of sellers. The server exchanges the approved setup token for a payment token. Confirm live approval and any required onboarding for your account.

The 2025 integration matrix says all four paths (JS SDK, Payment Method Tokens API, Android SDK, and iOS SDK) support PayPal and cards, with no Venmo purchase-later path. The later `@paypal/paypal-js@10.0.3` declaration conflicts with that matrix by adding a v6 Venmo save-payment session; use package-qualified evidence and verify the deployed runtime before treating Venmo as supported.

JS SDK caveat: client-side only integration saves PayPal Wallets only; client+server (Expanded Checkout) required to also save cards.

See [[source-paypal-save-payment-methods]] for integration path table.

## Save PayPal Wallet (during purchase, Orders API)

Server-side only, no client SDK. Requires **reference transaction approval** (contact account manager).

- **Two-step flow**: Create order → `PAYER_ACTION_REQUIRED` → payer approves via redirect → capture
- **`experience_context`**: `return_url` + `cancel_url` required; no `data-user-id-token`
- **`customer_type`** absent from payload (unlike JS SDK which includes it)
- **Webhook `VAULT.PAYMENT-TOKEN.DELETION-INITIATED`** — only documented on this page
- **No Venmo** support

## Save Cards (during purchase, Orders API)

For merchants who are PCI SAQ D compliant. Raw card `number` + `expiry` passed directly in the Create Order body — no client-side SDK component.

- **Single-step**: create + capture in one request (no separate approve step)
- **3DS**: `payment_source.card.attributes.verification.method: SCA_WHEN_REQUIRED` inline; `PAYER_ACTION_REQUIRED` returned if triggered
- The December [[source-paypal-portal-api-orders-v2-save-with-purchase-cards|direct Orders API card guide]] limits saving to PayPal and cards. The separate [[source-paypal-portal-sdk-js-save-with-purchase-venmo|JavaScript SDK v6 Venmo guide]] uses Orders v2 with Venmo vault attributes for US buyers. That example does not establish standalone Venmo vaulting through the direct integration.
- **Returning payer**: no `customer.id` shown in this guide (unlike SDK flows)
- **APPROVED vs VAULTED** + webhook — same pattern

See [[source-paypal-save-cards-orders-api]] for full detail.

## Save Venmo (during purchase, JS SDK)

Venmo vault follows the same pattern as PayPal Wallet but with key restrictions:

- **US only** — no other countries supported
- The July guide called for live testing. The December [[source-paypal-portal-sdk-js-save-with-purchase-venmo|v6 guide]] includes sandbox examples. The [[source-paypal-portal-venmo-test|Venmo testing guide]] lists sandbox support for one-time checkout and vault setup. It excludes later vault purchases, desktop QR checkout and settlement, and gives no SDK version.
- The July example uses `payment_source.venmo` and omits `customer_type`. The December JavaScript SDK v6 example sets `payment_source.venmo.attributes.vault.customer_type` to `CONSUMER`.
- The July guide and December v5 guide describe a QR code on desktop or when Venmo is absent. The December v6 guide describes automatic popup or redirect selection.
- The July and [[source-paypal-portal-sdk-js-v5-save-with-purchase-venmo|December v5]] guides exclude `onShippingAddressChange`, `onShippingChange` and `onShippingOptionsChange` when saving Venmo.
- The December v5 Venmo capture example includes `user_name` and a full address. The v5 PayPal example shows only `country_code` in its address object.

## Save PayPal Wallet (during purchase, JavaScript SDK v5)

A distinct vault path that uses the Orders v2 API rather than the setup token flow:

1. Generate user ID token: `POST /v1/oauth2/token` with `response_type=id_token`
2. For returning payers, include `target_customer_id` (PayPal-generated ID, not your internal ID)
3. Load JS SDK with `data-user-id-token="YOUR-ID-TOKEN"` — triggers vault-aware button rendering
4. Create order with `payment_source.paypal.attributes.vault.store_in_vault: ON_SUCCESS`
5. Check the vault status after authorization or capture. If `VAULTED`, store the returned vault and customer IDs. If `APPROVED`, the vault ID is pending. Subscribe to `VAULT.PAYMENT-TOKEN.CREATED` for `resource.id` and `resource.customer.id`. See the [[source-paypal-portal-sdk-js-v5-save-with-purchase-paypal|December v5 instructions and conflicting warning]].

The `customer.id` is a PayPal-generated identifier — store it against the payer in your system. On return visits, pass it via `target_customer_id` in the token request; the SDK renders saved methods as one-click buttons automatically.

The December [[source-paypal-portal-sdk-js-save-with-purchase-paypal|JavaScript SDK v6 guide]] initializes with `clientId`, requests `ON_SUCCESS` vaulting on the order and retrieves `payment_source.paypal.attributes.vault.id` via Get Order after checking capture success.

### Returning-buyer identity versus payment credentials

The `target_customer_id` above belongs in the server's ID-token request. In `@paypal/sdk-client@4.0.206`, `getUserIDToken()` reads the user ID token or falls back to an SDK token. Only the SDK token feeds `getCustomerId()`, which decodes `options.customer_id`. An ID token alone therefore yields an empty string from this particular helper, not proof that the buyer is unknown. Do not supply both: `getSDKToken()` throws when both are present.

Neither the decoded ID nor the separate client-token access token is a saved `vault.id`. These helpers do not select a saved method, record consent or establish an equivalent v6 checkout option. Keep Braintree's `preferredPaymentMethodToken` flow separate (see [[paypal-braintree-integration]]). Source: [[source-github-paypal-sdk-client]]; history: [[changelog-github-paypal-sdk-client]].

> [!info] Saving with or without a purchase
> The [[source-paypal-portal-api-save-with-purchase-save-payment-methods|Payment Method Tokens guide]] says no purchase is required despite its URL. The [[source-paypal-portal-sdk-js-v5-save-with-purchase-paypal|JavaScript SDK v5 guide]] warns against saving during purchase but also describes an `ON_SUCCESS` flow for that case. Check the flow before using those instructions.

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-sdk-js-save-with-purchase-cards]] - 2026-12-26 · JavaScript SDK v6 Card Fields guide to opt-in card saving with a one-time Orders v2 purchase in listed markets, requiring an existing card integration, PayPal approval for advanced card processing and a `VAULT.PAYMENT-TOKEN.CREATED` subscription to retrieve the vault ID when vault status is `APPROVED`
- [[source-paypal-portal-sdk-js-save-with-purchase-paypal]] - 2026-12-26 · JavaScript SDK v6 guide to saving a PayPal Wallet with a one-time purchase, enabling Save payment methods and checking server-side capture success before retrieving the Orders v2 vault token
- [[source-paypal-portal-sdk-js-v5-save-with-purchase-apple-pay]] - 2026-12-26 · Apple Pay save-with-purchase guide for JavaScript SDK v5 and Orders v2 covering merchant-initiated recurring charges, live eligibility review, the required `VAULT.PAYMENT-TOKEN.CREATED` subscription for `APPROVED` vault status and conflicting returning-buyer checkout guidance
- [[source-paypal-portal-sdk-js-v5-save-with-purchase-venmo]] - 2026-12-26 · JavaScript SDK v5 guide to saving Venmo during US checkout, with merchant eligibility review, live testing and a required `VAULT.PAYMENT-TOKEN.CREATED` subscription to retrieve the vault ID when vault status is `APPROVED`
- [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo]] - 2026-12-26 · Venmo for purchase later with JavaScript SDK v5 · US only, approved business accounts and onboarded platform sellers, server-side token exchange after payer consent without a purchase, required risk data for later charges
- [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo-v6]] - 2026-12-26 · JavaScript SDK v6 guide for platforms saving US Venmo accounts in a seller’s vault without a purchase, with seller onboarding and PayPal vetting for live use, a client-token-only optional eligibility check and no sandbox support for subsequent purchases
- [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-payment-tokens-api-venmo]] - 2026-12-26 · US-only Venmo saving without a purchase through Payment Method Tokens v3 and later charges through Orders v2, with live vault approval, required risk data and live-only testing of subsequent purchases

### Earlier entries

- [[source-paypal-portal-api-orders-v2-save-with-purchase-cards]] - 2026-12-26 · Orders v2 guide to saving cards during checkout with approved Expanded Checkout, PCI SAQ D for direct card data and `VAULT.PAYMENT-TOKEN.CREATED` subscription for vault IDs when vault status is `APPROVED`
- [[source-paypal-portal-api-payment-tokens-save-without-purchase-cards]] - 2026-12-26 · Server-side Payment Method Tokens v3 guide to saving cards without a purchase in listed markets and charging later through Orders v2, with options including no verification and conditional 3D Secure payer action. Merchants need an existing Advanced Credit and Debit Card Payments integration, PayPal approval of their business account for that service and SAQ D PCI compliance
- [[source-paypal-portal-api-save-with-purchase-save-payment-methods]] - 2026-12-26 · Payment Method Tokens v3 guide to saving cards and PayPal Wallets without a purchase for later Orders v2 payments, covering sandbox and production vaulting, PayPal consent, card authentication and required risk data for customer-initiated PayPal and Venmo token payments
- [[source-paypal-portal-sdk-js-save-with-purchase-venmo]] - 2026-12-26 · JavaScript SDK v6 guide for saving US buyers’ Venmo accounts with a one-time purchase, enabling Save payment methods and retrieving the vault token after successful capture
- [[source-paypal-portal-sdk-js-v5-save-with-purchase-paypal]] - 2026-12-26 · JavaScript SDK v5 guide to saving PayPal Wallets with a purchase, including live vetting, the conflicting warning against saving during purchase and the `VAULT.PAYMENT-TOKEN.CREATED` subscription needed to retrieve the vault ID when vault status is `APPROVED`
- [[source-paypal-portal-sdk-save-without-purchase-paypal]] - 2026-12-26 · JavaScript SDK v6 guide to saving PayPal without a purchase, with sandbox and production vault setup, session eligibility checks and server-side token conversion after customer approval
- [[source-paypal-portal-v5-checkout-best-practice-vaulted]] - 2026-12-26 · PayPal v5 mobile checkout best practices for vaulted payments averaging under $40 per transaction, with onboarding and login guidance and a recommendation to use one-time payments for customer-initiated, nonrecurring purchases

- [[source-braintree-docs-guides-paypal-vault-ios-v7]] — Braintree iOS v7 website guide for PayPal vault-request tokenization and nonce handoff, preserving the dated certificate warning, required device data for non-recurring Vault transactions, and merchant-displayed amount/currency conditions; this Braintree nonce path is distinct from direct PayPal Payment Method Tokens or Orders API vaulting and is not current exact-package, enablement or payment-execution proof.

- [[source-braintree-docs-guides-paypal-vault-android-v5]] — Braintree website guide for PayPal vaulted payments with Android SDK v5, including the authorization-to-nonce flow and consequential certificate and device-data conditions.
- [[source-braintree-paypal-checkout-with-vault-javascript-v3]] - Braintree JavaScript v3 one-time checkout plus Billing Agreement consent, with distinct single-use and implicitly vaulted tokens, server-side customer association, and a returning-customer switch to One-time Payments

- [[source-paypal-checkout-recurring-payment]] — Full recurring payments integration guide
- [[source-paypal-save-payment-methods]] — Save payment methods overview: two vault modes, 34-country eligibility, Venmo vault limitation, integration path table; JS SDK PayPal vault flow (`data-user-id-token`, `target_customer_id`, Create Order payload, APPROVED/VAULTED); Venmo vault (US-only, no sandbox, incompatible callbacks, `user_name` response field)
- [[source-paypal-save-paypal-payment-tokens-api]] — Payment Method Tokens API PayPal vault: billing agreement approval required, `shipping_preference`, `payment_method_preference: IMMEDIATE_PAYMENT_REQUIRED`, 3-day expiry, `PayPal-Client-Metadata-Id` header
- [[source-paypal-save-cards-payment-tokens-api]] — Payment Method Tokens API card vault: SAQ D, 3 verification modes (none/smart-auth/3DS), AVS/CVV test tables, off-session charge via `vault_id`
- [[source-paypal-save-paypal-purchase-later-ios-sdk]] — iOS SDK PayPal purchase-later: `PayPalVaultDelegate`, `PayPalVaultRequest`, `usage_type: PLATFORM`, `PAYER_ACTION_REQUIRED` status
- [[source-paypal-save-cards-purchase-later-ios-sdk]] — iOS SDK cards purchase-later: `CardVaultDelegate`, `cardVaultDidCancel`, `CREATED` setup token status, `customer.id` in setup token body
- [[source-paypal-save-paypal-purchase-later-android-sdk]] — Android SDK PayPal purchase-later: `PayPalWebCheckoutClient.vault()`, `usage_type: PLATFORM` (vs MERCHANT elsewhere), `PAYER_ACTION_REQUIRED` status
- [[source-paypal-save-cards-purchase-later-android-sdk]] — historical Android version 1 card-vault guide, `CREATED` setup token status, and `customer.id` in setup token body
- [[source-paypal-save-paypal-purchase-later-js-sdk]] — JS SDK PayPal purchase-later: Buttons with `createVaultSetupToken`, setup token with `experience_context`, `merchant-id` param, pop-up approval
- [[source-paypal-save-cards-purchase-later-js-sdk]] — JS SDK cards purchase-later: setup token → payment token, `createVaultSetupToken` replaces `createOrder`, 3DS option, token ID security note, 14 test cards
- [[source-paypal-save-paypal-orders-api]] — Orders API PayPal Wallet vault: reference transaction approval required, two-step flow, `experience_context`, `VAULT.PAYMENT-TOKEN.DELETION-INITIATED` webhook
- [[source-paypal-save-cards-orders-api]] — Orders API card vault: SAQ D required, raw card in request, single-step capture, no Venmo support
- [[source-paypal-save-paypal-ios-sdk]] — iOS SDK PayPal Wallet vault: `PayPalWebCheckoutClient`, `PayPalWebCheckoutDelegate`, 35 countries, `vault.id` for returning payers
- [[source-paypal-save-cards-ios-sdk]] — iOS SDK card vault: SwiftUI Toggle, `CardDelegate` protocol, US-only availability (contradicts Android/JS SDK 35-country support)
- [[source-paypal-save-paypal-android-sdk]] — Android SDK PayPal Wallet vault: `PayPalWebCheckoutClient`, deep link scheme, `vault.id` for returning payers, identical payload to JS SDK
- [[source-paypal-save-cards-android-sdk]] — historical Android version 1 listener guide plus Compose checkbox UX, returning-payer `customer.id`, and RTAU
- [[source-paypal-save-applepay-js-sdk]] — Apple Pay vault: APPROVED vs VAULTED status, VAULT.PAYMENT-TOKEN.CREATED webhook, merchant-initiated recurring pattern
- [[source-paypal-save-cards-js-sdk]] — Card vault JS SDK: checkbox UX, SCA_ALWAYS/SCA_WHEN_REQUIRED with vault, usage_type/customer_type/permit_multiple_payment_tokens fields, 14 test cards
- [[source-github-paypal-js]] — versioned core v10.0.1 legacy Buttons setup-token approval types plus React Braintree billing-agreement, checkout-with-vault, and Pay Later evidence
- [[source-github-paypal-sdk-client]] - script token precedence and limits of customer ID decoding
- [[source-github-paypal-checkout-components]] — package-qualified runtime, Venmo setup-token, and eligibility evidence
- [[source-github-paypal-ios]] — cumulative native iOS through `3.1.1`: BN session forwarding, iOS 16+, action/app-switch changes and retained earlier history
- [[changelog-github-paypal-ios]] — package-qualified iOS major-version and patch history
- [[source-github-paypal-android]] — cumulative Android through `3.1.0`: session-first v3 vaulting, public token enum and demo fix; v2 callbacks and Venmo boundary retained
- [[source-github-v6-web-sdk-sample-integration]] — current Web SDK setup-token, payment-token, and purchase-with-vault sample paths
- [[changelog-github-paypal-android]] — package-qualified Android full `3.0.0` and delta `3.1.0` history alongside earlier baselines
- [[source-github-paypal-rest-api-specifications]] — exact-SHA Payment Method Tokens 3.4 and Orders 2.32 schema boundary
- [[source-github-postman-collections]] — exact-commit setup-token, payment-token, save-during-purchase, and returning-buyer sequences
