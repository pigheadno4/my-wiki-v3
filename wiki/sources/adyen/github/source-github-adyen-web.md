---
title: "GitHub: Adyen/adyen-web"
type: source
date_ingested: 2026-07-26
date_updated: 2026-12-27
original_format: github-repo
raw_files:
  - "github/adyen/adyen-web/snapshots/2026-12-27-1bff093/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.51.0/2026-12-27/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-12-27-b564e6a/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.50.0/2026-12-27/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-12-05-75f5e71/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-12-05-75f5e71-eca246cf/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.49.0/2026-12-05/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-11-08-6ccc03f/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-11-08-6ccc03f-543c5280/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.48.1/2026-11-08/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-11-08-a05c118/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-11-08-a05c118-97e12dcc/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.48.0/2026-11-08/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-10-19-6068f43/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-10-02-d77a5f7-8f8a28a7/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-22-386715e/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-22-386715e-542cc72c/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-22-0d1e033/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-22-0d1e033-6cf5ddf4/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-14-b29934f/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-14-f10995d/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-14-f10995d-55e9e1ba/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-14-b989173/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-08-09-1e157f8/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-08-09-c98ea8a/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/manifest.json"
tags: [adyen, checkout, web-sdk, cards, 3d-secure, github-repository]
---

## Overview

`Adyen/adyen-web` contains Adyen's browser checkout SDK. It provides an all-in-one Drop-in and individually mounted payment-method Components, plus shared handling for sessions, payment actions, analytics, risk data, localization, and accessibility. This cumulative page begins with package-qualified release `@adyen/adyen-web@6.41.0` and preserves the original record through `@adyen/adyen-web@6.48.1` at exact SHA `6ccc03f83b064c2171bc836edd9b35444e582823`, preserving the 6.45.1 do-not-use warning and subsequent fix.

Repository: <https://github.com/Adyen/adyen-web>

The latest ingested release is `@adyen/adyen-web@6.51.0` at `1bff093b2b61639be8d3a276839d16cae0a79d01`. The version sections and [[changelog-github-adyen-web]] retain the earlier releases.

## Evidence boundary

The prior `@adyen/adyen-web@6.48.1` release, SHA `6ccc03f83b064c2171bc836edd9b35444e582823`, was delta-ingested 2026-11-08 after completing 6.48.0. Approved focused reading covered both modified retained package manifests, the one-file exact-SHA secured-fields constants supplement, release notes and affected prior context; generated inventories, 220 unchanged retained files and duplicated diff were checked mechanically. The primary payment-method announcements remain release-note-qualified rather than full IRIS/UPI/hosted-runtime verification. An ingest is not a live freshness guarantee.

The preceding `@adyen/adyen-web@6.48.0` delta used SHA `a05c1184195fa73ce7dc9e956fa080cb40638209`, ingested 2026-11-08 with approved focused reading. All 10 changed retained files and the five exact-SHA supplemental files were read, with affected prior/dependency context; unchanged files, generated inventories and duplicated diff were verified mechanically. Both 222-file snapshots and the supplement pass identity/hash/size checks. All older source sections, captures and warnings remain; this is not whole-repository, hosted-runtime or executed-payment verification.

The historical `@adyen/adyen-web@6.47.0` ingest used SHA `6068f43579dfbf50bad7505113b369e4e0d4df54`. This additive full ingest uses the explicitly approved focused-reading exception: all 34 changed retained files read fully, affected prior code and dependencies reviewed, and 188 unchanged current files, inventories and the duplicated comparison checked mechanically. Both 222-file snapshots passed hash and size verification. The effective full-mode list contains 231 paths; focused reading does not mean every unchanged source file or the whole upstream repository was semantically reread. No new supplement was collected for this release.

The preceding `6.46.0` additive full ingest at SHA `d77a5f76b7e37edcd785aa8f98a837ff081954b1` used its separately approved focused-reading exception: all 30 changed retained files and seven supplemental files read fully, affected prior context reviewed, and 192 unchanged current files plus manifest inventories checked mechanically. Older architecture, regression and rollback history remains preserved.

> [!warning] Do not use 6.45.1
> The collected upstream release notes warn of a payment-action handling bug and direct users to 6.45.2. Recording this release preserves evidence; it is not an upgrade recommendation.

- The ingested snapshots and supplements cover version-qualified implementation from `@adyen/adyen-web@6.41.0` through `@adyen/adyen-web@6.51.0`. They do not replace current Adyen integration guidance or prove that a payment method is enabled for a merchant.
- Drop-in and Components are presentation and client-orchestration surfaces. Payment-method availability still comes from backend responses, merchant configuration, shopper context, and regional or product eligibility.
- Stories are retained as intended integration scenarios. Tests were excluded by collection policy, so test-only behavior is outside this capsule.
- PayPal Fastlane support in this repository depends on `@paypal/paypal-js`; these snapshots describe Adyen's adapter and configuration surface, not the delegated PayPal runtime.

## Grounding excerpts

> "Adyen Web provides you with the building blocks to create a checkout experience for your shoppers"
>
> `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/README.md:7`

> "With this integration, installments configuration must be defined when you create the session."
>
> `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/Card/Card.tsx:107-113`

> "Credit: Should render CtP and installments"
>
> `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/Card/stories/Card.stories.tsx:303-310`

> "Only render component if we have a valid acsURL & postMessageDomain."
>
> `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/ThreeDS2/components/Challenge/PrepareChallenge3DS2.tsx:74-84`

> "The iframe now has no role."
>
> `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/Card/components/CardInput/a11y.docs.mdx:15-28`

## Integration surfaces and architecture

### 6.43.0 grounding

> `tags?: TagProps[];`
>
> [Select item type, line 10](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/files/packages/lib/src/components/internal/FormFields/Select/types.ts#L10)

> `export const Tag = ({ label, variant = TagVariant.INFO }: Readonly<TagProps>) => {`
>
> [Tag renderer, line 12](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/files/packages/lib/src/components/internal/Tag/Tag.tsx#L12)

> `// Clicking the input of an open list keeps it open`
>
> [Select button, line 61](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/files/packages/lib/src/components/internal/FormFields/Select/components/SelectButton.tsx#L61)

> `"@paypal/paypal-js": "10.0.3",`
>
> [Package dependency, line 140](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-b989173/files/packages/lib/package.json#L140)

### Established architecture

Drop-in is the all-in-one checkout surface. Components expose one payment method at a time for merchants that need control over layout and orchestration. The UMD bundle registers all Components, while tree-shakable integrations must register the Components they use.

The core resolves API, analytics, image, and translation endpoints from the selected environment. Initialization validates configuration, sets up an optional Checkout Session, builds the payment-method list, and creates shared risk, analytics, resources, localization, and screen-reader modules. A test or live client key must match the selected environment.

The registry maps payment-method transaction variants to native Components. For payment methods without a dedicated registered implementation, the runtime can use the generic redirect Component. Drop-in itself is not registered as a payment-method action Component.

## Sessions and advanced flow

With a Checkout Session, the SDK sends `sessionData` through setup, payment, payment-details, balance, order, cancellation, and donation service calls. Session setup returns the amount, locale, country, and payment methods that initialize the client.

The advanced flow delegates `/payments` to `onSubmit` and `/payments/details` to `onAdditionalDetails`. Responses can create redirect, 3DS2, voucher, QR-code, await, bank-transfer, or external-SDK actions. Redirect completion uses the configured details callback or the active Session; successful and failed terminal responses are routed to `onPaymentCompleted` and `onPaymentFailed`.

Session configuration is authoritative where the backend owns a setting. In `6.41.0`, Card component-level installments are hidden and a warning is emitted because the Sessions backend ignores that local configuration.

## Payment methods, stored methods, and Drop-in

The runtime processes regular and stored payment methods separately. Merchant allow/remove lists filter both groups, and stored methods are restricted to supported types with `Ecommerce` shopper interaction. Stored cards can inherit a funding source by matching their brand against the available card methods.

Drop-in creates and groups instant, stored, regular, and Fastlane elements, filters unavailable methods, tracks the active item, propagates amount changes, and mounts follow-up actions. Its payment-method list uses checked-state accessibility semantics even when the first method is not opened automatically.

## Card behavior

Card uses secured fields for sensitive input and can combine holder name, billing address, storage consent, dual-brand selection, installments, Click to Pay, Korean authentication fields, and Fastlane signup data.

Installments render only when configured options are nonempty, the amount is nonzero, and the card funding source is credit or unspecified. With split card funding sources, retained stories define the expected matrix:

| Funding source | Click to Pay | Installments |
| --- | --- | --- |
| Credit | Yes | Yes |
| Debit | Yes | No |
| Prepaid | No | No |

This is package-version implementation evidence, not a guarantee that a merchant's backend response enables each option.

## 3D Secure 2 and action safety

3DS2 device-fingerprint and challenge flows decode server tokens, create hidden or visible iframes, listen for `postMessage` completion, and enforce timeouts. The challenge path validates both the ACS URL and the origin derived from `threeDSNotificationURL` before rendering. Missing or invalid data is reported through the SDK error path instead of starting a flow that cannot complete.

The exact `6.41.0` release strengthens this boundary by detecting a challenge token whose notification URL lacks a valid domain. It also retains distinct `paymentData` and authorization-token handling between fingerprint, challenge, and redirect-derived flows.

In `6.42.0`, shared 3DS2 iframes accept explicit `allow` and optional `sandbox` attributes. Standard 3DS2 frames allow payment and public-key credential retrieval; an internal Visa passkey path can additionally permit credential creation and apply a constrained sandbox. The controlling `usePasskeyIFrameAttributes` flag is marked internal and requires the merchant-data flow, so this evidence does not establish a general merchant-facing configuration option.

## Accessibility

Secured-field iframes deliberately omit `role="presentation"` so assistive technology can discover their interactive content. The dual-brand selector uses buttons with keyboard handling and `aria-pressed`. A shared screen-reader panel announces validation and status messages through a polite live region, and submission errors are sorted by visual field order before focus moves to the first invalid field.

In `6.41.0`, Drop-in also restores `aria-checked` when `openFirstPaymentMethod` is false and replaces deprecated `keypress` handling with `keydown`.

## Analytics, risk, and sensitive-data boundary

The analytics layer queues component, action, error, and configuration events. Rendered-configuration analytics explicitly omit fields including `data`, holder name, shopper email, email, telephone number, and Click to Pay configuration.

From `6.42.0`, Drop-in emits `paymentListDisplayed` after its elements are created. The event records rendered methods in display order with `fastlane`, `instant`, `stored`, or `regular` display modes, plus methods returned by `/paymentMethods` that Drop-in did not render. Analytics construction is guarded so a reporting failure logs a warning instead of failing checkout rendering.

The optional risk module loads a hidden device-fingerprint iframe, validates the expected message origin, applies a 20-second timeout, and encodes the resulting risk payload. This client evidence does not describe Adyen's server-side risk decisioning.

## PayPal Fastlane dependency

Adyen Web contains a PayPal Fastlane Component and Card signup path. Valid signup configuration can propagate consent and optional phone data into encoded Card payment data. Release `6.41.0` depends on `@paypal/paypal-js@10.0.0`; `6.41.1` raises that dependency to `10.0.2`. The package augments the PayPal namespace with Fastlane types.

That dependency is an evidence boundary: questions about PayPal loader or delegated runtime behavior must also consult the independently collected `paypal/paypal-js` source rather than inferring those details from Adyen's adapter.

## `6.41.1` patch behavior

Release `6.41.1` fixes four narrow client behaviors without changing the broader Drop-in, Components, Sessions, or advanced-flow architecture:

- OpenInvoice error handling now searches and focuses within the current Component container. This prevents one OpenInvoice instance from focusing a matching field in another instance.
- Interactive selectors stop both `keypress` and `keydown` propagation. Pressing Enter while one of these controls is active no longer reaches the root submission handler and submits the payment unintentionally.
- Address formatting no longer trims or collapses whitespace during active input. `InputBase` still applies trimming on blur, avoiding duplicate characters with input method editors while preserving normalized completed values.
- BIN lookup narrows its internal element type to Card and Custom Card elements. This is an internal type-safety improvement, not a new merchant API.

The patch also raises `@paypal/paypal-js` from `10.0.0` to `10.0.2` and `@types/googlepay` from `0.7.10` to `0.7.11`. Delegated runtime behavior remains governed by those independently versioned packages.

## `6.42.0` minor-release behavior

Release `6.42.0` adds the Drop-in payment-list analytics event and the 3DS2 iframe attributes described above. It also fixes partial billing-address handling:

- When the country field is omitted from a partial-address form, the merchant-configured country is retained in form state and normalized to uppercase so country-specific formatting and validation still run.
- US postal codes use exact five-digit or ZIP+4 validation: `12345` or `12345-6789`.
- Country-specific postal formatting is selected from the retained country value rather than falling back to unrestricted formatting.

This is a contained minor release. It changes checkout telemetry, partial-address validation, and internal authentication-frame capabilities without replacing the established Drop-in, Components, Sessions, or advanced-flow architecture.

## `6.43.0` minor-release behavior

Released 2026-08-12 and delta-ingested against 6.42.0. The standard capsule retains 218 unchanged files and two changed package manifests; the approved 14-file supplement supplies the changed Select/Tag implementation, styles, and three stories.

- **Option tags:** internal `SelectItem.tags` accepts an array of labels with optional `info` or `success` styling; omitted variants default to `info`. Labels render literally, not as translation keys. Empty or missing tags render no tag-list node. These are presentation labels, not price, eligibility, or payment-state calculations.
- **Expanded versus collapsed:** options show supporting `secondaryText` below the name, with tags beside the content. The collapsed control shows the selected name and tags, but no supporting text. In filterable controls, selected tags are hidden while the list is open. Code: [list item](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/files/packages/lib/src/components/internal/FormFields/Select/components/SelectListItem.tsx), [button](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/files/packages/lib/src/components/internal/FormFields/Select/components/SelectButton.tsx).
- **Interaction correction:** clicking the filterable wrapper toggles the list and focuses the input; clicking the input while open keeps it open. Readonly controls do not attach these click/key handlers. Filtering still checks option names, not tag labels or supporting text; selection still rejects disabled options. Only the click-handler change is new in this delta, not all existing filter/selection behavior.
- **Layout and accessibility boundary:** name/input flex items can shrink and use ellipsis, while collapsed tags are limited to 50% width with overflow hidden. The existing polite result-announcement region gets a dedicated visually-hidden class. This is source/CSS evidence, not browser or screen-reader verification. Non-filterable controls with an ID label themselves through label/value IDs rather than necessarily including tag text in the accessible name.
- **Dependency:** `@paypal/paypal-js` changes from `10.0.2` to `10.0.3`. Do not infer a new Adyen payment capability from that bump; delegated package behavior belongs to [[source-github-paypal-js]]. Public package export mappings remain unchanged.

The [Select story](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/files/packages/lib/src/components/internal/FormFields/Select/Select.stories.tsx) covers tags, supporting text, long names, disabled options, filterable/non-filterable controls, and validation states. Tag and TagList stories demonstrate the variants and ordered multiple labels; they are examples, not executed tests.

**Migration:** recheck custom styling and any UX relying on supporting text remaining visible after collapse. Do not advertise the internal Select/Tag types as a new top-level merchant configuration API. No broad checkout architecture change or contradiction with earlier version-qualified knowledge was found.

## `6.44.0` minor-release behavior

Released 2026-08-19 and delta-ingested against 6.43.0 at SHA `f10995d33491d8107c01a27dec2bc1fc4d6e28b0`. The standard capsule has 24 modified files, one added file, and 196 unchanged files; the approved supplement adds 40 exact-SHA files. Review covered the assigned current source and supplementary implementation, not the entire upstream repository.

- **Keyboard dispatch:** the shared BaseElement/UIElement path moves from `keypress` to `keydown`, while the merchant callback remains `onEnterKeyPressed`. Without that callback, UIElement retains blur-then-submit behavior. Drop-in avoids submitting from a focused payment-method radio header; Click to Pay isolates its own Enter handling. The secured-field bridge still receives `enterKeyPressed` but dispatches a synthetic `keydown`. CustomCard's callback-only override and Giftcard's balance/payment routing remain distinct. This broadens the migration recorded for earlier releases, rather than asserting every path already migrated in 6.41.0.
- **Dual-brand selection:** the selector removes its bespoke Enter handler, suppresses action-key propagation on keydown, and retains click-based selection using native button activation. Related internal controls remove duplicate keypress handlers. See [[co-badged-cards]].
- **CVC and expiry guidance:** CVC rendering now receives the raw `errorCode` rather than already-translated text. For Amex, `cc.cvc.920` and `cc.cvc.921` resolve to `.amex` variants; other keys remain unchanged. Card and stored-card fields pass brand context, and the secured-field validation bridge applies the same mapping to `errorI18n` while retaining the raw error code. Release notes also report expiry/CVC format guidance in error states. Translation JSONs were not retained in this capsule, so this is not a full multilingual copy audit or a new top-level merchant API.
- **Null inputs and country normalization:** `useForm` normalizes null rules, formatters, default data, and field problems to empty objects, and null schema to an empty array. Address uses an empty address fallback. CardInput reads initial country null-safely and uppercases it before existing partial-address postal rules run. Required-field validation still applies; this is not universal malformed-input acceptance.
- **Screen-reader lifecycle:** the new loading hook announces completion only after loading has started. QRLoader owns its final announcement at a stable parent, avoiding a child-unmount/loading-effect overwrite. The generic accessibility hook no longer clears messages on unmount. Card error reporting passes whether errors were displayed so the no-error branch does not indiscriminately clear messages; this is not general message ownership tracking. Repeated identical nonempty messages get a new render key to trigger a DOM remount.
- **Dependencies and nonchanges:** Preact changes from `10.29.2` to `10.29.7`; the Secured Fields version constant changes from `6.2.1` to `6.3.0`. The external iframe runtime itself was not audited. `@paypal/paypal-js` stays at `10.0.3`. Changed 3DS2 files are formatting-only: the existing passkey iframe capability is not new in this release.

### 6.44.0 grounding

> `onKeyDown={stopPropagationForActionKeys}`
>
> [Dual-brand selector, line 43](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-f10995d/files/packages/lib/src/components/Card/components/CardInput/components/DualBrandSelector.tsx#L43)

> `'cc.cvc.920': 'cc.cvc.920.amex',`
>
> [CVC error mapping, line 200](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-f10995d/files/packages/lib/src/components/Card/components/CardInput/utils.ts#L200)

> `hasDisplayedErrors: !!sortedErrorList?.length`
>
> [Card screen-reader error reporting, line 46](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-f10995d/files/packages/lib/src/components/Card/components/CardInput/useSRPanelForCardInputErrors.ts#L46)

> `export const SF_VERSION = '6.3.0';`
>
> [Secured Fields constant, line 18](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-f10995d-55e9e1ba/files/packages/lib/src/components/internal/SecuredFields/lib/constants.ts#L18)

**Migration:** recheck merchant Enter handlers, nested interactive controls, Amex custom translation keys, null initial form data, lowercase partial-address countries, and loading/error announcements. No incompatible top-level export or broad architecture change was established. No browser, screen-reader, payment, or upstream test suite was executed.

**Mode decision:** the generated full/high recommendation remains recorded. Its security keyword signal matched "security code" (CVC), not evidence of a vulnerability. After supplement-backed source review bounded the changes, the user approved delta mode. Earlier version knowledge remains preserved.

## `6.45.0` review-page checkout and fixes

Released 2026-09-10; full-ingested additively on 2026-09-15 against 6.44.0 at SHA `b29934f6cf5de6e1912039f669b48ae45b75d3fd`. The standard capsule retains 221 files (13 modified, 208 unchanged); the approved 26-file supplement includes implementation, two architecture decisions, and three review-page story files. Full mode reflects a new cross-component payment lifecycle, not removal of earlier knowledge. The classifier's security signal concerns Content Security Policy, not established vulnerability evidence.

### Review and final submission

Core configuration adds `onReview(state, component, reviewDetails)` and `onAction(actionElement)`; both are propagated to Components. `ICore.processPayment(data: PaymentData): void` adds a component-independent Sessions submission path. See [[adyen-review-page-checkout]].

In [UIElement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/files/packages/lib/src/components/internal/UIElement/UIElement.tsx), submit first checks validity. If `onReview` is set, it optionally retrieves order status using the current order, emits review analytics, calls the callback with payment data and optional order status, then returns without normal payment execution. An order-status lookup failure still invokes review with empty details. Without review, the established payment execution path remains.

In [Core](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-b29934f/files/packages/lib/src/core/core.ts), `processPayment` requires a Session and calls its submission method directly. It does not re-run Component validation or `beforeSubmit`. An action creates a Component and requires `onAction` to mount it; a missing Session or action handler reports an implementation error through optional `onError`. An order with remaining balance calls `onOrderUpdated` and returns. Terminal results route to completion/failure callbacks after cleanup; completion does not supply the original payment Component. Cancellation errors are ignored.

**Merchant responsibilities:** preserve required validation and data transformation before final confirmation, prevent repeated or stale submissions, own action mounting/disposal, and implement error and partial-order recovery. This method returns `void`, not a Promise, and has no local in-flight guard. Advanced integrations must continue their own backend `/payments` flow and create returned actions; `processPayment` is not an Advanced API. Configuring `onAction` also intercepts ordinary mounted UIElement payment responses even without review. This does not establish that every additional-details or redirect-return path has changed.

### Buttons and payment-method exceptions

The internal PayButton review flag chooses the translated Continue label before custom text, amount, and zero-value authorization labels, and suppresses the icon. Its secondary amount-label helper is unchanged. Card, BacsDD, stored PayByBankUS, stored PayTo, and Twint pass this flag. A custom button calling normal submit retains the validity/review path; there is no new universal merchant `showReview` API.

| Retained path | 6.45.0 behavior |
| --- | --- |
| Google Pay | Its submit/payment-authorized path calls payment execution directly, bypassing inherited review. |
| Klarna | Widget enabled: direct payment execution and no review label. Widget disabled: inherited submit. |
| Gift card | Initial Redeem is not review; insufficient balance or transaction limit creates/reuses an order and pays before final review. Sufficient-balance confirmation uses inherited submit. |
| PayByBankPix | Hosted stored-payment branch bypasses review; merchant-page redirect still uses inherited submit. |
| Apple Pay, Amazon Pay, PayPal, ANCV | ADR/type comments document exclusions; complete implementations were not retained in this supplement. Do not infer new built-in PayPal review support from the ADR's Advanced-flow discussion. |

The [review stories](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/files/packages/lib/storybook/stories/demos/ReviewPage/review-page-renders.tsx) demonstrate Card and Drop-in with NL Sessions. They retain payment data, session ID and optional order status, then initialize a review-page checkout using the Session ID. Card end digits are separately captured from `onFieldValid`. The [review screen](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/files/packages/lib/storybook/stories/demos/ReviewPage/ReviewPage.tsx) disables confirmation while unready/submitting and mounts actions in a modal. It is an example, not production-complete: it prints the entire payment payload, lacks full error/order recovery and cleanup, and does not close the modal in every failure path. Do not reproduce that payload display in production.

### Donation, CSP, form and rendering changes

- **Donation:** `commercialTxAmount` becomes optional, falling back to checkout amount and then zero; a missing/zero amount still cannot support round-up donation. `processPayment` does not automatically set up Sessions donation presentation. Merchants inspect `askDonation` and construct Donation explicitly. No new `onDonationAvailable` callback is established.
- **Google Pay CSP:** optional `nonce` is forwarded to PaymentOptions and to the Google Pay script attribute when this loader injects it. An already-loaded Google runtime is not modified. This does not generate a nonce, configure CSP headers, or verify the external runtime. See [GooglePayService](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/files/packages/lib/src/components/GooglePay/GooglePayService.ts).
- **Address:** street, house number and city stop silently stripping the former punctuation set; blur validation instead rejects emoji and control/format characters while allowing ordinary punctuation and multilingual text. The Unicode regex includes pictographic, regional-indicator and keycap forms. Older browsers without Unicode property escapes fall back to narrower control-character checks. GB postcode formatting strips invalid characters and caps length at eight before existing postcode validation. This is not a general sanitization/security guarantee. Error key `field.error.invalidCharacters` and analytics code 937 are added; translation coverage was not audited. See [validator utilities](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/files/packages/lib/src/utils/validator-utils.ts).
- **Drop-in:** PaymentMethodDetails retains its vnode in a ref and renders on transition to selected, avoiding repeated component rendering/state resets and render analytics across list re-renders. This is not persistence across reloads. See [implementation](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-b29934f/files/packages/lib/src/components/Dropin/components/PaymentMethod/PaymentMethodDetails.tsx).
- **Select:** text/filter-input end spacing grows with mirrored RTL rules; the content gap shrinks and secondary-label color uses the label token. No browser layout validation was performed.
- **Dependencies and maintenance:** PayPal JS 10.0.3 to 10.1.0, Preact 10.29.7 to 10.29.8, Google Pay types 0.7.11 to 0.7.12. Delegated PayPal behavior belongs to [[source-github-paypal-js]]. Strict-null migration tooling/backlog is not proof that the entire library is strict-null clean. The retained README marks v6 active, v5 inactive, v4 EOL August 2026 and v3 EOL October 2025; this is release-qualified documentation, not a live support-policy check.

### Documentation discrepancies and grounding

> [!warning] Contradiction
> The exact-SHA ADR-0004 says `askDonation` requires a cast, but `PaymentCompletedData` and `SessionsResponse` already include it. ADR-0003 describes `core.update` with remaining-order handling, but this `processPayment` branch only calls `onOrderUpdated`. The blanket PayByBankPix exclusion is also broader than its retained branch behavior. See [[adyen-review-page-checkout]]; implementation governs these version-specific details and raw ADRs remain unchanged.

> `if (this.props.onReview) {`
>
> [UIElement, line 261](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/files/packages/lib/src/components/internal/UIElement/UIElement.tsx#L261)

> `public processPayment(data: PaymentData): void {`
>
> [Core, line 371](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-b29934f/files/packages/lib/src/core/core.ts#L371)

> `this.options.onOrderUpdated?.({ order });`
>
> [Core, line 403](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-b29934f/files/packages/lib/src/core/core.ts#L403)

> `nonce?: string;`
>
> [Google Pay configuration, line 13](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/files/packages/lib/src/components/GooglePay/types.ts#L13)

> `this.commercialTxAmount = donationCampaignProps.commercialTxAmount ?? checkout.options.amount?.value ?? 0;`
>
> [Donation service, line 34](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/files/packages/lib/src/components/Donation/DonationCampaignService.tsx#L34)

No upstream tests, browser, screen-reader, payment, or delegated wallet runtime were executed. Diff test excerpts are source evidence, not executed proof. Full ingestion covers the assigned packet and supplement, not the entire upstream tree.

## `6.45.1` regression and internal refactor

Released 2026-09-16; additive full ingest against 6.45.0. Manual review overrides the generated delta recommendation because public Card/UIElement status-method signatures lose their second argument. The user approved focused reading of all 14 changed retained files, the complete comparison, four exact-SHA supplements and existing wiki history; 207 unchanged files and manifest inventories were checked mechanically. No older knowledge was replaced.

- **Action regression:** upstream explicitly marks this release do not use. In the [UIElement supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-22-0d1e033-6cf5ddf4/files/packages/lib/src/components/internal/UIElement/UIElement.tsx), `setElementStatus(status)` and `setStatus(status)` stop forwarding the prior `props` argument. [Card](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-0d1e033/files/packages/lib/src/components/Card/Card.tsx) does likewise. Drop-in introduces an `elementRef` declaration and its own status-forwarding override, while its action handler still supplies `{ component: paymentAction }`. These are observed changes, not proof of the precise runtime cause. The base mount algorithm and UIElement action-response routing remain unchanged in the diff.
- **Not type-only:** the complete diff also changes component-reference wiring and form guards. The useForm supplement narrows reducer/action types and changes event-target detection; initial null-default normalization from 6.44.0 remains. No new payment method or replacement for the 6.45.0 review lifecycle is established.
- **Address lookup story:** the rejection example now uses `actions.reject({ errorMessage: 'Something went wrong, try adding manually.' })` rather than a string. Its catch still falls through to `actions.resolve(formattedData)`, so it is not a production-complete error-recovery template. See the [Card story](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-0d1e033/files/packages/lib/src/components/Card/stories/Card.stories.tsx).
- **Presentation and maintenance:** release notes report updated link styles; diff hunks show underlining, hover weight and highlight-token changes. Click to Pay wrapper props are reorganized and typed. Runtime dependencies stay at PayPal JS 10.1.0, Preact 10.29.8 and Google Pay types 0.7.12; development dependencies change. Diff-only component/style evidence is not a complete audit of those excluded implementations.

### 6.45.1 grounding

> `DO NOT USE THIS VERSION: Contains a bug with handling payment actions. Upgrade to 6.45.2`
>
> [Release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.1/2026-09-22/release-notes.md)

> `public setStatus(status: UIElementStatus): this {`
>
> [Card](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-0d1e033/files/packages/lib/src/components/Card/Card.tsx)

> `this.elementRef?.setStatus?.(status);`
>
> [UIElement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-22-0d1e033-6cf5ddf4/files/packages/lib/src/components/internal/UIElement/UIElement.tsx)

**Migration and limits:** follow the upstream warning rather than adapting a production integration to this bad release. No browser, payment-action reproduction, upstream tests or delegated runtime verification was performed. See [[adyen-review-page-checkout]] for preserved lifecycle responsibilities.

## `6.45.2` payment-action rollback fix

Released 2026-09-21; delta-ingested against 6.45.1 after complete reading of ten changed retained files, the complete comparison, four exact-SHA supplemental implementations and cumulative history. The 211 unchanged retained files and manifest inventories were checked mechanically. Delta records a bounded restoration of the established baseline, not a claim that all public types remained compatible with the intervening bad release.

- **Action/status restoration:** [UIElement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-22-386715e-542cc72c/files/packages/lib/src/components/internal/UIElement/UIElement.tsx) restores `setElementStatus(status, props?)` and `setStatus(status, props?)` forwarding. [Card](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-386715e/files/packages/lib/src/components/Card/Card.tsx) again forwards props to its primary component while passing only status to Click to Pay. [Drop-in](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-386715e/files/packages/lib/src/components/Dropin/Dropin.tsx) removes the new `elementRef` declaration and override; its action handler still supplies the created component through status props. Upstream calls this a fix for payment-action mounting; no single-line root cause or runtime reproduction is established here.
- **Review lifecycle preserved:** the complete UIElement supplement and retained Core, Card, Drop-in and DropinComponent implementations match the 6.45.0 evidence byte-for-byte. `onReview`, `onAction` and Sessions `processPayment` remain; the merchant responsibilities in [[adyen-review-page-checkout]] still apply.
- **Types and form behavior roll back too:** `PaymentData.clientStateDataIndicator` and the `OnChangeData.errors` entry's `error`/`rootNode` fields become required again in TypeScript, and the fingerprint result type returns to its earlier shape. These are not newly mandated server request fields. The useForm event-target guard and reducer optional-access changes are reverted, while null initial-default normalization remains. Integrations adapted specifically to 6.45.1 types should rerun their type checks.
- **Not a complete release rollback:** comparing all 221 retained files directly with 6.45.0 leaves six differing files: root and library package manifests, Card/types.ts (formatting only), ClickToPayHolder, ClickToPayWrapper and Card.stories. The latter three preserve the already-read 6.45.1 changes, including object-shaped address rejection and its catch/resolve caveat. This inventory comparison does not establish equality of excluded upstream files. Runtime dependency versions remain unchanged; library package exports and dependencies are also unchanged versus 6.45.1.

### 6.45.2 grounding

> `Fixed: revert internal changes to remove implicit and explicit any from BaseElement and UIElement to fix issue with payment actions mounting`
>
> [Release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.2/2026-09-22/release-notes.md)

> `this.elementRef?.setStatus(status, props);`
>
> [UIElement status forwarding](../../../../raw/github/adyen/adyen-web/supplements/2026-09-22-386715e-542cc72c/files/packages/lib/src/components/internal/UIElement/UIElement.tsx)

> `this.setStatus(paymentAction.props.statusType, { component: paymentAction });`
>
> [Drop-in action handling](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-386715e/files/packages/lib/src/components/Dropin/Dropin.tsx)

**Migration and limits:** 6.45.2 is the replacement named by the collected 6.45.1 warning. Recheck action mounting, additional-details completion, custom status handling and TypeScript compilation. No upstream build, tests, browser, payment or delegated runtime execution was performed. Older knowledge remains available and the 6.45.1 warning is not removed.

## `6.41.0` release findings

The release propagates the `healthcare` field to `onBinLookup`, validates the 3DS2 challenge notification domain, and replaces deprecated `keypress` events. It removes several explicit `any` types, prevents misleading component-level installments in Sessions, and fixes Drop-in checked-state accessibility.

These are patch findings. The broader architecture above is the accumulated source present at the same exact SHA.

## Related

- [[adyen-becs-direct-debit]] - Australian bank details, mandate and result display
- [[adyen-online-payments]] - checkout architecture and client diagnostics
- [[adyen-giving]] - campaign display and donation outcomes

- [[adyen-review-page-checkout]] - opt-in review lifecycle and merchant responsibilities from 6.45.0
- [[changelog-github-adyen-web]] — package-qualified release ledger
- [[adyen]] — company and knowledge-status page
- [[co-badged-cards]] — cross-provider card-network choice concept
- [[source-github-paypal-js]] — independent evidence for the delegated PayPal JS dependency

## `6.46.0` disclaimers and compatibility changes

`@adyen/adyen-web@6.45.2` -> `@adyen/adyen-web@6.46.0`, released 2026-09-28; approved additive full mode overrides the generated delta because public status signatures narrow. Earlier release sections remain authoritative for their own versions.

### Shared disclaimer configuration

Card no longer renders its disclaimer inside CardFieldsWrapper/StoredCardFieldsWrapper. Instead Card and the shared UIElement pass `disclaimerMessage` and `showPayButton` to PayButton. The configuration moves from Card-specific types to UIElementProps, allowing supported shared-button Components to expose it. Express/wallet Components with their own branded buttons are explicitly excluded: PayPal, Apple Pay, Google Pay, Amazon Pay and Cash App Pay.

`message` contains ordered `%{placeholder}` slots; `linkText` and `link` accept single strings or arrays. Names do not map to object keys. A missing string label removes its slot; a label without a string URL becomes plain text. The renderer checks the collected URLs with `isValidHttpUrl`; an invalid URL causes its label content to return null. Do not infer HTML injection support or legal consent recording.

PayButton renders the disclaimer before its conditional button and merges a stable disclaimer ID into `ariaDescribedBy`. With `showPayButton: false`, the disclaimer remains when this renderer is mounted; Card still gates it on `showCardUIElements`. Custom merchant buttons need their own accessible description association. No screen-reader or browser verification was performed.

Illustrative configuration, adapted from the retained Card story; `checkout` is an already initialized instance and the merchant owns backend callbacks/session configuration. This snippet was not executed:

```typescript
import { Card } from '@adyen/adyen-web';

const card = new Card(checkout, {
    disclaimerMessage: {
        message: 'By continuing you agree to the %{terms} and %{privacy}.',
        linkText: ['terms', 'privacy policy'],
        link: ['https://merchant.example/terms', 'https://merchant.example/privacy']
    }
}).mount('#card-container');

// Supported status call in 6.46.0:
card.setStatus('loading');
```

For Drop-in, use the payment method's configuration entry rather than passing this as a global AdyenCheckout option. See [[adyen-web-disclaimers]] for presentation and method boundaries.

### Status methods, references and types

- **Public migration:** Card changes `setStatus(status, props?)` to `setStatus(status)`; UIElement similarly drops props from `setStatus` and `setElementStatus`. TypeScript two-argument calls need migration; JavaScript second arguments are no longer forwarded by these methods. Do not use Card's old status props as a custom action rendering channel.
- **Drop-in remains distinct:** it declares the inherited `elementRef` without initializing a replacement field and explicitly preserves two-argument status overrides. Its `handleAction` passes `{ component: paymentAction }` to its own status method. Upstream reports prevention of inherited-property overwrites, but this evidence is not a reproduced payment result or a claim that all status APIs are backward compatible.
- **Typed callback/data contracts:** additional-details values narrow from `any` to `string | undefined`; redirect data becomes `Record<string, unknown>`; action options and core-injected props gain structured types. Error cause is `unknown`; optional `onChange` error/rootNode fields require guards. `PaymentData.clientStateDataIndicator` becomes optional in the type while BaseElement still emits `true`.
- **Risk data:** RiskElement's encoded getter moves from `data` to `riskData`, with `null` before valid fingerprinting rather than `false`. BaseElement and the risk completion callback use the new getter. Internal consumers of the old getter/sentinel need review; this is not a change to merchant eligibility or proof of altered fingerprint timing.
- **HTTP/analytics limits:** HTTP declarations become more structured, but the retained compatibility comment explicitly acknowledges `undefined` on 204/non-fatal paths despite `Promise<T>`. Analytics config serialization now guards non-objects and converts numeric/bigint/symbol values to strings. Do not treat type narrowing as runtime validation of every caller or a new backend request requirement.

`onReview`, `onAction` and Sessions-only `processPayment` remain version-qualified lifecycle knowledge; [[adyen-review-page-checkout]] preserves ownership and recovery responsibilities. The 6.45.1 do-not-use warning remains historical, not automatically applied to 6.46.0.

### Other changes and evidence limits

- The package pins `@paypal/paypal-js` from 10.1.0 to 11.0.0; Preact remains 10.29.8. Delegated PayPal behavior requires independent evidence from [[source-github-paypal-js]], not inference from a dependency bump. Development tooling also changes.
- **Release-note announcements only:** localized Japan address fields with a Prefecture (`stateOrProvince`) selector and minor Japanese translations; gift-card Pay-button loading during balance checks. Their complete implementations were outside this approved supplemental scope, so no detailed form mapping or loading-sequence recipe is asserted.
- No package build, upstream tests, browser, payment, wallet runtime or accessibility verification was performed. Raw upstream `AGENTS.md` is retained repository documentation, not authority over this wiki's instructions.

### 6.46.0 grounding

> `public setStatus(status: UIElementStatus): this {`
>
> [Card method, line 68](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/files/packages/lib/src/components/Card/Card.tsx#L68)

> `public setElementStatus(status: UIElementStatus, props?: Record<string, unknown>): this {`
>
> [Drop-in override, line 78](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/files/packages/lib/src/components/Dropin/Dropin.tsx#L78)

> `Hides the button itself. The disclaimer message is still rendered, since it belongs to the`
>
> [PayButton contract, line 36](../../../../raw/github/adyen/adyen-web/supplements/2026-10-02-d77a5f7-8f8a28a7/files/packages/lib/src/components/internal/PayButton/PayButton.tsx#L36)

> Matches a `%{placeholder}` link slot. Placeholder names are irrelevant, only their order matters.
>
> [Disclaimer formatter, line 4](../../../../raw/github/adyen/adyen-web/supplements/2026-10-02-d77a5f7-8f8a28a7/files/packages/lib/src/components/internal/DisclaimerMessage/utils.ts#L4)

> `"@paypal/paypal-js": "11.0.0",`
>
> [Package dependency, line 140](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/files/packages/lib/package.json#L140)

Implementation: [shared UIElement](../../../../raw/github/adyen/adyen-web/supplements/2026-10-02-d77a5f7-8f8a28a7/files/packages/lib/src/components/internal/UIElement/UIElement.tsx), [configuration types](../../../../raw/github/adyen/adyen-web/supplements/2026-10-02-d77a5f7-8f8a28a7/files/packages/lib/src/components/internal/UIElement/types.ts), [disclaimer renderer](../../../../raw/github/adyen/adyen-web/supplements/2026-10-02-d77a5f7-8f8a28a7/files/packages/lib/src/components/internal/DisclaimerMessage/DisclaimerMessage.tsx), [Card story](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/files/packages/lib/src/components/Card/stories/Card.stories.tsx), [core types](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/files/packages/lib/src/core/types.ts), [RiskElement](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/files/packages/lib/src/core/RiskModule/RiskModule.tsx), [HTTP](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/files/packages/lib/src/core/Services/http.ts).

## `6.47.0` configuration diagnostics, installments and resilience

`@adyen/adyen-web@6.46.0` -> `@adyen/adyen-web@6.47.0`, released 2026-10-15 and ingested 2026-10-19. The user approved additive full mode, overriding the packet's delta/high recommendation; historical baselines are not replaced. The packet classifies 349 repository-wide upstream changes, while the saved package-scoped comparison covers 279 changed paths. These counts are not retained-source counts: the capsule has 34 modified and 188 unchanged files, with no additions or deletions.

### Multiple-instance warning is not lifecycle enforcement

[Core](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/core/core.ts) increments static `metadata.numberOfInitialisedCheckouts` during construction. A count above one emits a console warning unless `suppressConfigWarnings` is true. [CoreConfiguration](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/core/types.ts) adds that optional boolean; the property validator recognizes it. This is advisory and does not block another instance or a payment. The counter is cumulative for the loaded Core class, not a count of simultaneously mounted instances; no decrement/reset is present in this retained class. It does not detect all independently loaded SDK copies. Suppression only guards this new warning, not all configuration warnings.

**Migration:** reuse the checkout instance when appropriate, particularly across UI re-renders. If multiple instances are intentional, suppression removes noise but is not cleanup or proof that the setup is safe. Story import changes to `@adyen/adyen-web` are example/tooling maintenance, not a new React integration API. The longstanding Card story address-rejection catch still falls through to resolve, so it remains an illustrative rather than production-complete recovery pattern.

### Installments without numeric values

[Installments](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Card/components/CardInput/components/Installments/Installments.tsx) makes `InstallmentOption.values` optional and defaults it to an empty array. Revolving/bonus configuration still renders one-time and supported plan radio choices without inventing numeric installments; the installments radio choice and numeric Select only appear when values exist. Regular-only configuration with no values renders no installment selector. A previously selected plan no longer present in the choices falls back to one-time.

The emitted state uses `{ value: 1, plan: 'revolving' }` or `{ value: 1, plan: 'bonus' }` for those plans. The existing [Card data helper](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Card/components/CardInput/utils.ts) includes these plans in payment data even with value one, but omits a plain one-time value. This is not a new server-side installment eligibility rule. [Card](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Card/Card.tsx) still obtains installments from Session configuration for Sessions integrations; the existing amount and funding-source gates remain. Recheck omitted/empty values and brand/plan switches in the merchant's own integration.

### Drop-in layout and stored-method controls

[DropinComponent.scss](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Dropin/components/DropinComponent.scss) disables scroll anchoring for non-selected methods and keeps details overflow hidden until the expand duration ends; reduced-motion users skip the transition/delay. [PaymentMethodItem styles](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Dropin/components/PaymentMethod/PaymentMethodItem/PaymentMethodItem.scss) suppress WebKit tap highlighting. Dual-brand buttons explicitly inherit the page font.

Stored-method confirmation uses shared Button components with new `disable-confirmation` modifiers instead of the former raw-button CSS classes. The remove-method link passes translated text through `label` rather than children. Existing confirmation visibility, disabled-state and action-key propagation handling remain. See [confirmation controls](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Dropin/components/PaymentMethod/DisableOneClickConfirmation.tsx) and [method item](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Dropin/components/PaymentMethod/PaymentMethodItem/PaymentMethodItem.tsx). Review custom selectors targeting the removed confirmation button classes. These CSS/source changes are not browser or assistive-technology test results.

### 3DS2 defensive changes and preserved architecture

[Challenge preparation](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/ThreeDS2/components/Challenge/PrepareChallenge3DS2.tsx) checks for a missing challenge `result` before reading its error fields. It also defaults missing completion inputs, defaults challenge size when neither option is set, guards optional callbacks and uses fallback analytics labels. The challenge explicitly receives Core's translation module. [Fingerprint preparation](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/ThreeDS2/components/DeviceFingerprint/PrepareFingerprint3DS2.tsx) gains null-aware state checks and fallback data keys/payment data. [ThreeDS2Form](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/ThreeDS2/components/Form/ThreeDS2Form.tsx) submits and reports submission only when its form reference exists. URL/origin validation remains; the new type guards do not validate every malformed token property. No universal authentication-success or passkey-availability claim follows. See [[adyen-3d-secure]].

The retained Core payment/review methods are unchanged from 6.46.0 apart from the new construction diagnostics elsewhere in the class. Sessions-only `processPayment`, merchant-owned action presentation, Card's one-argument status API and Drop-in's distinct status handling remain version-qualified knowledge. The HTTP change exports `AdyenApiErrorResponse` from its internal module without changing request logic; package exports are unchanged, so this alone does not establish a new top-level import. Its temporary Promise type still permits undefined at runtime on 204/non-fatal paths.

### Dependencies and release-note-only scope

- PayPal JS changes `11.0.0` -> `11.1.0`; Google Pay types change `0.7.12` -> `0.7.13`; Preact remains `10.29.8`. Delegated runtime behavior requires independent package evidence, including [[source-github-paypal-js]].
- **Release notes, not complete implementation review:** gift-card brand-specific placeholders with per-key fallback, surfaced balance failures and loading recovery; requested-locale amount/date formatting when translations are unavailable; wider Address, wallet, shared-field and validation null-safety; Riverty English consent fallback; SDK-wide button font inheritance. Retained code directly confirms the narrower dual-brand/Drop-in findings above. Do not infer complete wallet/gift-card recipes from excluded implementation or automatically carry older supplements forward as current code.
- No new cross-company comparison or contradiction was warranted. Earlier disclaimers, review lifecycle, regression/rollback history and the 6.45.1 warning remain. No build, upstream tests, browser, screen-reader, payment or delegated wallet runtime was executed.

### 6.47.0 grounding

> `if (Core.metadata.numberOfInitialisedCheckouts > 1 && !this.options.suppressConfigWarnings) {`
>
> [Core, line 109](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/core/core.ts#L109)

> `const installmentValues = installmentOptions?.values ?? [];`
>
> [Installments, line 57](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Card/components/CardInput/components/Installments/Installments.tsx#L57)

> `...(hasInstallmentValues ? [{ id: 'installments', name: 'installments.installments' }] : []),`
>
> [Installments, line 44](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Card/components/CardInput/components/Installments/Installments.tsx#L44)

> `overflow-anchor: none;`
>
> [Drop-in styles, line 59](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/Dropin/components/DropinComponent.scss#L59)

> `if (!challenge.result) {`
>
> [Challenge preparation, line 281](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/files/packages/lib/src/components/ThreeDS2/components/Challenge/PrepareChallenge3DS2.tsx#L281)

## `6.48.0` Session continuation, 3DS2 teardown and wallet diagnostics

`@adyen/adyen-web@6.47.0` -> `@adyen/adyen-web@6.48.0`, released 2026-10-28, delta-ingested 2026-11-08 at SHA `a05c1184195fa73ce7dc9e956fa080cb40638209`. Ten retained files change, 212 remain unchanged; the separately approved five-file supplement supplies ordinary UIElement order handling, ApplePayService and secured-fields wiring. All 75 repository-wide changes have dispositions (10 retained, 65 intentional exclusions); this does not mean all excluded implementations were reviewed. See [[changelog-github-adyen-web]] for the separate release ledger.

### `onOrderUpdated` exposes optional Session continuation data

`CoreConfiguration.onOrderUpdated` now accepts exported `OrderUpdatedData`: the existing `order` plus optional `sessionData?: string`. The package's types entry reexports the global types. Callers must tolerate absence; this is additive callback data, not a newly required backend request field or a universal order-update notification.

- **Ordinary partial-payment path:** UIElement.handleResponse handles actions before checking for a positive remaining order amount. Its handleOrder waits for `core.update({ order })` in Sessions, then obtains the resolved Core Session and emits truthy `session.data`. Core.update reinitializes Checkout; Session.setupSession updates/stores returned data. The source comment identifies this post-setup blob as newer than the payments response. Advanced handling retains its payment-method update/Core.update route and has no invented Session field when no Session exists.
- **Review-page final submission:** Core.processPayment emits its current `this.session.data` on the positive-remaining-amount branch, without the extra Core.update used above. Session.submitPayment already updates/stores a returned blob. The historical ADR/Core.update discrepancy remains relevant; adding this callback field does not make both paths identical. [[adyen-review-page-checkout]]
- **Not first-time persistence:** the retained Session already uses storage for refreshed Session blobs and restores a stored Session only when its ID matches. This release exposes current continuation data to the merchant callback. It does not establish cross-device restoration, final order completion, authorization/capture, or fulfillment eligibility.

Illustrative callback typing, not an executed integration or storage prescription:

```typescript
import type { CoreConfiguration } from '@adyen/adyen-web';

const onOrderUpdated: CoreConfiguration['onOrderUpdated'] = ({ order, sessionData }) => {
    // Retain order and, when present, sessionData in the merchant's chosen state layer.
    // Neither value is proof that the remaining amount has been paid.
};
```

Keep existing validation, final confirmation, stale/double-submit prevention, action cleanup and server-side outcome verification. `processPayment` remains Sessions-only and returns void.

### Detached 3DS2 callback protection

Both DoChallenge3DS2 and DoFingerprint3DS2 remove their message listener when their timeout-wrapped promise settles, then return without invoking the completion/error callback if `!base?.isConnected`. The helper uses Node.isConnected so an attached shadow tree is not automatically classified as detached. Normal Preact unmount still cancels the wrapper and removes the listener.

This closes a stale callback path when raw DOM removal bypasses Preact cleanup; it is not immediate listener cleanup at raw removal, cancellation of issuer/backend processing, or a universal duplicate-request/idempotency guarantee. The new TwoInstances story creates sibling Drop-ins sharing one Checkout/Session to illustrate the teardown case. It does not demonstrate two independent sessions, endorse that topology for production or constitute an executed regression test. [[adyen-3d-secure]]

### Apple Pay error-handling boundaries

ApplePayService funnels payment completion through a helper that catches `session.completePayment` exceptions and logs a warning. In its rejection branch, values with a numeric status are passed through as authorization results; other errors become `ApplePaySession.STATUS_FAILURE`. That check is not exhaustive result validation.

Merchant-validation failures attempt `session.abort()` in try/catch. If abort throws, the handler warns and returns without another onError call; the implementation comment attributes this to a prior cancellation event. If abort succeeds, it invokes `options.onError(error)`. Do not claim onError always fires. Payment-method/shipping/contact/coupon selection handlers keep their direct completion calls, so the fix is not universal protection against every wallet or merchant-callback rejection. A completed Apple Pay sheet is not proof of backend payment authorization/capture. No Safari/device/cancellation-race test was run.

### Secured-fields hosting diagnostics versus hosted enforcement

The supplemental SecuredField invokes the existing origin-check helper, parses feedback, requires action/numKey and matching per-field numKey, then dispatches messages. `invalidHosting` and `insecureMerchantDomain` become internal analytics error events, using supplied codes or fallback 501/502 and optional submitAnalytics. Their branches do not directly invoke merchant error/validation callbacks, show a shopper error, or independently reject payment. The imported origin helper was not collected as a new supplement; this is not a complete message-security audit.

SF_VERSION advances 6.3.0 -> 6.4.0. The retained handleConfig builds the hosted iframe URL with loadingContext, clientKey and that version, plus bundle/origin query data. Its local-development override separately passes `vn=${SF_VERSION}`. The external hosted implementation deciding URL/domain validity is not in this capsule; neither telemetry codes nor a version constant prove production rollout, complete allowlist behavior or a general security guarantee. [[adyen-online-payments]]

### Dependencies, qualified announcements and migration

- Runtime PayPal JS advances 11.1.0 -> 11.2.0; Preact stays 10.29.8, Apple Pay types 14.0.9 and Google Pay types 0.7.13. Delegated behavior belongs to independently versioned [[source-github-paypal-js]], not the bump alone. Development dependency changes are not new checkout functionality.
- Release notes additionally announce preserved address-lookup queries on blur and Click to Pay/shared Modal null-safety. Complete implementations remain outside the approved scope; no detailed recipe or universal malformed-input claim follows.
- Recheck partial-order callback consumers, continuation-state retention, teardown during 3DS2, Apple Pay dismissal/merchant-validation failure and diagnostics. SDK installation/build, upstream tests, browser, issuer, accessibility and payment execution were not performed. Earlier status/disclaimer/review architecture and the 6.45.1 do-not-use warning remain historical evidence.

### 6.48.0 grounding

> `sessionData?: string;`
>
> [OrderUpdatedData, line 247](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/types/global-types.ts#L247)

> `return !base?.isConnected;`
>
> [Detached-component helper, line 192](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/components/ThreeDS2/components/utils.ts#L192)

> `this.props.onOrderUpdated?.({ order, ...(session?.data && { sessionData: session.data }) });`
>
> [UIElement callback, line 483](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-a05c118-97e12dcc/files/packages/lib/src/components/internal/UIElement/UIElement.tsx#L483)

> `console.warn('ApplePayService: onpaymentauthorized session.completePayment() failed', error);`
>
> [Completion exception handling, line 141](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-a05c118-97e12dcc/files/packages/lib/src/components/ApplePay/services/ApplePayService.ts#L141)

> `export const SF_VERSION = '6.4.0';`
>
> [Hosted version selection, line 18](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-a05c118-97e12dcc/files/packages/lib/src/components/internal/SecuredFields/lib/constants.ts#L18)

## `6.48.1` secured-fields version and payment-method announcements

`@adyen/adyen-web@6.48.0` -> `@adyen/adyen-web@6.48.1`, released 2026-11-05, delta-ingested 2026-11-08 at SHA `6ccc03f83b064c2171bc836edd9b35444e582823`, serially after the completed 6.48.0 ingest. The standard 222-file capsule has two modified package manifests and 220 unchanged files. Its one-file approved supplement captures the new constants at this exact SHA. These retained counts are not the complete upstream release: the packet has 81 repository-wide changes (two retained, 79 intentional exclusions).

### Code-backed selection and dependency changes

The supplemental SecuredFields constants advance `SF_VERSION` 6.4.0 -> 6.4.1; the other constant content is unchanged. This retains the requested hosted-runtime version identity. The preceding 6.48.0 handleConfig shows how SF_VERSION enters the hosted URL, but it is not silently promoted into a new 6.48.1 full-file audit. The hosted HTML/runtime performing URL validation remains uncollected; the constant cannot prove its allowlist logic, deployment, production behavior or a security guarantee.

The library package pins PayPal JS 11.2.0 -> 11.2.1. Preact stays 10.29.8; Apple Pay and Google Pay type pins remain 14.0.9 and 0.7.13. Root/library development dependencies and the new `build:size` command are tooling, not new merchant-facing checkout capabilities. Package exports remain unchanged, and no delegated PayPal behavior is inferred. [[source-github-paypal-js]]

### Release-note-qualified findings and migration

- **IRIS mobile:** upstream announces bank-list-only presentation without a QR option. The IRIS/mobile-detection/shared-QR implementations are intentionally outside this retained scope; no precise device-detection recipe or merchant availability claim follows.
- **UPI:** upstream describes regulatory-related updates, without establishing a detailed compliance rule or complete integration recipe in the release note. The UPI/shared QR source was not collected/read completely, so do not infer current legal compliance, detailed branding/timer behavior or transaction eligibility.
- **Secured-fields beta compatibility:** upstream announces that the new URL validation permits checkoutshopper-beta environments. Pair that announcement with the exact 6.4.1 selection evidence; do not invent the hosted validation code or claim this adds a public merchant environment setting.

Review affected beta-host/card integration and IRIS/UPI shopper journeys in the merchant's own environment. No install/build, upstream tests, browser, compliance, hosted-runtime or payment execution was performed. Earlier Session continuation, 3DS teardown and Apple Pay findings remain preserved at their original evidence versions, not reclassified as new 6.48.1 features. No new cross-company comparison or contradictory claim is established.

### 6.48.1 grounding

> `"version": "6.48.1",`
>
> [Package identity, line 3](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-6ccc03f/files/packages/lib/package.json#L3)

> `"@paypal/paypal-js": "11.2.1",`
>
> [Runtime dependency, line 142](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-6ccc03f/files/packages/lib/package.json#L142)

> `export const SF_VERSION = '6.4.1';`
>
> [Secured-fields selection, line 18](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-6ccc03f-543c5280/files/packages/lib/src/components/internal/SecuredFields/lib/constants.ts#L18)

> Improved: Display only the bank list for IRIS on mobile, without the QR code option.
>
> [Release notes, line 3](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.1/2026-11-08/release-notes.md#L3)

> Fixed: new securedFields url validation also allows checkoutshopper-beta environments
>
> [Release notes, line 9](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.1/2026-11-08/release-notes.md#L9)

## `6.49.0` checkout callbacks, Donation and null-safety

Released 2026-12-02; full additive ingest 2026-12-05 against `6.48.1`, exact SHA `75f5e714266df596f14eb7246954ccca88497d3a`. Focused review covered the release transition and all eight attached implementation files. The current capsule has 223 files: 65 new or modified and 158 unchanged. All 445 files across both capsules matched their size, SHA-256 and Git blob IDs. The full-mode assignment contains 242 paths; this was not a whole-repository or runtime review.

- **Wallet cancellation versus payment failure:** Sessions `beforeSubmit` rejection creates a `CancelError`. Apple Pay rejects to the wallet with `STATUS_FAILURE` and resets the element to ready. Google Pay resolves a wallet authorization result with `transactionState: 'ERROR'`, resets ready, and returns before calling the SDK failure handler. Amazon Pay's fallback and ANCV use shared `executePaymentsCall`, which resets ready and returns on cancellation. These paths no longer turn merchant cancellation into `onPaymentFailed`; genuine failed responses remain separate. ANCV also skips the payments call if order creation reported an error and neither an existing nor a new order is available.
- **Donation decline:** The Sessions component calls `Session.cancelDonation()`. The request includes current `sessionData` when present; a response with new `sessionData` updates the Session. The service awaits the request, logs cancellation errors without invoking `onDonationFailure` for this decline path, then calls `onDonationSuccess({ didDonate: false })`. That flag is the shopper's decision, not proof of server-side token cancellation. This does not describe Advanced-flow donation handling.
- **Details and amount compatibility:** `onAdditionalDetails` now types the second argument as `UIElement | undefined`, matching the existing no-component redirect path in `checkout.submitDetails()`. With `shouldReinitializeCheckout: false`, a secondary-only amount update reuses the current primary amount when there is one; without a primary amount the update is skipped. The protected `UIElement.onActionComplete` now names the internal completion method; it forwards to additional-details handling. The challenge and fingerprint subcomponents rename their internal completion props, not the merchant's `onAdditionalDetails` callback.
- **Google Pay setup:** Missing `configuration.merchantId` throws an `IMPLEMENTATION_ERROR`. The SDK loader separately checks again after script loading and reports SDK unavailability if `window.google?.payments` is absent. These are different failure conditions.
- **Drop-in and diagnostics:** Standalone markup now depends on the combined stored and regular method count, so a one-item group can still be selectable when the other group contains methods. Partial-order rendering hides the deducted amount when that entry lacks an amount. Card refs, risk callbacks, and screen-reader setup add null guards; the screen-reader panel falls back to `body` when its node is explicitly undefined. Secured Fields config-failure code `503` is analytics, not direct merchant payment rejection or proof of hosted-runtime behavior.
- **Dependencies and limits:** `@paypal/paypal-js` changes from `11.2.1` to `11.3.0`; dependent runtime changes belong to [[source-github-paypal-js]]. Build scripts and tooling also change. Apple Pay's wider type changes, Donation radio focus, and clipboard fixes are not fully covered by the supplement. No SDK build, browser, wallet, or payment transaction was run.

**Grounding:**

- `reject: () => reject(new CancelError('beforeSubmitRejected'))` ([shared UIElement](../../../../raw/github/adyen/adyen-web/supplements/2026-12-05-75f5e71-eca246cf/files/packages/lib/src/components/internal/UIElement/UIElement.tsx#L315)).
- `this.onDonationCompleted?.({ didDonate: false });` ([Donation service](../../../../raw/github/adyen/adyen-web/supplements/2026-12-05-75f5e71-eca246cf/files/packages/lib/src/components/Donation/DonationCampaignService.tsx#L121)).
- `if (paymentResponse instanceof CancelError) return;` ([Google Pay](../../../../raw/github/adyen/adyen-web/supplements/2026-12-05-75f5e71-eca246cf/files/packages/lib/src/components/GooglePay/GooglePay.tsx#L241)).
- `const amountToUpdate = amount ?? this.options.amount;` ([Core](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-05-75f5e71/files/packages/lib/src/core/core.ts#L306)).

## `6.50.0` Australian Direct Debit, Secured Fields and checkout validation

Released 2026-12-08 at `b564e6a0ad2af9cef92bff70f069467db779e05b`. This full additive ingest from 6.49.0 overrides the packet's delta suggestion because the new payment method adds both a data-entry and a result flow. On 2026-12-27, focused reading covered the five changed snapshot files, all 32 same-commit supplements, release notes, affected prior code and cumulative history. Of the 223 snapshot files, 218 were unchanged and verified mechanically, along with the generated inventories and patch. The 289 upstream paths include material outside the snapshot. No hosted fields, browser, SDK build or payment was run.

### BECS Direct Debit (AU)

The [component export](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-b564e6a/files/packages/lib/src/components/index.ts) and [method map](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/components-map.ts) add `BECS` for `directdebit_AU`, distinct from Bacs and SEPA. The [AU example](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/BECS/stories/BECS.stories.tsx) instantiates `new BECS(checkout, componentConfiguration)`. This demonstrates a UI, not merchant activation. See [[adyen-becs-direct-debit]].

The [form](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/BECS/components/BECSComponent.tsx) requires a name, BSB, account number and email. The [validators](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/BECS/components/validate.ts) display six BSB digits as `123-456` and accept 4 to 9 account digits. [BECS.formatData](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/BECS/BECS.tsx) removes the BSB hyphen and places the email outside `paymentMethod`. Preserve leading zeros and forward both parts. Illustrative Component output, not a complete payment request:

```json
{
  "paymentMethod": {
    "type": "directdebit_AU",
    "holderName": "Example Shopper",
    "bankBranchCode": "012345",
    "bankAccountNumber": "00123456"
  },
  "shopperEmail": "shopper@example.com"
}
```

The form displays a translated mandate above Confirm. A truthy `url` selects the [result panel](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/BECS/components/BECSResult.tsx) instead. It announces the message and links separately to the authorised request and Adyen's service agreement. The `voucher-presented` callback describes presentation, not a bank debit, capture or settlement. The Success story supplies a sample URL without submitting a payment.

### Which Secured Fields event fired?

The [event definitions](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-b564e6a/files/packages/lib/src/core/Analytics/events/AnalyticsErrorEvent.ts) distinguish an iframe's own report from the parent SDK's timers. The timeout error paths already existed; this release adds analytics to them.

| Code | Trigger | What to check |
| --- | --- | --- |
| `503` | The iframe reports `configFailure`; the existing fallback code is now named `SECURED_FIELDS_CONFIG_STALLED`. | Look for the reported error and configuration log. |
| `504` | The [provider](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/SecuredFields/SFP/SecuredFieldsProvider.ts) is still not ready at the 30-second load deadline. | Check loading delays and blocked frames. A slow frame may recover. |
| `505` | Once the initial iframes load, the [handler](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/SecuredFields/SFP/SecuredFieldsProviderHandlers.ts) starts a separate 15-second configuration timer. It expires before readiness. | Distinguish loaded content from successful configuration. |

The [iframe handler](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/SecuredFields/lib/securedField/SecuredField.ts) suppresses a later generic `505` analytics event after a specific hosting, insecure-domain, configuration-failure or key error (`608` or `609` for the key cases). The guard does not cancel the timer or silence its `onError` call. Generic encryption error `610` alone does not set this flag. These codes identify client diagnostics, not HTTP responses or payment declines. See [[adyen-online-payments]].

### Form, link and theme upgrade checks

- [Postcodes](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/Address/validate.ts): Latvia permits a bare four-digit code, Malta allows more letter/digit combinations and spacing, New Zealand gains a four-digit check, and Slovakia permits an optional `SK-` prefix and space. [Formatting guidance](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/Address/validate.formats.ts) also changes independently of the validation patterns.
- [IBAN status](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/IbanInput/validate.ts): after the short-input guard, a country absent from the [local table](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/IbanInput/specifications.ts) now returns `VALID` instead of `INVALID_COUNTRY`. It skips the length, structure and checksum path for that case. This is not proof the bank account is valid or that the processor supports the transfer.
- [Donation](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/Donation/components/CampaignContent.tsx) and [Voucher](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/Voucher/Voucher.tsx) opt into both HTTP and HTTPS in the [URL helper](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/utils/isValidURL.ts). Invalid nonprofit URLs leave the campaign visible without a link; invalid instruction or download URLs omit the corresponding action. This is not a blanket change to all SDK links. See [[adyen-giving]].
- [Bento tokens](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-b564e6a/files/packages/lib/package.json) move from 1.10.0 to 2.8.0. For custom [button themes](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/Button/Button.scss), use `--adyen-sdk-color-background-inverse-primary` and its `-hover` and `-active` variants. The [fallback map](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/styles/variable-generator.scss) retains the old `always-dark` and `always-dark-active` values only as fallbacks for base and active. Check all three states. Runtime dependencies, including `@paypal/paypal-js@11.3.0`, are unchanged.

### 6.50.0 grounding

- `public static readonly type = TxVariants.directdebit_AU;` ([BECS.tsx:11](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/BECS/BECS.tsx#L11)).
- `onActionHandled?.({ componentType: paymentMethodType, actionDescription: 'voucher-presented' });` ([BECSResult.tsx:27](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/BECS/components/BECSResult.tsx#L27)).
- `this.csfLoadFailTimeoutMS = 30000;` ([SecuredFieldsProvider.ts:77](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/SecuredFields/SFP/SecuredFieldsProvider.ts#L77)).
- `this.csfConfigFailTimeoutMS = 15000;` ([SecuredFieldsProvider.ts:80](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/SecuredFields/SFP/SecuredFieldsProvider.ts#L80)).
- `if (!this.suppressConfigTimeoutAnalytics) {` ([SecuredFieldsProviderHandlers.ts:54](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/SecuredFields/SFP/SecuredFieldsProviderHandlers.ts#L54)).

## `6.51.0` payment method disclaimers and BECS mandate links

Released 2026-12-16 at `1bff093b2b61639be8d3a276839d16cae0a79d01`. Delta from 6.50.0, ingested 2026-12-27. Focused reading covered all three changed snapshot files, 16 exact-SHA supplements, affected prior code, release notes and the cumulative history. Verified the generated inventories, comparison and 220 unchanged snapshot files mechanically. The packet classifies 75 repository-wide changes. No browser, accessibility, network wallet or payment tests were run.

### Choose the disclaimer before rendering

The shared Pay button already supported merchant messages in 6.46.0. In 6.51.0, [UIElement](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/UIElement/UIElement.tsx) also looks up the selected payment method in the response. A nonblank merchant `disclaimerMessage.message` takes precedence. If it is absent or whitespace only, the [mapper](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/DisclaimerMessage/utils.ts) reads flat strings from the payment method's `configuration`. It selects one object, not a field-by-field merge.

For example, given this illustrative fragment of a `/paymentMethods` response:

```json
{
  "configuration": {
    "disclaimerMessage": "By continuing you agree to %{terms}.",
    "disclaimerLinkText": "the terms",
    "disclaimerLink": "https://merchant.example/terms"
  }
}
```

- No local message, or `disclaimerMessage: { message: " " }`: the backend message can appear above the SDK button with a link.
- `disclaimerMessage: { message: "Payment is due today." }`: only the local message is used. Backend link fields are not inherited.
- A valid link label without a URL becomes text; a slot without a label is removed. For links actually interpolated, the [renderer](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/DisclaimerMessage/DisclaimerMessage.tsx) uses the [URL helper](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/utils/isValidURL.ts) with its HTTPS-only default. A single invalid URL suppresses the whole label content. This differs from the explicit HTTP opt-in for 6.50.0 Donation and Voucher links. URL failure does not trigger another message selection.

### Where the notice appears

- The shared [PayButton](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/PayButton/PayButton.tsx) renders the disclaimer outside the button visibility check and adds its ID to the SDK button's accessible description. `showPayButton: false` therefore hides the button, not the notice, when that renderer is mounted. Custom buttons need their own association. The [configuration contract](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/UIElement/types.ts) excludes branded PayPal, Apple Pay, Google Pay, Amazon Pay and Cash App Pay buttons.
- [Card](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-1bff093/files/packages/lib/src/components/Card/Card.tsx) passes the message through the [Card wrapper](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-1bff093/files/packages/lib/src/components/Card/components/ClickToPayWrapper.tsx); [standalone Click to Pay](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/ClickToPay/ClickToPay.tsx) passes it directly to the [provider](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/ClickToPay/context/ClickToPayProvider.tsx). [CtPCards](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/ClickToPay/components/CtPCards/CtPCards.tsx) reads the context and shows the message with its own Pay button in the card selection view. It does not pass the parent's `showPayButton` flag. Do not assume a custom Card button hides the Click to Pay control. This changes display, not shopper eligibility, consent collection or the submitted payment data. See [[adyen-web-disclaimers]].
- The [BECS entry form](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/BECS/components/BECSComponent.tsx) now embeds the [fixed agreement URL](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/BECS/constants.ts) in the translated mandate above Confirm. The result screen already linked the agreement in 6.50.0. This form link does not depend on the response disclaimer. Check custom translations; the complete locale set was not audited. See [[adyen-becs-direct-debit]].
- [Pay button styles](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/Button/Button.scss) allow a centered label to wrap and the button to grow above its former fixed height. Test long translations in narrow layouts and remove fixed-height overrides that clip a second line. Runtime dependency pins are unchanged.

> [!warning] Contradiction
> The [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.51.0/2026-12-27/release-notes.md) describe Stylelint 18.0.0. The tagged [library manifest](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-1bff093/files/packages/lib/package.json) pins `stylelint` 18.1.0 and `stylelint-config-standard-scss` 18.0.0. Use the manifest for the development dependencies. Neither change is a checkout runtime upgrade.

### 6.51.0 grounding

- `const disclaimerMessage = hasDisclaimerMessage(finalProps.disclaimerMessage) ? finalProps.disclaimerMessage : configurationDisclaimer;` ([UIElement.tsx:164](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/UIElement/UIElement.tsx#L164)).
- `disclaimerMessage={disclaimerMessage}` ([CtPCards.tsx:124](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/ClickToPay/components/CtPCards/CtPCards.tsx#L124)).
- `const validUrls = urls.every(url => typeof url === 'string' && isValidHttpUrl(url));` ([DisclaimerMessage.tsx:42](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/DisclaimerMessage/DisclaimerMessage.tsx#L42)).
- `urls={[BECS_SERVICE_AGREEMENT_URL]}` ([BECSComponent.tsx:141](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/BECS/components/BECSComponent.tsx#L141)).
- `"stylelint": "18.1.0",` ([package.json:132](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-1bff093/files/packages/lib/package.json#L132)).

## Raw sources

- 6.51.0 evidence: [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-1bff093/manifest.json), [release record](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.51.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.51.0/2026-12-27/release-notes.md), [16 supplemental files](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/manifest.json), [attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-afb9d3a0e05c1d628625/attachment.json), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.50.0--6.51.0/comparison.json), [patch](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.50.0--6.51.0/diff.patch).

- 6.50.0 evidence: [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-b564e6a/manifest.json), [release record](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.50.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.50.0/2026-12-27/release-notes.md), [32 supplemental files](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/manifest.json), [attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-d0fb0fe98867ea06ed23/attachment.json), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.49.0--6.50.0/comparison.json), [patch](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.49.0--6.50.0/diff.patch).

- 6.49.0 evidence: [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-05-75f5e71/manifest.json), [release manifest](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.49.0/2026-12-05/manifest.json), [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.49.0/2026-12-05/release-notes.md), [eight-file supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-12-05-75f5e71-eca246cf/manifest.json), [attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-8de73c4b19aad005bc70/attachment.json), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.48.1--6.49.0/comparison.json).

- [6.48.1 snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-6ccc03f/manifest.json), [release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.1/2026-11-08/manifest.json) and [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.1/2026-11-08/release-notes.md)
- [6.48.1 constants supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-6ccc03f-543c5280/manifest.json) and [work-item attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-63a67800194fcf63cd6f/attachment.json)
- [6.48.0 to 6.48.1 comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.48.0--6.48.1/comparison.json), [retained patch](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.48.0--6.48.1/diff.patch) and [package metadata](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-6ccc03f/files/packages/lib/package.json)

- [6.48.0 snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/manifest.json), [release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.0/2026-11-08/manifest.json) and [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.0/2026-11-08/release-notes.md)
- [6.48.0 five-file supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-a05c118-97e12dcc/manifest.json) and [work-item attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-7af6b1df429e8b0d75bf/attachment.json)
- [6.47.0 to 6.48.0 comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.47.0--6.48.0/comparison.json) and [retained patch](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.47.0--6.48.0/diff.patch)
- [Core review flow](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/core/core.ts), [callback contract](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/core/types.ts), [global payload types](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/types/global-types.ts) and [Session storage/refresh](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/core/CheckoutSession/CheckoutSession.ts)
- [Challenge execution](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/components/ThreeDS2/components/Challenge/DoChallenge3DS2.tsx), [fingerprint execution](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/components/ThreeDS2/components/DeviceFingerprint/DoFingerprint3DS2.tsx) and [Drop-in stories](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/components/Dropin/stories/dropin/Dropin.stories.tsx)
- [Secured-field message dispatch](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-a05c118-97e12dcc/files/packages/lib/src/components/internal/SecuredFields/lib/securedField/SecuredField.ts), [iframe configuration](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-a05c118-97e12dcc/files/packages/lib/src/components/internal/SecuredFields/lib/CSF/extensions/handleConfig.ts) and [analytics error codes](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/files/packages/lib/src/core/Analytics/events/AnalyticsErrorEvent.ts)

- [6.47.0 snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/manifest.json)
- [6.47.0 release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.47.0/2026-10-19/manifest.json)
- [6.47.0 release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.47.0/2026-10-19/release-notes.md)
- [6.46.0 to 6.47.0 comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.46.0--6.47.0/comparison.json)

- [6.46.0 snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/manifest.json)
- [6.46.0 seven-file supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-10-02-d77a5f7-8f8a28a7/manifest.json)
- [6.46.0 release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.46.0/2026-10-02/manifest.json)
- [6.46.0 release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.46.0/2026-10-02/release-notes.md)
- [6.45.2 to 6.46.0 comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.45.2--6.46.0/comparison.json)

- [6.45.2 snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-386715e/manifest.json)
- [6.45.2 supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-22-386715e-542cc72c/manifest.json)
- [6.45.2 release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.2/2026-09-22/manifest.json)
- [6.45.2 release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.2/2026-09-22/release-notes.md)
- [6.45.1 to 6.45.2 comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.45.1--6.45.2/comparison.json)

- [6.45.1 snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-0d1e033/manifest.json)
- [6.45.1 supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-22-0d1e033-6cf5ddf4/manifest.json)
- [6.45.1 release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.1/2026-09-22/manifest.json)
- [6.45.1 release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.1/2026-09-22/release-notes.md)
- [6.45.0 to 6.45.1 comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.45.0--6.45.1/comparison.json)

- [6.45.0 snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-b29934f/manifest.json)
- [6.45.0 supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/manifest.json)
- [6.45.0 release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.0/2026-09-14/manifest.json)
- [6.45.0 release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.0/2026-09-14/release-notes.md)
- [6.44.0 to 6.45.0 comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.44.0--6.45.0/comparison.json)

- [6.44.0 snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-f10995d/manifest.json)
- [6.44.0 supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-f10995d-55e9e1ba/manifest.json)
- [6.44.0 release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.44.0/2026-09-14/manifest.json)
- [6.44.0 release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.44.0/2026-09-14/release-notes.md)
- [6.43.0 to 6.44.0 comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.43.0--6.44.0/comparison.json)

- [6.43.0 snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-b989173/manifest.json)
- [6.43.0 supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/manifest.json)
- [6.43.0 release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.43.0/2026-09-14/manifest.json)
- [6.43.0 release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.43.0/2026-09-14/release-notes.md)
- [6.42.0 to 6.43.0 comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.42.0--6.43.0/comparison.json)

- Current snapshot manifest: `raw/github/adyen/adyen-web/snapshots/2026-08-09-1e157f8/manifest.json`
- `6.42.0` release manifest: `raw/github/adyen/adyen-web/releases/adyen-web/6.42.0/2026-08-09/manifest.json`
- `6.42.0` release notes: `raw/github/adyen/adyen-web/releases/adyen-web/6.42.0/2026-08-09/release-notes.md`
- `6.41.1` to `6.42.0` comparison: `tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.41.1--6.42.0/comparison.md`
- `6.42.0` source supplement: `raw/github/adyen/adyen-web/supplements/2026-08-09-1e157f8-b6a47e83/manifest.json`
- Current snapshot manifest: `raw/github/adyen/adyen-web/snapshots/2026-08-09-c98ea8a/manifest.json`
- `6.41.1` release manifest: `raw/github/adyen/adyen-web/releases/adyen-web/6.41.1/2026-08-09/manifest.json`
- `6.41.1` release notes: `raw/github/adyen/adyen-web/releases/adyen-web/6.41.1/2026-08-09/release-notes.md`
- `6.41.0` to `6.41.1` comparison: `tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.41.0--6.41.1/comparison.md`
- `6.41.1` source supplement: `raw/github/adyen/adyen-web/supplements/2026-08-09-c98ea8a-4b5b69c5/manifest.json`
- Snapshot manifest: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/manifest.json`
- Release manifest: `raw/github/adyen/adyen-web/releases/adyen-web/6.41.0/2026-07-26/manifest.json`
- Release notes: `raw/github/adyen/adyen-web/releases/adyen-web/6.41.0/2026-07-26/release-notes.md`
- README: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/README.md`
- Core: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/core/core.ts`
- Drop-in: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/Dropin/`
- Card: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/Card/`
- 3DS2: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/ThreeDS2/`
- Analytics: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/core/Analytics/`
