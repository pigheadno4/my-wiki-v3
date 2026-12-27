---
title: "PayPal Pay Later"
type: concept
category: technology
tags: [paypal, pay-later, pay-in-4, pay-monthly, bnpl, installments, messaging, us]
---

## PayPal Pay Later

PayPal’s buy now, pay later products let eligible buyers pay in installments or defer a single payment, depending on the market and product. Merchants get paid up front. In Magento PayPal Express Checkout, Authorize delays capture and Sale captures immediately.

## Products by Country

> [!warning] Check the country and guide date
> The table and comparisons below reflect earlier guides. The [[source-paypal-portal-pay-later-overview|December 26, 2026 overview]] gives different purchase ranges for the US, Canada, France, Germany, Italy and Spain. It also lists longer French installment plans and UK Pay in 30 Days alongside Pay in 3. Its UK product list differs from the earlier PayPal Credit listing. The April 14 UK country guide gives £20–£3,000 for Pay in 3, while the April 17 overview gives £30–£2,000. The July and December Magento guides and portal overviews give £20–£3,000.

| Country | Product | Payments | Schedule | Purchase range | APR |
| ------- | ------- | -------- | -------- | -------------- | --- |
| US | Pay in 4 | 4 | Biweekly | $30–$1,500 USD | None |
| US | Pay Monthly | 3/6/12/24 | Monthly | $49–$10,000 USD | 9.99–35.99% |
| AU | Pay in 4 | 4 | Biweekly (1st at checkout) | AUD $1–$1,999.99 | None |
| CA | Pay in 4 | 4 | Biweekly (1st at checkout) | CAD $30–$1,500 | None |
| FR | Pay in 4 | 4 | Monthly over 90 days (1st at checkout) | €30–€2,000 EUR | Not specified in the country guide |
| DE | PayPal Ratenzahlung | 3/6/12/24 | Monthly | €99–€10,000 EUR | None |
| DE | Pay in 30 | 1 | Single payment within 30 days | €1–€2,000 EUR | None |
| IT | Pay in 3 | 3 | Monthly | €30–€2,000 EUR | None |
| IT | Pay in installments | 6/12/24 | Monthly | €120–€5,000 EUR | None |
| ES | Pay in 3 | 3 | Monthly | €30–€2,000 EUR | None |
| ES | Pay in installments | 6/12/24 | Monthly | €120–€5,000 EUR | None |
| UK | Pay in 3 | 3 | Monthly | £20–£3,000 GBP | None |
| UK | PayPal Credit | Revolving | Revolving | over £99 for 0% promo | 0% for 4 months; then standard rate |

US Pay Monthly lender: WebBank. US Pay in 4: PayPal NMLS #910457.

Country differences:

- AU: lower minimum ($1 vs $30 US), higher maximum ($1,999.99 vs $1,500), first payment at checkout
- CA: same range as US but CAD; first payment at checkout; requires bilingual support (`locale=en_CA`/`fr_CA`); stricter — cannot host own Pay Later content
- FR: higher cap (€2,000); payments monthly over 90 days (not biweekly); first payment at checkout
- DE: widest product set — Ratenzahlung (analogous to US Pay Monthly, up to €10K) + Pay in 30 (unique deferred single payment, buyer pays full amount within 30 days)
- IT + ES: identical product set — **Pay in 3** (not Pay in 4) + Pay in installments (6/12/24 months, up to €5,000)
- UK: **limited availability**; only GBP country; Pay in 3 (£20–£3,000, highest cap among Pay in 3 countries) + PayPal Credit (revolving, 0% for 4 months on over £99) The July 2026 overview requires FCA credit broking permission to advertise PayPal Credit.

## Key Mechanics

- Merchant paid upfront in full — no installment risk to merchant
- No late fees to buyers (Pay in 4)
- Dynamic messaging — shows offer based on cart contents
- Multiple placement points: product pages, cart, checkout

## Eligibility (US)

- US merchant + US-facing website + USD only
- Business Account required
- One-time payment integrations only
- **Not eligible**: Reference Transactions, Recurring Payments, Website Payments Standard

## Integration

Add `messages` to `components` in the JS SDK script tag: `components=messages,buttons`.

**5 placements** with two layout styles:

| Placement | `data-pp-placement` | Layout |
| --------- | ------------------- | ------ |
| Product page | `product` | `text` (logo-type, color, size) |
| Cart | `cart` | `text` |
| Checkout | `payment` | `text` |
| Home page | `home` | `flex` (banner, ratio 8x1 or 20x1) |
| Category page | `category` | `flex` |

Key attributes: `data-pp-message`, `data-pp-amount`, `data-pp-placement`, `data-pp-style-layout`.

### Web Messaging Runtime

The independent `@paypal/messaging-components@1.95.1` package is the browser implementation behind PayPal Credit and Pay Later promotional messaging. It exposes `Messages(options).render(selector)`, defaults to `[data-pp-message]`, merges SDK, JavaScript, and inline `data-pp-*` options, and updates an existing message instance when its amount or style changes. Dynamically inserted message containers and later `data-pp-*` attribute changes are observed and re-rendered.

The message itself is PayPal-served iframe content. Clicking it can open a PayPal-hosted learn-more or application modal; nested-frame contexts fall back to a popup. This is promotional presentment, not checkout execution, and the package does not establish merchant, buyer, country, or transaction eligibility.

At `1.95.1`, the long-term modal filters out non-qualifying offers before display, validates numeric payment counts, and applies explicit country-specific term ordering: ascending for US, ES, IT, and CA, and descending for AT, DE, and FR. The renderer also includes a Venmo logo mapping for PayPal-supplied v2 message content. That asset/rendering support is not evidence that Venmo is a Pay Later product or that the component enables Venmo checkout. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

At `1.96.0`, calculator input errors gain explicit invalid/described-by attributes, loading gains a localized status announcement and busy state, decorative shimmers are hidden from assistive technology, and offer-card titles become headings. The legacy message renderer adds a PayPal or PayPal Credit text alternative alongside its logo. These are source-level accessibility changes, not independently tested screen-reader outcomes. New US Apple Wallet-named modal content describes Pay Monthly and Pay in 4 using a single-use virtual card; it does not establish a merchant Apple Pay API or eligibility. The new v2 message fixtures are development content, not production availability evidence. Earlier `1.95.1` findings remain historical evidence. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

At `1.97.0`, web Messaging Components replaces `pageType: "view-edit-fi"` with `"view-edit-funding-instrument"`; the old value now warns and resolves to undefined rather than being aliased. Apple Wallet-named modal content opts into inline disclosure links, rendered in an iframe with a Back button, and native-webview click callbacks gain the link URL. This is disclosure presentation, not merchant Apple Pay checkout support. Spain and Italy message content adds borrowing-cost warnings with corresponding wrapping and font adjustments; v2 default text size changes from 14px to 12px. These are version-qualified implementation findings, not legal-compliance, eligibility or live-rendering proof. The full additive ingest preserves both earlier releases and includes two approved exact-SHA supplemental files. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

For the v6 React web component, `@paypal/react-paypal-js@10.1.2` expands the typed `logo-type` attribute from `MONOGRAM | WORDMARK` to `MONOGRAM | WORDMARK | TEXT`. This is a TypeScript/JSX contract for `<paypal-message>`, not evidence that every older JS SDK messaging integration accepts the same value.

For Braintree integrations, `@paypal/react-paypal-js@10.2.0` adds `useBraintreePayPalMessages()`. The hook asynchronously creates a Messages instance from Braintree's shared `paypalCheckoutV6` object, then exposes readiness, loading, error, and content-fetch state. Returned content can update its amount without a new fetch. An empty failure sentinel is still passed to `<paypal-message>` so the element can collapse while the hook exposes the fetch error.

At `@paypal/messaging-components@1.98.0` (September 28, 2026), Canadian presentment expands with English/French long-term message dispatch and modal/product-list content; Canadian localization was already present in older releases. Calculator/result amounts gain explicit English `CAD` or French `$ CA` formatting. FR/AT/DE messages add credit-warning copy and responsive warning layouts, and FR modal views conditionally render warning content. The modal's forward-Tab wrap branch now excludes Shift+Tab. These are version-qualified presentation/source changes, not new eligibility, changed qualification, legal-compliance or tested accessibility evidence. Removed French account-required wording does not prove that the requirement was removed. No new checkout or React API is established; all earlier version knowledge is preserved. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

At `@paypal/messaging-components@1.99.0` (October 8, 2026), short- and long-term prequalification CTAs pass their `useXProps()` amount to the existing redirect helper, which URL-encodes it alongside the offer and token. This is additional purchase context, not new buyer qualification or checkout execution. The calculator title becomes the input's associated label, its decorative input-label text is hidden from assistive technology, offer headings change from h4 to h3, and close-button shortcut metadata is removed without editing the close click handlers. Legacy disclaimer rendering deduplicates options resolving to the same content-entry index, preferring an exact tag match; this is not global text deduplication or a v2-renderer change. Source findings do not prove VoiceOver/visual results. Earlier release behavior remains version-qualified. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

At `@paypal/messaging-components@1.99.1` (October 15, 2026), AT/DE modal content adds provider attribution and borrowing/default-cost warnings, revises linked disclosures, and PayIn1 conditionally renders `creditWarning`. Tile removes an explicit interpolated accessible label and exposes its visible text column; click behavior is unchanged. US Apple Wallet-named copy clarifies single-purchase use and adding an approved virtual card to a digital wallet, not a new merchant Apple Pay API. Removed account-required wording is not proof of relaxed eligibility. Styles and accessibility outcomes remain untested; older versions remain preserved. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

At `@paypal/messaging-components@1.100.0` (October 22, 2026), inline click/apply/render attribute strings are copied into logger tracking metadata; callback compilation already existed. UK content adds conditional cashback messaging and responsive layout changes. French disclosure links and US Pay Monthly copy also change. The UK headline says GBP100+ while detailed copy says over GBP100, and visible US state abbreviations include MN while the screen-reader text omits Minnesota. These are source discrepancies, not resolved eligibility rules. No dependency migration or new checkout/React API is established; see [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

> [!warning] Contradiction
> Messaging `1.100.0` UK copy says GBP100+ in headlines but over GBP100 in modal detail. US Pay Monthly visible state abbreviations include MN while the screen-reader expansion omits Minnesota. These historical discrepancies are unresolved, not current eligibility guidance; see [[source-github-paypal-messaging-components]].

At `@paypal/messaging-components@1.101.0` (October 22, 2026), TikTok PayLater short-term modal content adds spending-power and autopay-method information. The ShortTerm view conditionally renders those objects through `InfoSection`, whose exact-SHA supplement renders an H2 and HTML paragraphs with wired spacing, typography and dark-mode styles. The component does not sanitize paragraph HTML locally; upstream trust and runtime safety were not tested. Spending power is described as an estimate, not a guaranteed credit line; repayment-method updates occur within the buyer's PayPal account, not a new merchant editing API. All earlier history remains valid for its versions; see [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

At the separate, unreleased Messaging Components checkpoint `default-branch@b0a201e` (delta ingested November 3, 2026), short-/long-term prequalification forwards server-provided `payerId` as URL parameter `payer_id`, alongside the existing offer and xprops amount. The shared ShortTerm renderer omits its donut row when no schedule entries exist; French-language and English-language FR content remove both schedule arrays, while retaining four-payment instructions. This is not evidence of changed repayment terms. US Credit modal content updates its new-account date and terms-link host. Package metadata and raw changelog remain at `1.101.0`; this checkpoint does not prove a released/hosted feature, new merchant prop, buyer identity contract, eligibility or checkout/React API. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

At unreleased `default-branch@8ebcac2` (delta ingested November 29, 2026), tracked message prop changes forward the existing `integrationType` to the message-render request; changing that field alone does not trigger a rerender. Four UK text layout variants adjust compact fallback and wrapping rules, and the v2 modal PayPal logo uses image alt text instead of an inline SVG label. Stable Messaging Components remains `1.101.0`. These changes do not establish an eligibility change, legal approval of UK copy, or tested screen-reader behavior. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

At unreleased Messaging Components `default-branch@0fc759a` (delta ingested December 13, 2026), long-term mixed-rate offers can fall back to the zero- or nonzero-APR disclosure for each offer. A shared Spending Power card is used only in prequalification views outside checkout. Eight changed US Pay Monthly templates remove Oregon from the visible and screen-reader exclusion text; this is an unreleased copy change, not current eligibility guidance. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

At unreleased Messaging Components `default-branch@95a481d` (December 27, 2026 ingest), Germany's long-term offer breakdown labels the same amount `Nettokreditbetrag` in German and `Net Credit Amount` in English. The calculator keeps the Canadian suffixes introduced in `1.98.0` but moves a lone caret out of the suffix on Backspace so the buyer can edit the number. Neither change alters financing calculations or qualification. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

### Native iOS Messages

The independent `paypal-messages-ios@1.2.0` package renders Pay Later and PayPal Credit promotion in UIKit or through a SwiftUI wrapper. It accepts client ID, environment, amount, placement, preferred offer, buyer country, language/locale, and style context; PayPal's response can still select a generic message. Buyer-country override requires PayPal approval.

An untagged `develop` documentation commit after `1.2.0`, `fdd1868`, changes the native iOS integration policy to Braintree-only: a merchant must have a Braintree account and integrate the Braintree SDK, and PPCP SDK integrations are unsupported. Only `README.md` changed, so this is policy evidence rather than a demonstrated runtime compatibility change or package release.

The September 10, 2026 release `paypal-messages-ios@2.0.0` now includes that Braintree-only README policy in a tagged package. It raises the deployment minimum from iOS 14 to iOS 15 in both Swift Package Manager and CocoaPods; Swift 5.8+ and Xcode 14.3+ remain documented. The retained configuration, view, modal and demo implementations are unchanged from `1.2.0`, including the `setConfig` omission of environment and partner identity. The release does not establish a new runtime Braintree-account check, buyer eligibility or payment-execution API. Preserve `1.2.0` for iOS 14 history; see [[source-github-paypal-messages-ios]] and [[changelog-github-paypal-messages-ios]].

This package is promotional presentment, not payment execution. Its click opens a learn-more/application modal; checkout still requires a separate payment integration. See [[source-github-paypal-messages-ios]].

### Native Android Messages

The independent `paypal-messages-android@1.3.0` package presents Pay Later and PayPal Credit promotion through `PayPalMessageView`; a Compose wrapper is present but the retained development guide explicitly says the Jetpack view does not currently work. The README also recommends sandbox use until an official release.

A parallel untagged `develop` README commit, `0424354`, documents the same Braintree-only merchant boundary as iOS: a Braintree account and Braintree SDK integration are required, and PPCP SDK integrations are unsupported. Its comparison begins at historical SHA `1d2238c`, not released `1.3.0` SHA `f1aa138`; only documentation changed.

Like iOS, Android Messages is promotional presentment rather than payment execution. The `1.3.0` capsule adds rendered-language analytics and `%bold%` message styling, but also preserves version-qualified callback, environment-update, and shared-state risks. See [[source-github-paypal-messages-android]] and [[changelog-github-paypal-messages-android]].

Untagged `develop@aede075` (September 1, 2026), directly after `0424354`, enlarges only demo message containers for CCD2 disclaimers: three Compose height settings change from 40dp to 100dp, and the XML wrapper changes from 80dp to 100dp. Library code and documentation are unchanged across this ref comparison. This is layout guidance, not a released SDK feature, a Compose compatibility fix, or compliance proof; `100dp` is a demo choice, not a documented universal merchant requirement. See [[source-github-paypal-messages-android]] and [[changelog-github-paypal-messages-android]].

### Checkout Button Runtime

At `@paypal/checkout-components@5.0.427`, an eligible backend-provided Pay Later variant of `AT` joins `DE` in rendering the German-language `Später Bezahlen` button label. The normal responsive and disable-max-height sizing paths also treat `AT` as a label requiring the smaller size calculation. This is version-qualified browser presentation evidence; it does not establish Austrian merchant enablement, buyer eligibility, purchase limits, or current product availability.

The same release changes rebranded button and overlay CSS from `PayPal Plain` to `PayPalOpen-Regular`. No merchant JavaScript API change was detected. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

At `@paypal/checkout-components@5.0.436` (September 29, 2026), the eligible `paylater` product with variant `CA` and locale language `fr` changes its label from `Payer en 4` to `Payer plus tard`. This helper supplies both legacy and rebranded button text and the configuration's `labelText`. Its conditions are independent: a later eligible `payIn4` branch can replace the label with `Pay in 4`, and the France-specific branch can replace it with `Payer en plusieurs fois`. The edit is conditional presentation, not Canadian product eligibility or financing-term evidence; it requires no documented merchant API migration. Earlier Austrian presentation history remains preserved. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

## Available Countries (beyond US)

Pay Later offerings differ by country — Australia, France, Germany, Italy, Spain, UK each have their own products. Check the Expanded Checkout eligibility page for which countries support Pay Later.

## Relevant Companies

- [[paypal]] — PayPal company overview

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-v5-pay-later-magento-2-paypal-gb]] - 2026-12-26 · UK Pay Later Messaging for Magento 2.4.3 or later with PayPal Express Checkout, covering GBP one-time payments, vaulted payment and billing agreement exclusions, the US-only Pay Later button and UK financial promotion restrictions
- [[source-paypal-portal-v5-pay-later-magento-2-paypal-fr]] - 2026-12-26 · Magento PayPal Express Checkout in France · Pay Later Messaging for merchants meeting French eligibility criteria on Magento 2.4.3 or higher, enabled for new merchants and requiring manual activation for existing merchants

### Earlier entries

- [[source-paypal-portal-pay-later-overview]] - 2026-12-26 · Pay Later overview for eight markets covering purchase ranges, one-time payment eligibility, recurring and reference transaction exclusions, messaging integrity, cross-border approval and limited UK availability with financial promotion risks
- [[source-paypal-portal-pay-later-reference]] - 2026-12-26 · Pay Later Messages SDK web reference for fetching and styling offers, including the `INLINE` logo fallback and the `buyerCountry` restriction to merchants approved for cross-border presentment
- [[source-braintree-paypal-messaging-javascript-v3]] - collected JavaScript v3 documentation route whose retained body instead records native iOS/Android Pay Later Messaging eligibility, Drop-in exclusion, one-time-payment and PayPal-checkout conditions, no-edit rules and category restrictions
- [[source-braintree-paypal-pay-later-offers-javascript-v3]] - Braintree JavaScript v3 implementation route for Pay Later messaging, standalone-button rendering, amount and funding configuration, and eligibility-check boundaries
- [[source-braintree-payment-methods-paypal-pay-later-offers]] - Braintree-specific Pay Later retrieval route for country-dependent offers, merchant and customer eligibility, Checkout with Vault enablement, and messaging presentation restrictions


- [[source-paypal-pay-later]] — Pay Later by country (US, AU, CA, FR, DE): product tables, purchase ranges, eligibility, bilingual support (CA)
- [[source-github-paypal-js]] — package-qualified React v10.1.2 Messages typing and v10.2.0 Braintree Messages hook behavior
- [[source-github-paypal-messaging-components]] — web messaging through released `1.101.0` and separate unreleased checkpoints through `95a481d` (German labels and Canadian calculator editing)
- [[changelog-github-paypal-messaging-components]] — package-qualified `1.95.1` through `1.101.0` ledger plus separate unreleased checkpoints
- [[source-github-paypal-messages-ios]] — native iOS Pay Later and PayPal Credit message configuration, rendering, modal, and lifecycle
- [[source-github-paypal-messages-android]] — native Android message view, modal, callbacks, caching, analytics, availability warning, and `1.3.0` source risks
- [[changelog-github-paypal-messages-android]] — managed Android `1.3.0` release plus cumulative earlier stable context
- [[source-github-paypal-checkout-components]] — version-qualified Pay Later button label, sizing, and checkout presentation runtime
- [[changelog-github-paypal-checkout-components]] — package-qualified checkout-components release history
