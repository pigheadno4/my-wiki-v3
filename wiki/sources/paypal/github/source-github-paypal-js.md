---
title: "GitHub: paypal/paypal-js"
type: source
date_ingested: 2026-04-13
date_updated: 2026-12-17
original_format: github-repo
raw_files:
  - "github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-12-12-7ffa7e5/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-10-24-21435c2/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-10-11-f58396a/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/manifest.json"
  - "github/paypal/paypal-js/supplements/2026-09-26-dfd184b-9ec86477/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/manifest.json"
  - "github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-09-13-b304434/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-08-30-1246244/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-08-08-1ce6b30/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-3caece5/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-31eb658/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-77487d6/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-702863f/manifest.json"
  - "github-paypal-js.md"
tags: [paypal, javascript-sdk, react, npm, typescript, github-repository, venmo]
---

## Overview

Latest ingested checkpoint (December 17, 2026): core `12.0.0` and React `11.0.0` share commit `9ff5746`. Package roots now default to v6; legacy integrations must explicitly use `/sdk-v5`. Each release has its own evidence and comparison below.

> [!warning] Contradiction - RulesHub's copied v6 types
> [[source-github-ruleshub|RulesHub at f46b10a]] says to wait for React and describes a void save approval. At `9ff5746` React exports the v6 provider. Core's [PayPal session declarations](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/files/packages/paypal-js/types/v6/components/paypal-payments.d.ts#L100) specify `vaultSetupToken`, a Promise-returning save approval and a Promise, not a function, for argument two of `start()`. The separate [[source-github-v6-web-sdk-sample-integration|54e132e sample]] recommends creation callbacks in session options. These fields are not declared on the retained direct PayPal session options. Do not infer hosted behavior from that typing gap.

December 12 checkpoint (historical): core `11.3.1` and React `10.6.2` share commit `7ffa7e5`. Core fixes v6 library declaration checks; React fixes React 19 JSX types and dispatches PayPal Credit save-payment to the intended factory. Neither introduces a new returning-buyer View/Edit Saved Payment wrapper.

### November 2 checkpoint (historical)

At this checkpoint, `@paypal/paypal-js@11.3.0` remained the retained core release, and `@paypal/react-paypal-js@10.6.1` raised its core dependency to `^11.3.0` without changing React implementation or exports. This was a dependency-minimum update, not a new React token-refresh or saved-payment editing API. Earlier package histories and warnings remain unchanged below.

### October 24 checkpoint (historical)

Latest ingested releases: `@paypal/paypal-js@11.3.0` (October 20 release, October 24 collection/ingest) and independently unchanged `@paypal/react-paypal-js@10.6.0`. Core adds the v6 `updateClientToken()` TypeScript contract, raises the loader timeout to 60 seconds and excludes non-v6 namespaces from successful-load detection. These changes do not establish hosted token-refresh implementation or a new React saved-payment editing wrapper. All earlier package-qualified sections, warnings and supplements remain below.

Prior October 12 checkpoint: `@paypal/paypal-js@11.2.2` (release record October 9 UTC) and `@paypal/react-paypal-js@10.6.0` (October 5 UTC), collected October 11 and ingested October 12. Core resolves a missing-load-event case when the namespace exists at its 30-second timeout; otherwise it preserves the no-timeout-retry behavior added in `11.2.1`. React adds Venmo save-with-purchase forwarding and a save-without-purchase button/hook. Earlier package-qualified knowledge, including the `11.2.0` retry-documentation contradiction and all prior supplements, remains below.

`paypal/paypal-js` is PayPal's JavaScript SDK monorepo. It contains two independently versioned packages: `@paypal/paypal-js`, the vanilla loader and TypeScript definitions, and `@paypal/react-paypal-js`, the React integration layer.

This cumulative page preserves package-qualified historical findings. The immutable pipeline contains independent v8 baselines for `@paypal/paypal-js@8.4.2` and `@paypal/react-paypal-js@8.9.2`, the shared-SHA major transition to `@paypal/paypal-js@9.8.0` and `@paypal/react-paypal-js@9.3.0`, the coordinated `10.0.0` environment-safety transition, every collected stable React v10 release through `10.4.0`, and the core `@paypal/paypal-js@11.0.0` TypeScript-contract baseline. Each package release retains its own record even when two releases point to one repository snapshot.

Repository: <https://github.com/paypal/paypal-js>

## Evidence boundary

- Package versions are not repository-wide versions. Always resolve `@paypal/paypal-js@<version>` or `@paypal/react-paypal-js@<version>`.
- A release record identifies one package release and links it to an exact-SHA repository snapshot.
- The React package delegates script loading and SDK behavior to `@paypal/paypal-js`; its component behavior remains separately versioned.
- Runtime behavior implemented by `paypal/paypal-checkout-components` is outside this repository and requires that repository's own evidence history.
- Current product guidance may be newer than an ingested historical package snapshot. Version-specific questions must use the matching release and SHA.
- September 15 work item `github-961c3611b36c6341ad56` was approved as full additive ingest with an explicit item-specific focused reading scope: all 24 changed retained files, relevant dependencies, complete release/comparison records and wiki history, and all six attached Storybook files. The entire capsule remains immutable; unchanged unrelated files and generated schemas were not reread. This does not change the registry's default full-reading policy or claim a whole-repository review.

## Grounding excerpts

### React 10.6.1 grounding

- `"version": "10.6.1",` - `raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/files/packages/react-paypal-js/package.json:3`.
- `"@paypal/paypal-js": "^11.3.0",` - same package manifest, line 69.
- `export const SCRIPT_LOAD_TIMEOUT_MS = 60_000;` - same snapshot, `files/packages/paypal-js/src/v6/constants.ts:11`.
- `updateClientToken: (clientToken: string) => void;` - same snapshot, `files/packages/paypal-js/types/v6/index.d.ts:231`.

### Core 11.3.0 grounding

- `export const SCRIPT_LOAD_TIMEOUT_MS = 60_000;` - `raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/paypal-js/src/v6/constants.ts:11`.
- `!paypalWindowReference.version.startsWith("6")` - same snapshot, `files/packages/paypal-js/src/v6/dom.ts:13`.
- `updateClientToken: (clientToken: string) => void;` - same snapshot, `files/packages/paypal-js/types/v6/index.d.ts:231`.
- `for the same clientId and merchant.` - same declaration file, line 219.

### Core 11.2.2 grounding

- `if (getPayPalWindowNamespace(namespace)) {` - `raw/github/paypal/paypal-js/snapshots/2026-10-11-f58396a/files/packages/paypal-js/src/v6/load-script-with-retry.ts:176`.
- `handleLoad();` - same file, line 177; the timeout branch uses the existing handler.
- `SCRIPT_LOADING_STATE.RESOLVED,` - same file, line 129; the handler marks the script resolved before returning the namespace.

### October 5 grounding

- `export const SCRIPT_LOAD_TIMEOUT_MS = 30_000;` - `raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/paypal-js/src/v6/constants.ts:11`.
- `observeTimedOutScriptOutcome(scriptElement, namespace);` - same snapshot, `files/packages/paypal-js/src/v6/load-script-with-retry.ts:179`.
- `savePayment?: boolean;` - same snapshot, `files/packages/paypal-js/types/v6/components/venmo-payments.d.ts:11`.
- `export { VenmoSavePaymentButton } from "./components/VenmoSavePaymentButton";` - same snapshot, `files/packages/react-paypal-js/src/v6/index.ts:61`.
- `await sessionRef.current.start(startOptions, createVaultToken());` - same snapshot, `files/packages/react-paypal-js/src/v6/hooks/useVenmoSavePaymentSession.ts:160`.

### September 28 grounding

> `export const MAX_SCRIPT_LOAD_ERROR_RETRIES = 2;`
>
> `raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/src/v6/constants.ts:9`

> `export const MAX_SCRIPT_LOAD_TIMEOUT_RETRIES = 1;`
>
> `raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/src/v6/constants.ts:10`

> `export const SCRIPT_LOAD_TIMEOUT_MS = 15_000;`
>
> `raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/src/v6/constants.ts:11`

> `const inFlightScriptLoads = new Map<string, Promise<PayPalV6Namespace>>();`
>
> `raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/src/v6/index.ts:15`

> `return Object.prototype.hasOwnProperty.call(options, key)`
>
> `raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/react-paypal-js/src/v6/getOwnProperty.ts:12`

### September 23 patch grounding

> `return Object.prototype.hasOwnProperty.call(options, key)`
>
> `raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/files/packages/paypal-js/src/utils.ts:177`

> `sessionFields: ["phone", "billingAddress"],`
>
> Klarna: `raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/files/packages/react-paypal-js/src/v6/config/lpmRegistry.ts:336`

> `).then((result) => ({ ...result, ...sessionFieldValues }));`
>
> `raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/files/packages/react-paypal-js/src/v6/hooks/useLPMOneTimePaymentSession.ts:179`

> `if (!eligiblePaymentMethods?.isEligible(storyConfig.fundingSource)) {`
>
> `raw/github/paypal/paypal-js/supplements/2026-09-26-dfd184b-9ec86477/files/packages/react-paypal-js-storybook/v6/src/shared/lpm/storyFactory.tsx:90`

### Earlier grounding retained

> "This is a collection of libraries intended to help developers more easily integrate with PayPal's JS SDK"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/files/README.md:3`

> "if (findScript(url, attributes) && existingWindowNamespace) { return PromisePonyfill.resolve(existingWindowNamespace); }"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/files/packages/paypal-js/src/load-script.ts:29-32`

> "clientToken: string; components: T;"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/files/packages/paypal-js/types/v6/index.d.ts:34-37`

> "It relies on the `<PayPalScriptProvider />` parent component for managing state related to loading the JS SDK script."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/files/packages/react-paypal-js/src/stories/venmo/VenmoButton.stories.tsx:37`

> "fix: use correct type name with v6 script load options"
>
> `raw/github/paypal/paypal-js/releases/paypal-js/8.4.2/2026-07-22/release-notes.md:3`

> "Add optional submit options to CardFields submit() method, including billingAddress and name fields for 3DS authentication support"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/paypal-js/CHANGELOG.md:11`

> "The return type changes based on which components are specified in the components array."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/paypal-js/types/v6/index.d.ts:85-88`

> "Braintree merchants use `BraintreePayPalProvider` instead of `PayPalProvider` to integrate PayPal via Braintree's `paypalCheckoutV6` module."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/react-paypal-js/README.md:728`

> "Server-side with Braintree SDK — send the nonce to your server and process it with the Braintree server SDK (not PayPal's Orders API)"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/react-paypal-js/README.md:1165`

> "Unlike other payment methods, Google Pay does not use a start() callback pattern."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/paypal-js/types/v6/components/googlepay-payments.d.ts:288-291`

> "**BREAKING:** The v6 `environment` option is now required on `loadCoreSdkScript`."
>
> `raw/github/paypal/paypal-js/releases/paypal-js/10.0.0/2026-07-22/release-notes.md:3`

> "'The \"environment\" option is required and must be either \"production\" or \"sandbox\"'"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/files/packages/paypal-js/src/v6/index.ts:104-107`

> "**The `environment` prop is required.** `clientId` does not select the environment in v6"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/files/packages/react-paypal-js/src/v6/components/PayPalProvider.tsx:59-61`

> "Augments `HTMLElementTagNameMap` so that `document.createElement()` and `document.querySelector()` return strongly-typed elements for non-React integrations"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/paypal-js/types/v6/components/web-components.d.ts:4-6`

> "Present for vault-without-purchase flows (Venmo, PayPal save-payment)."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/paypal-js/types/components/buttons.d.ts:55-56`

> "`BraintreePayPalPayLaterButton` is a prebuilt button that renders a `<paypal-pay-later-button>` web component and manages the Braintree PayPal Pay Later"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/react-paypal-js/src/v6/components/Braintree/BraintreePayPalPayLaterButton.tsx:14-16`

> "**Without eligibility, the button renders with `display: none` and is invisible.**"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/react-paypal-js/src/v6/components/Braintree/BraintreePayPalPayLaterButton.tsx:21-25`

> "'The \"environment\" option is required and must be either \"production\" or \"sandbox\"'"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/react-paypal-js/src/v6/hooks/useFetchEligibleMethods.ts:99-109`

> "Add a `default` export condition to the `./sdk-v6` subpath so bundlers/tracers (e.g. @vercel/nft) resolve it correctly and don't fall back to the v5 entry."
>
> `raw/github/paypal/paypal-js/releases/paypal-js/10.0.2/2026-07-22/release-notes.md:3`

> "\"default\": \"./dist/v6/esm/paypal-js.js\""
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/files/packages/paypal-js/package.json:17-20`

> "This is a tooling/dev-dependency change only — the published package output is unchanged"
>
> `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.1/2026-07-22/release-notes.md:3`

> "\"@paypal/paypal-js\": \"^10.0.2\""
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/files/packages/react-paypal-js/package.json:61-64`

> "Adding v6 types for Venmo vault-without-payment (SavePayment)"
>
> `raw/github/paypal/paypal-js/releases/paypal-js/10.0.3/2026-07-22/release-notes.md:3`

> "Creates a Venmo save payment session for storing payment methods for future use."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-3caece5/files/packages/paypal-js/types/v6/components/venmo-payments.d.ts:89-94`

> "`ApplePayOneTimePaymentButton` no longer writes a `disabled` attribute to Apple's `<apple-pay-button>`"
>
> `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.2/2026-07-22/release-notes.md:3`

> "\"logo-type\"?: \"MONOGRAM\" | \"WORDMARK\" | \"TEXT\";"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-3caece5/files/packages/react-paypal-js/src/v6/types/sdkWebComponents.ts:43-50`

> "Use hasOwnProperty to avoid picking up prototype-polluted values."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/paypal-js/src/utils.ts:70-83`

> "fetchContent: (options?: FetchContentOptions) => Promise<MessageContent>;"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/paypal-js/types/v6/components/paypal-messages.d.ts:136-142`

> "Hook for creating a Braintree PayPal Messages instance to fetch promotional / BNPL messaging content for `<paypal-message>` elements."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/react-paypal-js/src/v6/hooks/Braintree/useBraintreePayPalMessages.ts:27-35`

> "@deprecated Renamed to `fetchEligibleMethods`. This is a server-side async function, not a React hook"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/react-paypal-js/src/v6/server/fetchEligibleMethods.ts:135-141`

> "Normalize null to undefined so a server-hydrated payload (stored as null by PayPalProvider) matches a consumer that passes no payload (undefined)."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/react-paypal-js/src/v6/hooks/useEligibleMethods.ts:115-134`

> "Fix: race condition between server-hydrated eligibility and client-side fetch"
>
> `raw/github/paypal/paypal-js/releases/react-paypal-js/10.2.1/2026-07-30/release-notes.md:3`

> "Dispatched during render (not in an effect) so children see the correct status on the same render, before their own effects run."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/files/packages/react-paypal-js/src/v6/components/PayPalProvider.tsx:358-371`

> "Only block those on hydration; let payload-specific calls fetch immediately since hydration will never answer them."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/files/packages/react-paypal-js/src/v6/hooks/useEligibleMethods.ts:108-116`

> "`eligibleMethodsResponse` must be a resolved value, not a Promise."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/files/packages/react-paypal-js/README.md:2300-2304`

> "Merchants can now pass a merchant origin to the eligibility API via the server method fetchEligibleMethods."
>
> [React 10.3.0 release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.3.0/2026-08-08/release-notes.md)

> "merchant_info?: {"
> "merchant_origin?: string;"
> "};"
>
> [React 10.3.0 server eligibility helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-08-1ce6b30/files/packages/react-paypal-js/src/v6/server/fetchEligibleMethods.ts)

> "const body = await response.text();"
>
> [React 10.3.0 server eligibility helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-08-1ce6b30/files/packages/react-paypal-js/src/v6/server/fetchEligibleMethods.ts)

> "`@paypal/paypal-js/sdk-v6` no longer declares a stripped `ApplePaySession` class or augments the global `Window` interface with `ApplePaySession`."
>
> [Core 11.0.0 release notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.0/2026-08-30/release-notes.md)

> "initiatePayerAction(options: { orderId: string }): Promise<InitiatePayerActionResponse>"
>
> [Core 11.0.0 release notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.0/2026-08-30/release-notes.md)

> "export type LPMComponents = keyof LPMComponentToSessionMethod;"
>
> [Core 11.0.0 LPM types](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/files/packages/paypal-js/types/v6/components/lpm-payments.d.ts)

> "LPMInstanceFor<T>"
>
> [Core 11.0.0 SDK instance types](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/files/packages/paypal-js/types/v6/index.d.ts)

> "onApprove fires only once the buyer completes authentication"
>
> [React 10.4.0 release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.0/2026-08-30/release-notes.md)

> "return { transactionState: \"SUCCESS\" as const };"
>
> [React 10.4.0 Google Pay hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/files/packages/react-paypal-js/src/v6/hooks/useGooglePayOneTimePaymentSession.ts)

> "if (!isMountedRef.current) { return; }"
>
> [React 10.4.0 Google Pay hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/files/packages/react-paypal-js/src/v6/hooks/useGooglePayOneTimePaymentSession.ts)

### September 10 patch grounding

> `// Use hasOwnProperty to avoid picking up prototype-polluted values.`
>
> [Core v6 validator, line 103](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/paypal-js/src/v6/index.ts#L103)

> `onApprove?: (data: OnApproveDataOneTimePayments) => Promise<void>;`
>
> [Core session types, line 88](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/paypal-js/types/v6/components/paypal-payments.d.ts#L88)

> `sideEffects: ["./server.js", "./server.min.js"],`
>
> [React build configuration, line 170](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/react-paypal-js/rollup.config.js#L170)

> For PayPal, Pay Later, and PayPal Credit one-time payment flows, `onApprove` must return a Promise.
>
> [React README, line 336](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/react-paypal-js/README.md#L336)

### September 15 grounding

> `fundingSource: FundingSource;`
>
> Current snapshot `packages/paypal-js/types/v6/components/base-component.d.ts:11`.

> "Added new PayPalCardNameField component to use with Card Fields"
>
> Current snapshot `packages/react-paypal-js/CHANGELOG.md:7`.

> "Add React wrappers for all 50 v6 SDK Local Payment Methods (LPMs)"
>
> Current snapshot `packages/react-paypal-js/CHANGELOG.md:8`.

> "Session fields are merchant-collected inputs resolved on the"
>
> Current snapshot `packages/react-paypal-js/src/v6/hooks/useLPMOneTimePaymentSession.ts:172`; the next two lines place them on the second `start()` argument.

> "`sandboxSupport` is a temporary Venmo sandbox-testing flag that the JS SDK will"
>
> Current snapshot `packages/react-paypal-js/src/v6/hooks/useVenmoOneTimePaymentSession.ts:19`; the comment continues with planned removal and local-only typing.

## Package status

| Package | Latest ingested release | Evidence status |
| --- | --- | --- |
| `@paypal/paypal-js` | `12.0.0` | Full additive; v8 through 11.3.1 history retained |
| `@paypal/react-paypal-js` | `11.0.0` | Full additive; v8 through 10.6.2 and Storybook supplements retained |

This table reports wiki ingest progress, not the latest version published upstream.

## Core `12.0.0` and React `11.0.0` Shared-SHA Full Additive Baseline

Approved focused full ingest `github-9cdbc1428b0c14c7ba10`: `7ffa7e56246a9736bcd829c03df06b253fb8f25c` to `9ff574656b84fb5714c7da7b34f1eb2d6814307d`. Both tags shipped December 16 UTC (December 17 Asia/Shanghai). The current snapshot retains 167 files, 38 added or changed and 129 unchanged from the prior snapshot. The assigned reading expands to 190 paths; unchanged files and generated inventories were verified mechanically. Nine paths absent from the selected current snapshot are not nine upstream deletions: only the two root `index.js` files are identified as deleted. This is source and package-manifest evidence; the generated distributions, browser behavior, merchant enablement and payment execution were not tested.

### Core `12.0.0`: loader and type entry points

The root's `main`, `module`, and `types` now resolve to v6, including `loadCoreSdkScript` and its v6 declarations. Move v5 `loadScript`, `loadCustomScript`, and v5 types to `@paypal/paypal-js/sdk-v5`. It offers both ESM and CommonJS, with a tracked directory entry for older resolvers. The `window.paypal` v5 global declaration moves with those types; a type-only import from `/sdk-v5` can bring it into scope. The deprecated `/sdk-v6` path targets the same module as the root. The migration guide says the IIFE CDN builds retain the v5 loader. The v6 TypeScript entry also declares its existing `version` export as `string`.

`findPendingScript` accepts an existing pending DOM `<script>` only when URL origin, pathname and effective `data-namespace` match; a missing namespace is equivalent to `paypal`, and query parameters are not compared. This guards DOM pending-tag reuse, not all loader reuse. `loadCoreSdkScript` still looks up an already-loaded v6 global and an in-flight promise by namespace before constructing the environment-specific URL. Do not reuse a namespace across sandbox and production on the same page. Timeout and retry policy is not redesigned by this patch.

### React `11.0.0`: browser and server imports

Move v6 `PayPalProvider`, `VenmoSavePaymentButton` and other v6 exports from `/sdk-v6` to `@paypal/react-paypal-js`. Move `fetchEligibleMethods` from `/sdk-v6/server` to `/server`; keep that entry server-side and use a resolver that honors package exports. Existing v5 `PayPalScriptProvider`, `PayPalButtons` and related APIs move from the root to `/sdk-v5`, which retains CJS/ESM and a legacy resolver shim. The v6 entries have no CJS build. Deprecated browser and server aliases share their respective targets, so mixed old and new v6 imports in one package installation do not create a separate React context. The core dependency becomes `^12.0.0`; verify the actual lockfile when migrating.

The v6 Venmo stories switch the existing one-time and save-payment imports to the root; the retained component/hook bodies are unchanged. This does not add a Venmo vault feature, change the server token exchange or establish production eligibility. It also does not add a View/Edit Saved Payment wrapper. Any older `/sdk-v6` examples below are version-specific history, not the recommended import for these majors.

## Core `11.3.1` and React `10.6.2` Shared-SHA Delta

Approved focused delta for work item `github-9d06c2ccbc41c20b3e5e` at `7ffa7e56246a9736bcd829c03df06b253fb8f25c`. Both comparisons and release records are separate; the snapshot and review item are shared.

### Core: v6 declaration compatibility

The patch removes illegal default-value initializers from optional `start()` arguments in v6 `.d.ts` files, addressing TS1015/TS2371 with `skipLibCheck: false`. The parameter remains optional; for example, the base auto-presentation declaration now documents the default in a comment. The package adds a library TypeScript configuration with `skipLibCheck: false`, and its TypeDoc config uses it. This corrects type checking; it does not change loader runtime defaults or add a new payment-session API.

### React: PayPal Credit save-payment routing

The existing `PayPalCreditSavePaymentButton` calls `usePayPalCreditSavePaymentSession`. In `10.6.1`, the hook incorrectly invoked the generic `sdkInstance.createPayPalSavePaymentSession`. In `10.6.2`, it invokes `sdkInstance.createPayPalCreditSavePaymentSession`, forwarding the same `vaultSetupToken` and proxied callbacks. The hook still supports either a supplied token or an async `createVaultToken` callback. The tagged upstream test diff updates its mock and call assertions to target the Credit factory; tests are excluded from this retained capsule and were not run. This changes client-side session routing, not server token exchange, merchant eligibility, or View/Edit Saved Payment. The React patch also uses `React.JSX.Element` rather than global `JSX.Element` on affected components for React 19 typing compatibility, and raises its core dependency range to `^11.3.1`; verify the actual lockfile resolution.

### Grounding excerpts

- Core declaration, `packages/paypal-js/types/v6/components/base-component.d.ts:96` in the shared snapshot: `options?: PresentationModeOptionsForAuto,`
- Credit hook, `packages/react-paypal-js/src/v6/hooks/usePayPalCreditSavePaymentSession.ts:108`: `sdkInstance.createPayPalCreditSavePaymentSession({`
- Credit button, `packages/react-paypal-js/src/v6/components/PayPalCreditSavePaymentButton.tsx:38`: `}: PayPalCreditSavePaymentButtonProps): React.JSX.Element | null => {`

## `@paypal/paypal-js`

### Responsibility

The package describes itself as a "Loading wrapper and TypeScript types for the PayPal JS SDK." Its root export provides `loadScript()`, `loadCustomScript()`, the wrapper version, the legacy SDK namespace types, and generated Orders and Subscriptions API declarations. The `./sdk-v6` export provides `loadCoreSdkScript()` and v6 instance types.

### Legacy loader behavior

`loadScript()`:

- resolves to `null` outside a browser when `document` is unavailable;
- converts typed options into SDK query parameters and script attributes;
- defaults to the `paypal` window namespace unless `dataNamespace` is supplied;
- adds `data-js-sdk-library="paypal-js"` unless the caller supplies it;
- reuses an existing matching script only when its attributes match and the expected window namespace exists; and
- rejects after load when the configured namespace is still unavailable.

It accepts an optional Promise constructor for legacy environments. The exported `loadCustomScript()` uses the same validation and insertion path for a caller-supplied URL and attributes, returning `Promise<void>`.

The retained option surface includes:

- required `clientId` for the legacy SDK script;
- `buyerCountry`, `commit`, `components`, `currency`, `debug`, `disableFunding`, `enableFunding`, `integrationDate`, `intent`, `locale`, `merchantId`, and `vault` query options;
- client token, CSP nonce, client metadata ID, merchant ID, namespace, page type, partner attribution, integration source, UID, and user ID token data attributes;
- `crossorigin`; and
- wrapper-specific `environment` and `sdkBaseUrl` controls.

When multiple merchant IDs are passed, option processing moves the comma-separated IDs to `data-merchant-id` and uses `merchant-id=*`. Production remains the default base URL for backward compatibility; sandbox must be selected explicitly.

### Version 8

#### `@paypal/paypal-js@8.4.2`

The package exports both the legacy loader and the v6 loader subpath. Its declared v6 `createInstance()` surface requires `clientToken`, accepts a non-empty components tuple, and conditionally exposes methods for:

- `paypal-payments`;
- `venmo-payments`; and
- `paypal-legacy-billing-agreements`.

Every instance includes `findEligibleMethods()` and `updateLocale()`. The eligibility types cover PayPal, Pay Later, PayPal Credit, and Venmo. The Venmo session reuses PayPal one-time-payment callbacks but omits shipping-address and shipping-options change callbacks. Declared Venmo presentation modes are `auto`, `modal`, and `popup`.

The `8.4.2` patch corrects the v6 script-load option type name and the conditional `SdkInstance` type definitions. These are compile-time typing fixes; the release notes do not claim a new runtime checkout feature or a migration step.

The package also ships generated TypeScript declarations for Orders v2 and Billing Subscriptions v1. Those declarations are API typing context, not proof that this loader implements the server APIs.

### Version 9

#### `@paypal/paypal-js@9.8.0`

The retained v9 release is the latest selected v9 package at commit `31eb658ac885a490d38ef34e471c069b0c6e49cb`. It is a full major-version ingest from the v8.4.2 baseline, so this section records the cumulative v9 surface rather than only the four changes named in the 9.8.0 release note.

The `./sdk-v6` package surface now accepts exactly one of `clientId` or `clientToken`. Its conditional `SdkInstance` type expands from the three components evidenced in v8.4.2 to nine:

- `paypal-payments`, `venmo-payments`, and `paypal-legacy-billing-agreements`;
- `paypal-guest-payments`, `paypal-messages`, and `paypal-subscriptions`;
- `card-fields`, `applepay-payments`, and `googlepay-payments`.

Every instance exposes `findEligibleMethods()`, `updateLocale()`, and `hydrateEligibleMethods()`. The latter transforms a pre-fetched eligibility response and supports server-to-client eligibility hydration. Page typing also adds product listing and search results to the earlier checkout, product details, cart, mini-cart, and home contexts.

For Card Fields, one-time and save-payment sessions both accept an optional second `submit()` argument containing a cardholder `name` and billing address. The billing address includes address lines, administrative areas, postal code, and country code; the 9.8.0 release identifies this as support for 3DS authentication. Session `start()` presentation options are optional and default to `auto`.

Google Pay becomes a typed v6 component. Its session:

- formats eligibility configuration for Google's `PaymentsClient`;
- maps supported networks and merchant country into Google request fields;
- confirms a merchant-created PayPal order with Google payment-method data; and
- delegates native button and payment-sheet UI to Google's SDK.

The exact 9.8.0 declaration calls `initiatePayerAction()` a no-argument placeholder for future 3DS support. This package-specific limitation must not be replaced by broader current Google Pay guidance without checking the deployed SDK version.

The cumulative v9 changelog also records deterministic core-script loading, optional client-ID instance creation, eligibility hydration, Apple Pay and Google Pay component typing, and a prototype-pollution defense that accepts `sdkBaseUrl` only as an own property.

### Version 10

#### `@paypal/paypal-js@10.0.0`

The core `10.0.0` release is a focused breaking configuration change at commit `4bd05aba2f3263f0ea4694140dc71dfe1dd5b429`. The v6 `LoadCoreSdkScriptOptions` declaration now requires `environment: "production" | "sandbox"`. `loadCoreSdkScript()` validates the options before checking server context or touching the DOM, so JavaScript callers receive a thrown `Error` when the property is missing or invalid while TypeScript callers receive a compile-time error.

After validation, the loader maps `production` to `https://www.paypal.com/web-sdk/v6/core` and `sandbox` to `https://www.sandbox.paypal.com/web-sdk/v6/core`. It no longer silently defaults an omitted value to sandbox. This prevents a live client ID from accidentally loading the sandbox SDK, but it also means every v9 direct-loader call must add an explicit environment during migration.

The release note and changed public files identify no new payment component, session, payment method, or server API behavior. The root legacy loader exports remain separate from this v6 breaking change.

#### `@paypal/paypal-js@10.0.1`

The `10.0.1` patch shares commit `59cb2ce64d158ac4f4cabecdd82f7b4191a8dff3` with React `10.1.0`. It keeps the root and `/sdk-v6` export map stable while adding public TypeScript evidence in two areas.

First, non-React integrations receive DOM element types for eight custom elements through `HTMLElementTagNameMap`: PayPal, Venmo, Pay Later, Credit, basic-card button and container, PayPal Messages, and the Apple Pay button registered by Apple's SDK. Element-specific interfaces type properties such as Pay Later country/product codes and disabled state. The v6 `PayLaterCountryCodes` union also adds Canada. These are compile-time changes; they are not evidence that this package registers or renders every element itself.

Second, the legacy Buttons `OnApproveData` type adds optional `vaultSetupToken`. Expanded `createVaultSetupToken` and `onApprove` JSDoc covers PayPal and Venmo vault-without-purchase: return a server-created `/v3/vault/setup-tokens` token, use `payment_source.venmo` for Venmo, and read the approved token from `data.vaultSetupToken` while `data.orderID` is empty. The separate v6 save-payment token type already existed at `10.0.0` and must not be attributed to this patch.

The release also migrates repository tests to Vitest 4. That is build tooling, not merchant-facing payment behavior.

#### `@paypal/paypal-js@10.0.2`

The `10.0.2` patch shares commit `3d72ac928b059cffab3c004d83656bd964ff4a1b` with React `10.1.1`. It adds a `default` condition to the `./sdk-v6` package export, pointing to the same `./dist/v6/esm/paypal-js.js` file as the existing `import` condition. The `types` condition remains `./types/v6/index.d.ts`, and the root package export is unchanged.

This is a package-resolution correction for bundlers and dependency tracers such as `@vercel/nft`. Without a matching condition, those tools could fall back to the package's v5 entry even when an integration requested `@paypal/paypal-js/sdk-v6`. The release changes how tooling resolves the existing v6 build; it does not add a payment method, session API, callback, or runtime checkout behavior.

No application API migration is stated. Consumers using the `/sdk-v6` subpath should upgrade when their bundler or deployment tracer resolves the wrong entry, then verify the emitted server or deployment bundle. The repository also upgrades `openapi-typescript`, but the retained public declaration capsule shows no release-note claim of a generated API behavior change.

#### `@paypal/paypal-js@10.0.3`

The `10.0.3` patch shares commit `3caece5256428b6b5c713decbaec10ff7d785e9f` with React `10.1.2` and adds a v6 Venmo vault-without-payment contract. When `venmo-payments` is included in the SDK instance components, `VenmoPaymentsInstance` now exposes `createVenmoSavePaymentSession()`.

The new save-session types:

- replace the one-time `onApprove` payload with optional approval data containing `vaultSetupToken`;
- allow a setup token to be supplied in the session options;
- define the deferred session input as `Promise<{ vaultSetupToken: string }>`;
- retain Venmo's `auto`, `popup`, and `modal` presentation modes; and
- return a session with `start()`, `destroy()`, and `cancel()` behavior inherited from the base session contract.

The JSDoc describes saving a buyer's Venmo account for future transactions without a purchase. Its example creates the save session, supplies a promise resolving to a vault setup token, and receives the approved token through `onApprove`.

> [!warning] Contradiction
> The 2025 Save Payment Methods and Pay with Venmo documentation says Venmo is not supported for save-for-purchase-later, while this exact package release types a Venmo save-payment session for vault setup without a purchase. The declaration proves the `10.0.3` TypeScript surface, not production eligibility or runtime implementation in `paypal/paypal-checkout-components`. Verify current product documentation, merchant enablement, and the matching runtime before offering this flow.

#### `@paypal/paypal-js@10.1.0`

The `10.1.0` release shares commit `b496f3a7ea2a547b99ea5fb9895dfaf8cd01f6a3` with React `10.2.0`. It hardens legacy script option processing by accepting both `sdkBaseUrl` and `environment` only when each is an own property of the options object. An inherited `environment="sandbox"` value can therefore no longer switch a production-default script URL to sandbox through prototype pollution.

The v6 PayPal Messages declaration also changes `PayPalMessagesSession.fetchContent()` from `Promise<MessageContent | null>` to `Promise<MessageContent>`. API failures resolve to an empty sentinel content object rather than `null`, allowing `<paypal-message>` to receive that content and collapse its presentation. Integrations should process the returned content object and must not depend on a `null` result to identify this failure path.

The release does not add a payment method or establish merchant eligibility. The option-processing protection belongs to the legacy loader path, while the Messages declaration describes the v6 package contract.

### Version 11

#### `@paypal/paypal-js@11.0.0`

Core `11.0.0` is a full major baseline at commit `1246244faf376b5abe3ab35335d95b82426d74f5`. Its retained implementation entry points and legacy loader source are unchanged from `10.1.0`; the major release changes public `/sdk-v6` TypeScript contracts in Apple Pay, Google Pay, and Local Payment Methods.

For Apple Pay, the package removes its reduced declaration of Apple's browser-global `ApplePaySession` and the corresponding `Window` augmentation. That declaration conflicted with `@types/applepayjs` and was exported to every `/sdk-v6` TypeScript consumer, including applications not using Apple Pay. Consumers that reference the native global should install `@types/applepayjs`; the PayPal package still declares its own Apple Pay session bridge and payment types.

For Google Pay, `initiatePayerAction()` is no longer a no-argument placeholder. It requires `{ orderId }`, returns a promise, and can resolve with a `liabilityShift` value of `UNKNOWN`, `NO`, `YES`, or `POSSIBLE`. Cancellation or failed authentication rejects. The declaration also documents the UI-ordering constraint: return success from Google's `onPaymentAuthorized` callback so its sheet closes, then run PayPal payer action out of band. This package proves the contract, not the implementation owned by the deployed PayPal SDK or the React wrapper's separately versioned orchestration.

The release also exports typed v6 sessions for 50 local-payment components. `Components`, `CreateInstanceOptions`, and `SdkInstance` now recognize names such as `ideal-payments`, `bancontact-payments`, `blik-payments`, `pix-international-payments`, `wechatpay-payments`, and `sepa-payments`. `LPMInstanceFor<T>` narrows the returned SDK instance to only the creation methods requested, so an `ideal-payments` instance exposes `createIdealOneTimePaymentSession` without pretending every other LPM method is available.

An LPM session separates presentation options from a promise resolving to `orderId` and method-specific merchant fields. Those fields can include phone, billing address, tax information, expiry date, date of birth, or installment count; the v11 billing-address type requires `addressLine2` and `adminArea2`. These are compile-time contracts and do not establish runtime availability, country support, merchant enablement, or buyer eligibility for all 50 methods.

Migration from `10.1.0`:

- install `@types/applepayjs` when application code references the native Apple Pay global;
- update Google Pay 3DS calls to pass `{ orderId }`, await or otherwise handle the promise after the Google sheet closes, and handle rejection;
- decide capture using the complete server-side authentication result rather than treating the optional client `liabilityShift` alone as universal authorization; and
- use the component-qualified LPM instance types while continuing to verify product eligibility and runtime support independently.

#### `@paypal/paypal-js@11.0.1`

Patch release at `b304434a881b58d057558043c8d4d2914d1b1a8f` (released 2026-09-10, collected 2026-09-13), compared with `11.0.0`:

- **Environment validation:** both legacy and v6 validators now read only an own `environment` property. This extends the earlier `10.1.0` option-processing guard: inherited junk no longer makes legacy validation reject before its production default is applied; v6 does not accept an inherited `sandbox` and still requires an explicit own valid value. This is bounded hardening, not evidence of a general prototype-pollution cure. See [legacy loader](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/paypal-js/src/load-script.ts) and [v6 loader](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/paypal-js/src/v6/index.ts).
- **Optional one-time approval callback:** the [session type](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/paypal-js/types/v6/components/paypal-payments.d.ts) changes from intersecting `BasePaymentSessionOptions` with an optional member (which left it required) to `Omit<BasePaymentSessionOptions, "onApprove">` before redeclaring `onApprove?`. Pay Later and PayPal Credit aliases inherit the correction. Redirect integrations need not supply an in-page callback; supplied callbacks still return `Promise<void>`. This does not implement automatic capture or remove the need for server-side finalization.
- **V6 ESM packaging:** [Rollup configuration](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/paypal-js/rollup.config.js) writes a scoped `dist/v6/esm/package.json` containing `{"type":"module"}`, addressing module interpretation described in the release notes. Public export mappings and the legacy CommonJS package boundary are unchanged. The evidence is build configuration, not a tested published npm artifact.

Earlier Apple Pay, Google Pay 3DS, and local-method findings remain versioned above; this patch does not establish new payment-method availability.

#### `@paypal/paypal-js@11.1.0`

Released September 15 at `abc4c8331a64e91d90a6eec911b635f36c0f273f`, compared with `11.0.1` at `b304434`. The new [FundingSource declaration](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/paypal-js/types/v6/components/constants.d.ts) is exported through `/sdk-v6`. Its 58 string literals cover wallet, card, and local-method identifiers.

- Required `fundingSource` is added to `OnApproveDataOneTimePayments`, `OnApproveDataSavePayments`, `OnApproveDataBillingAgreements`, and `OnApproveDataSubscriptions`. Manually constructed typed data or test mocks can therefore stop compiling despite the minor version. Callbacks may ignore the new field; this does not make every existing integration incompatible or reverse the optional-callback change in `11.0.1`.
- [Card Fields declarations](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/paypal-js/types/v6/components/card-fields.d.ts) add `"name"` to field types and optional `name?: FieldState` to field-event state. The React wrapper is separately added in `10.5.0`.
- LPM session declarations already existed in `11.0.0`; formatting/type reuse in this release is not first-time runtime support. Registry keys and funding identifiers are not interchangeable: React uses `floa` and `fiuu`, whereas this union uses `floa_pay` and `fiuu_cash`.
- The retained loader implementation is hash-identical to `11.0.1`. Core `rollup.config.js` is absent from this collection's capsule but is not an upstream deletion in the Git comparison; do not infer a build removal.

Illustrative typed test data, not a payment request or observed SDK response:

```ts
import type { OnApproveDataOneTimePayments } from "@paypal/paypal-js/sdk-v6";

// The same object without fundingSource no longer satisfies the 11.1.0 type.
const approved: OnApproveDataOneTimePayments = {
  orderId: "EXAMPLE-ORDER",
  fundingSource: "ideal",
};
```

The full-mode override reflects the required public member missed by the automated API scan. It does not rewrite the immutable packet's original delta recommendation.

#### `@paypal/paypal-js@11.1.1`

Released September 23 at `dfd184b6abc9384d07a95f92db4be517d8c22c86`, compared with `11.1.0`. The new internal `getOwnProperty()` helper returns a value only when `Object.prototype.hasOwnProperty.call(options, key)` succeeds. It consolidates existing `environment`/`sdkBaseUrl` guards and applies own-property reads to selected additional configuration paths:

- Legacy loader: processed `data-namespace` and `data-js-sdk-library` attributes; `merchant-id` before comma-separated wildcard handling.
- Custom loader: `url` and `attributes`; an inherited URL alone now fails URL validation instead of supplying the script URL.
- v6 loader: `environment`, `debug`, `dataNamespace`, and `dataSdkIntegrationSource`, including namespace/integration-source validation.

Use explicit own configuration properties. v6 still requires an explicit valid environment; this patch does not restore a default. These are bounded hardening changes, not a claim that all prototype-related risks are eliminated or a new merchant-facing payment feature. No upstream tests or hosted checkout were run for this ingest.

Implementation: [utils](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/files/packages/paypal-js/src/utils.ts), [legacy/custom loaders](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/files/packages/paypal-js/src/load-script.ts), and [v6 loader](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/files/packages/paypal-js/src/v6/index.ts).

#### `@paypal/paypal-js@11.2.0`

Released at `d9966e6dd9a5bb880341a7df1809329e82906a41`, compared with `11.1.1`. The v6 entry delegates loading to a new retry helper; validation and DOM helpers move into separate files without relaxing the explicit own `environment` requirement. The legacy root loader and retained public declaration files are unchanged.

The [retry helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/src/v6/load-script-with-retry.ts) handles script error and timeout events, removes the failed script, clears its timer/listeners, and retries when permitted. Retry URLs append `paypal-sdk-retry=<attempt>`. Delay is `min(50 * 2 ** (retryCount - 1), 400)` milliseconds plus up to 50% jitter; 400 caps the base, not the jitter-inclusive delay.

| Failure sequence | Exact implementation boundary |
| --- | --- |
| Only script errors | Initial load plus at most two retries: three attempts |
| Only timeouts | Initial load plus at most one retry: two attempts, each with a 15-second timeout |
| Mixed error/timeout | Both paths increment the shared attempt counter; timeout allowance is tracked separately. Do not add the two budgets as independent guarantees |
| Load event without the expected global | Immediate rejection; not an error/timeout retry |

The initial cached-global check still requires a version starting with `6`. During a retry delay, the helper resolves if the namespace becomes available, without rechecking its version. Removing a timed-out script and ignoring stale events does not guarantee cancellation of the browser's already-sent request or prevention of late script evaluation; the upstream test patch explicitly acknowledges that limitation.

The [entry point](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/src/v6/index.ts) shares one pending chain per namespace and clears it after success or failure. Its key does not include environment, debug, or integration-source settings. Keep options consistent for a namespace; this is not environment-isolated caching. Initial pending-DOM reuse also matches the core pathname and loading state rather than the entire URL/namespace.

> [!warning] Contradiction - retry limits in release notes
> Both the [11.2.0 notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.0/2026-10-02/release-notes.md) and [raw changelog](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/CHANGELOG.md) describe five retries and 10 seconds. The exact [constants](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/src/v6/constants.ts) instead specify two error retries, one timeout retry, and 15 seconds per attempt. This discrepancy is also recorded in [[paypal-checkout]] and [[changelog-github-paypal-js]].

Existing direct calls gain retry behavior without a new retry option:

```ts
import { loadCoreSdkScript } from "@paypal/paypal-js/sdk-v6";

const sdk = await loadCoreSdkScript({
  environment: "sandbox",
  dataNamespace: "paypalCheckout",
});
// sdk may be null during SSR; create a payment instance only in the browser.
```

This retries loading the SDK only, not payment API requests. Continue handling final loader failure, buyer cancellation, and server-side order finalization separately. The retained HTML/mock files are test harnesses, not new merchant payment features or tests executed by this wiki review.

#### `@paypal/paypal-js@11.2.1`

Released October 5 at `cbec2ba41ce51129c28608e772f8112de0772f86`, compared with `11.2.0`. The [constants](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/paypal-js/src/v6/constants.ts) remove the timeout-retry allowance and raise the per-attempt wait from 15 to 30 seconds. The [retry helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/paypal-js/src/v6/load-script-with-retry.ts) now distinguishes a slow/pending request from an explicit error:

- A timeout rejects the caller without creating another script or removing the pending element. One shared `WeakSet`-controlled late observer updates it to resolved/rejected on a later load or removes it on a later error. An already rejected promise remains rejected.
- A manual follow-up call can reuse a pending element instead of issuing another request. This reduces duplicate evaluation from timeout retries; it cannot cancel an already sent browser request, and other callers/scripts are not universally controlled.
- Explicit errors still remove the failed element and allow up to two retries, using the existing backoff/jitter and `paypal-sdk-retry` parameter. Each attempt gets its own 30-second timer; 30 seconds is not a total budget across error retries.
- A load event without the expected namespace still rejects immediately. The unchanged entry point deduplicates by namespace, not environment/options; pending-element selection is still pathname/state based. Keep namespace configuration consistent.

Core also adds optional `savePayment?: boolean` to [Venmo one-time session options](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/paypal-js/types/v6/components/venmo-payments.d.ts). Save-without-purchase options explicitly omit it along with the one-time approval callback and retain their setup-token approval shape. The save-session method itself predates this release (`10.0.3`); this patch is not its first introduction.

Keep loader failure handling and payment finalization separate. The `11.2.0` retry-note contradiction remains version-qualified history, not the limits for `11.2.1`.

#### `@paypal/paypal-js@11.2.2`

Released at `f58396a4cc57552e475fb198234d8e822c25e6b4` (record 2026-10-09 UTC), compared with `11.2.1`. The [loader](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-f58396a/files/packages/paypal-js/src/v6/load-script-with-retry.ts) checks `getPayPalWindowNamespace(namespace)` at timeout before setting `settled` or rejecting. If truthy, it calls `handleLoad()`, clears the timer/listeners, marks the script resolved and returns that namespace. This handles a script whose namespace became available without an observed load event.

If the namespace is absent, the earlier 30-second rejection, retained pending element and shared late-result observer remain. Explicit-error retries, namespace-based in-flight deduplication, required environment and payment declarations are unchanged. The timeout check tests existence only, not the namespace's version/authenticity; it is not a security or cross-environment isolation control. A genuinely timed-out promise still is not resurrected by a later load.

React is still independently `10.6.0`; no React release belongs to this work item. Its existing core range `^11.2.1` permits `11.2.2`, but a merchant's actual installed version depends on dependency resolution/lockfile evidence. No new saved-payment, Venmo, or payment-session API is added by this core patch.

**Reading boundary:** approved delta `github-294704633f9b426cbd53`, ingested 2026-10-12 using focused reading. Changed code/metadata, complete patch and affected prior implementation/dependencies read; unchanged history and both inventories verified mechanically (324 file hashes/sizes). Three retained files modified, 158 unchanged; the prior timeout HTML and React changelog are no longer selected, not upstream deletions. Their prior evidence and the `11.2.1`/`10.6.0` knowledge remain. No browser, package build or payment execution.

#### `@paypal/paypal-js@11.3.0`

Released October 20 at `21435c291d38bf375abbc60b5207b8fff13fb69d`, compared with `11.2.2` at `f58396a4cc57552e475fb198234d8e822c25e6b4`. Approved delta `github-0e72035e00894050ad04`, collected and ingested October 24.

**Client-token replacement contract:** [the v6 declaration](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/paypal-js/types/v6/index.d.ts) adds `updateClientToken(clientToken: string): void` to `BaseInstance`, inherited by component-qualified SDK instances. Its JSDoc says it replaces the client token for the instance and its sessions without calling `createInstance()` again, for the same client ID and merchant. It accepts a PayPal JWT or Braintree-wrapped client token and documents a throw if the instance was created with a client ID or the token is not a valid JWT.

This is a declaration added to the loader/type package, not local implementation of token validation, session propagation, automatic expiry detection or token issuance. The matching hosted SDK must support the method; this ingest does not establish when that runtime first shipped or merchant eligibility. Client tokens are not persistent vault/payment tokens, and this addition is not the sample repository's View/Edit Saved Payment API.

Illustrative call on an existing token-created SDK instance; not a complete integration or executed runtime/compiler test:

```ts
import type { SdkInstance } from "@paypal/paypal-js/sdk-v6";

function replaceClientToken(
  sdkInstance: SdkInstance<readonly ["paypal-payments"]>,
  replacementToken: string,
) {
  // Obtain a browser-safe token from the merchant server for the same identity.
  // Handle a synchronous error; the declared return type is void, not a Promise.
  sdkInstance.updateClientToken(replacementToken);
}
```

**Loader wait:** [constants](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/paypal-js/src/v6/constants.ts) change the per-attempt timeout from 30,000 to 60,000 ms. The [unchanged retry helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/paypal-js/src/v6/load-script-with-retry.ts) still rejects a genuine timeout without adding another script, retains the pending element with its shared late-result observer, and permits at most two retries after explicit errors. Sixty seconds is per attempt, not a total deadline across error retries. A late load does not resurrect an already rejected promise. Applications retain responsibility for loading UX and final failure handling; this is not payment-request retry policy.

**Namespace correction:** [the DOM helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/paypal-js/src/v6/dom.ts) now returns a namespace only when `version` is a string starting with `6`. The entry point therefore reuses that validated helper result. All helper consumers, including retry-delay, load-event, timeout-success and late-observer paths, stop treating an existing v5 SDK as a successfully loaded v6 SDK. The `11.2.2` missing-load-event recovery remains, now constrained by that check. It is only a prefix check, not semantic-version parsing or authenticity verification; namespace-only in-flight keys and pathname/state-based pending-element selection remain unchanged, so use consistent environment/options.

**React boundary:** no React implementation, export or version changes. `10.6.0` still declares core `^11.2.1`, which allows `11.3.0`; inspect actual installed resolution rather than assuming an upgrade. This does not add a React refresh hook/provider integration or saved-payment editing wrapper. The automated API scan lists no public changes, but the exact `BaseInstance` declaration proves an additive method; do not treat that scan as exhaustive.

**Reading and evidence:** all six changed retained files, cumulative raw changelog, complete wiki source/changelog, release notes, comparison and affected prior code/dependencies read. Under the item-specific user exception, generated manifests and packet inventories were mechanically verified: 322 file sizes/SHA-256/Git blob IDs across two 161-file snapshots, 155 unchanged files and no retained additions/removals. All upstream changes have a disposition; tests are excluded under existing policy but their patch is retained as intended regression coverage, not executed results. No package build, browser, hosted SDK or payment test. Historical sections and raw links are preserved.

## `@paypal/react-paypal-js`

### Responsibility

The package describes itself as "React components for the PayPal JS SDK." It owns React lifecycle, context, reducer, component, and hook behavior while delegating script loading and SDK runtime calls to `@paypal/paypal-js`.

The React package:

- wraps script loading in `PayPalScriptProvider`;
- uses reducer state for initial, pending, resolved, and rejected script states;
- removes the existing SDK script before resetting options;
- exports Buttons, Marks, Messages, Braintree buttons, Hosted Fields, Card Fields, and related hooks; and
- retains historical Storybook examples as integration evidence in earlier capsules; from `10.1.1`, the v5 stories live in a separate repository workspace rather than in the published package workspace.

The retained Venmo story configures `buttons,funding-eligibility`, enables Venmo funding, and renders `PayPalButtons` with the Venmo funding source. This is an example for the React package and legacy JS SDK button flow; it is distinct from the v6 `venmo-payments` session types in `@paypal/paypal-js`.

### Version 8

#### `@paypal/react-paypal-js@8.9.2`

This release is the exact v8 React baseline at commit `77487d6cea80c2df694166e5d8f5c420cca41e7e`. Its public component and hook architecture remains consistent with the earlier focused v8 review, but Card Fields callback handling changes materially.

Grounding excerpts:

> "(fix) Proxy props added to Card Fields to prevent stale closure"
>
> `raw/github/paypal/paypal-js/releases/react-paypal-js/8.9.2/2026-07-22/release-notes.md:3`

> "new copies of this function without having to re-render the SDK components to pass new callbacks."
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/files/packages/react-paypal-js/src/hooks/useProxyProps.ts:12-14`

> "const proxyProps = useProxyProps(props);"
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/files/packages/react-paypal-js/src/components/cardFields/PayPalCardFieldsProvider.tsx:39`

> "\"@paypal/paypal-js\": \"^9.0.0\""
>
> `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/files/packages/react-paypal-js/package.json:49`

`useProxyProps()` keeps one stable JavaScript `Proxy` in a React ref. On every render it assigns the newest props to that proxy. When a proxied property is a function, the proxy returns a wrapper that looks up and invokes the current function at call time. This allows an SDK component initialized once to call current React callbacks without requiring SDK re-rendering.

React 8.9.2 applies that mechanism at two Card Fields levels:

- `PayPalCardFieldsProvider` proxies the full provider props and separately proxies `inputEvents` before creating `paypal.CardFields(...)`.
- `PayPalCardField` proxies each individual field's `inputEvents` before registering and rendering the field.

The retained `WithDynamicOrderState` stories vary React state after the Card Fields objects have mounted. They observe current state in `createOrder`, `onApprove`, provider input events, and the Name, Number, Expiry, and CVV field event callbacks. These stories are integration evidence for the stale-closure fix; tests remain excluded from the capsule.

The package dependency moves from `@paypal/paypal-js ^8.4.0` in collateral React 8.9.1 context to `@paypal/paypal-js ^9.0.0` in React 8.9.2. This is a package compatibility requirement, not permission to mark `@paypal/paypal-js@9.0.0` as independently ingested. The React release notes also mention a package-lock v3 and Rollup dependency fix, which affects repository/build maintenance rather than merchant integration behavior.

No API migration is stated for application code. Merchants using dynamic Card Fields callbacks should upgrade to receive fresh React state without rebuilding the SDK component.

#### Collateral React 8.9.1 context

The earlier `@paypal/paypal-js@8.4.2` SHA contains `@paypal/react-paypal-js@8.9.1` depending on `@paypal/paypal-js ^8.4.0`. It remains useful comparison context but is not a separately ingested React release.

### Version 9

#### `@paypal/react-paypal-js@9.3.0`

React 9.3.0 is the paired v9 release at the same `31eb658ac885a490d38ef34e471c069b0c6e49cb` SHA and depends on `@paypal/paypal-js ^9.8.0`. The root export remains the legacy React integration; the v6 client and server surfaces are explicitly exported as `@paypal/react-paypal-js/sdk-v6` and `@paypal/react-paypal-js/sdk-v6/server`.

The v6 `PayPalProvider` replaces the v8 `PayPalScriptProvider` integration pattern. It:

- accepts mutually exclusive `clientId` or `clientToken` values as strings, Promises, or deferred `undefined`;
- loads the v6 core script and defaults `components` to `paypal-payments`;
- creates the component-qualified SDK instance;
- optionally hydrates a pre-fetched eligibility response; and
- holds instance, eligibility, loading, error, and hydration state in React contexts.

Eligibility is not fetched automatically by the provider. Client integrations use `useEligibleMethods()`; server rendering can use the `/sdk-v6/server` export and pass the response into `eligibleMethodsResponse`.

> [!warning] Contradiction
> [[source-github-paypal-js-v6]] previously said `PayPalProvider` calls `findEligibleMethods()` on mount. The exact v9 changelog says the default eligibility request was removed, and the 9.3.0 provider only hydrates an explicitly supplied response. The older source summary is corrected accordingly.

The v6 public export includes provider, prebuilt button, and session-hook paths for PayPal one-time and saved payments, Venmo, Pay Later, PayPal Credit, guest payments, subscriptions, Card Fields, Apple Pay, Google Pay, and PayPal Messages. Buttons wait for client hydration, while hooks expose loading and error state for custom UI.

React 9.3.0 passes the new optional Card Fields `name` and billing-address submit values through one-time and save-payment hooks. It also makes presentation mode optional for v6 buttons and hooks, with each hook supplying its own default.

Google Pay uses a native Google button rather than a PayPal web component. `useGooglePayOneTimePaymentSession()` creates Google's `PaymentsClient`, checks `isReadyToPay()`, creates the native button, creates the PayPal order during authorization, and calls `confirmOrder()`. The exact wrapper invokes the core placeholder `initiatePayerAction()` when confirmation returns `PAYER_ACTION_REQUIRED`; this is not sufficient evidence of a complete awaited 3DS flow.

#### Braintree PayPal surface

React 9.3.0 adds a separate Braintree path under the same `/sdk-v6` export:

- `BraintreePayPalProvider` validates a Braintree namespace, creates a client from a server-generated Braintree client token, creates `paypalCheckoutV6`, loads the PayPal SDK, and tears down the instance on unmount.
- One-time payment, billing-agreement, and checkout-with-vault flows each have a prebuilt `<paypal-button>` wrapper and a custom session hook.
- Billing agreements support vault-only, recurring, subscription, unscheduled, and installment plan types.
- Checkout with vault combines one-time payment and billing-agreement consent.

These are nonce-based Braintree flows. The Braintree SDK creates the payment session from amount and currency, so the merchant does not provide PayPal `createOrder`. After approval, the integration calls `tokenizePayment()` with order/payer IDs or a billing token, sends the resulting nonce to its server, and processes it with a Braintree server SDK rather than PayPal's Orders API. See [[paypal-braintree-integration]].

#### Migration from React 8

The major integration migration is package-surface specific:

| React 8 legacy integration | React 9 v6 integration |
| --- | --- |
| Root import | `@paypal/react-paypal-js/sdk-v6` |
| `PayPalScriptProvider` with `options` | `PayPalProvider` with direct `clientId` or `clientToken` |
| `PayPalButtons` | Product-specific button components or session hooks |
| `createOrder` returns an order ID string | v6 callbacks return `{ orderId }` |
| Provider-managed script state | Provider plus explicit eligibility hook or hydrated response |

The root export still exists for legacy use. A merchant must choose the integration surface deliberately rather than treating package major 9 as an automatic runtime migration.

### Version 10

#### `@paypal/react-paypal-js@10.0.0`

The coordinated React `10.0.0` release shares commit `4bd05aba2f3263f0ea4694140dc71dfe1dd5b429` and depends on `@paypal/paypal-js ^10.0.0`. For the `/sdk-v6` surface, `PayPalProvider` inherits the required `environment` property from the core loader options and forwards it to `loadCoreSdkScript()`.

The provider documentation is explicit that `clientId` does not select the environment. A live client ID still loads the sandbox SDK when `environment="sandbox"`; applications must pass `environment="production"` for production traffic. Missing or invalid values fail through the core v10 validation path.

Migration from React v9 is additive to the existing source history:

- add `environment="production"` or `environment="sandbox"` to every v6 `PayPalProvider`;
- audit environment configuration independently from client-ID selection;
- run TypeScript checks to find missing props and exercise runtime configuration for untyped callers; and
- retain the established v9 component, eligibility, session, and Braintree behavior unless a later package-qualified release changes it.

The changed React files do not establish new payment functionality. `BraintreePayPalProvider` is a separate provider path and is not evidence that this `PayPalProvider` environment change applies to Braintree integrations.

#### `@paypal/react-paypal-js@10.1.0`

React `10.1.0` depends on `@paypal/paypal-js ^10.0.1` and adds three public Braintree exports under `/sdk-v6`: `BraintreePayPalPayLaterButton`, `useBraintreePayPalPayLaterSession()`, and `useBraintreeEligibleMethods()`.

The Pay Later hook creates a Braintree `createPayLaterSession()` with amount, currency, callbacks, shipping data, and presentation options. The prebuilt component renders `<paypal-pay-later-button>` and starts that session. Approval remains a Braintree flow: the merchant tokenizes the approval data and processes the nonce server-side.

Pay Later is eligibility-gated. `useBraintreeEligibleMethods()` calls the checkout instance's `findEligibleMethods()`, caches the result and request payload in provider context, deduplicates by checkout instance plus deep-equal options, and refetches when options change. Its typed result covers only PayPal, Pay Later, and Credit. The prebuilt button reads Pay Later country/product details from that result; integrations should wait for eligibility and avoid rendering when `paylater` is false.

Provider and eligibility errors become more actionable. Provider initialization errors are retained in context and surfaced separately from a missing checkout instance. Eligibility clears stale errors before refetch, avoids duplicate fetches, resets interrupted fetch markers, and treats payload-mismatched cached data as loading so stale buttons do not flash.

The release expands shipping types:

- one-time and Pay Later sessions add `shippingCallbackUrl`, typed `shippingAddressOverride`, and `contactPreference`;
- billing agreements replace the unstructured address override with `BraintreeShippingAddressOverride`; and
- checkout-with-vault adds `shippingCallbackUrl`.

> [!warning] Contradiction
> The release note says `shippingAddressOverride` and `contactPreference` were also added to checkout-with-vault. The exact `BraintreeCheckoutWithVaultSessionOptions` type and hook at this SHA expose only `shippingCallbackUrl`. The source declaration and implementation take precedence for this version.

Other fixes affect integration correctness:

- server-side `useFetchEligibleMethods()` now requires `environment`, validates it, and chooses the production or sandbox eligibility API explicitly;
- the basic-card JSX type uses the actual `buyer-country` attribute instead of ineffective `buyerCountry`;
- Google Pay reports a clear setup error through hook state and `onError` when `pay.js` is absent; and
- standard eligibility refetches clear stale errors and avoid a perpetual loading state after interrupted effects.

Migration from `10.0.0` is additive: provide `environment` to every server eligibility call, fetch Braintree eligibility before Pay Later rendering, change manually supplied basic-card buyer-country JSX to `buyer-country`, load Google `pay.js` before mounting Google Pay, and distinguish provider initialization errors from session errors.

#### `@paypal/react-paypal-js@10.1.1`

React `10.1.1` shares commit `3d72ac928b059cffab3c004d83656bd964ff4a1b` with core `10.0.2` and updates its runtime dependency to `@paypal/paypal-js ^10.0.2`.

The package's v5 Storybook is migrated from Storybook 6 to Storybook 10 with `@storybook/react-vite` and extracted into the separate `@paypal/react-paypal-js-storybook-v5` workspace. The root repository manifest now declares `packages/react-paypal-js-storybook/*` workspaces and dedicated v5/v6 Storybook scripts. Correspondingly, the React package removes its Storybook scripts, Storybook-only development dependencies, and in-package `src/stories` files.

The release notes state that the published package output is unchanged. The removed stories include useful Venmo, subscriptions, Card Fields, Hosted Fields, and Braintree examples, but their relocation is documentation/tooling maintenance rather than evidence that those integration behaviors were removed. Earlier immutable capsules remain the evidence authority for their historical contents; a future query about the relocated current stories requires a snapshot policy that includes the separate Storybook workspace.

No merchant application migration is required. Package maintainers use the root workspace's v5 Storybook commands, while application consumers receive the core `10.0.2` dependency range and otherwise retain the `10.1.0` public React surface.

#### `@paypal/react-paypal-js@10.1.2`

React `10.1.2` shares commit `3caece5256428b6b5c713decbaec10ff7d785e9f` with core `10.0.3` and updates its runtime dependency to `@paypal/paypal-js ^10.0.3`.

`ApplePayOneTimePaymentButton` removes its public `disabled` prop and no longer derives a disabled attribute from the Apple Pay hook's pending state. Apple's `<apple-pay-button>` ignored that attribute and manages availability through `canMakePayments()`, so the component now leaves presentation control to the merchant. It still attaches the click listener directly to the custom element because React's `onClick` does not cross the element's shadow DOM.

For PayPal Messages, the typed `<paypal-message>` `logo-type` attribute adds `TEXT` alongside `MONOGRAM` and `WORDMARK`. This is a JSX/TypeScript surface expansion; the release does not claim a broader Messages runtime or eligibility change.

Migration from `10.1.1` is narrow:

- remove `disabled` from `ApplePayOneTimePaymentButton` usage and control whether the component is presented in merchant UI;
- continue using Apple capability checks rather than treating an HTML disabled attribute as an availability gate; and
- permit `logo-type="TEXT"` where the matching v6 Messages runtime supports it.

#### `@paypal/react-paypal-js@10.2.0`

React `10.2.0` shares commit `b496f3a7ea2a547b99ea5fb9895dfaf8cd01f6a3` with core `10.1.0` and updates its runtime dependency to `@paypal/paypal-js ^10.1.0`.

The `/sdk-v6` surface adds `useBraintreePayPalMessages()`. It asynchronously creates a Messages instance through Braintree's shared `paypalCheckoutV6` object, exposes `isReady`, `isLoading`, `error`, and `handleFetchContent()`, and supports amount updates through the returned message content. Instance, provider-context, and content-fetch failures remain distinguishable. When Braintree returns an empty message sentinel, the hook sets a fetch error but still returns the content so `<paypal-message>` can collapse.

The server eligibility helper is renamed from `useFetchEligibleMethods()` to `fetchEligibleMethods()` because it is an async server function rather than a React hook. The old export remains as a deprecated alias for this release, and related client type aliases also remain deprecated rather than being removed. Consumers should migrate imports before the next major version.

Eligibility hydration now treats the provider's stored `null` payload and a consumer's omitted `undefined` payload as equivalent. A hydrated result is reused only when `useEligibleMethods()` is called without a different payload; supplying a payload still triggers the matching client-side eligibility request.

The TypeScript build cache moves outside `dist`, preventing stale incremental output after the distribution directory is removed. This is build correctness, not a payment API change. No public API incompatibility is reported for this release.

#### `@paypal/react-paypal-js@10.2.1`

React `10.2.1` is a contained patch at commit `7ff3eeec13e734f24f6e8fbf9aded68437c1398e`. It fixes a race between `PayPalProvider` hydrating server-fetched eligibility and a child `useEligibleMethods()` effect starting a client request.

The provider now tracks eligibility hydration separately from general SDK loading. When `eligibleMethodsResponse` is present, it exposes hydration as pending on the same render before child effects run, records successful hydration independently, and reports hydration errors as rejected. A no-payload `useEligibleMethods()` call waits while this hydration is pending, then reuses the hydrated result rather than issuing a competing request.

Payload-specific calls do not wait. Server-hydrated eligibility is stored without a client payload and cannot answer a different payload-specific query, so `useEligibleMethods({ payload })` still fetches immediately for that configuration.

For server rendering, await `fetchEligibleMethods()` and pass its resolved response to `eligibleMethodsResponse`; do not pass a Promise. Consume that hydrated result by calling `useEligibleMethods()` without a payload. No public API incompatibility, payment-session change, or new payment method is reported.

#### `@paypal/react-paypal-js@10.3.0`

React `10.3.0` is a contained minor release at commit `1ce6b30db4b7bcec8177a0c25aaf6408c6d523f2`. It extends the TypeScript `FindEligiblePaymentMethodsRequestPayload` with optional `merchant_info.merchant_origin`. The helper already serializes the supplied payload, so the retained implementation proves typed support for sending this field rather than a new serialization path.

The release note states that merchants can pass a merchant origin through `fetchEligibleMethods()` and that previous origin overwriting caused a bug particularly in the Google Pay payments flow. A typed server call can supply it as follows; the field remains optional, so existing calls remain valid.

```ts
await fetchEligibleMethods({
  environment: "production",
  headers,
  payload: { merchant_info: { merchant_origin: "https://checkout.example.com" } },
});
```

The helper also reads the response body for non-successful Eligibility API responses and includes that body after the HTTP status in the thrown error. This improves server diagnostics but may expose upstream error text to application logs, so merchants should continue controlling how server errors are logged or returned to clients.

This release does not update the package's `@paypal/paypal-js ^10.1.0` dependency and does not establish a new core package release, payment method, eligibility decision, or Google Pay runtime behavior. Retained code proves the React wrapper's request typing and error construction; the origin-preservation behavior is attributed to the release note.

#### `@paypal/react-paypal-js@10.4.0`

React `10.4.0` shares commit `1246244faf376b5abe3ab35335d95b82426d74f5` with core `11.0.0` and updates its runtime dependency from `@paypal/paypal-js ^10.1.0` to `^11.0.0`.

The Google Pay one-time-payment hook now coordinates the core 11 payer-action contract. When `confirmOrder()` returns `PAYER_ACTION_REQUIRED`, the hook starts `initiatePayerAction({ orderId })` without awaiting it inside Google's authorization callback, immediately returns `transactionState: "SUCCESS"` so the Google Pay sheet closes, and calls `onApprove` only after payer action resolves. The exported `GooglePayOnApproveData` adds optional `liabilityShift`; richer enrollment and authentication statuses remain on the order at `payment_source.google_pay.card.authentication_result` and should be read server-side when capture policy needs them.

If the buyer cancels 3DS or authentication fails, the core promise rejects and the hook records the error and calls `onError` instead of `onApprove`. Mounted-state guards suppress both callbacks when payer action settles after component unmount. The prebuilt `GooglePayOneTimePaymentButton` inherits this behavior through the hook.

The Apple Pay hook migrates from PayPal's removed `window.ApplePaySession` declaration to Apple's native `ApplePaySession` global, guarded with `typeof` for unsupported browsers. The package adds `@types/applepayjs` as a development dependency and casts the payment request and authorization event to the community types. Application code that directly references the browser global must install those typings itself.

Migration from `10.3.0`:

- upgrade the paired core dependency to `@paypal/paypal-js ^11.0.0`;
- let the hook close Google's sheet before the out-of-band 3DS modal and capture only from `onApprove` or an equivalent verified server decision;
- handle 3DS cancellation and failure through `onError`;
- read the complete authentication result from the order server-side when `liabilityShift` alone is insufficient; and
- install `@types/applepayjs` when merchant TypeScript code references `ApplePaySession`.

#### `@paypal/react-paypal-js@10.4.1`

The same September 10 SHA updates the core dependency from `^11.0.0` to `^11.0.1`; retained React component/hook implementation files are unchanged.

- The [README](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/react-paypal-js/README.md) loading-state example now supplies an async `onApprove`, awaits a server capture request, checks `response.ok`, and throws on HTTP failure. The common prop reference requires `Promise<void>`: return or await capture/authorization work so the SDK can wait for completion. Some older examples still show void-returning logging callbacks, so the examples are not uniformly corrected.
- The [React build configuration](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/react-paypal-js/rollup.config.js) adds the v6 ESM marker for client/server builds with `type: "module"` and `sideEffects: ["./server.js", "./server.min.js"]`, preserving server entry-point side effects. This does not relabel v5 CommonJS output.

> [!warning] Contradiction
> The React release note calls `onApprove` required. However, [button props](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/react-paypal-js/src/v6/components/PayPalOneTimePaymentButton.tsx) inherit [hook props](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/react-paypal-js/src/v6/hooks/usePayPalOneTimePaymentSession.ts), which derive from the now-optional core session type; [ButtonProps](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/files/packages/react-paypal-js/src/v6/types/sdkWebComponents.ts) does not reintroduce a required member. The declared type chain therefore permits omission with core 11.0.1. This is source-type reasoning, not a compiler test. For in-page checkout, still supply and await the appropriate finalization callback; redirect flows require their own return/server finalization. See also [[changelog-github-paypal-js]] and [[paypal-checkout]].

No runtime checkout, npm build/import, or merchant eligibility test was performed. The patch adds no retained React Apple Pay, Google Pay, or local-method implementation change.

#### `@paypal/react-paypal-js@10.5.0`

Released at the same September 15 SHA, compared with `10.4.1`; core dependency becomes `^11.1.0`. The [new exports](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/react-paypal-js/src/v6/lpmExports.ts) remain in `@paypal/react-paypal-js/sdk-v6`, sharing the existing provider/context/SDK instance. The legacy root entry is not replaced.

**Local methods:** all 50 registry methods receive a named all-in-one button, a named session hook, and a standalone button. `LPMOneTimePaymentButton` and `useLPMOneTimePaymentSession` also accept a dynamic `lpm` key. [The registry](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/react-paypal-js/src/v6/config/lpmRegistry.ts) maps each method to its component, session creator, button tag, rendered fields, session fields, and sandbox buyer country. Use those mappings rather than deriving names; FIUU deliberately uses `fiuu-cash-payments` but `fiuu-button`.

- LPM presentation options accept `popup`, not the other wallet presentation modes. Load the matching component and explicitly gate eligibility; the generic button/hook does not perform an eligibility request itself.
- The all-in-one button renders SDK payment fields and accepts `fieldValues` for initial prefills. Keep that object stable across renders; changing its reference rebuilds the fields. Hook-returned field components accept an initial `value`, not a controlled React input contract.
- Enhanced hooks return `LPMSessionProvider` and the method's field components, such as `NameField` for iDEAL and `NameField` plus `EmailField` for BLIK/MB WAY. Standalone buttons must be inside that session provider. Actual MB WAY exports are spelled `useMbwayOneTimePaymentSession` and `MbwayPaymentButton`.
- `phone`, `billingAddress`, `taxInfo`, and other configured session fields are merged into the promise resolving to order data, the second `start()` argument. They are not presentation options. The wrapper only forwards configured, non-undefined values; it does not enforce all method-specific requirements.
- [The session hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/react-paypal-js/src/v6/hooks/useLPMOneTimePaymentSession.ts) exposes `handleValidate()`, but `handleClick()` does not explicitly call it. `isPending` is SDK loading state, not a payment-in-progress lock. The source does not establish that the hosted SDK omits its own validation.
- Named factories have `/*#__PURE__*/` annotations retained by Rollup, with package side-effect metadata for compatible bundlers. Unused wrappers can be removed, but the shared registry remains when an LPM is used. No npm artifact or bundle-size measurement was performed.

**Card name:** `PayPalCardNameField` wraps the existing v6 `PayPalCardField` with `type="name"`; use it under `PayPalCardFieldsProvider`, with the appropriate session hook. The README describes it as optional. This is separate from the legacy root's `PayPalNameField`. The retained story gates `advanced_cards`, checks `submitResponse.state === "succeeded"`, and then calls server capture. The hook's `submit()` returns `Promise<void>` and catches errors into state, so resolution alone is not successful payment or capture.

**Venmo sandbox:** the one-time hook accepts temporary, locally typed `sandboxSupport?: { enabled: boolean }` and forwards it to the first `start()` argument when supplied. The unchanged prebuilt Venmo button forwards hook props as well. This is web sandbox-test configuration, not native Venmo support, new production entitlement, or a core public type guarantee.

##### React examples for the new APIs

Adapted from the retained iDEAL/BLIK stories and exact type declarations; not executed integration tests. Application-provided `createOrder` and `onApprove` below must implement server-owned amounts, appropriate finalization, and response verification. They are not SDK backend helpers.

```tsx
import {
  PayPalProvider,
  IdealOneTimePaymentButton,
  useEligibleMethods,
  type IdealOneTimePaymentButtonProps,
} from "@paypal/react-paypal-js/sdk-v6";

type CheckoutProps = {
  createOrder: NonNullable<IdealOneTimePaymentButtonProps["createOrder"]>;
  onApprove: NonNullable<IdealOneTimePaymentButtonProps["onApprove"]>;
};
const initialFields = { name: "Example Buyer" };

function IdealCheckout(props: CheckoutProps) {
  const { eligiblePaymentMethods, isLoading, error } = useEligibleMethods({
    payload: { currencyCode: "EUR" },
  });
  if (error) return <p>Payment method unavailable.</p>;
  if (isLoading) return <p>Loading payment methods...</p>;
  if (!eligiblePaymentMethods?.isEligible("ideal")) return null;
  return (
    <IdealOneTimePaymentButton
      presentationMode="popup"
      createOrder={props.createOrder}
      onApprove={props.onApprove}
      fieldValues={initialFields}
    />
  );
}

export function SandboxCheckout(props: CheckoutProps) {
  return (
    <PayPalProvider clientId="YOUR_SANDBOX_CLIENT_ID"
      environment="sandbox" components={["ideal-payments"]}
      testBuyerCountry="NL" pageType="checkout">
      <IdealCheckout {...props} />
    </PayPalProvider>
  );
}
```

For split field/button layout, inside the same provider and an eligibility-gated child:

```tsx
import {
  useMbwayOneTimePaymentSession,
  MbwayPaymentButton,
} from "@paypal/react-paypal-js/sdk-v6";

// Inside your component; createOrder/onApprove are application callbacks.
const { LPMSessionProvider, NameField, EmailField, isPending } =
  useMbwayOneTimePaymentSession({
    presentationMode: "popup", createOrder, onApprove,
    phone: { countryCode: "351", nationalNumber: "912345678" },
  });
return (
  <LPMSessionProvider>
    <NameField />
    <EmailField />
    <MbwayPaymentButton disabled={isPending} />
  </LPMSessionProvider>
);
```

Load `mbway-payments` for that second example; the phone is merchant-collected session data, not another iframe field. Add application-level transaction state where needed; `isPending` alone does not provide it. For an existing v6 card form with its session hook, adding the name field is simply:

```tsx
import { PayPalCardNameField } from "@paypal/react-paypal-js/sdk-v6";

// Inside the existing PayPalCardFieldsProvider, beside number/expiry/CVV.
<PayPalCardNameField placeholder="Cardholder name"
  containerStyles={{ height: "3rem" }} />;
```

> [!warning] Contradiction - eligibility examples
> Some retained README and `useEligibleMethods` comment examples supply REST-style `purchase_units`, but the client hook's exact `FindEligibleMethodsOptions` accepts `amount`, `currencyCode`, and `paymentFlow`. Use the client shape shown above rather than copying the server shape. This is mirrored in [[paypal-checkout]]. The prior `onApprove` documentation/type mismatch remains historical evidence, not resolved by this release.

**Example limitations:** the attached iDEAL/BLIK stories and shared Card Fields code await capture helpers that parse JSON without verifying `response.ok` or final capture status. Their success logs/UI do not prove capture. A card vault setup token likewise is not independently verified durable vault completion. No payment runtime, native integration, published-package compiler, or merchant-eligibility test was run; hosted behavior remains outside this source capsule.

#### `@paypal/react-paypal-js@10.5.1`

Released at the same September 23 SHA, compared with `10.5.0`; the core dependency becomes `^11.1.1`. The [registry](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/files/packages/react-paypal-js/src/v6/config/lpmRegistry.ts) changes 11 `sessionFields` lists:

| Registry key | 10.5.0 selected props | 10.5.1 selected props |
| --- | --- | --- |
| `pixInternational` | `phone`, `billingAddress`, `taxInfo` | `taxInfo` |
| `kredivo` | `phone`, `taxInfo` | `phone` |
| `bancomatPay` | `phone`, `taxInfo` | `phone` |
| `klarna` | None | `phone`, `billingAddress` |
| `afterpay` | None | `billingAddress` |
| `oxxopay` | None | `expiryDate` |
| `boletobancario` | `taxInfo` | `billingAddress`, `taxInfo`, `expiryDate` |
| `scalapay` | None | `phone` |
| `dragonpay` | None | `phone` |
| `indomaret` | None | `phone` |
| `alfamart` | None | `phone` |

This metadata affects execution: the unchanged [LPM hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/files/packages/react-paypal-js/src/v6/hooks/useLPMOneTimePaymentSession.ts) selects defined values from props and merges them after the `createOrder()` result into the promise passed as the second `session.start()` argument. Selected prop values therefore override same-key values returned by `createOrder()`. Undefined values are skipped; the hook does not check required-field completeness. Removing a field from this list only stops this particular selection step, not every possible route into the SDK: callback props and the order result are also spread elsewhere in the hook.

For example, within an already configured and eligibility-gated Klarna integration, the same JSX now forwards the two supplied values through that selection step:

```tsx
// Inside PayPalProvider with klarna-payments and a successful eligibility check.
// buyerPhone, buyerBillingAddress and callbacks are supplied by the merchant app.
<KlarnaOneTimePaymentButton
  presentationMode="popup"
  phone={buyerPhone}
  billingAddress={buyerBillingAddress}
  createOrder={createMerchantOrder}
  onApprove={handleMerchantApproval}
/>
// 10.5.0 selected session fields: none.
// 10.5.1: { ...createOrderResult, phone, billingAddress }.
```

This illustrative fragment is not a complete or runtime-tested checkout. Import the named button from `@paypal/react-paypal-js/sdk-v6`; merchant callbacks must create/finalize the payment on the server and handle errors. Session-field lists do not establish eligibility or universal required fields.

> [!warning] Contradiction - Pix README versus React 10.5.1 forwarding
> The [retained README](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/react-paypal-js/README.md) still supplies Pix phone, billing address, and tax information. The 10.5.1 registry selects only `taxInfo` from props for the payment-data promise passed to `session.start()`. Do not use that older example to infer phone/address forwarding through this step, or claim those fields can never reach the SDK through another route. The upstream comparison does not change this README. The same warning is recorded in [[paypal-apm]].

##### Storybook evidence at this SHA

The approved [54-file supplement](../../../../raw/github/paypal/paypal-js/supplements/2026-09-26-dfd184b-9ec86477/manifest.json) contains 50 story wrappers (48 new, iDEAL and BLIK reworked), shared configuration/factory, generator, and package scripts. The [factory](../../../../raw/github/paypal/paypal-js/supplements/2026-09-26-dfd184b-9ec86477/files/packages/react-paypal-js-storybook/v6/src/shared/lpm/storyFactory.tsx) checks loading/error/eligibility, requests `popup`, supplies configured session values, and delegates to shared order/approval callbacks. The [configuration](../../../../raw/github/paypal/paypal-js/supplements/2026-09-26-dfd184b-9ec86477/files/packages/react-paypal-js-storybook/v6/src/shared/lpm/config.ts) explicitly maps currencies and funding-source names, which need not equal registry keys (for example, `pixInternational` versus `pix_international`). Sample buyer values are demonstration data, not production requirements.

The generator reads the actual LPM registry and emits static Storybook titles, with `generate:lpm-stories` and `check:lpm-stories` scripts. Those scripts and the browser stories were not executed here. Fifty examples do not mean fifty newly launched or merchant-enabled methods.

##### Delta evidence boundary

Work item `github-16ddfb4cd25d5895e633` was ingested as one approved delta after reading assigned records, complete changed retained files, cumulative wiki history, and all 54 supplemental files. The snapshot contains 155 files; the retained comparison reports eight modified, 147 unchanged, and two no longer selected. The latter are the prior React README and rollup configuration, not upstream deletions. Older knowledge and raw evidence remain intact. This is not a full upstream-repository review or hosted/runtime proof.

#### `@paypal/react-paypal-js@10.5.2`

Released at the same September 28 SHA, compared with `10.5.1`. Its core dependency changes from `^11.1.1` to `^11.2.0`; the provider therefore uses the bounded v6 loader retry behavior above.

The new local own-property helper ignores inherited values. Previously, a direct read of an omitted option could retrieve a polluted prototype value and copy it into an explicit own property, defeating the downstream core guard. The [v6 provider](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/react-paypal-js/src/v6/components/PayPalProvider.tsx) now guards `environment`, `debug`, `dataNamespace`, and `dataSdkIntegrationSource` before forwarding them. The [server eligibility helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/react-paypal-js/src/v6/server/fetchEligibleMethods.ts) guards `payload`, `headers`, and `environment`; `signal` remains directly destructured.

Legacy Buttons, Marks, Messages, Card Fields, and Hosted Fields also guard `dataNamespace` when resolving the SDK global and constructing related diagnostics. Other option reads remain outside this change. The release note describes remote-code-execution prevention; the retained code establishes bounded own-property hardening, not independent exploit reproduction or a complete security guarantee.

Pass normal explicit props; no new retry prop or component is required. This illustrative provider shell assumes `CheckoutPage` is the merchant's existing checkout component:

```tsx
import { PayPalProvider } from "@paypal/react-paypal-js/sdk-v6";

<PayPalProvider
  clientId={clientId}
  environment="sandbox"
  dataNamespace="paypalCheckout"
  components={["paypal-payments"]}
>
  <CheckoutPage />
</PayPalProvider>;
```

Selected values supplied only through a prototype are no longer accepted at these guarded reads. No retained payment-session hook, public v6 export, or core payment declaration changes in this delta. It does not add a typed/React View/Edit Saved Payment integration; the independent Braintree v6 sample and Braintree runtime evidence retain ownership of that flow. Earlier LPM forwarding and documentation/type contradictions remain unchanged.

Work item `github-5b2a7f87f06b9859f5c8` used full reading of all 37 assigned paths, including both complete manifests, cumulative raw and wiki changelogs, release records, changed files, and comparison patches. No focused-reading exception, whole-upstream-repository claim, browser/payment test, or package build is implied.

#### `@paypal/react-paypal-js@10.6.0`

Released October 5 at the same `cbec2ba` SHA, compared with `10.5.2`; the core dependency becomes `^11.2.1`. The `/sdk-v6` barrel adds `VenmoSavePaymentButton`, `useVenmoSavePaymentSession`, and `UseVenmoSavePaymentSessionProps`. The automated public-API scan reports no changes, but the exact barrel and declaration diff establish these additive exports and options; do not interpret that scan as an exhaustive API verdict.

**Save with purchase:** the existing `VenmoOneTimePaymentButton` inherits `savePayment` through its hook props. The [updated hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/react-paypal-js/src/v6/hooks/useVenmoOneTimePaymentSession.ts) explicitly passes it into `createVenmoOneTimePaymentSession({ orderId, savePayment, ...callbacks })`, and changing it recreates the session. `createOrder()` still resolves to `{ orderId }` through the second `start()` argument; this does not create/capture an order or persist the vaulted method itself.

**Save without purchase:** the [new hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/react-paypal-js/src/v6/hooks/useVenmoSavePaymentSession.ts) wraps the older core save-session API with mutually exclusive typed token paths:

| Path | Merchant input | Wrapper behavior |
| --- | --- | --- |
| Lazy | `createVaultToken: () => Promise<{ vaultSetupToken: string }>` | Called on click; its promise is passed as the second `session.start()` argument |
| Eager | `vaultSetupToken: string` | Passed into session creation; `start()` gets presentation options only |

Approval provides `{ vaultSetupToken }`, not a permanent payment token or independently verified storage. The merchant must complete and verify the appropriate server-side token exchange and customer association. The wrapper itself contains no token-creation HTTP request, permanent-token exchange, database or account-authorization layer.

The hook defaults presentation to `auto`, forwards `fullPageOverlay` and the locally typed temporary `sandboxSupport` flag to start options, proxies callbacks, recreates the session for a changed SDK/token, and destroys it on effect cleanup. It exposes cancellation and explicit destruction. Missing SDK/session and session-creation errors enter hook state; rejected `createVaultToken()` or `start()` calls are not caught into that state by `handleClick()`. Custom-hook callers should handle rejection; the prebuilt button attaches that async click handler without an explicit catch.

The [button](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/react-paypal-js/src/v6/components/VenmoSavePaymentButton.tsx) renders `<venmo-button>` only after hydration, otherwise a `<div>`. It disables on merchant `disabled`, SDK loading or hook error and logs hook errors to the console. `isPending` means SDK loading, not an operation-in-progress lock or protection against repeated clicks. Load `venmo-payments`, check eligibility, and add application-level operation/error handling where needed.

Illustrative fragments inside an existing `PayPalProvider` with `components={["venmo-payments"]}`, explicit environment, and an eligibility-gated child. The named callbacks below are merchant-owned, not package functions; no browser/compiler/payment test was performed:

```tsx
import {
  VenmoOneTimePaymentButton,
  VenmoSavePaymentButton,
} from "@paypal/react-paypal-js/sdk-v6";

// Purchase plus save: createMerchantOrder resolves to { orderId }.
<VenmoOneTimePaymentButton
  savePayment={true}
  createOrder={createMerchantOrder}
  onApprove={finalizeMerchantOrder}
/>;

// Save only: createMerchantSetupToken resolves to { vaultSetupToken }.
<VenmoSavePaymentButton
  createVaultToken={createMerchantSetupToken}
  onApprove={exchangeAndStoreApprovedSetupToken}
/>;
// Alternative: vaultSetupToken={serverCreatedSetupToken}, without createVaultToken.
```

> [!warning] Contradiction - historical Venmo availability guidance
> The older product documentation excludes Venmo save-for-purchase-later. React `10.6.0` now adds a concrete wrapper around the older core declaration, strengthening code evidence but not resolving deployed runtime, product/account eligibility, or native-app support. The historical warning is preserved in [[paypal-vault]]. This is not a PayPal View/Edit Saved Payment wrapper or proof of returning-buyer feature parity with v5.

**Reading boundary:** approved delta `github-9a59802f1b9e9778125b`, ingested 2026-10-12 with item-specific focused reading. Changed implementation, comparisons, affected prior code and dependencies were read fully; both snapshot inventories (328 file hashes/sizes) and unchanged raw changelog history were checked mechanically. Twelve added/modified retained paths and 151 unchanged paths are shared between the two package views; four prior harness paths are no longer selected, not upstream-deleted. Current Storybook Venmo examples are outside this capsule and were not collected/read; older supplements remain. No upstream tests, package build, hosted SDK, payment or eligibility test was executed.

#### `@paypal/react-paypal-js@10.6.1`

Released October 23 at `03cb21a40d22c7685690a1fdc28015c505700a1b`, compared with React `10.6.0` at `cbec2ba41ce51129c28608e772f8112de0772f86`. Approved delta `github-e7a6adbcbec9036c4367`, collected and ingested November 2, 2026.

The [React package manifest](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/files/packages/react-paypal-js/package.json) changes only its own version and core dependency, from `@paypal/paypal-js ^11.2.1` to `^11.3.0`; the [React changelog](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/files/packages/react-paypal-js/CHANGELOG.md) adds the corresponding patch note. All 117 retained React implementation files are hash-identical to `10.6.0`. Package exports, peer ranges and other metadata remain unchanged.

**Dependency range, not a pin:** `^11.3.0` raises the minimum permitted core version; it does not require an exact `11.3.0` installation. The older `^11.2.1` range already allowed core `11.3.0`, so a merchant already resolving it need not receive new loader behavior merely by upgrading this React patch. Inspect the actual dependency tree and lockfile rather than inferring installed versions from either range. No React JSX or callback migration is evidenced by this release.

**Inherited core behavior:** the capsule's core package is `11.3.0`; all 38 retained core files are hash-identical to the separately ingested October 24 core checkpoint. Compared with the older React baseline's core `11.2.1`, it includes missing-load-event recovery, the 60-second per-attempt timeout, the v6 namespace check and the `updateClientToken(clientToken): void` declaration already documented above. Do not reattribute those core changes to newly authored React behavior. Timeouts still do not automatically insert another script; explicit errors still permit at most two retries, and installed/runtime verification remains separate.

The token method remains a core SDK-instance type contract for a replacement token with the same client ID/merchant. React adds no token-expiry scheduler, refresh hook, provider refresh integration or View/Edit Saved Payment wrapper here. Existing Venmo save-only/save-with-purchase support and its eligibility, permanent-token and rejection-handling cautions remain scoped to `10.6.0` and earlier evidence; this dependency patch does not resolve those boundaries. [[paypal-checkout]] records the dependency distinction.

**Reading and evidence:** user-approved focused reading covers the complete current wiki source/changelog, all changed retained implementation and metadata, new changelog entries, the release and complete comparison patch, prior affected code and the assigned prior HTML harness. Both generated inventories and unchanged raw history were mechanically checked. Across prior/current React snapshots and the core checkpoint, 485 file sizes, SHA-256 hashes and Git blob IDs pass. Relative to the React baseline, eight retained paths are modified, 153 unchanged and two prior paths no longer selected: the old core changelog and timeout HTML harness. Their absence is not an upstream deletion; earlier raw evidence is preserved. No unclassified upstream changes or recorded gaps. No upstream package tests/build, dependency installation, browser, hosted SDK, payment or eligibility test was executed.

## Historical evidence retained from the earlier ingest

The earlier repository review at commit `f59f94baefea4b2ddb38553669ed0ac4ede86167` established the legacy loader option handling above and recorded a broader v6 component set, including guest payments, card fields, messages, subscriptions, Apple Pay, and Google Pay. That snapshot did not retain an exact package-qualified release identity, so its broader surface is useful historical context but must not be attributed to `@paypal/paypal-js@8.4.2`.

Additional focused findings remain available through:

- [[source-github-react-paypal-js-v8]] — focused React v8 implementation evidence;
- [[source-github-paypal-js-v6]] — later SDK v6 and React v9 source evidence; and
- [[source-npm-react-paypal-js-v9]] — package documentation for React v9.

These pages must not be used as substitutes for an exact package release when answering version-specific questions.

## Release history

See [[changelog-github-paypal-js]] for the chronological package release ledger and path-qualified release evidence.

## Related

- Company: [[paypal]]
- Concepts: [[paypal-checkout]], [[paypal-vault]], [[paypal-apm]], [[paypal-expanded-checkout]]
- Sources: [[source-paypal-javascript-sdk-reference]], [[source-paypal-js-sdk-v6-setup]]

## Raw Sources

- [December 17 shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/manifest.json), [core manifest](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/files/packages/paypal-js/package.json), [core loader](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/files/packages/paypal-js/src/v6/load-script-with-retry.ts), [React manifest](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/files/packages/react-paypal-js/package.json), [React v6 barrel](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/files/packages/react-paypal-js/src/v6/index.ts) and [packet](../../../../tracking/github/repos/paypal/paypal-js/ingest-packets/github-9cdbc1428b0c14c7ba10/packet.md).
- [Core and React shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-12-7ffa7e5/manifest.json), [core release](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.3.1/2026-12-12/manifest.json), [React release](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.2/2026-12-12/manifest.json), [core comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.3.0--11.3.1/comparison.json), and [React comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.6.1--10.6.2/comparison.json).
- [React 10.6.1 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/manifest.json), [release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.1/2026-11-02/manifest.json), [notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.1/2026-11-02/release-notes.md), [comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.6.0--10.6.1/comparison.json) and [patch](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.6.0--10.6.1/diff.patch)
- [React package metadata](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/files/packages/react-paypal-js/package.json), [React changelog](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/files/packages/react-paypal-js/CHANGELOG.md), [core loader](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/files/packages/paypal-js/src/v6/load-script-with-retry.ts) and [core instance declaration](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/files/packages/paypal-js/types/v6/index.d.ts)

- [Core 11.3.0 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/manifest.json), [release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.3.0/2026-10-24/manifest.json), and [notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.3.0/2026-10-24/release-notes.md)
- [Core 11.2.2 to 11.3.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.2--11.3.0/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.2--11.3.0/diff.patch), [v6 entry](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/paypal-js/src/v6/index.ts), and [unchanged React package metadata](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/react-paypal-js/package.json)

- [Core 11.2.2 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-f58396a/manifest.json), [release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.2/2026-10-11/manifest.json), and [notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.2/2026-10-11/release-notes.md)
- [Core 11.2.1 to 11.2.2 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.1--11.2.2/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.1--11.2.2/diff.patch), and [unchanged DOM helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-f58396a/files/packages/paypal-js/src/v6/dom.ts)

- [October 5 shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/manifest.json)
- [Core 11.2.1 record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.1/2026-10-11/manifest.json) and [notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.1/2026-10-11/release-notes.md)
- [React 10.6.0 record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.0/2026-10-11/manifest.json) and [notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.0/2026-10-11/release-notes.md)
- [Core 11.2.0 to 11.2.1 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.0--11.2.1/comparison.json) and [React 10.5.2 to 10.6.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.5.2--10.6.0/comparison.json)
- [Venmo types](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/paypal-js/types/v6/components/venmo-payments.d.ts), [React exports](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/react-paypal-js/src/v6/index.ts), and [unchanged one-time button](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/react-paypal-js/src/v6/components/VenmoOneTimePaymentButton.tsx)

- [September 28 exact-SHA snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/manifest.json)
- [Core 11.2.0 record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.0/2026-10-02/manifest.json) and [release notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.0/2026-10-02/release-notes.md)
- [React 10.5.2 record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.2/2026-10-02/manifest.json) and [release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.2/2026-10-02/release-notes.md)
- [Core 11.1.1 to 11.2.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.1.1--11.2.0/comparison.json) and [React 10.5.1 to 10.5.2 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.5.1--10.5.2/comparison.json)

- [September 23 snapshot, collected September 26](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/manifest.json)
- [September 23 Storybook supplement](../../../../raw/github/paypal/paypal-js/supplements/2026-09-26-dfd184b-9ec86477/manifest.json) and [work-item attachment](../../../../tracking/github/repos/paypal/paypal-js/evidence-attachments/github-16ddfb4cd25d5895e633/attachment.json)
- [Core 11.1.1 record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.1.1/2026-09-26/manifest.json) and [release notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.1.1/2026-09-26/release-notes.md)
- [React 10.5.1 record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.1/2026-09-26/manifest.json) and [release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.1/2026-09-26/release-notes.md)
- [Core 11.1.0 to 11.1.1 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.1.0--11.1.1/comparison.json) and [React 10.5.0 to 10.5.1 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.5.0--10.5.1/comparison.json)

- [September 15 shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/manifest.json)
- [Core 11.1.0 release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.1.0/2026-09-19/manifest.json) and [release notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.1.0/2026-09-19/release-notes.md)
- [React 10.5.0 release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.0/2026-09-19/manifest.json) and [release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.0/2026-09-19/release-notes.md)
- [Core 11.0.1 to 11.1.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.0.1--11.1.0/comparison.json) and [React 10.4.1 to 10.5.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.4.1--10.5.0/comparison.json)
- [React README](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/react-paypal-js/README.md), [client eligibility type](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/paypal-js/types/v6/components/find-eligible-methods.d.ts), and [client hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/react-paypal-js/src/v6/hooks/useEligibleMethods.ts)
- [Base approval data](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/paypal-js/types/v6/components/base-component.d.ts), [save-payment data](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/paypal-js/types/v6/components/paypal-payments.d.ts), [billing-agreement data](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/paypal-js/types/v6/components/paypal-legacy-billing-agreements.d.ts), and [subscription data](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/paypal-js/types/v6/components/paypal-subscriptions.d.ts)
- [Card name wrapper](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/react-paypal-js/src/v6/components/PayPalCardNameField.tsx), [one-time card hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/react-paypal-js/src/v6/hooks/usePayPalCardFieldsOneTimePaymentSession.ts), and [Venmo hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/files/packages/react-paypal-js/src/v6/hooks/useVenmoOneTimePaymentSession.ts)
- [Same-SHA Storybook supplement](../../../../raw/github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/manifest.json): all six retained files reviewed, including [iDEAL](../../../../raw/github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/files/packages/react-paypal-js-storybook/v6/src/stories/lpm/IdealOneTimePaymentButton.stories.tsx), [BLIK](../../../../raw/github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/files/packages/react-paypal-js-storybook/v6/src/stories/lpm/BlikOneTimePaymentButton.stories.tsx), [Card Fields](../../../../raw/github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/files/packages/react-paypal-js-storybook/v6/src/stories/card-fields/CardFieldsOneTimePayment.stories.tsx), [shared code](../../../../raw/github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/files/packages/react-paypal-js-storybook/v6/src/shared/code.ts), [shared helpers](../../../../raw/github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/files/packages/react-paypal-js-storybook/v6/src/shared/utils.ts), and [provider decorator](../../../../raw/github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/files/packages/react-paypal-js-storybook/v6/src/decorators/PayPalProviderDecorator.tsx)
- [September 10 shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/manifest.json)
- [Core 11.0.1 release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.1/2026-09-13/manifest.json)
- [Core 11.0.1 release notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.1/2026-09-13/release-notes.md)
- [Core 11.0.0 to 11.0.1 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.0.0--11.0.1/comparison.json)
- [React 10.4.1 release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.1/2026-09-13/manifest.json)
- [React 10.4.1 release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.1/2026-09-13/release-notes.md)
- [React 10.4.0 to 10.4.1 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.4.0--10.4.1/comparison.json)

- [Core 11.0.0 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/manifest.json) — exact-SHA source capsule shared with the later React release record
- [Core 11.0.0 release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.0/2026-08-30/manifest.json) — package-qualified core release identity
- [Core 11.0.0 release notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.0/2026-08-30/release-notes.md) — Apple Pay, Google Pay 3DS, and LPM contract changes
- [Core 10.1.0 to 11.0.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/10.1.0--11.0.0/comparison.json) — package-qualified major comparison
- [React 10.4.0 release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.0/2026-08-30/manifest.json) — package-qualified React release identity
- [React 10.4.0 release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.0/2026-08-30/release-notes.md) — Google Pay 3DS orchestration and Apple Pay migration
- [React 10.3.0 to 10.4.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.3.0--10.4.0/comparison.json) — package-qualified delta comparison
- [React 10.3.0 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-08-1ce6b30/manifest.json) — exact-SHA source capsule
- [React 10.3.0 release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.3.0/2026-08-08/manifest.json) — package-qualified release identity
- [React 10.3.0 release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.3.0/2026-08-08/release-notes.md) — merchant-origin eligibility notes
- `raw/github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/manifest.json` — exact-SHA source capsule for React `10.2.1`
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.2.1/2026-07-30/manifest.json` — package-qualified React `10.2.1` release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.2.1/2026-07-30/release-notes.md` — SSR eligibility hydration race patch notes
- `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/manifest.json` — shared exact-SHA source capsule for core `10.1.0` and React `10.2.0`
- `raw/github/paypal/paypal-js/releases/paypal-js/10.1.0/2026-07-30/manifest.json` — package-qualified core `10.1.0` release record
- `raw/github/paypal/paypal-js/releases/paypal-js/10.1.0/2026-07-30/release-notes.md` — loader and Messages patch notes
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.2.0/2026-07-30/manifest.json` — package-qualified React `10.2.0` release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.2.0/2026-07-30/release-notes.md` — Braintree Messages and eligibility patch notes
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-3caece5/manifest.json` — shared exact-SHA source capsule for core `10.0.3` and React `10.1.2`
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.3/2026-07-22/manifest.json` — package-qualified core `10.0.3` release record
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.3/2026-07-22/release-notes.md` — Venmo save-payment patch notes
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.2/2026-07-22/manifest.json` — package-qualified React `10.1.2` release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.2/2026-07-22/release-notes.md` — Apple Pay and Messages patch notes
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/manifest.json` — shared exact-SHA source capsule for core `10.0.2` and React `10.1.1`
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.2/2026-07-22/manifest.json` — package-qualified core `10.0.2` release record
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.2/2026-07-22/release-notes.md` — core package-resolution patch notes
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.1/2026-07-22/manifest.json` — package-qualified React `10.1.1` release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.1/2026-07-22/release-notes.md` — React Storybook-tooling patch notes
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/manifest.json` — shared exact-SHA source capsule for core `10.0.1` and React `10.1.0`
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.1/2026-07-22/manifest.json` — package-qualified core `10.0.1` release record
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.1/2026-07-22/release-notes.md` — core patch notes
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.0/2026-07-22/manifest.json` — package-qualified React `10.1.0` release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.0/2026-07-22/release-notes.md` — React minor-release notes
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/manifest.json` — shared exact-SHA source capsule for the coordinated `10.0.0` releases
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.0/2026-07-22/manifest.json` — package-qualified core v10 release record
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.0/2026-07-22/release-notes.md` — core v10 breaking-change notes
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.0.0/2026-07-22/manifest.json` — package-qualified React v10 release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.0.0/2026-07-22/release-notes.md` — React v10 breaking-change notes
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/manifest.json` — shared exact-SHA source capsule for the selected v9 releases
- `raw/github/paypal/paypal-js/releases/paypal-js/9.8.0/2026-07-22/manifest.json` — package-qualified core v9 release record
- `raw/github/paypal/paypal-js/releases/paypal-js/9.8.0/2026-07-22/release-notes.md` — core 9.8.0 release notes
- `raw/github/paypal/paypal-js/releases/react-paypal-js/9.3.0/2026-07-22/manifest.json` — package-qualified React v9 release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/9.3.0/2026-07-22/release-notes.md` — React 9.3.0 release notes
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/manifest.json` — exact-SHA source capsule for `@paypal/react-paypal-js@8.9.2`
- `raw/github/paypal/paypal-js/releases/react-paypal-js/8.9.2/2026-07-22/manifest.json` — package-qualified React release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/8.9.2/2026-07-22/release-notes.md` — React patch notes
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/manifest.json` — exact-SHA source capsule for `@paypal/paypal-js@8.4.2`
- `raw/github/paypal/paypal-js/releases/paypal-js/8.4.2/2026-07-22/manifest.json` — package-qualified release record
- `raw/github/paypal/paypal-js/releases/paypal-js/8.4.2/2026-07-22/release-notes.md` — upstream patch notes
- [[github-paypal-js]] — legacy repository snapshot retained for historical links
