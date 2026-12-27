---
title: "GitHub: paypal/paypal-messaging-components"
type: source
date_ingested: 2026-08-29
date_updated: 2026-12-27
original_format: github-repo
raw_files:
  - "github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-12-13-0fc759a/manifest.json"
  - "github/paypal/paypal-messaging-components/supplements/2026-12-13-0fc759a-e5f0d820/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-11-29-8ebcac2/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-25-f1092bb/manifest.json"
  - "github/paypal/paypal-messaging-components/supplements/2026-10-25-f1092bb-8f31dd39/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-25-a85a51e/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/manifest.json"
  - "github/paypal/paypal-messaging-components/supplements/2026-09-20-39769bc-70608700/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/manifest.json"
tags: [paypal, pay-later, paypal-credit, messaging, javascript, github-repository]
---

## Overview

`paypal/paypal-messaging-components` implements PayPal Credit and Pay Later promotional messaging for merchant websites. This cumulative page begins with package-qualified baseline `@paypal/messaging-components@1.95.1` at exact SHA `2bdaf940cdb0dcd29a8a3bc992eea975798d6d00`.

The latest locally ingested release here is `@paypal/messaging-components@1.101.0`, released October 22, 2026, at `f1092bb9c89377399bed184a786fde81bfa8b901`. It adds TikTok PayLater information sections, with an approved exact-SHA component/style supplement. The `1.95.1` baseline and all intervening release history below remain preserved. This is not a live upstream-latest or hosted-rollout assertion.

Separately, the unreleased `develop` checkpoint `default-branch@b0a201e`, exact SHA `b0a201e92d95a384c2af1ceb9ab25583a0fc4df9`, was delta ingested on November 3, 2026. It forwards prequalification payer context and changes modal presentment/content; unchanged package metadata and changelog do not establish a new release.

The November 29 delta adds a second unreleased checkpoint, `default-branch@8ebcac2`, for message-refresh context, UK responsive rendering and modal logo markup. It does not replace the released `1.101.0` or prior unreleased evidence.

The December 13 delta adds unreleased `default-branch@0fc759a` for per-offer APR disclosure, inline prequalification and authored US messaging copy. It does not change the release baseline.

The December 27 delta adds `default-branch@95a481d` for German long-term offer labels and editing amounts with a currency suffix. This is unreleased `develop` evidence, separate from `@paypal/messaging-components@1.101.0`.

Repository: <https://github.com/paypal/paypal-messaging-components>

## Evidence Boundary

- This repository establishes browser message rendering, modal behavior, merchant-facing options, server rendering, and package changes. It does not establish live merchant enablement, buyer qualification, regional rollout, or transaction eligibility.
- Messages promote financing products and open PayPal-hosted explanatory or application content. Checkout payment execution remains owned by separate checkout integrations.
- The initial capsule retains all 667 policy-selected source files. It excludes tests, so implementation branches are source evidence rather than proof of runtime test results.
- `@paypal/sdk-release@5.0.569` independently pins Messaging Components `1.94.0`. The direct `1.95.1` release here is newer; the two records describe different package/version boundaries and are not contradictory.
- Venmo logo support in the v2 renderer means that PayPal-supplied message content can render the brand asset. It does not establish Venmo checkout, Venmo Pay Later, or merchant eligibility.

## Grounding Excerpts

> "A messaging component allowing easy integration of PayPal Credit Messages onto your site."
>
> `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/README.md:7`

> "PayPal messaging library for integrating PayPal Credit messaging on merchant websites"
>
> `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/package.json:4`

> `render: (selector = '[data-pp-message]') => {`
>
> `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/src/library/controllers/message/interface.js:42-44`

> `offers.filter(offer => offer.meta.qualifying === 'true')`
>
> `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/src/components/modal/v2/parts/TermsTable.jsx:58-68`

> "guard against null target window in modal sendEvent"
>
> `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/CHANGELOG.md:9`

## Merchant Integration Surface

The package publishes `dist/messaging.js` as its main entry and retains `src/library`, `src/utils`, the distribution bundle, `__sdk__.js`, and `globals.js` as package files. It supports SDK, standalone, standalone-modal, and server-rendering build targets.

The public browser entry is `Messages(options).render(selector)`. The selector defaults to `[data-pp-message]`; a selector can also be an element or element array. Configuration is merged in this order:

1. global SDK or standalone configuration;
2. JavaScript options passed to `Messages()`; and
3. inline `data-pp-*` attributes on the message container.

Inline placement is normalized to `pageType`. Material options include account/client identity, merchant and customer IDs, amount, currency, page type, style, preferred offer, buyer country, language/locale, channel, contextual components, CSP nonce, feature flags, and render/click/apply callbacks.

The library auto-renders new `[data-pp-message]` elements inserted into the DOM. It also observes later `data-pp-*` changes and updates existing Zoid component props rather than always creating another iframe. Multiple containers are rendered serially enough to prioritize the first, with idle-callback or timed scheduling for later placements.

## Message And Modal Lifecycle

Each message is a Zoid component restricted to a PayPal domain and rendered in an iframe. The component fetches PayPal message markup, applies responsive text or flex presentation, reports render and visibility telemetry, and hides content that cannot meet the returned minimum dimensions.

When an account is available, the message receives a modal controller. A click can open PayPal-hosted offer detail, calculator, prequalification, or product-list content. The modal overlays the top-level merchant page, manages focus and viewport scrolling, supports Escape and close actions, and uses a popup when the component is already inside another iframe. Native-webview callback handlers and a controlled PayPal-domain popup path are also present.

The modal supports short-term installments, long-term monthly offers, Pay in 1, no-interest PayPal Credit, and product-list views. Content and country determine which view appears; source-level view presence is not proof that a given buyer or merchant receives the offer.

## Rendering And Style Contracts

Message presentation supports text, flex, and legacy custom layouts. Text options include logo type/position, color, size, alignment, and custom fonts. Flex options include color themes and `1x1`, `1x4`, `8x1`, and `20x1` ratios with responsive parent sizing.

The newer v2 server renderer maps legacy logo inputs to wordmark, monogram, inline, or text presentation and renders PayPal, PayPal Credit, and Venmo assets locally. Unknown image blocks fall back to the PayPal-supplied source URL. It supports both text and flex content blocks but explicitly defers several v6-parity behaviors, including text-variable placeholders and some card-offer logo overrides.

## `1.95.1` Offer Processing

The `1.95.1` release is a focused modal-correctness update:

- filter offers to `meta.qualifying === 'true'` before display and sorting;
- convert `total_payments` to a number and avoid ordering malformed values;
- use explicit ascending term order for US, ES, IT, and CA;
- use explicit descending term order for AT, DE, and FR;
- fall back to the default APR disclaimer when a term-specific disclaimer is absent; and
- guard modal event delivery when the target window is null.

These fixes affect how already-returned financing offers are presented. They do not change the upstream qualification decision or prove new product availability.

## `1.96.0` Accessibility And Content Delta

Compared with `1.95.1`, the retained capsule adds 41 files and modifies 25, with no removals and 642 unchanged files. Ingest used the user's one-time focused-reading exception: changed implementation/content and affected prior versions read completely; unchanged changelog history and manifest inventories checked mechanically. This is not a new full-repository baseline.

### Calculator And Financing Plans

- `Calculator.jsx` distinguishes input errors from the generic request error. For a non-generic error after an initial amount or input use, it sets `aria-invalid="true"`, gives the error `id="purchase-amount-error"`, and links the input with `aria-describedby`. The visual warning uses the separate entered-amount condition; a generic request error no longer activates that input warning treatment.
- An empty US input receives the formatted placeholder as its accessible name. The existing required attribute and polite error region remain.
- A `role="status"` region reports `loadingLabel` while loading, defaulting to `Loading financing options`; the results region adds `aria-busy`. Sixteen existing modal JSONs add localized `loadingLabel` values without changing their other content.
- Both accordion and card loading shimmers add `aria-hidden="true"`. `OfferCard.jsx` changes the financing-plan title from `<strong>` to `<h4>`.

Exact new calculator attributes, shown as an excerpt rather than a standalone merchant component:

```jsx
aria-label={country === 'US' && displayValue === '' ? formattedInputPlaceholder : undefined}
aria-invalid={hasInputError ? 'true' : undefined}
aria-describedby={hasInputError ? 'purchase-amount-error' : undefined}
```

The legacy message renderer now pairs its logo with `<span className="sr-only">{brandName}</span>`. It chooses `PayPal Credit` for `PAYPAL_CREDIT_NO_INTEREST`, otherwise `PayPal`. The visual logo wrapper itself remains hidden from assistive technology. This describes that renderer branch, not every custom layout or the separate v2 renderer.

These changes establish authored semantics, not verified screen-reader or visual behavior. Upstream modal SCSS and tests are excluded from the capsule; no reduced-motion or visual-parity conclusion is made.

### Apple Wallet-Named Modal Content

Two new US PL2GO JSONs supply long- and short-term content:

- `apple_wallet_long_term.json`: Pay Monthly copy describing application, a single-use virtual card and monthly installments. It is byte-identical to this release's existing `pl2go_long_term.json`.
- `apple_wallet_short_term.json`: Pay in 4 copy describing application, a single-use virtual card and payments today and at two-, four- and six-week intervals.

These are promotional/modal content records. They do not show merchant Apple Pay integration methods, wallet provisioning, transaction execution, enrollment or current availability. Country, rate and eligibility wording in raw content must not be promoted to current commercial guidance without the relevant official authority.

### V2 Development Evidence And Layout

The new `content/messages/v2/` directory contains 38 JSON fixtures plus a README for AU, DE, ES, FR, GB, IT and US message cases. The README calls them `representative CPS v2 message content fixtures`; the content covers text, images, variable placeholders and links. This does not prove production support for every fixture's product or legal copy.

Demo documentation adds `features=useRenderV2Message` to exercise the v2 renderer on the standalone page. Package scripts add `dev:v2-comparison` and v2-specific test commands, but their supporting demo/script/test files are outside this capsule, so this ingest does not claim a runnable or tested local demo. V2 flex styling changes `.pp-message.pp-flex` height from `100%` to `100vh`, referencing the rendering document's viewport rather than guaranteeing merchant-page sizing.

No merchant public-API migration is identified in the retained delta. Runtime dependencies are unchanged. The development dependency `jest-image-snapshot` is pinned from `^6.5.2` to `6.5.2`; an empty generated dependency-change list must not be read as proof that every dependency field is unchanged.

## `1.97.0` Page Type, Disclosures And Layout

Compared with `1.96.0`, the retained snapshot has 2 added and 55 modified files, no removals and 653 unchanged files. The user approved **full additive ingest** because of the incompatible page-type enum change below, overriding the generated delta recommendation. The separate, one-time focused-reading approval covers complete changed implementation/content and affected prior versions, with unchanged history and inventories checked mechanically. Two approved exact-SHA supplemental files complete the disclosure component evidence; neither the original snapshot nor future collection policy was changed.

### Page-Type Migration

The message validator replaces `view-edit-fi` with `view-edit-funding-instrument`. At `1.97.0`, the old value logs `invalid_option_value` and returns `undefined`; there is no old-to-new alias and no throw in this validation branch. The message component uses that validator for its `page_type` query parameter.

```js
// Version-qualified options excerpt, not a complete checkout integration.
const previousOptions = { pageType: "view-edit-fi" }; // 1.96.0
const updatedOptions = { pageType: "view-edit-funding-instrument" }; // 1.97.0
```

Only consumers using that old enum value need this rename. This does not imply that all message rendering or checkout fails. The packet's empty public-API-change list missed this runtime enum change; the manual finding takes precedence for the approved ingest mode.

### Inline Disclosure And Native Callback

Both US Apple Wallet-named PL2GO JSONs now set `meta.useInlineDisclosure` to the **string** `"true"`. The short-term JSON also changes the New Mexico disclosure link from `/us/webapps/mpp/campaigns/newmexicodisclosure` to `/us/digital-wallet/new-mexico-disclosure` on `www.paypal.com`.

For array-based link content, `InlineLinks.jsx` checks whether **any supplied view** has that string flag, not only the active view. If so, it prevents navigation and opens the disclosure state; otherwise it retains the normal browser link action. Its non-array HTML-content branch is unchanged. Every array-link callback now includes the original URL alongside the link name and source.

```jsx
// Exact excerpts from the retained implementation and approved supplement.
if (shouldUseInlineDisclosure(views)) {
    event.preventDefault();
    openDisclosure(linkUrl);
}
// BodyContent renders this when disclosureUrl is set:
<Disclosure url={disclosureUrl} onBack={closeDisclosure} />
// Disclosure renders the external document:
<iframe className="disclosure-view__frame" src={url} title={backButtonLabel} />
```

`DisclosureViewProvider` stores the URL; Back clears it. Its formatter replaces the origin of HTTPS URLs whose hostname is exactly `paypal.com` or `www.paypal.com` with `getPayPalDomain()`, preserving path, query and fragment. Other URLs and parsing failures are returned unchanged. This formatter is **not a URL-rejection allowlist**. The domain helper is environment-aware and can delegate to the SDK.

The supplemental `Disclosure.jsx` renders a dialog wrapper, Back button and iframe; `_disclosure.scss` defines a fixed, inset-zero overlay with z-index 1002 and a flex-filling frame. The default button label and iframe title are `Back`. The component itself contains no explicit iframe sandbox, load-error handling or focus-management code. The existing link aria-label fallback still says `opens new tab`, even when the click is intercepted for inline display. These are source-level limitations to verify, not a browser or assistive-technology test result. The stylesheet aggregation file remains uncollected, so this evidence does not prove build wiring or deployed styling.

In the non-embedded native-webview setup, `onClick` now forwards `url` to the existing iOS/Android callback handler. A native host can consume it, but this repository change does not implement or prove that host's half-sheet presentation. None of these changes establishes merchant Apple Pay checkout, wallet provisioning or eligibility.

### Spain And Italy Warning Layouts

Seven ES and seven IT message JSONs add a `large` disclaimer. The respective wording is:

- ES: “Atención, un crédito puede tener un coste y debe ser devuelto.”
- IT: “Attenzione! Prendere in prestito denaro comporta dei costi.”

Locale mutations include that disclaimer in text/flex presentation and change wrapping and logo breakpoints. The new `disclaimerWrap()` helper sets normal wrapping and an inline-block minimum width for the large disclaimer below a configured breakpoint. Text CSS renders it with normal weight, no underline and normal whitespace.

Flex changes are substantial, not copy-only: for example, the base `1x1` headline rules change from 10vw to 5vw in ES and from 10vw to 6vw in IT, with further width-dependent rules. The IT `20x1` rule at widths up to 350px uses 5px for headline and warning text; ES `6x1` includes a `margin-right: none` declaration. Small-size readability and layout therefore remain explicit visual-QA questions, not assumed improvements. The release labels this work CCDII/CCD2, but this ingest makes no legal-compliance conclusion or qualification-rule claim.

### V2 Default And Other Changes

V2 `styles.js` changes its default font size from 14 to 12, and `validOptions.js` makes 12 the first/default text size. `validateStyle.js` uses that first value for missing or invalid input. Explicit valid sizes 10 through 16 remain accepted, including 14; this is not a forced change to every customized message or the legacy renderer.

The package manifest changes only the version. Demo account edits format commented examples; they do not enable new accounts. No upstream build, browser, native-host, visual or production test was run for this ingest.

## `1.98.0` Canadian Presentment, Credit Warnings And Modal Navigation

Compared with `1.97.0`, the capsule adds 16 files and modifies 133, with no removals and 577 unchanged files. Full additive mode follows the reviewed capsule-budget change from 720 to 760 files; that does not itself indicate a breaking payment API. Under the item-specific focused-reading exception, all changed current implementation/content and affected prior files were read completely, along with the new changelog section and full comparison; unchanged inventories/history were checked mechanically. The snapshot retains 726 files, not the entire upstream repository.

### Canadian Bilingual Long-Term Presentment

The CA dispatcher adds `PLLT_MQ_GZ` and `PLLT_NQ_GZ`, selecting new qualified/non-qualified long-term mutation modules instead of the prior generic fallback. Four new English/French message JSONs supply long-term headlines, while the modules handle text/flex layouts, bilingual breaks, logo variants and ratio-specific punctuation. This chooses the supplied message's presentation; it does not decide buyer qualification.

New English/French long-term modal and product-list JSONs expand the content. The product list describes Pay in 4 and monthly financing with merchant/consumer eligibility qualifications. Long-term checkout (`xo`) offer JSONs are also new. Existing Canadian short-term and French checkout content is revised, so this is not the first Canadian localization or first French Canadian support.

Calculator formatting changes English `$<value>` to `$<value> CAD` and French `<value> $ CAD` to `<value> $ CA`. Language now passes through `TermsTable` to `OfferCard`; for CA interest/total amounts, English appends `CAD` and French replaces a trailing `$` with `$ CA`. Other countries and falsey values keep the prior branch. This is scoped display formatting, not a general currency parser.

Ordinary long-term threshold errors now give a purchase-range instruction for both below/above-range cases; checkout variants retain separate lower/upper instructions. French Canadian labels change to `Payer par mois` and `TAP`. Revised nonzero-rate disclaimer copy adds Quebec/Newfoundland-specific wording. These are authored `1.98.0` content findings, not verified current financing terms, legal guidance or product availability. Qualifying-offer filtering and term sorting remain unchanged.

### FR, AT And DE Credit Warnings

Five FR message JSONs and sixteen each for AT and DE add a `large` credit-warning disclaimer. FR warns about repayment/borrowing cost; AT/DE use borrowing-cost warnings for generic/interest-bearing content and late-payment-cost warnings for zero-interest/Pay in 30 content. Mutations put `large` before the default link and, for cross-border variants, the existing extra account disclaimer. That account disclaimer remains.

New AT/DE text CSS applies normal weight, no underline and normal wrapping; it explicitly styles `extra` because inserting `large` moves it out of the first-of-type position. FR uses the new `disclaimerSpanWrap()` to allow the first multi-span warning to wrap separately from the following link. The existing `disclaimerWrap()` changes from fixed-minimum-width warning treatment to restoring inline messaging and span wrapping below the breakpoint. Its older behavior remains recorded in `1.97.0` above.

Flex changes affect headlines, logos, warning sizes and placement across square, tall and wide banners. For example, AT/DE GPL square warnings use a base 5.5vw rule, narrow 150px rules use a 6.5px disclaimer, and 20x1 rules up to 650px use 1vw warning text. Internal `6x1` CSS is a mobile base, not a new public ratio. Narrow-container readability needs runtime QA; release CCD2 wording does not establish legal compliance.

FR long-term, short-term and product-list views conditionally render supplied `creditWarning`; short-term English/French content supplies it. FR modal disclosures remove explicit French-account-required wording and revise links/provider text while retaining resident/approval qualifications. Product-list copy adds creditworthiness and market-dependent cross-border wording. Copy changes alone establish neither relaxed account requirements nor cross-border entitlement.

### Modal Navigation And Country Class

The forward-Tab wrap branch now requires `!e.shiftKey`; previously it could run when Shift+Tab was pressed from the last tabbable element. This is a source-level correction, not complete keyboard/screen-reader accessibility proof. `BodyContent` appends a lowercased country class to its content container. The excluded modal stylesheet aggregation prevents a claim about a specific resulting modal color, especially because release history includes a removal and revert.

Version-qualified implementation excerpts, not merchant integration code:

```jsx
// 1.98.0 forward-wrap condition; Shift+Tab no longer enters this branch.
} else if (!e.shiftKey && document.activeElement === tabArray[tabArray.length - 1]) {
```

```js
// 1.98.0 CA dispatch; the prior version used the generic fallback for these IDs.
case 'PLLT_MQ_GZ':
    return longTermQ[type];
case 'PLLT_NQ_GZ':
    return longTermNQ[type];
```

### Grounding And Scope

Five exact excerpts from the `2026-10-04-a639ec7/files/` snapshot:

- `src/components/modal/v2/lib/utils.js:101`: `} else if (!e.shiftKey && document.activeElement === tabArray[tabArray.length - 1]) {`
- `src/components/modal/v2/parts/BodyContent.jsx:93`: `const countryClassName = country?.toLowerCase();`
- `content/modals/FR/short_term_en.json:49`: `"creditWarning": "Caution! A credit costs money and must be repaid.",`
- `src/server/locale/CA/mutations/index.js:11-12`: `case 'PLLT_MQ_GZ':` followed by `return longTermQ[type];`
- `src/server/message/mediaQueries.js:222`: ``return `.message__disclaimer > span.multi:first-of-type { white-space: normal; }`;``

No detected public API or dependency change: `package.json` changes only its version; Puppeteer is already `^25.3.0` in the prior snapshot. Commented demo accounts do not enable production accounts. This is not `paypal-js`, its React wrapper or checkout orchestration, and the release does not establish a new saved-payment/token contract. No build, browser, visual, screen-reader or payment test was run.

## `1.99.0` Prequalification Amount And Accessibility

Delta-ingested 2026-10-15 after `1.98.0`, at SHA `6c5b6649b08abbfd47e9e35029823bc278b4bb74`. Eleven retained files are modified, none added/removed, and 715 unchanged; the snapshot retains 726 files. Under this item's approved focused-reading method, changed implementation and affected prior code were read completely; unchanged cumulative changelog history and manifest/packet inventories were verified mechanically. No upstream code was executed.

### Prequalification Amount Forwarding

Both short- and long-term views now pass `{ offer: product, amount }` to the existing `usePrequalification()` hook. The amount comes from `useXProps()`: this change is not a new read of calculator-local `displayValue`. The unchanged hook calls `onClick({ linkName: clickTitle })` when supplied, then invokes `openPrequalification(queryParams)`.

The redirect helper adds `amount` alongside `offer` to the existing tokenized prequalification URL. It omits undefined, null and empty-string values and URL-encodes included values; numeric zero is not filtered out by that predicate. Token generation, the configured endpoint and `window.location.assign()` navigation remain unchanged. This adds context to an existing prequalification flow; it is not the first prequalification support, a financing approval, a new checkout payment API or a React wrapper feature.

```js
// Internal implementation excerpt, not a public merchant integration method.
const handlePrequalification = usePrequalification(spendingPowerClickTitle, onClick, {
    offer: product,
    amount
});
// openPrequalification now builds its optional query from both fields:
const query = Object.entries({ offer, amount })
    .filter(([, val]) => typeof val !== 'undefined' && val !== null && val !== '')
    .map(([key, val]) => `${key}=${encodeURIComponent(val)}`)
    .join('&');
```

### Labels And Headings

`Calculator.jsx` replaces its title h3 with a `label htmlFor="purchase-amount"`. Its former input label becomes an `aria-hidden="true"` span that always renders `inputLabel`, and the US empty-input placeholder `aria-label` branch is removed. The actual placeholder, invalid/described-by/required attributes, error region and loading/busy announcements remain. This supersedes the empty-US-input naming behavior recorded for `1.96.0`, without deleting that historical behavior.

`OfferCard.jsx` changes its plan heading from h4 to h3, superseding the earlier h4. Both header components remove `aria-keyshortcuts="escape"` from the close button; their accessible labels and close click handlers are unchanged. Removal of shortcut metadata alone does not establish removal of Escape-key handling elsewhere. These are authored accessibility semantics, not independently tested VoiceOver outcomes.

### Legacy Disclaimer Deduplication

The legacy message renderer enables the new `deduplicate` prop only for its disclaimer `MutatedText` call. The default is false; headline/subheadline calls and the custom-renderer branch are not switched to this new behavior, and this is not the separate v2 message renderer.

Options are resolved to content-entry indices through `getDataByTag()`, whose existing lookup tries an exact tag, then the prefix before a dot, then `default`, and returns an empty string for no match. Deduplication groups by resolved entry index, drops unmatched options, keeps the first option unless a later exact tag replaces a fallback, and renders retained options in their original relative order. It does not compare text strings or collapse identical text in distinct content entries. Currency formatting and text rendering after selection remain unchanged.

### Grounding And Limits

Five exact excerpts from `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/`:

- `src/components/modal/v2/lib/utils.js:160`: `const query = Object.entries({ offer, amount })`
- `src/components/modal/v2/parts/Calculator.jsx:212`: ``<label htmlFor="purchase-amount" className={`title ${cta ? 'checkout-title' : ''}`}>``
- `src/components/modal/v2/parts/OfferCard.jsx:28`: `<h3`
- `src/server/message/index.jsx:152`: `<MutatedText tagData={markup.disclaimer} options={mutationRules.disclaimer} deduplicate />`
- `src/server/message/parts/MutatedText.jsx:36`: `if (!previous || (resolved.exact && !previous.exact)) {`

The package manifest changes only its version; dependencies and scripts are unchanged. All 120 upstream changes have dispositions: 11 retained and 109 policy-excluded. Those exclusions include generated distributions, tests/snapshots and two modal SCSS files (`_calculator.scss` and NoInterest `styles.scss`), so visual parity and distributed/hosted behavior are not established. No browser, VoiceOver, visual, build or payment test was run. No merchant API migration, new eligibility, financing terms or current market availability is established by this delta.

Assembly `@paypal/sdk-release@5.0.582` independently pins this exact component version; this ingest closes its earlier component-reading gap, not proof of deployment. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

## `1.99.1` Credit Warnings, Tile Markup And Apple-Wallet Copy

Delta ingested 2026-10-25 after `1.99.0`, SHA `a85a51e837f8e4cccaacb5519a30b255285ea4ec`: 15 retained files modified, 711 unchanged, no additions/removals. Package changes only its version; dependencies and scripts are unchanged.

AT/DE Pay Monthly, Pay in 30 and product-list content adds PayPal attribution and credit warnings, simplifies disclosures and revises terms-link labels. Austrian Pay Monthly disclosure values change from strings to link-bearing arrays. Removed local-account/SEPA-required wording and APR detail are copy changes, not evidence that eligibility or financing rules changed. PayIn1 now conditionally renders supplied `creditWarning` and adds the `pay-in-1` disclosure class; navigation and CTA handlers are unchanged.

Tile removes the explicit header/body `aria-label` and removes `aria-hidden="true"` from its text column, exposing the visible header/body for accessible-name computation. The button type, view navigation and click callback are unchanged. This is authored semantic evidence, not a tested screen-reader result.

The two US Apple-wallet PL2GO content records replace broad shopping wording with single-purchase in-store/online wording, explicitly mention adding an approved single-use virtual card to a digital wallet, and use Apple-BNPL-specific disclosure links. Existing inline-disclosure and dark-mode flags remain; no merchant Apple Pay API, provisioning method or new payment execution is established.

Grounding in this snapshot's `files/`: `Tile.jsx` at `src/components/modal/v2/parts/` contains `<div className="tile__col">`; PayIn1 `Content.jsx` contains `creditWarning &&`; `content/modals/DE/long_term_en.json` contains `"creditWarning": "Caution! Borrowing money costs money.",`; Apple short-term content contains `"Use for a single purchase in-store or online.",`.

Evidence: [snapshot](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-a85a51e/manifest.json), [release](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.99.1/2026-10-25/manifest.json), [notes](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.99.1/2026-10-25/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.0--1.99.1/comparison.json), [details](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.0--1.99.1/comparison.md), [patch](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.0--1.99.1/diff.patch). The changed shared modal `_content.scss` remains policy-excluded; no visual, browser, screen-reader, build or hosted-rollout proof is claimed. All earlier history remains above.

## `1.100.0` Inline-Handler Analytics, UK Campaign And Disclosures

Delta ingested 2026-10-25 after `1.99.1`, SHA `ab6c48b676bfdc439cb128f0a36ba920a6cc10d2`: 36 retained files modified, 690 unchanged. Package changes only version; no dependency or script migration is established.

`getInlineOptions()` records nonempty `data-pp-onclick`, `data-pp-onapply` and `data-pp-onrender` values in `inlineExpressionOnclickValue`, `inlineExpressionOnapplyValue` and `inlineExpressionOnrenderValue`, with an `inlineExpression` flag. Existing `new Function(nodeValue)` callback construction is not introduced by this release. The controller forwards these values to message props; each new Zoid prop is optional and `queryParam: false`. On readiness, the component copies them into `trackingDetails.INLINE_EXPRESSION*`, normalizing missing strings to empty strings, and includes trackingDetails through the existing logger meta builder. This establishes source-level logger metadata, not an observed network payload, server retention or privacy-compliance conclusion. Do not treat these fields as a required merchant integration API.

UK Pay in 3/Pay in 30 message and modal content adds a first-use GBP15 cashback campaign. PayIn1/ShortTerm render `cashbackOffer` through existing `InlineLinks` only when supplied; existing CTA/prequalification behavior remains. Detailed copy describes a reward after 35 days, one per customer, a literal end date `07/01/27` or 140,000 redemptions, with external terms. These are versioned content, not verified current offers. GB mutation modules adjust wrap/fallback thresholds and logo placement; flex CSS changes headline/disclaimer sizes and responsive breaks. For example, the square banner uses 5vw at widths of at least 140px; 20x1 warnings/headlines use 1.2vw in narrow branches. No visual/readability result is inferred.

> [!warning] Contradiction
> UK headlines say `Spend £100+ and get £15 cashback`, while detailed modal copy specifies `a purchase of over £100`. Exact GBP100 eligibility is unresolved by this source; do not reconcile it without applicable terms evidence. The US Pay Monthly content adds AZ, MN, NJ and OR to the visible excluded-state list, but its screen-reader expansion omits Minnesota. Preserve both authored versions; do not promote this historical copy to current availability guidance. The same boundaries are recorded in [[paypal-pay-later]].

French Pay Monthly/Pay in 4 disclosures replace URL-shaped link labels with readable localized labels and opening-context labels; French short-term content adds provider attribution. Eight US Pay Monthly content records expand the visible excluded-state list and remove the missed-payment credit-score sentence. Removing a sentence does not prove the underlying eligibility or credit-reporting rule changed. Shared modal `_content.scss` and ShortTerm SCSS changes remain outside the capsule.

Grounding in this snapshot's `files/`: `src/utils/elements.js`, getInlineOptions, contains `expressionStyleHandlerValues[expressionValueKeyByAttribute[attributeName]] = nodeValue;`; `src/library/zoid/message/component.js`, onReady, contains `trackingDetails.INLINE_EXPRESSION = Boolean(inlineExpression);`; ShortTerm `Content.jsx` contains `<InlineLinks text={cashbackOffer} />`; `content/messages/GB/pi30q.json`, headline, contains `Pay in 30 days. New to Pay Later? Spend £100+ and get £15 cashback`.

Evidence: [snapshot](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/manifest.json), [release](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.100.0/2026-10-25/manifest.json), [notes](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.100.0/2026-10-25/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.1--1.100.0/comparison.json), [details](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.1--1.100.0/comparison.md), [patch](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.1--1.100.0/diff.patch). Earlier versions remain preserved; no runtime, payment or hosted-rollout test was run.

## `1.101.0` TikTok Information Sections And Supplemental Rendering Evidence

Delta ingested 2026-10-25 after `1.100.0`, SHA `f1092bb9c89377399bed184a786fde81bfa8b901`: four retained files modified, 722 unchanged. Three approved supplemental files close this release's missing InfoSection/style evidence without modifying the original snapshot or future capsule policy. Package changes only version.

TikTok's US PLHub short-term content adds `spendingPowerSection` and `autopayMethodSection`. Spending-power text describes an estimate based on account data and sometimes bureau data, not a guaranteed credit line, and keeps loan approval separate. Autopay copy describes choosing or updating the repayment method inside the buyer's PayPal account, for one loan or all TikTok PayLater loans. This is explanatory content, not a merchant payment-method editing API. Disclosure text and the New Mexico link are revised; historical content does not establish current eligibility or legal guidance.

ShortTerm renders each information section only if its corresponding content object exists, after offer terms inside the first content column. The supplemented `InfoSection.jsx` renders a wrapper, H2 headline and one paragraph per array element; a non-array `paragraphs` value renders no paragraph list. It inserts paragraph strings with `dangerouslySetInnerHTML` and has no local sanitizer. This establishes a source-level content-trust boundary, not an exploitable vulnerability, accepted arbitrary merchant HTML or runtime security proof. Existing payment/CTA/prequalification handlers are unchanged.

The supplemental stylesheet specifies left alignment, wrapper margin 12px vertically, right padding 24px and left padding 37px under the tablet mixin. Headings are 18px/24px, bold; paragraphs are 14px/20px, with 12px bottom margins except the last. Both use the main text token and white under `.darkMode`. The style entry includes `components/info-section`, and the retained Modal imports that entry and inserts its CSS. Token values, the tablet breakpoint and compiled/hosted appearance remain outside this narrow supplement's proof. The later style entry does not retroactively establish the previously uncollected `1.97.0` aggregation file.

Grounding: supplemented `InfoSection.jsx` contains `<h2 className="info-section__headline">{headline}</h2>` and `dangerouslySetInnerHTML={{ __html: paragraph }}`; supplemented `_info-section.scss` contains `padding-left: 37px;`; supplemented `styles/index.scss` contains `@use 'components/info-section';`; current TikTok content has `"headline": "TikTok Exclusive Spending Power",`.

Evidence: [snapshot](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-f1092bb/manifest.json), [release](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.101.0/2026-10-25/manifest.json), [notes](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.101.0/2026-10-25/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.100.0--1.101.0/comparison.json), [details](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.100.0--1.101.0/comparison.md), [patch](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.100.0--1.101.0/diff.patch), [supplement](raw/github/paypal/paypal-messaging-components/supplements/2026-10-25-f1092bb-8f31dd39/manifest.json), [attachment](tracking/github/repos/paypal/paypal-messaging-components/evidence-attachments/github-68fe35a7162ca6bf6502/attachment.json). Earlier version knowledge and raw evidence remain intact; no upstream build/browser/visual/screen-reader/payment test or hosted rollout was verified.

## Unreleased `default-branch@b0a201e`: Prequalification And Modal Presentment

**Boundary:** released `1.101.0` SHA `f1092bb9c89377399bed184a786fde81bfa8b901` -> untagged `develop` SHA `b0a201e92d95a384c2af1ceb9ab25583a0fc4df9`. Approved delta with focused reading; six retained files modified, 720 unchanged. All six changed files were read fully, including three content JSON files beyond the packet's source selectors. The 58 upstream test changes have explicit policy-excluded dispositions. Package metadata and cumulative raw changelog are byte-identical; `1.101.0` remains the latest locally ingested released package, not a name for this later tree.

### Prequalification Context

Both LongTerm and ShortTerm read `payerId` from `useServerData()` and pass it with `offer: product` and xprops `amount` to the existing prequalification hook. The helper now maps it to snake-case `payer_id` in the redirect query. Existing URL encoding, token creation, click callback and `window.location.assign` behavior remain unchanged; undefined, null and empty-string values are omitted, while numeric zero is retained. This extends the existing prequalification path, not every modal click. The earlier content-fetch helper already used `payer_id`; this is not its first use anywhere in the repository.

```js
const { offer, amount, payerId } = params;
const query = Object.entries({ offer, amount, payer_id: payerId })
    .filter(([, val]) => typeof val !== 'undefined' && val !== null && val !== '')
    .map(([key, val]) => `${key}=${encodeURIComponent(val)}`)
    .join('&');
```

This is internal server-provided context, not a newly documented merchant prop or proof of buyer-identity semantics, authentication, qualification rules, React-wrapper support or checkout execution. Amount continues to come from xprops rather than calculator-local state.

### Schedule Rendering And Content

- The shared ShortTerm fallback becomes `donutTimestamps ?? []`, and the donut row renders only when `elements.length > 0`. Timestamp fallback uses `donutTimestamps?.[index]`. Supplied nonempty schedules still render; this is not a blanket malformed-data validator or a country-coded FR-only branch.
- Both FR short-term JSON variants remove only `donutTimestamps` and `estimatedInstallments`. Remaining copy still describes four payments, including 25% today and subsequent automatic debits. The resulting absence of the schedule graphic is presentation evidence, not a change to contractual repayment terms.
- US `v2_ppc_ni.json` changes its new-account date from `11/1/2025` to `10/1/2026`, moves the terms URL from `www.synchronycredit.com` to `www.synchronybankterms.com` with the same `/syfterms/html/PayPalCreditApplyTerms_combo.html` path, and changes adjacent punctuation. Numeric APR/fee wording is otherwise unchanged. These are versioned authored contents, not verified current financial terms or eligibility guidance.

Grounding in the current snapshot: `utils.js:157` contains `const { offer, amount, payerId } = params;`; line 160 contains `const query = Object.entries({ offer, amount, payer_id: payerId })`; ShortTerm `Content.jsx:159` contains `const elements = hasInstallments ? estimatedInstallments?.items : donutTimestamps ?? [];`, and line 174 contains `{elements.length > 0 && (`. US content line 56 contains `"https://www.synchronybankterms.com/syfterms/html/PayPalCreditApplyTerms_combo.html",`.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/f1092bb--b0a201e/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/f1092bb--b0a201e/diff.patch). Older release sections and existing contradiction warnings remain intact. No build, browser, screen-reader, payment or hosted-rollout result was established; older supplements remain evidence only for their own SHAs.

## Unreleased `default-branch@8ebcac2`: Message Refresh, UK Layout, And Modal Logo

**Boundary:** `develop` advances from `b0a201e92d95a384c2af1ceb9ab25583a0fc4df9` to `8ebcac2c65950900a2a4db6984d6bf94bcd1447d`, three upstream commits. Delta ingested November 29, 2026 with focused reading. Both 726-file inventories match file bytes, size and Git blob identity; six retained paths changed and 720 are unchanged. Package metadata and raw changelog are byte-identical. This is not a new package release.

**Message refresh:** `Message.js` reads the existing build-target-derived `integrationType` from the update callback's xprops and includes that exact camel-case key in the same-origin `/credit-presentment/smart/message` GET query. The existing serializer omits falsy values and URL-encodes included values. Initial iframe rendering already included this query prop. Because the field is not in tracked state, changing it alone does not trigger a render; it is forwarded when another tracked prop causes a refresh. No new merchant prop or observed hosted-server behavior is established.

**UK layout:** `gpl`, `gplq`, `pi30nq`, and `pi30q` update text-layout mutations. Default compact fallback thresholds change from `textSize * 16` to `textSize * 20` for GPL and `textSize * 18` for the other three variants. Selected logo branches have different thresholds and placement; the non-qualified Pay in 30 no-logo threshold decreases. Several medium-headline rules use `Credit` as a conditional break marker, not a forced line break: none of the four retained medium templates contains that substring. Flex rules and retained templates are unchanged. These are layout rules, not new offer terms or eligibility logic, and do not resolve historical campaign-copy discrepancies.

**Modal logo:** the built-in PayPal logo switches from labeled inline SVG to a 45-by-45 image backed by a percent-encoded SVG data URL and `alt="PayPal"`. Artwork and dimensions are unchanged. The old logo already had an accessible name; the close icon, header buttons and Escape handling are unchanged. Despite the upstream commit subject, the retained implementation does not show a direct close-button change or a tested Windows screen-reader improvement.

**Grounding** (paths relative to the current snapshot): `src/components/message/Message.js:183` adds `integrationType,` to the query; `src/components/modal/v2/parts/Icon.jsx:19` returns `<img src={paypalLogoSrc} alt="PayPal" width="45" height="45" />`; `src/server/locale/GB/mutations/gpl.js:19` uses `xSmallFallback(textSize * 20)`; line 26 sets `br: ['Credit']`.

**Evidence scope:** the generated packet is scoped to retained paths. GitHub's [full upstream comparison](https://github.com/paypal/paypal-messaging-components/compare/b0a201e92d95a384c2af1ceb9ab25583a0fc4df9...8ebcac2c65950900a2a4db6984d6bf94bcd1447d) separately identifies 26 changes under policy-excluded `tests/`; none were retained or run. No browser, screen-reader, payment or hosted-rollout verification. See the [snapshot](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-29-8ebcac2/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/b0a201e--8ebcac2/comparison.json) and [patch](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/b0a201e--8ebcac2/diff.patch).

## Unreleased `default-branch@0fc759a`: APR Disclosure And Spending Power

**Boundary:** `develop` from `8ebcac2c65950900a2a4db6984d6bf94bcd1447d` to `0fc759aae00e69952f6815d53ce47cc3f17495b8`, three commits. Approved focused delta ingested 2026-12-13, item `github-bb4141d93c0a45a40c0c`. The retained capsule adds one file, modifies 22, and retains 704 unchanged. The package manifest and upstream changelog are byte-identical; this is not a new release or a change to tagged `1.101.0`.

**APR:** For a mix of qualifying zero- and nonzero-APR offers, the previous code assigned the mixed type to every offer. The new branch retains mixed treatment for an offer when its own disclosure supplies a truthy `mixedAPR` value. Otherwise it selects zero- or nonzero-APR text from that offer, falling back to the corresponding view-level text when the offer text is nullish. Entries stay keyed by payment term. The all-zero, all-nonzero and no-qualifying-offer branches are unchanged. This changes which text is displayed, not the APR or qualification decision.

**Spending Power:** LongTerm and ShortTerm replace their qualifying-only fixed prequalification CTAs with an inline card; ProductList gains the same card and receives view metadata and the checkout-design flag from BodyContent. All three gate the card on string `"true"` prequalification metadata and exclude views with a checkout CTA or the new checkout design. LongTerm and ShortTerm pass the current product; ProductList omits the offer. The component uses the existing click and redirect hook with xprops amount and server-provided payer ID, not a new merchant field. The attached stylesheet defines the card layout and a visible button focus outline; stylesheet aggregation and token changes are outside the retained evidence, so compiled or hosted appearance is not established.

**Content:** Fully read all 18 changed JSON files: eight US prequalification message templates and ten US modal templates. The new generic prequalification template uses `See spending power`; seven existing templates use `See spending power & terms` in visible and screen-reader copy. Four modal templates supply the new card's headline, subtext and button text. The product-list JSON defaults prequalification to string `"false"`, so the presence of card copy alone does not enable it. Eight Pay Monthly templates remove Oregon from both versions of the exclusion text, including PL2GO, Apple Wallet-named, PLHub, switch, onboarding and standard/checkout variants. This is versioned copy, not a determination of current eligibility. Earlier disclosure history remains above.

**Grounding:** LongTerm `Content.jsx:64` checks `} else if (disclaimer?.mixedAPR) {`; line 75 assigns `aprType: isZeroAPR ? 'zeroAPR' : 'nonZeroAPR'`. Supplemental `SpendingPowerCard.jsx:14` passes `{ offer, amount, payerId }` to the existing hook. `content/modals/US/v2_product_list.json:7` declares `"prequalExperience": "false"`.

**Evidence scope:** 23 changed retained files and two exact-SHA supplements were used. The upstream range also includes 209 test paths, five other stylesheets and one development proxy file outside this ingest. Inventories and hashes were verified mechanically. No merchant API migration, build, runtime, accessibility or live eligibility result was established.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-13-0fc759a/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/8ebcac2--0fc759a/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/8ebcac2--0fc759a/diff.patch), [supplement](../../../../raw/github/paypal/paypal-messaging-components/supplements/2026-12-13-0fc759a-e5f0d820/manifest.json) and [attachment](../../../../tracking/github/repos/paypal/paypal-messaging-components/evidence-attachments/github-bb4141d93c0a45a40c0c/attachment.json).

## Unreleased `default-branch@95a481d`: German Offer Labels And Calculator Editing

**Boundary:** Two commits on `develop`, from `0fc759aae00e69952f6815d53ce47cc3f17495b8` to `95a481d9f5e99eca726867c6b9d0adac18d4c74e`. Focused delta `github-778e7166ff88660a4341` ingested 2026-12-27. Four retained files changed and 723 were unchanged, including `package.json` and `CHANGELOG.md`.

**Germany:** In the `PAY_LATER_LONG_TERM` breakdown, only `content.termsLabel.eMoney` changes. The German label moves from `E-Geld-Transaktionsbetrag` to `Nettokreditbetrag`, and the English translation for Germany from `E-money transaction amount` to `Net Credit Amount`. Both templates retain their transaction amount, qualification, APR, threshold and installment fields. This is a label change, not a recalculation.

**Calculator:** With a caret at the end of `$30 CAD` or `30 $ CA`, Backspace previously targeted a suffix character that the formatter put back. The new `getAmountEndIndex` returns the position after the last digit, dot or comma. On Backspace, if nothing is selected and the caret is beyond that position, the key handler moves it there before normal deletion. It does not move an in-number caret or a selected range. The helper is shared, not gated on country; the Canadian English and French formats from `1.98.0` illustrate the issue. No change to the numeric limit or offer calculation is present.

**Grounding:** `content/offers/DE/long_term.json:45` reads `"eMoney": "Nettokreditbetrag"`; `long_term_en.json:45` reads `"eMoney": "Net Credit Amount"`. After the helper in `src/components/modal/v2/lib/locale.js:80` identifies the boundary, `src/components/modal/v2/parts/Calculator.jsx:156-157` checks `if (selectionStart === selectionEnd && selectionStart > amountEnd) {` and calls `evt.target.setSelectionRange(amountEnd, amountEnd);`.

**Scope:** Reviewed both offer files and both implementation files against their prior versions. The [full upstream comparison](https://github.com/paypal/paypal-messaging-components/compare/0fc759aae00e69952f6815d53ce47cc3f17495b8...95a481d9f5e99eca726867c6b9d0adac18d4c74e) also includes 96 test screenshots and one unit test outside the retained paths. No merchant integration change, new package release, hosted rollout or runtime test result is established.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/0fc759a--95a481d/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/0fc759a--95a481d/diff.patch).

## Version-Qualified Use

Use this source and [[changelog-github-paypal-messaging-components]] for the `1.95.1` baseline and exact `1.96.0` through `1.101.0` changes. Earlier behavior remains version-qualified rather than overwritten by the newer release. Use official Pay Later documentation for current eligibility and product availability, [[source-github-paypal-js]] for loader and React contracts, and [[source-github-paypal-sdk-release]] for the version assembled into a particular combined SDK release.

## Related

- Company: [[paypal]]
- Concept: [[paypal-pay-later]]
- Release history: [[changelog-github-paypal-messaging-components]]
- JS loader and React wrappers: [[source-github-paypal-js]]
- Combined SDK bill of materials: [[source-github-paypal-sdk-release]]

## Raw Sources

- Unreleased `95a481d`: [manifest](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/manifest.json), [German offer](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/files/content/offers/DE/long_term.json), [English offer for Germany](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/files/content/offers/DE/long_term_en.json), [locale.js](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/files/src/components/modal/v2/lib/locale.js), [Calculator.jsx](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/files/src/components/modal/v2/parts/Calculator.jsx).
- Unreleased `0fc759a`: [manifest](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-13-0fc759a/manifest.json), [LongTerm view](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-13-0fc759a/files/src/components/modal/v2/parts/views/LongTerm/Content.jsx), [generic prequalification content](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-13-0fc759a/files/content/messages/US/prequalification/generic.json).
- Unreleased `0fc759a` supplement: [manifest](../../../../raw/github/paypal/paypal-messaging-components/supplements/2026-12-13-0fc759a-e5f0d820/manifest.json), [card](../../../../raw/github/paypal/paypal-messaging-components/supplements/2026-12-13-0fc759a-e5f0d820/files/src/components/modal/v2/parts/SpendingPowerCard.jsx), [stylesheet](../../../../raw/github/paypal/paypal-messaging-components/supplements/2026-12-13-0fc759a-e5f0d820/files/src/components/modal/v2/styles/components/_spending-power-card.scss).
- Unreleased `8ebcac2`: [manifest](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-29-8ebcac2/manifest.json), [Message.js](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-29-8ebcac2/files/src/components/message/Message.js), [modal Icon.jsx](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-29-8ebcac2/files/src/components/modal/v2/parts/Icon.jsx), [UK GPL layout](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-29-8ebcac2/files/src/server/locale/GB/mutations/gpl.js).
- Unreleased `b0a201e`: [manifest](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/manifest.json), [prequalification helper](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/files/src/components/modal/v2/lib/utils.js), [LongTerm](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/files/src/components/modal/v2/parts/views/LongTerm/Content.jsx), [ShortTerm](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/files/src/components/modal/v2/parts/views/ShortTerm/Content.jsx).
- Unreleased content: [FR](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/files/content/modals/FR/short_term.json), [FR English](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/files/content/modals/FR/short_term_en.json), [US Credit](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/files/content/modals/US/v2_ppc_ni.json).

- `1.101.0`: [snapshot](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-f1092bb/manifest.json), [ShortTerm](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-f1092bb/files/src/components/modal/v2/parts/views/ShortTerm/Content.jsx), [TikTok content](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-f1092bb/files/content/modals/US/PLHub/tiktok_paypal_pay_later_short_term_us.json).
- `1.101.0` supplement: [manifest](raw/github/paypal/paypal-messaging-components/supplements/2026-10-25-f1092bb-8f31dd39/manifest.json), [InfoSection](raw/github/paypal/paypal-messaging-components/supplements/2026-10-25-f1092bb-8f31dd39/files/src/components/modal/v2/parts/InfoSection.jsx), [component style](raw/github/paypal/paypal-messaging-components/supplements/2026-10-25-f1092bb-8f31dd39/files/src/components/modal/v2/styles/components/_info-section.scss), [style entry](raw/github/paypal/paypal-messaging-components/supplements/2026-10-25-f1092bb-8f31dd39/files/src/components/modal/v2/styles/index.scss), [attachment](tracking/github/repos/paypal/paypal-messaging-components/evidence-attachments/github-68fe35a7162ca6bf6502/attachment.json).

- `1.100.0`: [snapshot](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/manifest.json), [inline options](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/files/src/utils/elements.js), [message controller](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/files/src/library/controllers/message/interface.js), [message component](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/files/src/library/zoid/message/component.js), [UK offer](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/files/content/modals/GB/short_term.json), [US disclosure](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/files/content/modals/US/v2_long_term.json).

- `1.99.1`: [snapshot](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-a85a51e/manifest.json), [Tile](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-a85a51e/files/src/components/modal/v2/parts/Tile.jsx), [PayIn1](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-a85a51e/files/src/components/modal/v2/parts/views/PayIn1/Content.jsx), [DE content](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-a85a51e/files/content/modals/DE/long_term_en.json), [Apple short-term content](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-a85a51e/files/content/modals/US/PL2GO/apple_wallet_short_term.json).

- `1.99.0` snapshot: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/manifest.json`
- Release record and notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.99.0/2026-10-15/manifest.json`, `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.99.0/2026-10-15/release-notes.md`
- Comparison, detail and patch: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.98.0--1.99.0/comparison.json`, `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.98.0--1.99.0/comparison.md`, `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.98.0--1.99.0/diff.patch`
- Prequalification helper: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/lib/utils.js`
- Prequalification hook: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/lib/hooks/prequalification.js`
- Short-/long-term callers: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/parts/views/ShortTerm/Content.jsx`, `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/parts/views/LongTerm/Content.jsx`
- Calculator and headings: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/parts/Calculator.jsx`, `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/parts/OfferCard.jsx`
- Header close buttons: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/parts/Header.jsx`, `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/parts/CheckoutHeader.jsx`
- Disclaimer caller and selector: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/server/message/index.jsx`, `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/server/message/parts/MutatedText.jsx`
- Tag lookup: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/utils/miscellaneous.js`
- Package: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/package.json`

- `1.98.0` snapshot: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/manifest.json`
- Release record: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.98.0/2026-10-04/manifest.json`
- Release notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.98.0/2026-10-04/release-notes.md`
- Comparison: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.97.0--1.98.0/comparison.json`
- Comparison detail and patch: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.97.0--1.98.0/comparison.md`, `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.97.0--1.98.0/diff.patch`
- Tab guard: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/components/modal/v2/lib/utils.js`
- Country class: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/components/modal/v2/parts/BodyContent.jsx`
- Calculator: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/components/modal/v2/parts/Calculator.jsx`
- Currency selection: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/components/modal/v2/lib/locale.js`
- Result formatting: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/components/modal/v2/parts/OfferCard.jsx`
- CA dispatcher: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/server/locale/CA/mutations/index.js`
- CA long-term content: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/content/modals/CA/long_term.json`
- CA product-list content: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/content/modals/CA/product_list_fr.json`
- FR warning/disclosure content: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/content/modals/FR/short_term_en.json`
- AT message warning: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/content/messages/AT/generic.json`
- DE text disclaimer: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/server/locale/DE/GPL/styles/text/disclaimer.css`
- FR layout: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/server/locale/FR/styles/flex/ratio--20x1.css`
- Shared wrapping: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/server/message/mediaQueries.js`
- Review: `tracking/github/repos/paypal/paypal-messaging-components/ingest-review-93c29d33.md`
- `1.97.0` snapshot: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/manifest.json`
- Release record: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.97.0/2026-09-20/manifest.json`
- Release notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.97.0/2026-09-20/release-notes.md`
- Comparison: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.96.0--1.97.0/comparison.json`
- Validation: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/library/zoid/message/validation.js`
- Message component: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/library/zoid/message/component.js`
- Inline links: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/components/modal/v2/parts/InlineLinks.jsx`
- Disclosure state: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/components/modal/v2/lib/providers/disclosureView.js`
- Modal body: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/components/modal/v2/parts/BodyContent.jsx`
- Native bridge: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/components/modal/v2/lib/zoid-polyfill.js`
- Supplement manifest: `raw/github/paypal/paypal-messaging-components/supplements/2026-09-20-39769bc-70608700/manifest.json`
- Disclosure component: `raw/github/paypal/paypal-messaging-components/supplements/2026-09-20-39769bc-70608700/files/src/components/modal/v2/parts/Disclosure.jsx`
- Disclosure stylesheet: `raw/github/paypal/paypal-messaging-components/supplements/2026-09-20-39769bc-70608700/files/src/components/modal/v2/styles/components/_disclosure.scss`
- Apple short-term content: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/content/modals/US/PL2GO/apple_wallet_short_term.json`
- ES wording: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/content/messages/ES/short_term_q.json`
- IT wording: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/content/messages/IT/short_term_q.json`
- ES wrapping: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/server/message/mediaQueries.js`
- IT narrow layout: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/server/locale/IT/styles/flex/ratio--20x1.css`
- ES narrow layout: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/server/locale/ES/styles/flex/ratio--6x1.css`
- V2 style defaults: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/server/v2/validOptions.js`
- V2 validation: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/server/v2/validateStyle.js`
- `1.96.0` snapshot: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/manifest.json`
- Release record: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.96.0/2026-09-20/manifest.json`
- Release notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.96.0/2026-09-20/release-notes.md`
- Comparison: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.95.1--1.96.0/comparison.md`
- Calculator: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/src/components/modal/v2/parts/Calculator.jsx`
- Shimmer: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/src/components/modal/v2/parts/LoadingShimmer.jsx`
- Offer card: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/src/components/modal/v2/parts/OfferCard.jsx`
- Message renderer: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/src/server/message/index.jsx`
- Logo: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/src/server/message/parts/Logo.jsx`
- Apple long-term content: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/content/modals/US/PL2GO/apple_wallet_long_term.json`
- Apple short-term content: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/content/modals/US/PL2GO/apple_wallet_short_term.json`
- Fixture boundary: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/content/messages/v2/README.md`
- V2 styles: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/src/server/v2/flexStyles.js`
- Demo guidance: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/docs/message-demo-pages.md`
- Package: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/package.json`
- Snapshot manifest: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/manifest.json`
- Release manifest: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.95.1/2026-08-28/manifest.json`
- Release notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.95.1/2026-08-28/release-notes.md`
- README: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/README.md`
- Package manifest: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/package.json`
- Changelog: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/CHANGELOG.md`
- Message interface: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/src/library/controllers/message/interface.js`
- Modal component: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/src/library/zoid/modal/component.js`
- Offer terms table: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/src/components/modal/v2/parts/TermsTable.jsx`
- V2 message renderer: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/src/server/v2/message.jsx`
