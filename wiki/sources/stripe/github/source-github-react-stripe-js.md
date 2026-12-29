---
title: "GitHub: stripe/react-stripe-js"
type: source
date_ingested: 2026-05-08
date_updated: 2026-12-29
original_format: github-repo
raw_files:
  - "github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-27-fd7981c/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-27-1a31984/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-15-d270c7e/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-01-e814674/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/manifest.json"
  - "github-react-stripe-js.md"
tags: [stripe, react, stripe-js, elements, checkout, typescript, github-repository]
---

## Overview

`stripe/react-stripe-js` publishes `@stripe/react-stripe-js`, the official React component and hook layer for Stripe.js and Elements. This cumulative page preserves the legacy `6.3.0` manual capsule, the approved `6.8.0` baseline and deltas through `6.12.0`, and adds the full `@stripe/react-stripe-js@7.0.0` baseline at commit `3b42f3d838c5f2279e719a4faac93b617c7e83af`.

The `7.0.1` delta fixes Embedded Checkout wrapper attribution. The `7.1.0` full additive ingest records the Stripe.js 10.3.0 peer minimum, beta `/pricing` subpath, and beta Payment Element field event binding without replacing earlier knowledge.

The `8.0.0` full additive ingest records removal of the old Financial Accounts disclosure wrapper and migration to the existing `TreasuryDisclosure` export. All earlier history remains available below.

`8.0.1` corrects publishing instructions only. For Checkout Form options, check the installed Stripe.js version as well as the React wrapper. See [[source-github-react-stripe-js#Checkout Form compatibility in 8.0.1|the compatibility checks]].

Repository: <https://github.com/stripe/react-stripe-js>

## Evidence Boundary

- This repository owns React providers, hooks, component lifecycle, and TypeScript props. Runtime payment behavior is delegated to `@stripe/stripe-js` and the Stripe-hosted Stripe.js runtime.
- An exported component or declaration does not prove account eligibility, runtime rollout, payment-method availability, or recurring-payment support.
- The current immutable collector first retained `6.8.0`. The older `6.3.0` evidence is a legacy manual capsule, so this page preserves it as historical context without presenting an automated exact diff.
- Generated `dist/` targets are declared public package outputs but are not tracked in the upstream repository. The retained source capsule covers their source inputs rather than generated bundles.
- Tests were excluded by the approved capsule policy. Examples and the complete retained public source were included.
- The `6.8.1` public-source edits are formatting-only under the upgraded Prettier configuration. They do not establish a React API or runtime behavior change; the substantive integration change is in the README and demo organization.
- Version `6.8.2` changes only `README.md` and the package version. Removing the full Payment Intents sample from the README does not establish an API removal, deprecation, or hosted-runtime change.

> [!warning] Contradiction
> The 2025 summary in [[source-stripe-react-stripejs]] describes the entire `Elements.options` prop as immutable. The retained `6.8.0` implementation blocks updates only for `clientSecret` and `fonts`, then forwards other changed options through `elements.update()`. Treat the older statement as dated documentation context.

## Grounding Excerpts

> "React components for
> [Stripe.js and Elements](https://stripe.com/docs/stripe-js)."
>
> `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/README.md:1-4`

> "The minimum supported version of React is v16.8."
>
> `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/README.md:8-13`

> `"@stripe/stripe-js": ">=9.5.0 <10.0.0",`
>
> `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/package.json:134-137`

> "`useCheckout()` will keep working under both providers and returns the Elements-shaped result for backward compatibility."
>
> `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/checkout/components/CheckoutContext.tsx:161-171`

> "Requires beta access:
> Contact [Stripe support](https://support.stripe.com/) for more information."
>
> `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/checkout/index.ts:79-85`

## Package Status

| Package | Latest ingested release | Exact SHA | Evidence status |
| --- | --- | --- | --- |
| `@stripe/react-stripe-js` | `8.0.1` | `ab956d5fc5c12ede0e754120ac703b27727e8c35` | Delta with focused reading; 8.0.0 and earlier history retained |

This table reports wiki ingest progress, not the latest version published upstream.

**Unreleased:** [[source-github-react-stripe-js#Checkout Form demo at 9bc4341|The Checkout Form demo at 9bc4341]] changes how the example loads Stripe.js. The latest ingested package release remains `8.0.1`.

## Package Shape and Compatibility

Version `7.0.0` preserves the two explicit entrypoints established by the `6.8.0` baseline:

- `@stripe/react-stripe-js` for standard Elements, Embedded Checkout, disclosure components, hooks, and the root Element component set.
- `@stripe/react-stripe-js/checkout` for Checkout Elements and beta Checkout Form providers, hooks, and components.

Both entrypoints declare separate CommonJS, ES module, and TypeScript outputs under generated `dist/`. The package requires:

- `@stripe/stripe-js >=10.0.0 <11.0.0` in 7.0.0 (6.10.0 through 6.12.0 required `>=9.16.0 <10.0.0`; 6.9.0 required `>=9.10.0 <10.0.0`; 6.8.x required `>=9.5.0 <10.0.0`);
- React `>=16.8.0 <20.0.0`; and
- React DOM `>=16.8.0 <20.0.0`.

The README directs consumers to install both React Stripe.js and Stripe.js. Type declarations imported from `@stripe/stripe-js` are part of the public contract, so compatible versions must be resolved together.

From `7.1.0`, the new beta `/pricing` entrypoint is separate from the root and `/checkout` paths. The Stripe.js peer requirement becomes `>=10.3.0 <11.0.0`; the React and React DOM ranges above remain unchanged.

## Standard Elements Surface

`Elements` accepts a Stripe object, a promise resolving to one, or `null` for initial server rendering. It creates and publishes Stripe and Elements context once the Stripe object is available. Replacing a non-null `stripe` prop is unsupported.

The provider treats `clientSecret` and `fonts` as immutable. Other changed options are compared recursively and forwarded to `elements.update()`. The `useStripe()` and `useElements()` hooks expose the current context; `ElementsConsumer` provides the same values to class components.

The historical v6 root entrypoint exports the following set; 7.0.0 removes Payment Request Button only from this list:

- Card, split-card, IBAN, Payment, Address, Link Authentication, Express Checkout, Payment Request Button, Payment Method Messaging, Contact Details, Tax ID, and Currency Selector components;
- five Issuing components for card number, CVC, expiry, PIN, and copy-button rendering;
- beta-gated `TermsElement` and, from 6.10.0, `LinkSignupElement`;
- `EmbeddedCheckoutProvider` and `EmbeddedCheckout`; and
- Financial Account and Issuing disclosure components, plus `TreasuryDisclosure` from 6.12.0.

`createElementComponent()` owns the shared lifecycle. It creates the appropriate underlying Element, attaches only requested event callbacks, updates mutable options, mounts once, and destroys the Element during cleanup. On the server it renders only the wrapper element after validating provider context.

## Checkout Surfaces

### Checkout Elements

`CheckoutElementsProvider` calls `stripe.initCheckoutElementsSdk(options)`. After `loadActions()` succeeds, it combines the SDK methods, Checkout actions, and current session into the success value returned by `useCheckoutElements()`. Session changes update that value.

The provider can apply later `elementsOptions.appearance` and `elementsOptions.fonts` changes through the Checkout SDK. Its `clientSecret` remains part of the one-time initialization contract.

### Checkout Form

The beta label below reflects the earlier SDK documentation. For the distinction between the current example and compact layout access, see [[stripe-checkout#React Checkout Form demo at 9bc4341 (unreleased)|Checkout Form access]].

`CheckoutFormProvider` calls the beta `stripe.initCheckoutFormSdk(options)`. `useCheckoutForm()` returns the narrower Form action surface, reflecting fields and actions owned by the form UI. Appearance and fonts are top-level options for this provider.

`useCheckout()` is retained as an Elements-shaped backward-compatibility alias, deprecated since `6.3.0`. Its comment planned removal in v7, but the retained 7.0.0 implementation and `/checkout` export still exist. Provider-specific code should use `useCheckoutElements()` or `useCheckoutForm()`. The runtime rejects calling a provider-specific hook under the wrong provider.

> [!warning] Contradiction
> The 7.0.0 JSDoc says the alias will be removed in 7.0.0, while the same snapshot implements and exports it. The older planned-removal statement is not proof of removal. This resolution is also recorded in [[stripe-elements]] and [[stripe-checkout]]; prefer their provider-specific hook guidance.

An application cannot wrap the same consumer in both standard `Elements` and a Checkout provider.

### Checkout Components

The `/checkout` entrypoint maps:

- `PaymentElement` to `createPaymentElement()`;
- `CheckoutForm` to the Form SDK's `createForm()`;
- Express Checkout, Tax ID, Contact Details, billing address, and shipping address to their Checkout SDK factories;
- Currency Selector to the shared Checkout SDK; and
- beta `TermsElement` to `createTermsElement()`; and
- from 6.10.0, beta `LinkSignupElement` to `createLinkSignupElement(options)`, supported by Checkout Elements but not Checkout Form.

Billing and shipping wrappers inject their fixed address mode. Unsupported Element types inside a Checkout provider throw instead of silently falling back to standard Elements.

## Embedded Checkout and SSR

`EmbeddedCheckoutProvider` accepts `clientSecret` or `fetchClientSecret`, initializes `createEmbeddedCheckoutPage()` once, and destroys the instance when the provider unmounts. `EmbeddedCheckout` mounts and unmounts that instance in the browser; on the server it returns a context-validated wrapper `div`.

Standard and Checkout providers also allow a `null` Stripe value for server rendering. This is an initialization allowance, not permission to swap between populated Stripe instances later.

## Version History

### Checkout Form demo at 9bc4341

Unreleased commit dated 2026-12-22 UTC. Full additive ingest with focused reading on 2026-12-29, `@stripe/react-stripe-js@8.0.1` (`ab956d5fc5c12ede0e754120ac703b27727e8c35`) to `default-branch@9bc4341` (`9bc4341eff30239ad2161f3cf8e1f0d719b2f63d`) on `master`, item `github-0c59ef15267bbb35433b`.

Only `examples/hooks/13-Checkout-Form.tsx` changed upstream. The [released example](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/files/examples/hooks/13-Checkout-Form.tsx#L57) requested a beta at initialization. The [branch example](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/examples/hooks/13-Checkout-Form.tsx#L55) uses ordinary initialization and removes the [console log of the Stripe promise and Session client secret](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/files/examples/hooks/13-Checkout-Form.tsx#L75).

```diff
- loadStripe(pk, {betas: ['custom_checkout_habanero_1']})
+ loadStripe(pk)
```

The other 64 retained files match by hash. The [package version](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/package.json#L3) is still `8.0.1`. No export, peer dependency, component or confirmation API changed. No package migration is required.

- **Setup:** [CheckoutFormProvider](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/examples/hooks/13-Checkout-Form.tsx#L113) receives the Stripe promise, the Checkout Session client secret and appearance. It [initializes the Form SDK](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/src/checkout/components/CheckoutFormProvider.tsx#L83). The [form](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/examples/hooks/13-Checkout-Form.tsx#L32) passes `layout` through its own options to [createForm()](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/src/components/createElementComponent.tsx#L144). The demo [starts in expanded mode](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/examples/hooks/13-Checkout-Form.tsx#L51).
- **Confirmation:** [The handler](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/examples/hooks/13-Checkout-Form.tsx#L26) calls `checkoutState.checkout.confirm({formConfirmEvent: event})` only when the hook reports `success`. That means the [checkout actions loaded](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/src/checkout/components/CheckoutFormProvider.tsx#L87), not that payment succeeded. The demo does not await the call or catch confirmation exceptions.

> [!warning] Contradiction
> The unchanged [CheckoutFormProps comment](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/src/types/index.ts#L327) still says beta access is required. [Stripe's React quickstart](https://docs.stripe.com/checkout/form/quickstart) uses plain initialization for the embedded form. It describes `expanded` as single-step and `compact` as a multi-step private preview available by request. Omitting `layout` lets Stripe choose. Neither the [demo selector](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/examples/hooks/13-Checkout-Form.tsx#L36) nor TypeScript acceptance grants access. See the separate [[source-github-stripe-js#Checkout Form access at d733afe|Stripe.js evidence]] and [[stripe-checkout#React Checkout Form demo at 9bc4341 (unreleased)|integration guidance]].

### `@stripe/react-stripe-js@8.0.1` - Publishing instructions

Released 2026-12-15 UTC. Delta ingest with focused reading on 2026-12-29, `@stripe/react-stripe-js@8.0.0` (`47045c6cec0672cd00d5ab5b519657ccd6ed5453`) to `@stripe/react-stripe-js@8.0.1` (`ab956d5fc5c12ede0e754120ac703b27727e8c35`), item `github-0fa801af42d093ba5cac`.

The [release note](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/8.0.1/2026-12-29/release-notes.md#L4) identifies the registry login hints. The [patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/8.0.0--8.0.1/diff.patch#L22) adds `--registry $NPM_REGISTRY` to the npm and Yarn instructions shown to maintainers after a failed login check. The checks already targeted that registry. This changes neither merchant authentication nor the checkout flow. No application migration from `8.0.0` is needed.

The only difference between the [old](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/files/package.json#L3) and [new package manifests](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/files/package.json#L3) is the version. The other 64 retained files match by hash, including the checkout demos and the wrapper source. The publishing script is available as a diff, not as a standalone retained file.

#### Checkout Form compatibility in 8.0.1

The [peer ranges](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/files/package.json#L151) remain `@stripe/stripe-js >=10.3.0 <11.0.0` and React and React DOM `>=16.8.0 <20.0.0`. [CheckoutFormProps](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/files/src/types/index.ts#L334) uses `StripeCheckoutFormOptions` from Stripe.js. The [React factory](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/files/src/components/createElementComponent.tsx#L144) forwards these options to `createForm()`. The amount summary option therefore depends on the installed Stripe.js types, not a new React export.

With React Stripe.js `8.0.1` and strict TypeScript 5.9.3, both `layout` values and `confirm({formConfirmEvent: event})` compiled against Stripe.js `10.3.0`, `10.4.0`, `10.5.0` and `10.5.1`. Adding `features.amountSummary.expanded: 'always'` failed with TS2353 on the first two and passed on the last two. These are type checks, not hosted checkout or account-access tests. See [[source-github-stripe-js]] and [[stripe-checkout#Stripe.js 10.5.0 Checkout Form Amount Summary|the amount summary setting]].

### `@stripe/react-stripe-js@8.0.0` - TreasuryDisclosure Migration

Released 2026-12-03 UTC. Full additive ingest with focused reading on 2026-12-13, from `7.1.0` (`d6670a276b1271b934b3fd58359ec554a6fe30ec`) to `8.0.0` (`47045c6cec0672cd00d5ab5b519657ccd6ed5453`), item `github-59106c85cb5563387aac`.

**Breaking root export removal:** v8 deletes `FinancialAccountDisclosure.tsx` and its root export. Replace the import and JSX component with `TreasuryDisclosure` from `@stripe/react-stripe-js`, not the `/checkout` subpath. The replacement is byte-identical to v7.1.0 and already shipped alongside the old wrapper. Both accept a Stripe object/promise (or null for initial rendering), optional `options.businessName` and `options.learnMoreLink`, and `onLoad`/`onError`. The wrapper is standalone; its implementation does not consume Elements provider context.

```tsx
import {TreasuryDisclosure} from '@stripe/react-stripe-js';

<TreasuryDisclosure
  stripe={stripePromise}
  options={{businessName, learnMoreLink}}
  onLoad={handleLoad}
  onError={handleError}
/>;
```

**What to verify:** The React wrapper calls the hosted `createTreasuryDisclosure` factory, not `createFinancialAccountDisclosure`. Update mocks accordingly and check rendering and callbacks with the target Stripe instance. The unchanged wrapper calls `onError` for a returned error object; it does not catch rejected calls or add a post-await unmount or stale-response guard. Source inspection does not verify hosted factory availability, disclosure wording, or account eligibility. See [[stripe-financial-account-disclosures]].

**Checkout and tooling:** The root, `/checkout` and beta `/pricing` export maps and all peer ranges are unchanged: Stripe.js `>=10.3.0 <11.0.0`, React and React DOM `>=16.8.0 <20.0.0`. `CheckoutForm.options` still uses the installed Stripe.js `StripeCheckoutFormOptions` and forwards it to `createForm()`. Thus React v7.1.0 and v8.0.0 both expose `options.features.amountSummary.expanded` with Stripe.js `10.5.0`; React v8 is not required for it. The other manifest change pins the Storybook `open` resolution; the comparison shows separate lockfile updates, not checkout changes.

**Grounding:** [Root export](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/files/src/index.ts#L35): `export {TreasuryDisclosure} from './components/TreasuryDisclosure';`. [Replacement factory](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/files/src/components/TreasuryDisclosure.tsx#L99): `).createTreasuryDisclosure({`. The [prior wrapper](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/components/FinancialAccountDisclosure.tsx#L96) used `).createFinancialAccountDisclosure({`. The [Checkout Form props](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/files/src/types/index.ts#L334) declare `options?: stripeJs.StripeCheckoutFormOptions;`.

**Evidence scope:** 65 current retained files, two modified, one prior retained file deleted, and 63 unchanged. Both inventories were verified mechanically. The old component test and lockfile are outside the capsule but visible in the comparison. No package build, browser, hosted disclosure or payment test was run.

### `@stripe/react-stripe-js@7.1.0` - Pricing subpath, field events and Stripe.js peer migration

Full additive ingest on 2026-11-29 from `@stripe/react-stripe-js@7.0.1` (`ee4edbcd46348fd5ac8818de5267369f2a6265b3`) to `@stripe/react-stripe-js@7.1.0` (`d6670a276b1271b934b3fd58359ec554a6fe30ec`).

**Compatibility migration:** Stripe.js peers narrow to `>=10.3.0 <11.0.0`, from `>=10.0.0 <11.0.0` in 7.0.1. Update any Stripe.js `10.0.x` through `10.2.x` pin before upgrading the React wrapper; retained Stripe.js `10.4.0` satisfies the range. React and React DOM continue to declare `>=16.8.0 <20.0.0`. Existing root and `/checkout` exports remain. `/pricing` adds declared CommonJS, ESM and TypeScript targets and a TypeScript subpath mapping. The comparison shows build and entrypoint stubs, not independently verified published bundles.

**Beta Pricing wrapper:** `PricingProvider` accepts a Stripe instance, promise or null and calls `initializePricing(options)` when a usable instance becomes available. A pricing policy string is required and a detected-currency override is optional. It locks options once initialization starts, exposes loading/success/error through context, subscribes to `change` with cleanup, and rejects pending readiness on actual unmount. Initial null is SSR-compatible but does not initialize pricing. Replacing initialized options or an established Stripe prop is unsupported; no automatic pricing initialization retry is established.

- `useResolvedPrice(priceId)` resolves one price; `useCurrencySelection()` reads available and selected currencies and provides `setSelectedCurrency()`. Both read hooks refetch on pricing change, report loading or normalized errors, and may retain prior data while refreshing. Check `loading` before treating it as current. Results from superseded effects are ignored, not canceled at the SDK level.
- `usePricingToken().createPricingToken()` and the currency setter await provider readiness. Token creation is a client contract, not proof of token redemption, server-side pricing, or compatibility with any particular Checkout or payment flow. See [[stripe-pricing-sdk]] and [[source-github-stripe-js]].

**React field state:** Both root and `/checkout` `PaymentElement` props expose beta `onFieldChange`. The shared wrapper attaches the callback to Stripe.js `fieldchange` and removes it on cleanup. The callback uses `StripePaymentElementFieldChangeEvent`; inspect nested `state.error` for validation, not raw buyer field data or payment success. This does not add the prop to `CheckoutForm` or establish hosted beta eligibility. See [[stripe-elements]] and [[stripe-checkout]].

**Additive baseline review:** 66 retained files: nine added, three modified, 54 unchanged. Focused reading covered changed authored source, affected prior code and exact comparisons; unchanged retained files and generated inventories were verified mechanically. The Embedded Checkout registration correction from 7.0.1 remains. Tooling and development dependency changes are not evidence of a merchant security or runtime fix. No package build, browser test, or payment execution was run.

**Grounding:**

> `"@stripe/stripe-js": ">=10.3.0 <11.0.0",` - [`package.json:151`](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/package.json#L151).

> `.initializePricing(options)` - [`src/pricing/PricingProvider.tsx:111`](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/pricing/PricingProvider.tsx#L111).

> `{loading: true, data: state.result.data};` - [`src/pricing/useRequestOnChange.tsx:88`](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/pricing/useRequestOnChange.tsx#L88).

> `useAttachEvent(element, 'fieldchange', onFieldChange);` - [`src/components/createElementComponent.tsx:114`](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/components/createElementComponent.tsx#L114).

### `@stripe/react-stripe-js@7.0.1` - Embedded Checkout wrapper registration

Delta ingest on 2026-11-29 from `@stripe/react-stripe-js@7.0.0` (`3b42f3d838c5f2279e719a4faac93b617c7e83af`) to `@stripe/react-stripe-js@7.0.1` (`ee4edbcd46348fd5ac8818de5267369f2a6265b3`).

**Wrapper attribution:** `EmbeddedCheckoutProvider` registers `loadedStripe.current` rather than the React ref object, and runs the effect when `ctx.embeddedCheckout` changes. The previous call passed the ref to a helper looking for methods on the Stripe object, so registration returned without attaching metadata. The internal helper now accepts `Stripe | null` and checks that both `_registerWrapper` and `registerAppInfo` are functions before calling either. This is wrapper identification, not proof of a payment-flow or Session change. No merchant integration migration is identified for this patch. See [[stripe-checkout]].

**Compatibility and evidence:** The root and `/checkout` exports and peer ranges remain unchanged: Stripe.js `>=10.0.0 <11.0.0` and React/React DOM `>=16.8.0 <20.0.0`. Three retained files changed and 54 were unchanged. Upstream test and development lockfile changes are comparison-only. Focused reading covered the changed implementations and affected prior code; generated inventories and unchanged files were verified mechanically. No package build, browser test, or payment execution was run.

**Grounding:**

> `registerWithStripeJs(loadedStripe.current);` - [`src/components/EmbeddedCheckoutProvider.tsx:152`](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/files/src/components/EmbeddedCheckoutProvider.tsx#L152).

> `}, [ctx.embeddedCheckout]);` - [`src/components/EmbeddedCheckoutProvider.tsx:153`](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/files/src/components/EmbeddedCheckoutProvider.tsx#L153).

> `typeof stripe._registerWrapper !== 'function' ||` - [`src/utils/registerWithStripeJs.ts:7`](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/files/src/utils/registerWithStripeJs.ts#L7).

### `@stripe/react-stripe-js@7.0.0` - full additive baseline

Released 2026-10-01; full-ingested 2026-10-16 from `@stripe/react-stripe-js@6.12.0` (`fd7981cbe61020b3cebd29157d098950e4e7cfdf`) to `@stripe/react-stripe-js@7.0.0` (`3b42f3d838c5f2279e719a4faac93b617c7e83af`). All 57 retained current files, four assigned deleted prior demo/story files and cumulative wiki context were read fully. Generated inventories and the duplicated comparison diff were mechanically verified under explicit approval. The retained comparison has 18 modified, four removed and 39 unchanged files, with all 35 upstream paths classified (22 retained, 13 policy exclusions). No evidence gaps or unclassified paths. Older version sections remain intact.

**Compatibility:** Stripe JS peers move from `>=9.16.0 <10.0.0` to `>=10.0.0 <11.0.0`. React and React DOM peers remain `>=16.8.0 <20.0.0`; the React 19 release note is not a React-19-only consumer requirement. Development dependencies move to React/React DOM 19.1.0, React 19 types, TypeScript 5.6.3 and Jest 29.7.0. Root and `/checkout` entrypoints and generated output targets remain; `prop-types` stays the runtime dependency. Declared compatibility is not a locally executed compatibility matrix.

**Breaking removal:** `src/index.ts` no longer exports `PaymentRequestButtonElement`; `src/types/index.ts` removes its props, component type and React-specific `StripeElements.getElement` overload. Both class/hooks Payment Request Button examples and stories are deleted upstream. The shared factory no longer treats `paymentRequest` as an immutable option key. This is a React public-surface removal even though the packet's `public_api_changes` array is empty. It does not establish removal of every lower-level `stripe.paymentRequest` API or browser wallet capability. The historical v6 examples remain queryable in their immutable snapshot.

**Migration:** remove the deleted React imports/types before upgrading, resolve Stripe JS v10 alongside the wrapper, and adapt the wallet flow rather than renaming the component. `ExpressCheckoutElement` remains on both entrypoints, but its matching provider, availability events and confirmation contract must be respected. See [[stripe-express-checkout-element]]. This ingest does not independently collect Stripe JS v10 internals or verify wallet rollout.

**React lifecycle:** standard `Elements` adds `elementsInitializedRef` to guard context-population initialization; it checks existing context first, sets the ref before calling `stripe.elements(options)` and resets it in effect cleanup. The synchronous `useState` initializer still creates Elements directly. Therefore this is a scoped React 19 StrictMode guard, not an across-all-renders exactly-once guarantee or permission to replace a populated Stripe prop. `clientSecret`/`fonts` remain immutable; other changed provider options are forwarded as before. No general Stripe-promise rejection handling is added to standard `Elements`.

**Checkout hooks:** `useCheckoutElements()` and `useCheckoutForm()` now invoke their memoization before the successful-state provider-kind guard, keeping that hook in the call order before a possible wrong-provider throw. The guard remains. Deprecated `useCheckout()` still maps to the Elements-shaped result and is re-exported, contradicting its unchanged planned-v7-removal JSDoc. Use matching provider-specific hooks rather than assuming the alias disappeared or provides Form-specific typing.

**Retained architecture:** the full baseline still separates SDK-only context from Checkout session state; providers initialize `initCheckoutElementsSdk` or beta `initCheckoutFormSdk`, load actions, expose loading/error/success and apply appearance/font updates. Standard Elements and Checkout providers cannot wrap the same consumer. Shared Element wrappers mount, attach/detach requested callbacks and destroy on cleanup, with SSR returning a context-validated wrapper. Embedded Checkout still owns a separate `createEmbeddedCheckoutPage` path. Financial Account, Issuing and Treasury disclosures remain standalone wrappers; the previously recorded disclosure rejection/post-await race limits are not fixed by this release.

**Integration evidence:** the unchanged README retains server-created Checkout Sessions using trusted pricing, client-secret/HTTP checks, `canConfirm`, duplicate-submission disabling and returned/thrown error handling. Changed demo handlers use `SubmitEventHandler`. Demos are not production payment proof: the detailed Card demos create a PaymentMethod and explicitly say no money was charged; the removed Payment Request demos call `event.complete('success')` without confirming/capturing payment. The custom Checkout demo still does not reset loading in a `finally` block or inspect returned confirmation errors, so prefer the stronger README error pattern. No upstream tests/build, browser checkout, hosted runtime, merchant/beta eligibility or payment execution was performed.

#### 7.0.0 grounding

> `"@stripe/stripe-js": ">=10.0.0 <11.0.0",`
>
> [Package peer contract](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/files/package.json), line 140.

> `"react": ">=16.8.0 <20.0.0",`
>
> [Package peer contract](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/files/package.json), line 141.

> `if (elementsInitializedRef.current) return ctx;`
>
> [Standard Elements provider](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/files/src/components/Elements.tsx), line 105.

> `export const useCheckout = (): StripeUseCheckoutResult => {`
>
> [Checkout hook implementation](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/files/src/checkout/components/CheckoutContext.tsx), line 183; [retained public export](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/files/src/checkout/index.ts), line 3.

> `* @deprecated Since v6.3.0. Will be removed in v7.0.0. Prefer the`
>
> [Contradictory JSDoc](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/files/src/checkout/components/CheckoutContext.tsx), line 172.

- [7.0.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.0/2026-10-16/manifest.json) and [notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.0/2026-10-16/release-notes.md)
- [6.12.0 to 7.0.0 comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.12.0--7.0.0/comparison.json)
- [Root exports](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/files/src/index.ts) and [React props/lookup types](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/files/src/types/index.ts)
- [Current custom Checkout demo](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/files/examples/hooks/11-Custom-Checkout.tsx) and [historical Payment Request demo](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-fd7981c/files/examples/hooks/3-Payment-Request-Button.tsx)

### `@stripe/react-stripe-js@6.12.0`

Released 2026-09-23; delta-ingested 2026-09-29 against 6.11.0. Adds `TreasuryDisclosure.tsx` and its root export; package.json changes only the version. One retained file added, two modified and 58 unchanged. All four upstream paths are classified; the added test is comparison-only evidence. Peer ranges remain Stripe JS `>=9.16.0 <10.0.0` and React/React DOM `>=16.8.0 <20.0.0`.

**Contract:** this standalone wrapper receives its own `stripe` object/promise or null, optional `options.businessName` and `options.learnMoreLink`, and `onLoad`/`onError`. Comments describe account-derived business-name fallback. It does not consume an Elements provider. The effect calls `(stripeState as any).createTreasuryDisclosure(...)`, clears the container, appends the returned HTML element and calls `onLoad`. This is a Financial Accounts disclosure surface, not a checkout integration or replacement of the existing FinancialAccountDisclosure. See [[stripe-financial-account-disclosures]].

**Error and lifecycle boundaries:** `onError` handles a returned error object only. Neither the async Stripe resolution nor disclosure creation catches rejections; synchronous creation throws also become unhandled async failures. The disclosure effect checks the container before awaiting but not afterward and has no cleanup/cancellation or request-generation guard. Completion after unmount can dereference null; overlapping requests can display stale content. Changed callback identities also rerun creation. These are static findings, not reproduced live failures. Invalid synchronous Stripe props throw during parsing; changing an established Stripe prop is documented as unsupported and warns, rather than being a hard rejection.

**Evidence limits:** the added mock tests cover basic rendering, options and returned-error/success callbacks, not rejection, unmount or racing-request behavior. They were read but not executed. The `any` call does not establish public Stripe.js typing, runtime availability, account eligibility, legal wording or compliance. Existing checkout implementations are unchanged. The packet's empty public-API-change array does not negate the new root export found by source review.

#### 6.12.0 grounding

> `export {TreasuryDisclosure} from './components/TreasuryDisclosure';`
>
> [Root exports](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-fd7981c/files/src/index.ts).

> `onError?: (error: StripeError) => void;`
>
> [Component props](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-fd7981c/files/src/components/TreasuryDisclosure.tsx).

> `if (error && onError) {`
>
> [Returned-error branch](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-fd7981c/files/src/components/TreasuryDisclosure.tsx).

> `container.appendChild(disclosureContent);`
>
> [DOM insertion after await](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-fd7981c/files/src/components/TreasuryDisclosure.tsx).

### `@stripe/react-stripe-js@6.11.0`

Released 2026-09-21; delta-ingested 2026-09-27 against 6.10.0. Six retained files changed, 54 unchanged. All 13 upstream paths have dispositions; tests and CI remain comparison-only policy exclusions. Public entrypoints and dependency ranges are unchanged, including Stripe JS `>=9.16.0 <10.0.0`.

**Initialization:** both Checkout providers catch rejected Stripe promises (including validation failures from asynchronously resolved objects), synchronous SDK initialization and `loadActions()` throws, and rejected action loading. Hook consumers receive error state. A no-op rejection observer covers derived promises discarded by StrictMode, while the retained effect still reports errors. Invalid synchronous Stripe props are validated during render and still throw; this is not universal error capture. The initialization guard is not reset, so no automatic retry is introduced.

**Context and identity:** `CheckoutSdkContext` holds Stripe/SDK references separately from session state. Element wrappers and `useStripe()` consume SDK context; session-only changes no longer propagate through that context. Checkout hooks memoize results by state identity and refresh on SDK session events, including reused session objects because the provider creates a new state object. Parent-driven renders remain possible. Elements can still mount before action loading completes; after initialization failure the SDK context becomes null while Stripe remains available. This does not imply existing Elements are automatically destroyed on failure.

**Options:** `isEqual()` returns immediately for identical references, including shared subtrees. Use immutable option updates; this does not add in-place mutation detection. Existing component option/callback updates and provider restrictions remain intact.

**Evidence boundary:** added test patches cover StrictMode, failure paths, hook identity, session updates, early mounting, SSR and mixed providers. They were read, not executed. CI actions are pinned to commit SHAs. No hosted checkout or payment behavior was tested. No new concept, cross-company comparison or contradiction is needed; older history is preserved.

#### 6.11.0 grounding

> `result.stripePromise.catch(() => {});`
>
> [Checkout Elements provider](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-1a31984/files/src/checkout/components/CheckoutElementsProvider.tsx) - StrictMode rejection observation.

> `setState({type: 'error', error});`
>
> [Checkout Form provider](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-1a31984/files/src/checkout/components/CheckoutFormProvider.tsx) - initialization error handler.

> `// Element wrappers and useStripe need SDK references, not session updates.`
>
> [Checkout context](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-1a31984/files/src/checkout/components/CheckoutContext.tsx).

> `if (left === right) {`
>
> [Option comparison](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-1a31984/files/src/utils/isEqual.ts) - immediate equality return.

### `@stripe/react-stripe-js@6.10.0`

Released 2026-09-10; delta-ingested on 2026-09-15 against 6.9.0. The release adds beta Link Signup React wrappers and raises both the development Stripe JS range to `^9.16.0` and the peer minimum to `>=9.16.0 <10.0.0`. React and React DOM ranges remain unchanged. Six retained files change (package manifest and five source files); 54 remain unchanged, including README, providers and examples/stories.

**Creation and provider contract:** both root and `/checkout` export `LinkSignupElement`. Standard Elements delegates to `elements.create('linkSignup', options)`. The Checkout branch checks whether `createLinkSignupElement` exists on the SDK, calls it with initial options when present, and otherwise throws the explicit CheckoutElementsProvider/CheckoutFormProvider error. This is a capability check, not a direct provider-name check. The `/checkout` documentation explicitly excludes Checkout Form. Both exports require beta access.

**Typed React surface:** root options are `StripeLinkSignupElementOptions`; Checkout substitutes `StripeCheckoutLinkSignupElementOptions` while inheriting the other root props. Callbacks include `onReady` with the underlying Element, inherited focus/blur events, no-argument `onEscape`, and `onLoadError`/`onLoaderStart` with the `linkSignup` discriminator. There is no public typed `onChange` prop. The standard `StripeElements.getElement(LinkSignupElement)` overload returns `StripeLinkSignupElement | null`; the wrapper keeps its `__elementType` marker for native lookup. Do not treat Link Signup as a renamed Link Authentication component or transfer its email-change semantics.

**Lifecycle limit:** the existing shared factory mounts once and forwards changed options only if the underlying Element has an `update` member. A changed options prop does not recreate the instance. The added mock test exercises the no-update case, but the guard itself predates this release. Do not assume reactive default-value updates or infer hosted behavior from mocks.

**Comparison-only evidence:** added/changed tests cover initial options, callback forwarding, instance lookup, no-update handling, provider rejection and type expectations excluding `onChange`/entered `value`. Test mocks gain the Link Signup factories and component-marker lookup; the lockfile resolves Stripe JS 9.16.0. These files remain policy exclusions represented by the exact patch, not complete standalone test/lockfile snapshots. No tests, build, browser flow, beta access or payment runtime was executed or verified.

**Migration:** resolve Stripe JS 9.16.0 or later within v9, choose the matching entrypoint and provider, verify beta access separately, and rerun application type/build checks. The separately ingested [[source-github-stripe-js]] owns underlying declaration evidence; this release supplies the React bindings, not enrollment, consent or payment behavior. Prior release history remains intact. No new contradiction or cross-company comparison was needed.

#### 6.10.0 grounding

> `"@stripe/stripe-js": ">=9.16.0 <10.0.0",`
>
> [Package manifest, line 139](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/files/package.json#L139)

> "Requires beta access and must be used inside `CheckoutElementsProvider`."
>
> [Checkout export, line 57](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/files/src/checkout/index.ts#L57)

> "It is not supported inside `CheckoutFormProvider`."
>
> [Checkout export, line 58](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/files/src/checkout/index.ts#L58)

> `onReady?: (element: stripeJs.StripeLinkSignupElement) => any;`
>
> [Root props, line 265](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/files/src/types/index.ts#L265)

### `@stripe/react-stripe-js@6.9.0`

Released 2026-09-03; delta-ingested on 2026-09-15 against 6.8.2. The Stripe JS peer minimum rises from 9.5.0 to 9.10.0, retaining the upper bound below 10. React and React DOM ranges stay unchanged. The development Stripe JS range was already `^9.10.0`; that is not a new development dependency bump in this release.

Only `package.json` changes in the 60-file retained capsule; 59 files remain unchanged. No component, provider, hook, public export or README behavior changes. Link Signup is not introduced in this release.

The exact comparison also records CI and lockfile changes outside the standalone capsule. CI limits token permissions to `contents: read` and adds a minimum-peer job that extracts the declared Stripe JS floor, installs that exact version, typechecks and builds using Node 24. This records the intended compatibility check, not proof that it passed. The lockfile raises `fast-uri` 3.1.5 to 3.1.7 and consolidates Browserslist resolutions at 4.28.8 with associated browser-data updates. These are tooling evidence, not a demonstrated merchant runtime feature or vulnerability fix.

**Migration:** check the resolved Stripe JS version, update installations below 9.10.0, and rerun application type/build checks. The independently ingested Stripe JS 9.16.0 falls within this peer range; that compatibility statement is not runtime or beta-eligibility verification. Earlier 6.8.x requirements remain preserved above and in the changelog. No new contradiction or cross-company comparison was warranted.

#### 6.9.0 grounding

> `"version": "6.9.0",`
>
> [Package manifest, line 3](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d270c7e/files/package.json#L3)

> `"@stripe/stripe-js": ">=9.10.0 <10.0.0",`
>
> [Package manifest, line 139](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d270c7e/files/package.json#L139)

> `"react": ">=16.8.0 <20.0.0",`
>
> [Package manifest, line 140](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d270c7e/files/package.json#L140)

No upstream test suite, build, browser or payment runtime was executed. Workflow/lockfile findings are grounded in the retained comparison, not complete standalone workflow/lockfile snapshots.

### `@stripe/react-stripe-js@6.8.2`

This patch strengthens the Checkout Sessions README guidance introduced in `6.8.1`. It recommends creating the Session from trusted product and pricing data and explicitly failing when Stripe does not return `session.client_secret`.

The client example now treats `useCheckoutElements()` as a stateful result. It renders loading and initialization failures, checks `checkout.canConfirm`, prevents duplicate submission, clears prior errors, handles both returned confirmation errors and thrown exceptions, and renders Session line items and the total before presenting `PaymentElement`. Session creation is represented as a promise supplied through `options.clientSecret`, while Appearance configuration is nested under `elementsOptions`.

> "Create a Checkout Session on your server using trusted product and pricing data, then return its client secret:"
>
> `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/files/README.md:46-47`

> "if (result.type !== 'success' || !result.checkout.canConfirm)"
>
> `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/files/README.md:91-96`

> "<button type=\"submit\" disabled={!checkout.canConfirm || isSubmitting}>"
>
> `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/files/README.md:138-143`

Only `README.md` and the package version changed from `6.8.1`. The README no longer includes the complete direct Payment Intents sample, but it still identifies Payment Intents as the fine-grained-control path. No retained runtime source, public export, dependency, or peer range changed.

### `@stripe/react-stripe-js@6.8.1`

This patch changes the recommended starting point for a new custom payment form. The README now leads with Checkout Sessions using `ui_mode: 'elements'`, a server-created Checkout Session client secret, `CheckoutElementsProvider`, `useCheckoutElements()`, and `checkout.confirm({returnUrl})`. It retains a lower-level Payment Intents example for existing integrations or merchants that need finer control and accept the additional implementation and maintenance work.

The repository demos were converted from JavaScript to typed TSX and exposed as Storybook stories across card, split-card, Payment Request Button, IBAN, custom Checkout, Embedded Checkout, Checkout Form, Payment Element, and Issuing scenarios. Storybook moved to v10, the development workflow moved to Node 24, and development dependencies including PostCSS, `fast-uri`, and Prettier were updated.

No public export, peer-dependency range, or merchant runtime contract changed in the retained diff. The apparent edits across public source files are formatting-only; do not interpret them as new API behavior.

### `@stripe/react-stripe-js@6.8.0`

The exact release note is limited to adding Terms Element. The retained full baseline also establishes the current package shape, compatibility window, provider-specific Checkout hooks, Checkout Form surface, Issuing components, SSR behavior, and component lifecycle. Those broader findings describe the complete `6.8.0` capsule and must not be attributed solely to the patch note.

Both root and `/checkout` Terms components carry explicit beta-access notices. Merchants must verify access separately.

### Legacy `@stripe/react-stripe-js@6.3.0`

The prior manual capsule established the standard `Elements`, `useStripe()`, `useElements()`, and `ElementsConsumer` path; Checkout Elements through `CheckoutElementsProvider` and `useCheckoutElements()`; Embedded Checkout; the shared Element factory; and Payment Element examples.

The `6.8.0` baseline preserves these responsibilities while adding later public surfaces. Because the old capsule predates the immutable collector and no automated `6.3.0--6.8.0` comparison exists, this page does not claim an exhaustive transition.

## Integration Guidance

- Call `loadStripe()` outside React render so the Stripe object is not recreated.
- Disable submission until the required Stripe, Elements, or Checkout state is ready.
- For Payment Element flows, call `elements.submit()` before server-side Intent creation when using the deferred client-secret pattern, then confirm with the same Elements instance.
- Use provider-specific Checkout hooks; do not start new code on deprecated `useCheckout()`.
- Treat Stripe objects and initialization secrets as immutable provider inputs. Remount a new provider for a genuinely new instance.
- Re-run TypeScript checks whenever either React Stripe.js or `@stripe/stripe-js` changes because the React package imports its runtime-facing types from Stripe.js.
- Verify beta access and runtime feature availability independently of the React export surface.
- For a new custom checkout page, prefer the documented Checkout Sessions plus Checkout Elements path unless the integration specifically needs direct Payment Intents control. Existing Payment Intents integrations remain supported by the retained examples.
- In Checkout Elements UI, gate confirmation on `checkout.canConfirm`, represent loading and initialization failures explicitly, disable the submit button while confirming, and handle both returned and thrown confirmation errors.
- Create Checkout Sessions from server-trusted product and pricing data, verify that `session.client_secret` exists, and check the HTTP response before passing the secret promise to the provider.

## Related

- Company: [[stripe]]
- Concepts: [[stripe-elements]], [[stripe-checkout]], [[stripe-express-checkout-element]], [[stripe-address-element]], [[stripe-link]], [[stripe-pricing-sdk]]
- Runtime and declaration dependency: [[source-github-stripe-js]]
- Documentation reference: [[source-stripe-react-stripejs]]
- History: [[changelog-github-react-stripe-js]]

## Raw Sources

- Unreleased `default-branch@9bc4341`: [8.0.1 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/manifest.json), [9bc4341 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/manifest.json), [comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/default-branch/ab956d5--9bc4341/comparison.json), [summary](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/default-branch/ab956d5--9bc4341/comparison.md) and [exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/default-branch/ab956d5--9bc4341/diff.patch).

- [8.0.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/manifest.json), [8.0.1 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/manifest.json), [release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/8.0.1/2026-12-29/manifest.json), [release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/8.0.1/2026-12-29/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/8.0.0--8.0.1/comparison.json), [summary](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/8.0.0--8.0.1/comparison.md) and [exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/8.0.0--8.0.1/diff.patch).

- [8.0.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/manifest.json), [release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/8.0.0/2026-12-13/manifest.json), [release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/8.0.0/2026-12-13/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.1.0--8.0.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.1.0--8.0.0/diff.patch).

- [7.1.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.1.0/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.1.0/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.0.1--7.1.0/comparison.json) and [exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.0.1--7.1.0/diff.patch)
- [Package manifest](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/package.json), [Pricing provider](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/pricing/PricingProvider.tsx), [Pricing hooks](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/pricing/index.ts), [Hook refresh logic](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/pricing/useRequestOnChange.tsx), [Element event binding](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/components/createElementComponent.tsx), [React props](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/types/index.ts)
- [7.0.1 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.1/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.1/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.0.0--7.0.1/comparison.json) and [exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.0.0--7.0.1/diff.patch)
- [Provider](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/files/src/components/EmbeddedCheckoutProvider.tsx), [Registration helper](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/files/src/utils/registerWithStripeJs.ts), [Package manifest](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/files/package.json)
- [7.0.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/manifest.json)
- [7.0.0 release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.0/2026-10-16/manifest.json)
- [7.0.0 release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.0/2026-10-16/release-notes.md)
- [6.12.0 to 7.0.0 comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.12.0--7.0.0/comparison.json)
- [6.12.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-fd7981c/manifest.json)
- [6.12.0 release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.12.0/2026-09-27/manifest.json)
- [6.12.0 release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.12.0/2026-09-27/release-notes.md)
- [6.11.0 to 6.12.0 comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.11.0--6.12.0/comparison.json)
- [6.12.0 exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.11.0--6.12.0/diff.patch)

- [6.11.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-1a31984/manifest.json)
- [6.11.0 release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.11.0/2026-09-27/manifest.json)
- [6.11.0 release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.11.0/2026-09-27/release-notes.md)
- [6.10.0 to 6.11.0 comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.10.0--6.11.0/comparison.json)
- [6.11.0 exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.10.0--6.11.0/diff.patch)
- [6.11.0 component factory](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-1a31984/files/src/components/createElementComponent.tsx)

- [6.10.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/manifest.json)
- [6.10.0 release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.10.0/2026-09-15/manifest.json)
- [6.10.0 release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.10.0/2026-09-15/release-notes.md)
- [6.9.0 to 6.10.0 comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.9.0--6.10.0/comparison.json)
- [6.10.0 exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.9.0--6.10.0/diff.patch)
- [6.10.0 root exports](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/files/src/index.ts)
- [6.10.0 Checkout props](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/files/src/checkout/types/index.ts)
- [6.10.0 shared factory](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/files/src/components/createElementComponent.tsx)

- [6.9.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d270c7e/manifest.json)
- [6.9.0 release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.9.0/2026-09-15/manifest.json)
- [6.9.0 release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.9.0/2026-09-15/release-notes.md)
- [6.8.2 to 6.9.0 comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.2--6.9.0/comparison.json)
- [Exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.2--6.9.0/diff.patch)

- `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/manifest.json` — exact-SHA `6.8.2` source capsule
- `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.2/2026-09-01/manifest.json` — package-qualified `6.8.2` release record
- `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.2/2026-09-01/release-notes.md` — exact upstream `6.8.2` release note
- `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.1--6.8.2/comparison.json` — machine-readable `6.8.2` change inventory
- `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.1--6.8.2/comparison.md` — human-readable `6.8.2` change inventory
- `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.1--6.8.2/diff.patch` — exact `6.8.1--6.8.2` patch
- `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/files/README.md` — strengthened Checkout Sessions implementation guidance
- `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/files/package.json` — `6.8.2` identity with unchanged package contract
- `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-e814674/manifest.json` — exact-SHA `6.8.1` source capsule
- `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.1/2026-09-01/manifest.json` — package-qualified `6.8.1` release record
- `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.1/2026-09-01/release-notes.md` — exact upstream `6.8.1` release note
- `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.0--6.8.1/comparison.json` — retained machine-readable change inventory
- `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.0--6.8.1/comparison.md` — retained human-readable change inventory
- `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.0--6.8.1/diff.patch` — exact retained patch
- `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-e814674/files/README.md` — Checkout Sessions-first recommendation and both integration paths
- `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-e814674/files/package.json` — unchanged public entrypoints and peer ranges plus development-tool updates
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/manifest.json` — exact-SHA `6.8.0` source capsule
- `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.0/2026-07-30/manifest.json` — package-qualified release record
- `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.0/2026-07-30/release-notes.md` — exact upstream release note
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/README.md` — purpose, installation, React requirement, and usage
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/package.json` — entrypoints and peer compatibility
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/index.ts` — root public exports
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/components/Elements.tsx` — standard provider and hooks
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/components/createElementComponent.tsx` — shared component lifecycle
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/components/EmbeddedCheckoutProvider.tsx` — Embedded Checkout initialization
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/checkout/index.ts` — Checkout entrypoint components
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/checkout/components/CheckoutContext.tsx` — provider-specific hook contracts
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/checkout/components/CheckoutElementsProvider.tsx` — Checkout Elements provider
- `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/checkout/components/CheckoutFormProvider.tsx` — Checkout Form provider
- `raw/github-react-stripe-js.md` — legacy `6.3.0` manual capsule pointer
