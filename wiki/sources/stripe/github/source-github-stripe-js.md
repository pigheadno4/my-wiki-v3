---
title: "GitHub: stripe/stripe-js"
type: source
date_ingested: 2026-07-30
date_updated: 2026-12-29
original_format: github-repo
raw_files:
  - "github/stripe/stripe-js/snapshots/2026-12-29-d733afe/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-12-29-9a18803/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/manifest.json"
  - "stripe-changelog-dahlia-2026-03-25-rename-init-checkout-to-init-checkout-elements-2026-11-07.md"
  - "github/stripe/stripe-js/snapshots/2026-11-29-62262ed/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-11-29-6287f71/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-10-18-3de39c5/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-10-18-857e6cd/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-09-27-ad7bd52/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-09-01-9c83132/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/manifest.json"
tags: [stripe, stripe-js, javascript, typescript, elements, checkout, github-repository]
---

## Overview

`stripe/stripe-js` publishes `@stripe/stripe-js`, the CommonJS and ES module loader plus TypeScript declarations for Stripe.js. This cumulative page preserves the approved `@stripe/stripe-js@8.11.0` baseline, the full major-version transition to `@stripe/stripe-js@9.12.1`, and approved declaration deltas through `9.16.0` at commit `e03ec565455178cd2b236f6b495ddc952397c3f0`.

The initial v10 additive full baseline is `10.0.0` at `857e6cd8e0f308e0f685fa1d3eb9c7e5fcb5b784`, following `9.17.0` at `ad7bd52fd1d38edd60968874b1c9546c0134c798`. The `10.1.0` delta at `3de39c594529799c58d589e9260559db1249a173` fixes shared script-load concurrency and extends appearance/WeChat typing. The subsequent `10.2.0` additive full ingest records a Payment Element type migration and Checkout Elements name actions; all earlier sections remain retained.

In `10.5.1`, TypeScript callers can inspect failures when updating an Elements group. A wrapper that directly returns the SDK promise as `Promise<void>` needs a change. See [[source-github-stripe-js#Elements update migration in 10.5.1|the migration example]].

Repository: <https://github.com/stripe/stripe-js>

## Evidence Boundary

- The npm package loads Stripe-hosted Stripe.js; it does not contain a self-hostable Stripe.js runtime.
- Package source proves loader behavior and the public TypeScript contract. It does not prove server API behavior or the implementation behind the remotely loaded `window.Stripe`.
- `@stripe/stripe-js` package versions and Stripe.js release trains are related but distinct. Version-specific answers must identify both when relevant.
- The declarations track a broad API surface, including legacy APIs. A declared method is not by itself a recommendation to start a new integration with that method.
- Current Stripe documentation can be newer than either retained package version. Later package releases are added cumulatively rather than replacing older sections.
- The 9.14.0 upstream release notes retain their empty-section template and do not classify the listed commits. The exact retained comparison is the authority for the release findings below.
- The 9.15.0 release changes declarations only: it does not change the loader or include the remotely hosted Stripe.js implementation. The new types do not independently prove runtime rollout or merchant eligibility.

> [!warning] Contradiction
> The v9 declarations conflict with the April 2026 snapshot in [[source-stripe-checkout-elements-beta-changelog]] on which train is latest and whether `initCheckout()` remains a current entrypoint. Treat that page as historical Clover migration guidance and use package-qualified evidence for version-specific implementation work.

- [[raw/stripe-changelog-acacia-2025-02-24-stripe-js-versioning-2026-11-07]] — 2025-02-24.acacia reference. Hosted Stripe.js versioning and twice-yearly major update cadence.

- [[raw/stripe-sdks-stripejs-versioning-2026-11-07]] — Separate Stripe-hosted Stripe.js versioning and migration guide.

## Grounding Excerpts

> "You cannot include it in a bundle or host it yourself. This package wraps the global `Stripe` function provided by the Stripe.js script as an ES module."
>
> `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/README.md:8-10`

> "Updates for this package only impact tooling around the `loadStripe` helper itself and the TypeScript type definitions provided for Stripe.js."
>
> `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/README.md:13-15`

> "If you call `loadStripe` in a server environment it will resolve to `null`."
>
> `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/README.md:50-55`

> "Ensure that we only attempt to load Stripe.js at most once"
>
> `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/src/shared.ts:101-104`

> "The Stripe object is your entrypoint to the rest of the Stripe.js SDK."
>
> `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/types/stripe-js/stripe.d.ts:1412-1415`

> "export const RELEASE_TRAIN: ReleaseTrain = 'dahlia';"
>
> `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/src/shared.ts:15`

> "Updates for this package only impact tooling around the `loadStripe` helper itself and the TypeScript type definitions provided for Stripe.js. Updates do not affect runtime availability of features of Stripe.js."
>
> `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/README.md:12-16`

> "Form SDK actions omit the client-only update methods that are handled internally by the CheckoutForm UI."
>
> `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/types/stripe-js/checkout.d.ts:774-786`

> "Use `stripe.handleNextAction` to handle the required next action when a SharedPaymentToken has a `requires_action` status."
>
> `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/types/stripe-js/stripe.d.ts:678-688`

> "Control whether the promotion code collection UI is displayed in the CheckoutForm."
>
> `raw/github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/files/types/stripe-js/checkout.d.ts:472-484`

> "Only applies when `allow_promotion_codes`is enabled on the Checkout Session."
>
> `raw/github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/files/types/stripe-js/checkout.d.ts:477-484`

> "The subset of `StripePaymentElementOptions` that can be updated after the `PaymentElement` has been created."
>
> `raw/github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/files/types/stripe-js/elements/payment.d.ts:406-422`

> "Control wallet behavior options in the Payment Element."
>
> `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/elements/payment.d.ts:339-342,400-403`

> "Additional options to configure the Custom Payment Method in the Express Checkout Element."
>
> `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/elements-group.d.ts:1470-1495`

> "[customPaymentMethodId: string]: {available: boolean} | undefined;"
>
> `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/elements/express-checkout.d.ts:600-612`

> "@deprecated Dynamic shipping updates are deprecated in Embedded Checkout."
>
> `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/embedded-checkout.d.ts:164-169`

> `"version": "9.15.0"`
>
> `raw/github/stripe/stripe-js/snapshots/2026-09-01-9c83132/files/package.json:3`

> `metadata?: MetadataParam;`
>
> `raw/github/stripe/stripe-js/snapshots/2026-09-01-9c83132/files/types/api/confirmation-tokens.d.ts:116`

> `buttonBoxShadow?: string;`
>
> `raw/github/stripe/stripe-js/snapshots/2026-09-01-9c83132/files/types/stripe-js/elements-group.d.ts:1250`

## Package Status

| Package | Latest ingested release | Stripe.js train | Evidence status |
| --- | --- | --- | --- |
| `@stripe/stripe-js` | `10.5.1` | `endive` | Full additive ingest with focused reading; earlier history retained |

This table reports wiki ingest progress, not the latest version published upstream.

`10.5.1` remains the latest stable release in this wiki. Separately, [[source-github-stripe-js#Unreleased Stripe.js update at d733afe|default-branch@d733afe]] tightens the Payment Request shipping types and revises Checkout Form access guidance.

## Responsibility and Package Shape

The package manifest exposes:

- CommonJS through `lib/index.js`;
- ES modules through `lib/index.mjs`;
- declarations through `lib/index.d.ts`;
- the side-effect-free loader through the `pure` entrypoint; and
- copied declaration and runtime output through generated `dist` targets referenced by the public entrypoints.

The retained package requires Node.js 12.16 or newer and documents TypeScript 3.1.1 or newer for consumers. Its examples use `loadStripe()`, create an Elements group, mount a Card Element, and call `stripe.createPaymentMethod()` on submit.

## Version 8

### `@stripe/stripe-js@8.11.0`

#### Runtime Loading

The standard entrypoint schedules Stripe.js loading immediately after import. It searches existing scripts under `https://js.stripe.com`, reuses a recognized v3 or named-train script, or injects `https://js.stripe.com/clover/stripe.js`. A single cached promise coordinates concurrent calls. A failed load clears that promise so a later call can retry.

Outside a browser, `loadScript()` resolves to `null`, making import safe in isomorphic code. After loading, `initStripe()` requires a string publishable key, creates the Stripe instance, and registers wrapper name, package version, and load start time when the runtime exposes `_registerWrapper`.

With a test publishable key, the wrapper compares the loaded runtime version with the expected `clover` train and warns on a mismatch. That warning is diagnostic; the wrapper still initializes the returned Stripe object.

#### Standard and Pure Entrypoints

Importing `@stripe/stripe-js` has a script-loading side effect. `@stripe/stripe-js/pure` defers loading until the first `loadStripe()` call.

The pure entrypoint additionally exposes:

```ts
loadStripe.setLoadParameters({advancedFraudSignals: false});
```

The setting must be supplied before `loadStripe()` runs. Repeating the same parameters is tolerated, but changing parameters after the first call throws. If a Stripe.js script already exists, its parameters win and the wrapper warns.

#### Public Stripe.js Surface

The v8 declarations make the `Stripe` object the primary client entrypoint. Major API families include:

- PaymentIntent confirmation and retrieval, including card, wallets, bank methods, BNPL, vouchers, and redirect methods;
- SetupIntent confirmation and retrieval for reusable payment credentials;
- PaymentMethod and ConfirmationToken creation;
- Elements creation through either a client secret or client-side `mode`, amount, and currency;
- Payment Request, token, Source, Orders, Identity, Financial Connections, Radar Session, and Issuing nonce helpers;
- Checkout Elements through `initCheckout()` and its `initCheckoutElementsSdk()` alias; and
- Embedded Checkout through `initEmbeddedCheckout()`.

Constructor options include a connected-account ID, API version override, locale, beta flags, and developer-tooling settings.

#### Elements

The retained Elements declarations cover Card, Payment, Express Checkout, Address, Shipping Address, Link Authentication, AU Bank Account, IBAN, Payment Request Button, Payment Method Messaging, Currency Selector, Tax ID, and Issuing Elements.

Every normal Element inherits lifecycle operations such as `mount`, `blur`, `clear`, `destroy`, `focus`, and `unmount`. `StripeElements` can update group options, fetch updates, submit validation, create supported element types, and retrieve mounted elements.

The Payment Element supports tabs, accordion, or automatic layout; configurable fields, terms, wallets, saved methods, and ordering; and change events carrying completion, value, collapse, and payment-method information.

The Express Checkout Element declares Apple Pay, Google Pay, PayPal, and Link presentation controls; ready, click, confirm, cancel, shipping-address, and shipping-rate events; and resolve or reject callbacks for merchant updates. These declarations describe wallet presentation and confirmation callbacks, not independent recurring-payment capability.

#### Checkout

The v8 `StripeCheckout` contract exposes element factories and `loadActions()`. The action surface includes:

- confirmation;
- promotion-code application and removal;
- shipping and billing address updates;
- email and phone updates;
- line-item quantity changes;
- tax-ID and shipping-option updates; and
- `runServerUpdate()` for a merchant server callback.

The session model includes line items, recurring details, shipping, discounts, taxes, totals, saved payment methods, and status. `StripeEmbeddedCheckout` remains a separate mountable instance.

#### Payment and Setup Method Coverage

The declaration capsule includes typed confirmation data for cards, PayPal, Amazon Pay, Apple Pay-related flows, Google Pay-related PaymentMethod data, Cash App Pay, Klarna, Affirm, Afterpay/Clearpay, bank debits, bank redirects, bank transfers, vouchers, and regional methods. Exact eligibility, country availability, recurring support, and runtime behavior require the corresponding Stripe product documentation and account configuration.

## Version 9

### `@stripe/stripe-js@9.12.1`

#### Release Train and Runtime Boundary

Version 9 changes the package's pinned Stripe.js train from `clover` to `dahlia`. The loader now injects `https://js.stripe.com/dahlia/stripe.js`, and test-key initialization warns when an already loaded runtime does not match that train.

The package boundary does not change: Stripe.js remains a Stripe-hosted runtime, while this repository supplies loading behavior and TypeScript declarations. The package README explicitly warns that `loadStripe()` loads the latest Stripe.js runtime and that package updates do not determine runtime feature availability. Therefore, the v9 declarations prove the package's typed contract, not rollout or account eligibility for every declared feature.

- [[source-stripe-js]] — November 2026 Stripe guide — Stripe.js reference.

#### Checkout API Reshape

The v9 declarations replace the generic v8 `StripeCheckout` naming with `StripeCheckoutElementsSdk` and introduce a beta `StripeCheckoutFormSdk`:

- `initCheckout()` is removed; `initCheckoutElementsSdk()` is the Elements entrypoint.
- `initCheckoutFormSdk()` adds a beta form integration with `createForm()` and `getForm()`.
- `initEmbeddedCheckout()` is renamed to `createEmbeddedCheckoutPage()`.
- The former Payment Form Element contract is renamed to `CheckoutForm`, including its event discriminator.
- Form SDK actions deliberately omit imperative email, phone, address, and tax-ID updates because the form UI owns those fields.

Checkout session state expands with optional items, removable line items, price IDs, decimal unit amounts, unit labels, currency options, surcharge state and totals, and richer recurring and tax details. The action contract adds `validateElements()`, `addOptionalLineItem()`, and `removeOptionalLineItem()`.

These are cumulative v8-to-v9 contract findings. They are not all changes introduced by the 9.12.1 patch itself.

- [[raw/stripe-js-custom-checkout-get-form-2026-11-07]] — November 2026 raw reference — Get the embedded form.

#### March 2026 Dahlia Stripe.js Checkout initialization migration

The March 25, 2026 Dahlia hosted Stripe.js changelog renames `stripe.initCheckout()` to `stripe.initCheckoutElementsSdk()`. The new method accepts the same options and returns the same Checkout object. Calling the old method throws `IntegrationError` in this release. For Elements with Checkout Sessions, the HTML and JavaScript example passes `{clientSecret}` to `initCheckoutElementsSdk()`. The React example replaces `CheckoutProvider` with `CheckoutElementsProvider` from `@stripe/react-stripe-js/checkout`.

For `ui_mode: "form"`, the HTML and JavaScript migration calls `stripe.initCheckoutFormSdk({clientSecret})`, then `createForm()` on the returned SDK. In React, replace `CheckoutProvider` with `CheckoutFormProvider` and replace `PaymentFormElement` with `CheckoutForm`. The sample imports both from `@stripe/react-stripe-js/checkout`.

This hosted changelog establishes the dated browser behavior. The package declaration findings above establish a separate contract. The announcement leaves package minimums and account availability unspecified. See [[source-stripe-react-stripejs#Checkout Sessions (`@stripe/react-stripe-js/checkout`)|React Checkout Sessions]], [[source-stripe-checkout-form#Summary|Checkout Form]], [[source-stripe-how-checkout-works#Lifecycle per Mode (April 2026 full bodies)|Checkout integration modes]], and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[raw/stripe-js-custom-checkout-checkout-object-2026-11-07]] — November 2026 raw reference — Checkout actions.

#### Elements Changes

`StripeElements.update()` now returns `Promise<void>`, allowing callers to await propagation across rendered Elements. The group adds Contact Details and beta Terms Element creation and lookup, while retaining the beta Currency Selector Element.

This is the v9 declaration. For the later return type and event payload, see [[source-github-stripe-js#Elements update migration in 10.5.1|10.5.1]].

The Payment Element adds:

- an `availablepaymentmethodschange` event;
- payment-method-specific billing-detail field configuration;
- a larger typed payment-method union;
- Klarna terms-display configuration; and
- a stricter radio-layout option that no longer accepts a boolean.

Address Element value retrieval can request Latin or localized formatting. Tax ID Element options add verification behavior, and change events can report `pending`, `verified`, `unverified`, or `unavailable`.

- [[source-stripe-api-changelog#March 2026 Dahlia Stripe.js Elements update completion]] — 2026-03-25.dahlia Stripe.js release. Dated hosted Elements update Promise, event compatibility and TypeScript annotations.

#### Client Surface and Migration

The v9 `Stripe` interface removes client-side `createSource()` and `retrieveSource()` plus `SourceResult`; token creation remains declared. Existing Source-based integrations must not assume that upgrading to v9 preserves those typed client helpers.

The interface also adds a `handleNextAction({hashedValue})` overload for Shared Payment Tokens requiring action. This declaration establishes the client handoff shape only; the complete agent/seller flow remains owned by the Shared Payment Tokens product documentation.

For a v8-to-v9 migration:

1. replace `initCheckout()` with `initCheckoutElementsSdk()`;
2. replace `initEmbeddedCheckout()` with `createEmbeddedCheckoutPage()`;
3. migrate Payment Form Element names to Checkout Form where using that beta surface;
4. remove uses of client-side Source creation or retrieval from the typed integration;
5. await `elements.update()` where ordering matters; and
6. re-run TypeScript checks for changed Checkout, Payment Element, Address, Tax ID, and wallet option contracts.

- [[source-stripe-legacy-apis#March 2026 Dahlia Stripe.js legacy method removals]] — 2026-03-25.dahlia Stripe.js release. Dated Stripe.js methods removed and client or API migration routes.

### `@stripe/stripe-js@9.13.0`

Version 9.13.0 is a contained TypeScript contract update on the retained `dahlia` train. It does not change the package's loader boundary or establish runtime rollout by itself.

Checkout Form options add `features.promotionCodeCollection?: 'auto' | 'never'`. The default is `auto`, and the setting only controls whether the promotion-code collection UI is displayed when the Checkout Session already has `allow_promotion_codes` enabled. It does not enable promotion codes on the session.

Payment Element `update()` now accepts `Partial<StripePaymentElementUpdateOptions>` instead of all partial creation options. The updateable subset is `defaultValues`, `business`, `paymentMethodOrder`, `fields`, `readOnly`, `terms`, `layout`, and `applePay`. In particular, `wallets` remains a creation option but is no longer accepted by the typed post-creation update call. Consumers upgrading from 9.12.1 should run TypeScript checks around every `paymentElement.update()` call and move wallet visibility configuration to element creation.

### `@stripe/stripe-js@9.14.0`

Version 9.14.0 remains on the retained `dahlia` train and changes public declarations rather than the loader implementation. Its upstream release notes list commits under an unfinished template, so the exact 9.13.0-to-9.14.0 comparison provides the reliable change classification.

#### Wallet Contact Collection

Payment Element adds `walletOptions` with boolean `emailRequired` and `phoneNumberRequired` fields. The option is available both to standard Elements and Checkout Elements Payment Element creation. Unlike the separate `wallets` visibility option, `walletOptions` is included in `StripePaymentElementUpdateOptions`, so contact requirements can be changed after element creation in the typed contract.

#### Embedded Custom Payment Methods

`CustomPaymentMethod.options` becomes optional and supports either `static` or `embedded` form rendering. The new `payment` property is an alias for Payment Element configuration. Embedded rendering receives an `HTMLDivElement` through required `handleRender()` and can define optional `handleDestroy()` cleanup.

A beta `expressCheckout` property adds an embedded Custom Payment Method button with the same render-and-cleanup lifecycle. Express Checkout's `availablepaymentmethodschange` event now accepts dynamic custom payment-method IDs in addition to built-in wallet keys.

> [!warning] Versioned availability
> Existing product documentation in [[stripe-custom-payment-methods]] records Express Checkout Element as unsupported. The v9.14 declarations explicitly mark this new surface as requiring beta access. Treat it as typed preview evidence, not proof of general runtime availability or merchant eligibility.

#### Embedded Checkout Shipping Deprecation

`StripeEmbeddedCheckoutOptions.onShippingDetailsChange` remains declared but is now marked deprecated because dynamic shipping updates are deprecated in Embedded Checkout. Existing integrations can retain the callback for their pinned version, but new work must verify Stripe's current replacement path rather than following older dynamic-shipping guidance unchanged.

### `@stripe/stripe-js@9.15.0`

Version 9.15.0 is a contained additive TypeScript declaration update on the retained `dahlia` train. The package loader, entrypoints, Node engine, and dependency ranges do not change.

#### ConfirmationToken Metadata

`ConfirmationTokenCreateParams` adds `metadata?: MetadataParam`, allowing typed web integrations to include metadata under `params` when calling `stripe.createConfirmationToken({elements, params})`. The declaration documents a maximum of 50 keys and uses the existing Stripe metadata parameter type. The exact type tests accept a string-valued `order_id` and reject a boolean value.

This declaration adds compile-time support; it does not independently establish server persistence behavior or the availability of the remotely hosted Stripe.js implementation.

#### Elements Button Shadow Variable

`Appearance.variables` adds `buttonBoxShadow?: string`. This is an additive styling type for Stripe Elements buttons. No other Appearance variable, Element lifecycle, or payment behavior changes in the retained comparison.

### `@stripe/stripe-js@9.16.0`

Released 2026-09-09 and delta-ingested on 2026-09-15 at exact SHA `e03ec565455178cd2b236f6b495ddc952397c3f0`. The capsule has 80 files: four modified, one added, 75 unchanged. All seven upstream changed paths have a disposition; two type-test files remain excluded as standalone raw, with their changes retained in the comparison. The loader, release train, entrypoints, engine and dependency ranges do not change. Upstream notes again retain empty template headings; the exact patch establishes the details.

#### Link Signup Element, beta

Standard Elements adds `create('linkSignup', options?)` and `getElement('linkSignup')`. Checkout Elements SDK adds `createLinkSignupElement(options?)` and `getLinkSignupElement()`. Both factory/lookup pairs explicitly require beta access. Options permit only the declared optional `defaultValues` fields: string email, name and phone. Lookup returns the Element or null. The new declaration is exported through the Elements barrel and included in `StripeElementType` and `StripeElement`.

`StripeLinkSignupElement` inherits `StripeElementBase` and declares `ready`, `focus`, `blur`, `escape`, `loaderstart`, and `loaderror`, each with `on`, `once`, and `off`. Payloads identify `elementType: 'linkSignup'`; load errors also carry `StripeError`. It does not declare a `change` event, `update()` or `getValue()`. The retained test diff explicitly rejects those calls and non-string defaults; it was not executed.

This is a new type distinct from Link Authentication, which remains declared. Do not infer equivalent authentication, autofill, consent or enrollment behavior. Checkout validation errors can now identify `linkSignup`; Checkout Form SDK does not gain the same factory. No React wrapper change is established by this repository. See [[stripe-link]] and [[stripe-elements]].

#### Tiered and package pricing response data

`StripeCheckoutLineItem` gains two required-but-nullable fields:

- `pricing`: graduated or volume pricing, distinguished by `tiersMode`. Both contain `tiers` and nullable `recurringTiers` arrays.
- `transformQuantity`: `divideBy`, `round` (`up` or `down`), and `packageCount`.

Each `StripeCheckoutTierBreakdown` has nullable `upTo`, `unitAmount`, `unitAmountDecimal`, `flatAmount`, `flatAmountDecimal`, and `total`, plus numeric `quantity`. Amount values use the existing `{minorUnitsAmount: number; amount: string}` type, even the decimal-named fields. These are Checkout session line-item response contracts, not new create-price parameters or a pricing calculator. `StripeCheckoutOptionalItem` does not receive these fields in this delta. See [[stripe-checkout]].

**Migration:** update typed line-item mocks/adapters to include the two fields, using null where appropriate; null-check pricing and tier amounts, and revisit exhaustive Element/validation-error handling. Beta access and Stripe-hosted behavior need independent verification. Existing consumers that only read unchanged fields need no demonstrated runtime migration. No incompatible loader or broad architecture change was found; the user approved delta for this bounded declaration update.

#### 9.16.0 grounding

> `pricing: StripeCheckoutGraduatedPricing | StripeCheckoutVolumePricing | null;`
>
> [Checkout types, line 182](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/files/types/stripe-js/checkout.d.ts#L182)

> `transformQuantity: StripeCheckoutTransformQuantity | null;`
>
> [Checkout types, line 183](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/files/types/stripe-js/checkout.d.ts#L183)

> `packageCount: number;`
>
> [Checkout types, line 189](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/files/types/stripe-js/checkout.d.ts#L189)

> `/* Requires beta access: Contact [Stripe support](https://support.stripe.com/) for more information. */`
>
> [Checkout Link Signup factory gate, line 889](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/files/types/stripe-js/checkout.d.ts#L889)

**Evidence limits:** this is declaration evidence, not runtime or merchant-eligibility proof. No payment, browser or upstream type tests were run. No new contradiction with version-qualified prior knowledge was found. The documentation's seven-Element overview is not an exhaustive beta export catalog, and absence of a prebuilt Checkout Elements summary does not mean absence of summary data.

### `@stripe/stripe-js@9.17.0`: Pre-Collected Consent

Released 2026-09-21, delta-ingested 2026-09-27 at `ad7bd52fd1d38edd60968874b1c9546c0134c798`. Compared with `9.16.0`, four retained files change and 76 remain unchanged. The loader, release train, dependency ranges, engines and entrypoints do not change.

The exported `PreCollectedConsent` interface contains required `consent: string` and `collectedAt: number`. The former identifies a `financial_connections.consent` object returned by the merchant's server; the latter is Unix time in seconds when the customer affirmatively accepted the complete consent text. An optional `preCollectedConsent` property is added to the options for:

- `collectFinancialConnectionsAccounts`
- `collectBankAccountToken`
- `collectBankAccountForPayment`
- `collectBankAccountForSetup`

Beta access and server-side eligibility/validation are explicit. Passing the object does not guarantee that Stripe.js omits its consent pane. This is not a `confirmPayment` option, evidence of an ACH debit mandate, or proof that the payment/setup completed. See [[stripe-ach-direct-debit]]. No change to existing integrations is required merely because this optional field is available.

Grounding from [Financial Connections declarations](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-27-ad7bd52/files/types/stripe-js/financial-connections.d.ts):

> "Requires beta access:" (line 2)

> "does not guarantee that Stripe.js will omit its consent pane." (line 6)

> "ID of a financial_connections.consent object returned by the merchant's server." (line 10)

> "Unix timestamp in seconds when the customer affirmatively accepted the complete consent text." (line 15)

The comparison also retains upstream type-test changes accepting this object on the four collection methods and rejecting it on `confirmPayment`, plus GitHub Actions SHA pinning. Tests and CI files remain intentional capsule exclusions; their patch was read, not executed. All eight upstream changed paths have dispositions. The package proves the typed contract, not hosted-runtime rollout or consent-object creation behavior. Full assigned evidence was read; no new contradiction or cross-company comparison was warranted.

## Version 10

### `@stripe/stripe-js@10.0.0` - additive full baseline

Released 2026-10-01, full-ingested 2026-10-18 from `@stripe/stripe-js@9.17.0` (`ad7bd52fd1d38edd60968874b1c9546c0134c798`) to `@stripe/stripe-js@10.0.0` (`857e6cd8e0f308e0f685fa1d3eb9c7e5fcb5b784`). All 79 retained current files, assigned prior removed type, release notes and cumulative wiki context were fully read. Generated manifests/inventories and duplicated diff were mechanically checked under explicit approval. Ten retained files modified, one removed, 69 unchanged; all 20 upstream changes classified, no evidence gaps. This is not a claim to have read the entire upstream repository.

**Package and runtime:** source and `ReleaseTrain` become `endive`; injected URL is `https://js.stripe.com/endive/stripe.js`. CommonJS/ESM, `lib` forwarding files, `/pure`, Node `>=12.16` and documented TypeScript `>=3.1` remain. Existing recognized scripts and `window.Stripe` are reused; test-key train mismatch only warns and still initializes. The npm package does not bundle the hosted implementation or prove account/method availability. Examples still create PaymentMethods, not charge/capture payments. Checkout Elements, beta Form, Embedded Checkout, consent, Link Signup, ConfirmationToken, wallet and legacy typed surfaces remain unless explicitly removed below.

**Breaking Elements changes:** removes Payment Request Button declarations, barrel export, create/getElement overloads and union members. It does not remove `stripe.paymentRequest(options)`, `PaymentRequest.show()`, wallet readiness/events or lower-level confirmation APIs. `paymentMethodTypes` and `payment_method_types` disappear from mode-based Elements creation and group updates. `allowedPaymentMethodTypes`, `excludedPaymentMethodTypes` and payment-method configuration remain; they do not automatically reproduce the old explicit-method semantics. Server Intent parameters, Intent response `payment_method_types`, Express Checkout's `paymentMethods` and Messaging Element's `paymentMethodTypes` are separate contracts and remain. See [[stripe-elements]] and [[stripe-express-checkout-element]].

**Loader retry and limitation:** `loadScript()` makes a second `load()` attempt after the first rejects. This retries loading Stripe.js, not creating or confirming payment. However, 10.0.0 no longer assigns the in-flight promise to shared `stripePromise`. That cache remains null and cannot coordinate concurrent direct shared-loader calls. `/pure` calls the shared loader directly; the standard entrypoint separately caches its own promise. Overlapping calls can remove earlier listeners/reinject the script and leave a caller unresolved. This is a static risk, not a reproduced browser failure; do not claim the v8/v9 shared-cache guarantee for this release. With non-null load parameters and an existing script, the warning branch can also reuse that script rather than entering reinjection. No universal network-recovery guarantee is implied.

**Pay by Bank:** declares `confirmPayByBankPayment(clientSecret, data?, options?) -> Promise<PaymentIntentResult>`. Data accepts an existing method ID or `Omit<CreatePaymentMethodPayByBankData, 'type'>`, plus optional `return_url`; `handleActions` defaults true by comment and false delegates redirect handling. `CreatePaymentMethodPayByBankData` declares `type: 'pay_by_bank'`, but is not added to the standalone `CreatePaymentMethodData` union. Confirmation typing is not blanket standalone PaymentMethod-creation support or a payment-method launch. See [[stripe-payment-intents]].

**BLIK setup:** declares `confirmBlikSetup(clientSecret, data, options?) -> Promise<SetupIntentResult>`. `data.payment_method_options.blik.code` is required (string, described as six digits); `payment_method` is optional for an already attached method or new BLIK data. Optional `handleActions: false` delegates success/failure determination. Comments describe banking-app mandate authorization. Setup does not charge funds or establish recurring eligibility for all banks/accounts; preview restrictions remain in [[stripe-blik]].

> [!warning] Contradiction
> The 10.0.0 code/type targets Endive while its README still omits v10 from the train table and embeds a manual Dahlia URL. Since an existing recognized script wins, following the stale snippet can load the wrong train; test-key mismatch is only a warning. The shared-loader comment also says loading occurs at most once, but its in-flight cache is not populated in this release. These dated conflicts are recorded in [[stripe-elements]] without changing immutable raw or older history.

**Grounding** (paths beneath `raw/github/stripe/stripe-js/snapshots/2026-10-18-857e6cd/files/`):

> `export const RELEASE_TRAIN: ReleaseTrain = 'endive';` - `src/shared.ts:15`.

> `return retryableLoad().catch(() => retryableLoad());` - `src/shared.ts:164`.

> `confirmPayByBankPayment(` - `types/stripe-js/stripe.d.ts:511`.

> `confirmBlikSetup(` - `types/stripe-js/stripe.d.ts:939`.

> `paymentRequest(options: PaymentRequestOptions): PaymentRequest;` - `types/stripe-js/stripe.d.ts:1177`.

**Migration/evidence:** remove deleted button imports/types, adapt Express Checkout rather than renaming the Element, audit mode-based Elements configuration and keep React 7's independently verified Stripe JS v10 peer range aligned. Preserve existing v8/v9 integrations as versioned knowledge. No SDK build/type tests, browser, payment, account eligibility or hosted-runtime verification was run; generated empty public-API classifications do not negate observed removals/additions. See [[source-github-react-stripe-js]] for React-owned behavior and [[changelog-github-stripe-js]] for this release ledger.

### `@stripe/stripe-js@10.1.0` - loader concurrency and typed additions

Released 2026-10-13, delta-ingested 2026-10-18 from `@stripe/stripe-js@10.0.0` (`857e6cd8e0f308e0f685fa1d3eb9c7e5fcb5b784`) to `@stripe/stripe-js@10.1.0` (`3de39c594529799c58d589e9260559db1249a173`). Five retained files modified, 74 unchanged, no additions/removals; all 11 upstream changed paths classified with no gaps. Changed source, affected prior code and cumulative wiki context were fully read; generated manifests/inventories and duplicated diff mechanically verified under explicit approval. The prior full baseline and all v8/v9 history remain intact.

**Shared loading fixed:** `loadScript()` now assigns `stripePromise = load().catch(() => load()).catch(...)` and returns that cached promise. Concurrent calls share the constructor load, including its one automatic retry. Only final failure clears the cache for a later call. This resolves the 10.0.0 missing-cache limitation; each public `loadStripe()` call still passes its own arguments to `initStripe()` and constructs its own Stripe instance. Sharing a script load does not share merchant credentials/instances or retry a payment. Existing script reuse, parameter precedence, server-side null, Endive train and warning-only test-key mismatch remain unchanged. Retained test patches cover concurrent standard/pure calls, but were not executed.

**Accordion appearance:** `Appearance.variables` adds optional string `accordionItemTriggerColor`, `accordionItemTriggerSelectedColor` and `accordionItemTriggerHoverColor`. These are trigger controls distinct from the existing label colors. Appearance remains accepted at Elements creation and group update; no new React wrapper component or payment behavior follows from these declarations. See [[stripe-elements]].

**WeChat Pay:** `ConfirmWechatPayPaymentData.payment_method_options.wechat_pay.client` expands from optional `'web'` to optional `'web' | 'mobile_web'`. This is direct confirmation data, not a Checkout Sessions or native SDK contract. `ConfirmWechatPayPaymentOptions.handleActions` remains required boolean; its comment instructs `false`, leaving the merchant responsible for `next_action`. Do not infer a specific mobile redirect payload or fulfillment success from the union. See [[stripe-wallets]].

> [!warning] Contradiction
> Older WeChat integration knowledge describes a web-only QR flow; 10.1.0 adds `mobile_web` typing. The guide remains historical evidence, not a universal restriction; availability and runtime behavior still require product/account verification. This distinction is recorded in [[stripe-wallets]]. The README corrects its train table to v10 = Endive but still embeds a manual Dahlia script URL; [[stripe-elements]] preserves this unresolved snippet mismatch separately from the fixed loader-cache issue.

**Other changes and limits:** package version changes but entrypoints, engines, dependency ranges and Endive train do not. Release notes list brace-expansion and example proxy-addr lockfile bumps; these development/example changes do not establish a merchant runtime security fix. No SDK build/type tests, browser or payment execution was performed. Empty generated API classifications are not proof of no declaration changes.

**Grounding** in the [10.1.0 exact snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-3de39c5/manifest.json):

> `stripePromise = load()` - `src/shared.ts:160`.

> `return stripePromise;` - `src/shared.ts:167`.

> `accordionItemTriggerSelectedColor?: string;` - `types/stripe-js/elements-group.d.ts:1217`.

> `client?: 'web' | 'mobile_web';` - `types/stripe-js/payment-intents.d.ts:1469`.

> `| v10                   | endive        |` - `README.md:46`.

### `@stripe/stripe-js@10.2.0` - Payment Element layout migration and Checkout actions

Released 2026-10-26 UTC; Full additive ingested 2026-11-29 from `@stripe/stripe-js@10.1.0` (`3de39c594529799c58d589e9260559db1249a173`) to `@stripe/stripe-js@10.2.0` (`fc91efffad469b8d669b2561458251148e8c8668`).

**Migration:** `StripePaymentElementUpdateOptions.layout` now uses `Layout | Omit<LayoutObject, 'defaultCollapsed' | 'paymentMethodLogoPosition'>`. Keep those two options in the creation configuration for standard or Checkout Sessions Payment Elements, not in inline post-creation update objects. `radios`, `spacedAccordionItems`, and `visibleAccordionItemsCount` remain updateable. This is a TypeScript compatibility correction, not evidence of a new hosted behavior change.

**Checkout Elements:** The successful `loadActions()` result adds `updateIndividualName(string | null)` and `updateBusinessName(string | null)`, each with a success result carrying a session. `StripeCheckoutSession.nameCollection` is required but nullable; both name values are nullable. The existing top-level `businessName` remains. The beta Checkout Form SDK omits both actions. Checkout Elements also gains `getContactDetailsElement(): StripeContactDetailsElement | null` alongside the existing factory. The Form SDK does not gain this getter.

**Other contract changes:** `applyPromotionCode()` adds the `promotionCodeAmountInsufficient` discriminant with a message, distinct from the preexisting optional-item removal error with minimum-amount metadata. Payment Method Messaging now accepts `currency: 'RON'`; this does not establish buyer or BNPL eligibility. Existing Endive loader, package entrypoints and dependencies are unchanged. See [[stripe-elements]] and [[stripe-checkout]].

**Grounding** (files in the [exact snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/manifest.json)):

> `'defaultCollapsed' | 'paymentMethodLogoPosition'` - [`types/stripe-js/elements/payment.d.ts:418`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/elements/payment.d.ts#L418).

> `nameCollection: {` - [`types/stripe-js/checkout.d.ts:408`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/checkout.d.ts#L408).

> `getContactDetailsElement(): StripeContactDetailsElement | null;` - [`types/stripe-js/checkout.d.ts:881`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/checkout.d.ts#L881).

> `| 'RON'` - [`types/stripe-js/elements/payment-method-messaging.d.ts:56`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/elements/payment-method-messaging.d.ts#L56).

### `@stripe/stripe-js@10.2.1` - Beta Pricing SDK and Canary Islands tax ID

Released 2026-11-02 UTC; Delta ingested 2026-11-29 from `@stripe/stripe-js@10.2.0` (`fc91efffad469b8d669b2561458251148e8c8668`) to `@stripe/stripe-js@10.2.1` (`6287f71df6b1c27e1921c6e39b32ce7a21a89641`).

**Beta pricing:** `stripe.initializePricing()` requires a string `pricingPolicy`, allows an optional `detectedCurrencyOverride` and returns `Promise<Pricing>`. `Pricing` exposes asynchronous currency listing, selection and assignment, `resolvePrice(priceId)`, and `createPricingToken()` (result with `id`). `ResolvedPrice` includes a currency, nullable regular and decimal amounts (formatted `amount` plus numeric `minorUnitsAmount`), and `minorUnitsAmountDivisor`. The `change` event is typed as an empty object, so reread the selected currency rather than extracting it from the event. The `on`, `once` and `off` declarations are chainable. Token acceptance, rollout and account eligibility are not shown, and these declarations do not establish parity with [[stripe-adaptive-pricing]]. See [[stripe-pricing-sdk]].

**Tax ID:** `ic_nif` is now in `StripeCheckoutTaxIdType`, `TaxIdType`, and `ExternalTaxIdType`. This is Canary Islands NIF typing, not proof of server-side validation or eligibility. See [[stripe-tax-id-element]]. Loader and package entrypoints are unchanged.

**Grounding** (files in the [exact snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/manifest.json)):

> `pricingPolicy: string;` - [`types/stripe-js/pricing.d.ts:21`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/pricing.d.ts#L21).

> `createPricingToken(): Promise<PricingToken>;` - [`types/stripe-js/pricing.d.ts:37`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/pricing.d.ts#L37).

> `initializePricing(options: InitializePricingOptions): Promise<Pricing>;` - [`types/stripe-js/stripe.d.ts:1350`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/stripe.d.ts#L1350).

> `| 'ic_nif'` - [`types/stripe-js/elements/tax-id.d.ts:205`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/elements/tax-id.d.ts#L205).

### `@stripe/stripe-js@10.3.0` - Beta Payment Element field state

Released 2026-11-12 UTC; Delta ingested 2026-11-29 from `@stripe/stripe-js@10.2.1` (`6287f71df6b1c27e1921c6e39b32ce7a21a89641`) to `@stripe/stripe-js@10.3.0` (`b4d68b60a9a7b62e7d0c283dbe07a62f2ee0da37`).

`StripePaymentElement` adds `on`, `once`, and `off` overloads for `fieldchange`. The typed payload contains `elementType: 'payment'`, `fieldId`, `paymentMethodType`, a transition `type`, and the current `state`. Transitions include display, focus, autofill, completion, value entry/clearing, enablement and error/correction. The event reports flags, not raw field values. Validation is nested as `state.error`, either `null` or a code/message pair. The declaration explicitly requires beta access even though release notes call the types public. Do not treat field completion as payment success or infer a React callback from this package. See [[stripe-elements]].

The upstream patch also pins the npm registry in Stripe's internal publish script. That script is outside the capsule policy and unrelated to merchant checkout. The Endive loader is unchanged.

**Grounding** (files in the [exact snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/manifest.json)):

> `eventType: 'fieldchange',` - [`types/stripe-js/elements/payment.d.ts:127`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/files/types/stripe-js/elements/payment.d.ts#L127).

> `fieldId: string;` - [`types/stripe-js/elements/payment.d.ts:532`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/files/types/stripe-js/elements/payment.d.ts#L532).

> `paymentMethodType: PaymentElementPaymentMethodType;` - [`types/stripe-js/elements/payment.d.ts:569`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/files/types/stripe-js/elements/payment.d.ts#L569).

> `state: {` - [`types/stripe-js/elements/payment.d.ts:574`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/files/types/stripe-js/elements/payment.d.ts#L574).

### `@stripe/stripe-js@10.4.0` - Billing names and Checkout Sessions Express Checkout availability

Released 2026-11-24 UTC; Delta ingested 2026-11-29 from `@stripe/stripe-js@10.3.0` (`b4d68b60a9a7b62e7d0c283dbe07a62f2ee0da37`) to `@stripe/stripe-js@10.4.0` (`62262ed3bfac32c81e44539d2c3046393dec7072`).

**Billing details:** `StripePaymentElementChangeEvent.value.billingDetails` gains `name?: string`; its `address` remains required when `billingDetails` is present. Checkout Form adds `CheckoutFormValues.payment.billingDetails.name?: string` to the value shared by `change` and `getValue()`, with `payment` and `billingDetails` still optional. Neither field is a replacement for Checkout Session `nameCollection` or proof of persisted billing details. See [[stripe-elements]] and [[stripe-checkout]].

**Express Checkout:** `StripeCheckoutExpressCheckoutElement` gains `on`, `once`, and `off` for `availablepaymentmethodschange`. The preexisting general `StripeExpressCheckoutElementAvailablePaymentMethodsChangeEvent` is reused: `paymentMethods` may be undefined, and built-in and custom method keys can be absent. This is not a new event on the Payment Element or the preexisting standard Express Checkout Element. No account eligibility, event timing, hosted runtime, or React change is proven; loader remains unchanged. See [[stripe-express-checkout-element]].

**Grounding** (files in the [exact snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/manifest.json)):

> `name?: string;` - [`types/stripe-js/elements/payment.d.ts:494`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/elements/payment.d.ts#L494).

> `name?: string;` - [`types/stripe-js/elements/payment-form.d.ts:53`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/elements/payment-form.d.ts#L53).

> `eventType: 'availablepaymentmethodschange',` - [`types/stripe-js/checkout.d.ts:674`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/checkout.d.ts#L674).

> `export interface StripeExpressCheckoutElementAvailablePaymentMethodsChangeEvent {` - [`types/stripe-js/elements/express-checkout.d.ts:600`](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/elements/express-checkout.d.ts#L600).

### `@stripe/stripe-js@10.5.0` - Card Wallet Types And Checkout Form Amount Summary

Released 2026-12-01 UTC. Full additive ingest on 2026-12-13 from `10.4.0` (`62262ed3bfac32c81e44539d2c3046393dec7072`) to `10.5.0` (`22f93ecbb0b7eeb5dbed20d9436b89bc7f259f22`), item `github-01c837ea38b1eea70ea4`. The approved full mode overrides the packet's delta recommendation because the public declaration loses its open-ended index signature.

**Card wallet:** `PaymentMethod.Card.wallet` changes from `null | {[k: string]: any}` to `Card.Wallet | null`. The object requires a typed `type` and nullable `dynamic_last4`. Optional subtype objects cover `amex_express_checkout`, `apple_pay`, `google_pay`, `link`, `masterpass`, `samsung_pay` and `visa_checkout`. Masterpass and Visa Checkout declare nullable billing/shipping addresses, name and email; the other named subtype interfaces do not declare fields. The already-existing ConfirmationToken preview reuses `PaymentMethod.Card`, so its wallet gets the same contract. Null-check the card/wallet and optional subtype, use known keys instead of arbitrary indexing, and update typed mocks. This is not a new wallet eligibility list or evidence that PayPal payment-method support was removed. See [[stripe-wallets]].

**Checkout Form:** The new optional `features.amountSummary.expanded` accepts `'auto'` (default) or `'always'`. Per the declaration, `'auto'` initially collapses the summary when it has expandable content and allows toggling; `'always'` prevents collapse. It is a client display option passed at form creation, not a change to server pricing, the general Payment Element, or the separate Elements SDK. The existing beta annotation on the Form SDK remains. See [[stripe-checkout]].

```ts
const form = checkoutFormSdk.createForm({
  features: {amountSummary: {expanded: 'always'}},
});
```

Grounding in the [exact snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/manifest.json): `types/api/payment-methods.d.ts:310` has `wallet: Card.Wallet | null;`; line 347 has `dynamic_last4: string | null;`; `types/stripe-js/checkout.d.ts:544` declares `expanded?: 'auto' | 'always';` and line 964 accepts `StripeCheckoutFormOptions` in `createForm()`.

**Evidence scope:** Focused reading covered changed declarations, affected prior contracts, release notes and the comparison. Both 80-file inventories were verified, with 77 unchanged paths. The third retained change is the manifest version bump only. Two type-test changes are present in the comparison but excluded from the snapshot and were not run. The loader remains on Endive; no hosted-runtime, eligibility, payment, or React-wrapper change is established. Earlier history remains intact.

### `@stripe/stripe-js@10.5.1` - Typed Elements update failures

Released 2026-12-15 UTC. Full additive ingest on 2026-12-29 from `10.5.0` (`22f93ecbb0b7eeb5dbed20d9436b89bc7f259f22`) to `10.5.1` (`9a18803c967cecd4ad260733aeb33cedba21220c`), item `github-662521b26bc5923f0f51`. The full-mode override reflects a verified TypeScript incompatibility in a patch release.

#### Elements update migration in 10.5.1

| Ordinary Elements group | 10.5.0 | 10.5.1 |
| --- | --- | --- |
| `await elements.update(options)` | No typed result | `StripeElementsUpdateResult`: an empty object on success, or an `error` on failure |
| `elements.on('update-end', handler)` | Callback takes no argument | Callback receives `StripeElementsUpdateEndEvent` with optional `error` |

Choose one way to handle completion. A resolved promise alone does not establish a successful update. Both paths expose the same optional [StripeError](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/stripe.d.ts#L1555): `type` is required, `code` and `message` are optional, and there is no top-level `status`. By contrast, [fetchUpdates()](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/elements-group.d.ts#L85) refreshes the associated PaymentIntent or SetupIntent and still permits `error.status`. Neither operation confirms a payment.

For an amount change, a wrapper can forward the new result type to its caller, or keep `Promise<void>` by handling the result itself. In this example the wrapper throws on a reported error; the caller should catch it and stop checkout until the amount is reconciled.

```ts
import type {StripeElements} from '@stripe/stripe-js';

async function applyAmount(elements: StripeElements, amount: number): Promise<void> {
  const {error} = await elements.update({amount});
  if (error) throw new Error(error.message ?? 'Could not update checkout');
}
```

**Compatibility check:** With TypeScript 5.9.3 in strict mode, a function declared `Promise<void>` that directly returned `elements.update({amount})` compiled against the previous declarations and failed with TS2322 against 10.5.1. Awaiting without reading the result and using a no-argument listener still compiled, but neither checks the error. The wrapper pattern above and reading `event.error` compiled against 10.5.1. These were local checks against retained declarations, not upstream tests, browser runs or payments.

**Scope:** The group update options are unchanged, including [amount](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/elements-group.d.ts#L1033) and [customerSessionClientSecret](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/elements-group.d.ts#L1110). The patch does not change individual Payment Element updates, Checkout Elements or Form actions, Link, saved-method handling, Apple Pay or Google Pay declarations. The Endive loader is unchanged. This establishes a package typing change, not a new hosted-runtime rollout. See [[stripe-elements]].

**Grounding** in `types/stripe-js/elements-group.d.ts`:

- `update(options: StripeElementsUpdateOptions): Promise<void>;` ([10.5.0:60](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/files/types/stripe-js/elements-group.d.ts#L60))
- `error?: StripeError;` ([10.5.1:52](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/elements-group.d.ts#L52))
- `): Promise<StripeElementsUpdateResult>;` ([10.5.1:70](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/elements-group.d.ts#L70))
- `handler: (event: StripeElementsUpdateEndEvent) => void` ([10.5.1:78](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/elements-group.d.ts#L78))
- `fetchUpdates(): Promise<{error?: {message: string; status?: string}}>;` ([10.5.1:85](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/elements-group.d.ts#L85))

**Evidence:** Focused reading covered the changed files, affected prior code, release notes, comparison and cumulative history. The two 80-file inventories were verified by hash. Only the group declaration and the package version changed in the snapshot. The patch includes two type-test files and a registry login hint in the publishing script outside the retained files. No later default-branch changes are included.

## Unreleased Stripe.js update at d733afe

Full additive ingest with focused reading on 2026-12-29, item `github-3649e1a54695454cf64c`. Two commits on `master` take the stable `@stripe/stripe-js@10.5.1` snapshot (`9a18803c967cecd4ad260733aeb33cedba21220c`) to `default-branch@d733afe` (`d733afeec4590c8cb82f63e09b208b561a1ac42e`). The [package version](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/package.json#L3) still reads `10.5.1`. This is not a new package release or a change to the released types.

### Payment Request shipping at d733afe

[e1d9b28](https://github.com/stripe/stripe-js/commit/e1d9b2806e3c413447b7f9dd670980498aaadeef) (2026-12-16) makes one field required. In [10.5.1](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/payment-request.d.ts#L500) it was `status?: PaymentRequestUpdateDetailsStatus;`. At [d733afe](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/payment-request.d.ts#L500) it is `status: PaymentRequestUpdateDetailsStatus;`. Both [address](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/payment-request.d.ts#L464) and [option](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/payment-request.d.ts#L529) callbacks pass these details to `event.updateWith()`. Totals, line items and shipping options remain optional.

When subscribed, respond within 30 seconds for each event. Use `'success'` to accept the change or `'fail'` to reject it. The shared union also allows `'invalid_shipping_address'` in either callback at compile time, but the [declaration](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/payment-request.d.ts#L489) says "Can only be used in a `shippingaddresschange` handler." See [[source-stripe-js-appendix-update-details|UpdateDetails]] and [[source-stripe-js#PaymentRequest and supporting browser APIs|the callback deadlines]].

For example, given server-quoted cart totals in minor units keyed by the available shipping option IDs for the current address:

```ts
import type {PaymentRequest} from '@stripe/stripe-js';

function bindShipping(request: PaymentRequest, totals: ReadonlyMap<string, number>) {
  request.on('shippingoptionchange', event => {
    const amount = totals.get(event.shippingOption.id);
    if (amount === undefined) {
      event.updateWith({status: 'fail'});
      return;
    }
    event.updateWith({status: 'success', total: {label: 'Total', amount}});
  });
}
```

Strict TypeScript 5.9.3 accepted omitted status in both handlers on `10.5.1` and rejected both with TS2345 from `e1d9b28` onward. A shipping decision does not confirm a payment. The change does not affect `paymentRequest.update()` while the sheet is hidden, [[stripe-elements|Elements group updates]] or [[stripe-express-checkout-element|Express Checkout's shipping callbacks]].

### Checkout Form access at d733afe

[d733afe](https://github.com/stripe/stripe-js/commit/d733afeec4590c8cb82f63e09b208b561a1ac42e) (2026-12-22) changes comments only. For `ui_mode: "form"`, [the initializer](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/stripe.d.ts#L1324) drops the [10.5.1 beta notice](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/stripe.d.ts#L1327) and links to Checkout Form documentation. The [layout union](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/checkout.d.ts#L493) remains optional and unchanged, but the [new comment](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/checkout.d.ts#L493) says "'compact' layout requires beta access." The [[source-stripe-checkout-form-quickstart#November 2026 Checkout Form quickstart|quickstart]] describes `expanded` as single-step and `compact` as multi-step. This is separate from [[stripe-checkout#Stripe.js 10.5.0 Checkout Form Amount Summary|amount summary expansion]].

> [!warning] Contradiction
> The commit title refers to general availability, yet the [SDK interface and methods](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/checkout.d.ts#L957) still mark `StripeCheckoutFormSdk`, `createForm()` and `getForm()` as requiring beta access. The signature remains `createForm(options?: StripeCheckoutFormOptions): StripeCheckoutForm;`. Both layouts type-check, but the declarations cannot establish account access. Confirm eligibility for `compact` with Stripe. See [[stripe-checkout#Checkout Form access at d733afe (unreleased)|Checkout Form access]].

Only three of 80 retained files changed. The other 77 match by hash. The two upstream type-test changes are outside the retained snapshot. There is no loader, Link, saved-method or wallet API change in this comparison. No React wrapper, hosted runtime or live payment was tested.

## Compatibility and Operational Notes

- Stripe.js must be loaded from `js.stripe.com` for the documented PCI boundary.
- The default import loads Stripe.js as a side effect; use `/pure` when deferred loading is required.
- Server rendering must handle `loadStripe()` resolving to `null`.
- Content Security Policy must allow the Stripe.js origins required by Stripe.
- Stripe recommends loading Stripe.js throughout the site to improve advanced fraud signals; disabling those signals is an explicit pure-entrypoint choice.
- Minor and patch package releases can include small backwards-incompatible declaration corrections without changing the remote Stripe.js runtime.
- In `9.13.0`, Checkout Form promotion-code visibility depends on the server-created Session setting, and Payment Element wallet visibility must be configured at creation rather than through the typed `update()` call.
- In `9.14.0`, wallet contact requirements can be created or updated through `walletOptions`; this does not make the separate `wallets` visibility option updateable.
- In `9.15.0`, ConfirmationToken metadata and `buttonBoxShadow` are additive typed options; existing integrations have no documented migration requirement.
- Embedded Custom Payment Method rendering requires trusted content, explicit cleanup, and beta-access verification. The declaration does not transfer third-party payment processing to Stripe.
- Embedded Checkout dynamic shipping updates are deprecated; version-specific maintenance guidance must not be presented as the recommended new-integration path.

## Related

- Company: [[stripe]]
- Concepts: [[stripe-elements]], [[stripe-checkout]], [[stripe-link]], [[stripe-express-checkout-element]], [[stripe-payment-intents]], [[stripe-radar]], [[stripe-pricing-sdk]], [[stripe-tax-id-element]]
- History: [[changelog-github-stripe-js]]

## Raw Sources

- Unreleased `default-branch@d733afe`: [10.5.1 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/manifest.json), [d733afe snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/manifest.json), [comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/default-branch/9a18803--d733afe/comparison.json), [summary](../../../../tracking/github/repos/stripe/stripe-js/comparisons/default-branch/9a18803--d733afe/comparison.md) and [exact patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/default-branch/9a18803--d733afe/diff.patch).
- [10.5.1 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/manifest.json), [release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.5.1/2026-12-29/manifest.json), [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.5.1/2026-12-29/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.5.0--10.5.1/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.5.0--10.5.1/diff.patch).
- [10.5.0 group contract](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/files/types/stripe-js/elements-group.d.ts#L51), [10.5.1 group contract](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/elements-group.d.ts#L51), [10.5.1 package manifest](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/package.json).
- [10.5.0 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/manifest.json), [release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.5.0/2026-12-13/manifest.json), [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.5.0/2026-12-13/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.4.0--10.5.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.4.0--10.5.0/diff.patch).
- 10.5.0 declarations: [card wallet](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/files/types/api/payment-methods.d.ts#L310), [Checkout Form options](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/files/types/stripe-js/checkout.d.ts#L543).
- [[raw/stripe-changelog-dahlia-2026-03-25-rename-init-checkout-to-init-checkout-elements-2026-11-07|March 2026 Dahlia Stripe.js Checkout initialization migration changelog]]
- [10.4.0 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.4.0/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.4.0/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.3.0--10.4.0/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.3.0--10.4.0/diff.patch)
- [Checkout SDK](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/checkout.d.ts), [Payment Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/elements/payment.d.ts), [Checkout Form](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/elements/payment-form.d.ts), [Express Checkout event payload](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/elements/express-checkout.d.ts)
- [10.3.0 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.3.0/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.3.0/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.2.1--10.3.0/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.2.1--10.3.0/diff.patch)
- [Payment Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/files/types/stripe-js/elements/payment.d.ts)
- [10.2.1 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.2.1/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.2.1/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.2.0--10.2.1/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.2.0--10.2.1/diff.patch)
- [Pricing SDK](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/pricing.d.ts), [Stripe client](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/stripe.d.ts), [Tax ID Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/elements/tax-id.d.ts), [Checkout SDK](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/checkout.d.ts)
- [10.2.0 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.2.0/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.2.0/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.1.0--10.2.0/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.1.0--10.2.0/diff.patch)
- [Payment Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/elements/payment.d.ts), [Checkout SDK](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/checkout.d.ts), [Messaging Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/elements/payment-method-messaging.d.ts)
- [10.1.0 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-3de39c5/manifest.json)
- [10.1.0 release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.1.0/2026-10-18/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.1.0/2026-10-18/release-notes.md)
- [10.0.0 to 10.1.0 comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.0.0--10.1.0/comparison.json) and [exact patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.0.0--10.1.0/diff.patch)
- [10.1.0 loader](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-3de39c5/files/src/shared.ts), [Elements appearance](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-3de39c5/files/types/stripe-js/elements-group.d.ts), [confirmation data](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-3de39c5/files/types/stripe-js/payment-intents.d.ts) and [README](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-3de39c5/files/README.md)
- [10.0.0 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-857e6cd/manifest.json)
- [10.0.0 release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.0.0/2026-10-18/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.0.0/2026-10-18/release-notes.md)
- [9.17.0 to 10.0.0 comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.17.0--10.0.0/comparison.json)
- [10.0.0 loader](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-857e6cd/files/src/shared.ts), [client types](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-857e6cd/files/types/stripe-js/stripe.d.ts), [Elements types](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-857e6cd/files/types/stripe-js/elements-group.d.ts) and [README](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-857e6cd/files/README.md)
- [9.17.0 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-27-ad7bd52/manifest.json)
- [9.17.0 release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/9.17.0/2026-09-27/manifest.json)
- [9.17.0 release notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/9.17.0/2026-09-27/release-notes.md)
- [9.16.0 to 9.17.0 comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.16.0--9.17.0/comparison.json)
- [9.17.0 exact patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.16.0--9.17.0/diff.patch)
- [Financial Connections options](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-27-ad7bd52/files/types/stripe-js/financial-connections.d.ts)
- [PaymentIntent collection options](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-27-ad7bd52/files/types/stripe-js/payment-intents.d.ts)
- [SetupIntent collection options](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-27-ad7bd52/files/types/stripe-js/setup-intents.d.ts)

- [9.16.0 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/manifest.json)
- [9.16.0 release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/9.16.0/2026-09-15/manifest.json)
- [9.16.0 release notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/9.16.0/2026-09-15/release-notes.md)
- [9.15.0 to 9.16.0 comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.15.0--9.16.0/comparison.md)
- [Exact patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.15.0--9.16.0/diff.patch)
- [Checkout declarations](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/files/types/stripe-js/checkout.d.ts)
- [Elements group declarations](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/files/types/stripe-js/elements-group.d.ts)
- [Link Signup declarations](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/files/types/stripe-js/elements/link-signup.d.ts)

- `raw/github/stripe/stripe-js/snapshots/2026-09-01-9c83132/manifest.json` — exact-SHA v9.15.0 source capsule
- `raw/github/stripe/stripe-js/releases/stripe-js/9.15.0/2026-09-01/manifest.json` — package-qualified v9.15.0 release record
- `raw/github/stripe/stripe-js/releases/stripe-js/9.15.0/2026-09-01/release-notes.md` — upstream v9.15.0 release notes
- `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.14.0--9.15.0/comparison.md` — retained v9.14.0-to-v9.15.0 comparison
- `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.14.0--9.15.0/diff.patch` — exact retained delta
- `raw/github/stripe/stripe-js/snapshots/2026-09-01-9c83132/files/types/api/confirmation-tokens.d.ts` — ConfirmationToken metadata typing
- `raw/github/stripe/stripe-js/snapshots/2026-09-01-9c83132/files/types/stripe-js/elements-group.d.ts` — Elements `buttonBoxShadow` appearance variable
- `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/manifest.json` — exact-SHA v9.14.0 source capsule
- `raw/github/stripe/stripe-js/releases/stripe-js/9.14.0/2026-08-21/manifest.json` — package-qualified v9.14.0 release record
- `raw/github/stripe/stripe-js/releases/stripe-js/9.14.0/2026-08-21/release-notes.md` — upstream release notes with unfinished template
- `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.13.0--9.14.0/comparison.md` — retained v9.13.0-to-v9.14.0 comparison
- `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.13.0--9.14.0/diff.patch` — exact retained delta
- `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/elements/payment.d.ts` — wallet contact collection and update typing
- `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/elements-group.d.ts` — embedded Payment and Express Checkout Custom Payment Methods
- `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/elements/express-checkout.d.ts` — dynamic custom-method availability keys
- `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/embedded-checkout.d.ts` — dynamic shipping callback deprecation
- `raw/github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/manifest.json` — exact-SHA v9.13.0 source capsule
- `raw/github/stripe/stripe-js/releases/stripe-js/9.13.0/2026-08-21/manifest.json` — package-qualified v9.13.0 release record
- `raw/github/stripe/stripe-js/releases/stripe-js/9.13.0/2026-08-21/release-notes.md` — exact v9.13.0 release notes
- `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.12.1--9.13.0/comparison.md` — retained v9.12.1-to-v9.13.0 comparison
- `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.12.1--9.13.0/diff.patch` — exact retained delta
- `raw/github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/files/types/stripe-js/checkout.d.ts` — Checkout Form promotion-code display control
- `raw/github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/files/types/stripe-js/elements/payment.d.ts` — Payment Element updateable-option subset
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/manifest.json` — exact-SHA v9.12.1 source capsule
- `raw/github/stripe/stripe-js/releases/stripe-js/9.12.1/2026-07-30/manifest.json` — package-qualified v9 release record
- `raw/github/stripe/stripe-js/releases/stripe-js/9.12.1/2026-07-30/release-notes.md` — exact 9.12.1 patch note
- `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/8.11.0--9.12.1/comparison.md` — retained v8-to-v9 path comparison
- `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/8.11.0--9.12.1/diff.patch` — exact retained transition patch
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/README.md` — v9 train and runtime boundary
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/src/shared.ts` — Dahlia loader implementation
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/types/stripe-js/stripe.d.ts` — v9 Stripe client contract
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/types/stripe-js/elements-group.d.ts` — v9 Elements group contract
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/types/stripe-js/checkout.d.ts` — v9 Checkout Elements and Form SDK contracts
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/manifest.json` — exact-SHA v8.11.0 source capsule
- `raw/github/stripe/stripe-js/releases/stripe-js/8.11.0/2026-07-30/manifest.json` — package-qualified release record
- `raw/github/stripe/stripe-js/releases/stripe-js/8.11.0/2026-07-30/release-notes.md` — upstream release notes
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/README.md` — package boundary, usage, and versioning
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/src/shared.ts` — script discovery, loading, retry, and initialization
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/src/index.ts` — side-effecting entrypoint
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/src/pure.ts` — deferred loader and load parameters
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/types/stripe-js/stripe.d.ts` — Stripe client contract
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/types/stripe-js/elements-group.d.ts` — Elements group contract
- `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/types/stripe-js/checkout.d.ts` — Checkout Elements contract
