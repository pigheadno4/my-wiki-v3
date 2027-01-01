---
title: "Stripe Checkout"
type: concept
category: technology
tags: [stripe, checkout, checkout-sessions, payment-element, adaptive-pricing, embedded, hosted]
---

## Stripe Checkout

**Metronome private previews, December 29.** Use the completion signal for the item sold. A completed Checkout Session alone is insufficient.

- For [[source-stripe-payments-checkout-metronome-contracts#December 29, 2026 · Sign up customers for Metronome contracts with Checkout|contract sign-up]] (`2026-12-16.preview`), wait for Metronome’s `contract.create`. When selling a Stripe subscription alongside it, also wait for `customer.subscription.created`.
- For [[source-stripe-payments-checkout-metronome-credit-purchases#December 29, 2026 · Sell prepaid usage credits with Checkout|prepaid credits on an existing contract]] (`2026-09-30.preview`), wait for `commit.create`. The Checkout purchase guide describes product mappings as optional. The [[raw/metronome/integrations/invoice-integrations/stripe-2026-12-29|native Stripe invoice integration, December 29, line 120]] separately requires a product mapping for each product on a payment-gated commit.

> [!warning] Contradiction
> The [[source-stripe-accept-a-payment#December 29, 2026 · Online payments|December 29 overview]] describes no-code launch, configuration and monitoring from the Dashboard. The [[source-stripe-payments-checkout-studio|November 7 Studio guide]] still includes Session creation and webhook setup in the Full page and Embedded form launch checklist. Do not assume that Dashboard configuration satisfies those requirements. The [[source-stripe-payments-use-cases-get-started#December 29, 2026 · Find your use case|December 29 use case guide]] directs businesses without a website or coding resources to Payment Links.


Stripe Checkout uses the Checkout Sessions API. Choose a full page, an embedded form or a custom page with Elements for web checkout. Checkout Studio offers Dashboard configuration and monitoring without code. Account for Session creation and webhook setup when implementing Full page or Embedded form. The [[source-stripe-accept-a-payment#December 29, 2026 · Online payments|December 29 online payments guide]] lists native Mobile Checkout Elements separately in private preview. For a no-code route or a business without a website, the [[source-stripe-payments-use-cases-get-started#December 29, 2026 · Find your use case|use case guide]] recommends [[stripe-payment-links]].

## Two UI Options

> [!warning] Contradiction
> The April comparison below covers two options. The November 7 overview distinguishes Full page, Embedded form and Elements. Embedding a Full page is distinct from choosing Embedded form. See [[source-stripe-build-payments-page]].


| | Checkout Page (Recommended) | Checkout Elements |
| --- | --- | --- |
| API | Checkout Sessions | Checkout Sessions |
| Hosting | Hosted (redirect) or Embedded | Embedded only |
| Complexity | Low | Highest |
| Customization | 15 brand settings | Full CSS via Appearance API |
| Order summary | Full (subtotals, tax, shipping, cross-sells, upsells, trials, discounts) | None |
| Ongoing maintenance | No | Yes |
| Features | Billing, Tax, Adaptive Pricing, Stripe Managed Payments, Link, Dynamic payment methods, Surcharging, Split-tender | Adaptive Pricing, Link, Dynamic payment methods |

## 3 Hosting Modes

1. **Stripe-hosted redirect** — customer is sent to Stripe's hosted Checkout page via `session.url`; the April 2026 client sample checks `?success=true`/`?canceled=true` for return-page messaging. Wait for payment success before fulfillment; the URL query is not payment proof.
2. **Full embedded Checkout page** (`ui_mode: 'embedded_page'` in the November create reference) — The April Accept a Payment example calls this an embedded form and renders Checkout in an iframe. The server supplies a Session client secret. The create reference requires `return_url` when redirect-based payment methods are enabled and disallows `success_url` in `embedded_page` and `elements`. The separate return example places `{CHECKOUT_SESSION_ID}` in `return_url`. Checkout substitutes the ID before redirecting. The example passes it to `/session-status`, checks `session.status`, and remounts when `open`. May multicapture and older embedded examples use `complete` for success messaging. The November Checkout Session object describes `open` as in progress before payment processing and `complete` as Session completion while payment may continue processing. For paid fulfillment, verify `payment_status=paid` server-side or await `checkout.session.async_payment_succeeded` when pending, and handle `checkout.session.async_payment_failed` separately. Apply the separate no-payment-required rule when applicable. Use PaymentIntent status for capture. The Accept a Payment URL selector `ui=embedded-page` and the separate prebuilt Checkout Form’s `ui_mode=form` have their own scopes. See [[source-stripe-accept-a-payment]], [[source-stripe-multicapture]] and [[source-stripe-managed-payments-update-checkout]] for the dated examples, including migration samples that set `success_url` without selecting an embedded mode.
3. **Checkout Elements** (`ui_mode: 'elements'`) — initialize with `stripe.initCheckoutElementsSdk`; full CSS control; no order summary

**Embedded React components**: `EmbeddedCheckoutProvider` + `EmbeddedCheckout` from `@stripe/react-stripe-js`; `fetchClientSecret` callback; call `loadStripe` **outside** component render.

> [!info] The earlier documentation suggested Checkout Sessions and Checkout Page for most integrations and reserved Checkout Elements for teams needing full CSS control. The November 7 overview recommended Checkout Sessions for most integrations. The [[source-stripe-accept-a-payment#December 29, 2026 · Online payments|December 29 overview]] recommends the full page, lists custom Elements with Checkout Sessions and separately describes Elements with Payment Intents. It does not make full CSS control a prerequisite.

- [[source-stripe-checkout-quickstart#Embedded quickstart — separate 2026-11-07 capture|Embedded quickstart — separate 2026-11-07 capture]] — Link the full embedded Checkout page route to the November quickstart subsection for server-side embedded Session creation, its distinct HTML and React samples, and the separate return-page and webhook roles.
- [[source-stripe-checkout-form-quickstart#November 2026 Checkout Form quickstart|November 2026 Checkout Form quickstart]] — See the dedicated Form walkthrough for `ui_mode=form`, Form-specific confirmation and the captured layout and Appearance restrictions.

- [[raw/stripe-checkout-fulfillment-2026-11-07]] — Exact dated full-page and embedded Checkout Form fulfillment chooser.

- [[source-stripe-js-custom-checkout|Stripe.js Checkout Sessions browser SDK reference]] maps the composed Elements and combined Form SDKs, Checkout Session readiness and confirmation, server updates, and component events.
- [[source-stripe-js-custom-checkout-confirm|Confirm the Checkout Session]] documents the browser SDK’s amount-display prerequisite, payment method selection, and return behavior.
- [[source-stripe-checkout-elements-quickstart#November 2026 Stripe.js Checkout Elements SDK initialization|Stripe.js Checkout Elements SDK initialization]] documents the browser client secret, loader, address sync, saved payment methods, and Adaptive Pricing options.
- [[source-stripe-collect-addresses#November 2026 Checkout shipping address action|Checkout shipping address action]] documents programmatic shipping address entry and the wallet-address rule for Express Checkout payments.

- [[raw/stripe-js-custom-checkout-checkout-object-2026-11-07]] — November 2026 raw reference — Checkout actions.

## Historical Stripe.js v8 API Baseline

The `@stripe/stripe-js@8.11.0` declarations expose three distinct Checkout entrypoints:

- `stripe.initCheckout(options)` initializes the Checkout Elements-style `StripeCheckout` interface.
- `stripe.initCheckoutElementsSdk(options)` is an alias for that same interface and integration pattern.
- `stripe.initEmbeddedCheckout(options)` returns a separate `StripeEmbeddedCheckout` instance with `mount`, `unmount`, and `destroy`.

The v8 `StripeCheckout` interface provides element creation and lookup plus `loadActions()`. Its actions cover confirmation, promotion codes, shipping and billing addresses, contact details, line-item quantities, tax IDs, shipping options, and server updates. These declarations are a historical package baseline; later major versions can rename or reshape the interfaces without erasing the v8 evidence. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

## Historical Stripe.js v9 API Transition and Delta

The retained `@stripe/stripe-js@9.12.1` declarations target the `dahlia` Stripe.js train and reshape the v8 Checkout entrypoints:

- `initCheckout()` is removed in favor of `initCheckoutElementsSdk()`.
- `initCheckoutFormSdk()` adds a beta Checkout Form SDK whose UI owns contact, address, and tax-ID updates rather than exposing those imperative action methods.
- `initEmbeddedCheckout()` becomes `createEmbeddedCheckoutPage()`.
- Payment Form Element naming becomes Checkout Form.
- Checkout actions add element validation and optional-line-item add/remove operations.
- Session state adds optional items, removable line items, price IDs, decimal unit amounts, currency options, and surcharge status and totals.

This is a cumulative v8-to-v9 package comparison, not the 9.12.1 patch note alone. The [[source-stripe-checkout-elements-beta-changelog]] remains dated beta-to-Basil-to-Clover migration evidence; its November 7, 2026 capture explicitly excludes integrations on Clover or later. Its former “latest” label and Clover `initCheckout()` example are not current for the retained v9 declarations. The refreshed illustrative pre-Basil Endive beta header does not establish an Endive beta integration path.

The approved `@stripe/stripe-js@9.13.0` delta adds `features.promotionCodeCollection?: 'auto' | 'never'` to Checkout Form options. Its default is `auto`; `never` suppresses the collection UI. This is only a display control when the server-created Checkout Session already enables `allow_promotion_codes`, not a client-side replacement for that Session setting.

The approved `@stripe/stripe-js@9.14.0` delta adds Payment Element `walletOptions` to the Checkout Elements path, allowing wallet email and phone collection to be required at creation and updated later. It also marks Embedded Checkout `onShippingDetailsChange` deprecated because dynamic shipping updates are deprecated in that surface.

- [[source-stripe-checkout-quickstart#September 2025 Clover Stripe.js Checkout redirect removal|September 2025 Clover Stripe.js Checkout redirect removal]] — The September 30, 2025 Clover changelog documents `stripe.redirectToCheckout` removal and separate migrations for client-only paths and Session URL redirects.

- [[source-stripe-checkout-quickstart#March 2026 Dahlia Stripe.js Embedded Checkout initialization|March 2026 Dahlia Stripe.js Embedded Checkout initialization]] — The March 25, 2026 hosted Stripe.js changelog documents `IntegrationError` for the old Embedded Checkout initializer and preserves the options and return type on the renamed method.

## Stripe.js 9.16.0 Checkout Declaration Delta

Checkout Elements SDK gains beta `createLinkSignupElement` and `getLinkSignupElement`, with optional string defaults for email/name/phone. Validation-error Element discriminants now include `linkSignup`. This does not add a corresponding factory to Checkout Form SDK or prove a React binding; see [[stripe-link]].

`StripeCheckoutLineItem` adds required-but-nullable `pricing` and `transformQuantity`. Pricing discriminates graduated versus volume tiers and includes `tiers` plus nullable `recurringTiers`. Each tier records its upper bound, nullable unit/flat amounts (including decimal variants), quantity and nullable total. Amount fields use `StripeCheckoutAmount` objects, not plain decimal strings. Quantity transformation records `divideBy`, `round: 'up' | 'down'`, and `packageCount`.

These are response/display contracts for merchant-built summaries, not a pricing engine or client-side price-setting API. The earlier "no order summary" description concerns prebuilt UI, not absence of session data. Typed mocks need the new fields (null when inapplicable), and readers must handle nullable pricing/tier values. No server pricing, runtime rollout or eligibility was verified. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

## Stripe.js 10.2.0 Checkout Elements Actions

`@stripe/stripe-js@10.2.0` adds `updateIndividualName(string | null)` and `updateBusinessName(string | null)` to the successful `loadActions()` result from `initCheckoutElementsSdk()`. The session has a required-but-nullable `nameCollection` whose individual and business name fields are also nullable. The separate Checkout Form SDK omits these imperative actions and does not expose the new `getContactDetailsElement()` getter. `applyPromotionCode()` now has a typed `promotionCodeAmountInsufficient` error branch. These declarations do not prove hosted runtime rollout or React binding changes. See [[source-github-stripe-js]].

- [[source-stripe-tax-id-element#November 2026 Checkout Tax ID Element options|November 2026 Checkout Tax ID Element options]] provides dated browser visibility, validation and verification behavior alongside the separate package declaration.
- [[source-stripe-js-custom-checkout-update-business-name|Stripe.js updateBusinessName]] documents the browser Session prerequisite and confirm-time conflict with a mounted Tax ID Element collecting the business name.

- [[raw/stripe-js-custom-checkout-get-contact-details-element-2026-11-07]] — November 2026 raw reference — Get the Contact Details Element.

- [[raw/stripe-js-custom-checkout-update-individual-name-2026-11-07]] — November 2026 raw reference — Update the Customer's individual name.

- [[raw/stripe-js-custom-checkout-update-tax-id-info-2026-11-07]] — November 2026 raw reference — Update the Customer's business name and tax ID.

## Stripe.js 10.4.0 Checkout Value and Availability Types

`@stripe/stripe-js@10.4.0` adds optional `value.payment?.billingDetails?.name` to Checkout Form's `change` and `getValue()` types. It also adds `availablepaymentmethodschange` to the Checkout Sessions Express Checkout Element. These are typed client observations, not authoritative payment status or independent React-wrapper changes. See [[source-github-stripe-js]] and [[stripe-express-checkout-element]].

## Stripe.js 10.5.0 Checkout Form Amount Summary

The Checkout Form SDK's `createForm()` accepts `features.amountSummary.expanded` in `@stripe/stripe-js@10.5.0`. By the declaration, `'auto'` (default) starts collapsed when there is expandable content and lets the buyer toggle it; `'always'` keeps it open. This is a Form creation option, not an API for setting the Session amount, and does not establish hosted rollout or a React-wrapper change. See [[source-github-stripe-js]].

## Checkout Form access at d733afe (unreleased)

At `default-branch@d733afe`, Stripe.js still accepts `layout: 'expanded'` (single step) or `'compact'` (multiple steps) in `createForm()`. The new comment explicitly requires beta access for `compact`, consistent with the [[source-stripe-checkout-form-quickstart#November 2026 Checkout Form quickstart|request-only preview in the quickstart]]. Layout chooses the form flow. The separate `features.amountSummary.expanded` option controls the amount breakdown.

> [!warning] Contradiction
> Compared with `10.5.1`, `initCheckoutFormSdk()` loses its general beta warning, but `StripeCheckoutFormSdk`, `createForm()` and `getForm()` still carry beta notices at the same SHA. The signatures did not change. Verify access before selecting `compact`; successful compilation does not establish account eligibility. See [[source-github-stripe-js#Checkout Form access at d733afe|the declaration comparison]].

## React Stripe.js v6.8 Binding

`@stripe/react-stripe-js@6.8.0` binds the v9 Checkout contracts into two provider-specific React surfaces:

- `CheckoutElementsProvider` initializes `initCheckoutElementsSdk()`, and `useCheckoutElements()` returns the Elements action and session surface.
- `CheckoutFormProvider` initializes the beta `initCheckoutFormSdk()`, and `useCheckoutForm()` returns the narrower Form action and session surface.
- `useCheckout()` remains a backward-compatible Elements-shaped alias, deprecated since v6.3.0; the v6 comment planned removal in v7, but the retained 7.0.0 code still exports it (see below).
- Both providers initialize once, accept a sync Stripe object, promise, or `null` for SSR, and reject changing the Stripe prop after it has been set.
- The `/checkout` entrypoint also exposes Payment, Express Checkout, address, Tax ID, Contact Details, Checkout Form, Currency Selector, and beta Terms components.

Embedded Checkout remains a separate root-package path through `EmbeddedCheckoutProvider` and `EmbeddedCheckout`. Its provider accepts either `clientSecret` or `fetchClientSecret`, creates the embedded page once, and destroys it on unmount. These React bindings depend on `@stripe/stripe-js`; they do not independently prove the behavior or rollout of the Stripe-hosted runtime. See [[source-github-react-stripe-js]].

The `@stripe/react-stripe-js@6.8.1` documentation makes Checkout Sessions with `ui_mode: 'elements'` the recommended starting point for most new custom React checkout pages. The server creates the Session from trusted pricing data and returns its client secret; the client passes that secret to `CheckoutElementsProvider`, reads state through `useCheckoutElements()`, and confirms through `checkout.confirm({returnUrl})`. The lower-level `Elements` plus Payment Intents path remains documented for existing integrations or cases requiring finer-grained control. This is a guidance and demo change, not a removal of Payment Intents support or a React runtime API change.

The April and November 2026 [[source-stripe-payment-intents#Checkout Sessions and Payment Intents|Payment Intents guide]] shows the Session secret initializing `ui_mode: 'elements'` with `CheckoutElementsProvider` in React or `initCheckoutElementsSdk` and `loadActions()` in HTML. The Intent-based Elements path uses a PaymentIntent secret for its own confirmation. The separate [[source-stripe-checkout-sessions]] overview retains the literal `ui_mode: 'custom'` in its examples.

Version `6.8.2` strengthens that example without changing the runtime surface. The server must verify `session.client_secret`; the client should handle loading and initialization errors, require `checkout.canConfirm`, disable duplicate submission, process both returned and thrown confirmation errors, and validate the Session-creation HTTP response. Removing the complete Payment Intents snippet from the README does not deprecate that lower-level integration path.

- [[source-stripe-js-react-stripe-js]] — November 2026 website chapter for Checkout Elements and CheckoutForm provider selection, Session readiness, confirmation and component props. The retained package versions have separate evidence.

- [[raw/stripe-js-react-stripe-js-checkout-form-use-checkout-2026-11-07]] — November 2026 React Checkout Form raw reference — use checkout.

### React Stripe.js 6.10.0 Link Signup delta

The separately retained `@stripe/react-stripe-js@6.10.0` adds the beta `/checkout` `LinkSignupElement` wrapper with `StripeCheckoutLinkSignupElementOptions`. It requires `CheckoutElementsProvider`; the creation branch checks for `createLinkSignupElement` and throws an explicit error when absent, documenting Checkout Form as unsupported. This supplies React binding evidence beyond the Stripe.js 9.16.0 declaration record above. Its peer range is `@stripe/stripe-js >=9.16.0 <10.0.0`; beta access and hosted runtime behavior remain unverified. See [[source-github-react-stripe-js]] and [[stripe-link]].

### React Stripe.js 6.11.0 initialization handling

Both Checkout providers now surface rejected Stripe promises, invalid asynchronously resolved Stripe objects, and synchronous SDK initialization/loadActions exceptions through their hook error state. Invalid synchronous Stripe props still throw during render. StrictMode observes discarded derived promises, but the release adds no automatic retry. SDK-only consumers are separated from session updates; checkout hooks retain loading/error/success semantics. See [[source-github-react-stripe-js]].

### React Stripe.js 7.0.0 full baseline

The React wrapper now requires Stripe JS `>=10.0.0 <11.0.0`, with React/React DOM peers unchanged at `>=16.8.0 <20.0.0`. The `/checkout` Elements and beta Form providers, loading/error/success states, SDK/session separation, appearance/font updates and matching hooks remain. `useCheckoutElements()` and `useCheckoutForm()` compute their memoized result before the successful-state wrong-provider guard; the guard still throws. The package's root Payment Request Button wrapper is removed, but this is not removal of the Checkout Elements or Embedded Checkout paths. Source: [[source-github-react-stripe-js]].

> [!warning] Contradiction
> The 7.0.0 JSDoc still says `useCheckout()` will be removed in 7.0.0, yet that release implements and re-exports it. Keep the older plan as historical evidence, not an actual removal. Prefer the provider-specific hooks; no new payment capability, beta eligibility or hosted-runtime behavior is proven. See [[stripe-elements]], [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

### React Stripe.js 7.0.1 Embedded Checkout registration

`@stripe/react-stripe-js@7.0.1` fixes the root `EmbeddedCheckoutProvider`'s wrapper registration. The effect depends on the embedded Checkout instance and passes the Stripe object, not its React ref container. This restores wrapper attribution when the Stripe instance exposes the registration methods; it does not change the Session, client-secret, or payment flow. See [[source-github-react-stripe-js]].

### React Stripe.js 7.1.0 Payment Element and pricing

The `/checkout` `PaymentElement` inherits the beta `onFieldChange` prop, but the separate `CheckoutForm` does not gain that prop. The beta `PricingProvider` and hooks are in the distinct `/pricing` subpath, not a new Checkout provider in `/checkout`. `@stripe/react-stripe-js@7.1.0` requires Stripe.js `>=10.3.0 <11.0.0`. See [[source-github-react-stripe-js]] and [[stripe-pricing-sdk]].

### React Stripe.js 8.0.1 Checkout Form compatibility

The `8.0.1` patch changes publishing instructions, not the React checkout API. Pass `layout` and `features.amountSummary.expanded` to `CheckoutForm` through its `options` prop. The installed Stripe.js declarations determine which options TypeScript accepts. Layout and confirmation compiled with `10.3.0` and `10.4.0`, but adding the amount summary required `10.5.0` or `10.5.1` in the tested releases. This display setting does not change the amount charged. See [[source-github-react-stripe-js#Checkout Form compatibility in 8.0.1|the compatibility checks]].

### React Checkout Form demo at 9bc4341 (unreleased)

The [[source-github-react-stripe-js#Checkout Form demo at 9bc4341|React demo on master]] now calls `loadStripe(pk)` without the beta flag shown in the `8.0.1` example. Use `CheckoutFormProvider` for the Checkout Session client secret and pass `layout` to `CheckoutForm` itself. The demo starts with `expanded`. This change does not affect `EmbeddedCheckoutProvider`.

> [!warning] Contradiction
> The React `CheckoutFormProps` comment still says beta access is required. [Stripe's quickstart](https://docs.stripe.com/checkout/form/quickstart) uses plain initialization and distinguishes single-step `expanded` from multi-step `compact`, which requires private preview access. The demo's layout selector does not establish merchant eligibility. See also the separate [[source-github-stripe-js#Checkout Form access at d733afe|Stripe.js declarations]].

## Checkout Sessions vs Payment Intents (for Elements)

Both integrate with Elements + Appearance API. **Use Checkout Sessions for most integrations** — it handles the same payment flows as Payment Intents with significantly less code.

| Feature | Checkout Sessions | Payment Intents |
| --- | --- | --- |
| Tax calculation | Built-in (`automatic_tax.enabled`) | Manual Tax API integration |
| Subscriptions | Built-in | Manual Subscriptions API |
| Coupons & discounts | Built-in | Manual calculation |
| Shipping costs | Built-in | Manual calculation |
| UI flexibility | Hosted page + embedded + custom | Custom Elements only |
| Address collection | Built-in (billing, shipping, customer) | Manual |
| Order tracking & receipts | Built-in | Custom implementation |
| Amount updates | Dynamic line item updates | Manual |
| Session expiration | Automatic after 24 hours | None |
| Webhook events | Full checkout lifecycle | Payment status only |
| **Adaptive Pricing** | ✓ Exclusive to Checkout Sessions | ✗ Not available |

The November 7, 2026 [[source-stripe-elements-advanced-payments|Advanced Elements matrix]] lists Multicapture, Overcapture, Extended authorization and Incremental authorization for both APIs under its IC+ only footnote. The May 11, 2026 [[source-stripe-overcapture|Overcapture guide]] describes the IC+ offering and gives standard-pricing users a Support route to ask about access. Exceptions, plan changes and actual access are unverified.

- [[source-stripe-checkout-elements-quickstart#September 2026 Endive Stripe.js Checkout canConfirm during updates|September 2026 Endive Stripe.js Checkout canConfirm during updates]] — The September 2026 hosted Stripe.js notice describes `canConfirm` while Checkout server updates are queued or in progress.

- [[source-stripe-js|Stripe.js browser reference]] — Browser entry points for the full embedded Checkout page, composable Checkout Elements and the embedded Form.
- [[source-stripe-js-custom-checkout-create-payment-element|Checkout Payment Element factory]] documents per-method billing fields, Checkout update and confirmation responsibilities, and wallet contact collection.
- [[source-stripe-js-custom-checkout-session-object|Browser Checkout Session object]] documents current state readback, confirmation readiness, browser status and display amounts.

- [[raw/stripe-js-custom-checkout-element-events-on-loaderstart-2026-11-07]] — November 2026 raw reference — LoaderStart event.

- [[source-stripe-collect-addresses#November 2026 Checkout shipping address action]] — November 2026 Stripe guide — Update the Customer's shipping address.

## Key Capabilities

- **100+ payment methods** — dynamic presentment based on location, currency, transaction
- **Adaptive Pricing** — auto local currency in 150+ countries (always enabled for Payment Links; available for Checkout); merchant pays 0%, customer pays 2–4% fee; unlocks 20 local PMs; `presentment_details` in webhook; see [[stripe-adaptive-pricing]]
- **Subscriptions**: recurring prices → subscription mode
- **Save payment methods**: `payment_intent_data.setup_future_usage` or `saved_payment_method_options.payment_method_save`
- **Auth + capture**: `payment_intent_data.capture_method: 'manual'`. The April and November 2026 [[source-stripe-auth-and-capture|hold guides]] use the PaymentIntent ID from the Session to capture. The May 11, 2026 [[source-stripe-overcapture|Overcapture guide]] requires `payment_intent_data.capture_method=manual` for hosted and embedded Checkout, although both Session examples omit it. Embedded Session `complete` can precede PaymentIntent capture. Check the PaymentIntent and latest Charge server-side.
- [[source-stripe-api-checkout-sessions-create#September 2025 Clover Checkout capture method overrides|September 2025 Clover Checkout capture method overrides]] — The September 30, 2025 Clover release describes per-method manual capture on Checkout Session Create and the distinct scope of the REST method rows.
- **Mobile** — For Checkout Sessions, the [[source-stripe-accept-a-payment#December 29, 2026 · Online payments|December 29 overview]] lists Mobile Checkout Elements in private preview. The advanced route with Payment Intents uses the Mobile Payment Element for iOS, Android and React Native. PaymentSheet examples on that route do not establish native Checkout Sessions support.

- [[raw/stripe-changelog-acacia-2024-11-20-advanced-card-features-2026-11-07]] — 2024-11-20.acacia reference. Four Checkout card authorization and capture options for IC+ payment-mode manual-capture Sessions.

- [[source-stripe-api-checkout-sessions-create#July 2025 Basil Checkout app-to-web origin context|July 2025 Basil Checkout app-to-web origin context]] — July 2025 Basil changelog for Checkout Session app-to-web origin context and Create and object scope.

## Notable Details

- **Custom domains**: Paid feature for hosted Checkout, Payment Links and the customer portal. The November 7, 2026 [[source-stripe-managed-payments-how-it-works|Managed Payments guide]] excludes custom domains from Managed Payments checkouts.
- **Link payment-method domains**: The separate [[source-stripe-pmd-registration|registration guide]] documents every displaying domain and subdomain for Link in Elements and the embedded Checkout form in its May 2026 capture. In November the lead retains that UI scope and links Dashboard and API variants. The May [[source-stripe-checkout-link|Link with Checkout guide]] gave an unqualified registration statement, which its November capture omits. Its Checkout Session examples use the hosted success URL. The embedded flow has its own return URL rules.
- **Session expiry**: 24h default; configurable 30min–24h via `expires_at`; can also expire manually via API

- **Cancel a Checkout payment or setup flow**. The November [[source-stripe-api-checkout-sessions-object#Intent control and cancellation|Checkout Session object reference]] routes cancellation to Session expiration. The separate PaymentIntent Cancel API documents direct cancellation of a Checkout-linked PaymentIntent in `requires_capture`.

- **Manual Session expiry**. The November 2026 [[source-stripe-api-checkout-sessions-expire|Expire a Checkout Session API]] expires an `open` Session. The customer can no longer complete that Session, and the operation returns an error for an already-expired or otherwise ineligible Session.

> [!warning] Contradiction
> The Checkout Session object reference gives a broad prohibition. The separate [[source-stripe-payment-intents#Lifecycle and cancellation|PaymentIntent Cancel reference]] documents direct cancellation for a Checkout-linked PaymentIntent in `requires_capture`.

- **Mixed cart**: set `mode: 'subscription'` + include both recurring + one-time Price IDs in `line_items`
- **Save payment methods**: `payment_intent_data.setup_future_usage` (payment mode) or automatic saving in subscription mode can save cards for later charges, but those cards have `allow_redisplay: 'limited'` and don't prefill returning Checkout purchases. With `saved_payment_method_options.payment_method_save: 'enabled'`, an optional customer consent checkbox can save an eligible card with `allow_redisplay: 'always'` for Checkout prefill; Checkout only prefills saved cards.
- **Guest customers.** When a Session has no associated Customer or customer-configured Account, Checkout can group payments as guest payments. To associate a returning customer when creating the Session, the merchant can supply an existing Customer ID in `customer` or a customer-configured Account ID in `customer_account`. Stripe groups guest payments by card, email or phone. Guest records are read-only and cannot save payment methods or support later charges. `customer_creation` controls automatic Customer creation. Find guests in Dashboard → Customers → Guests. They are absent from Payments exports.
- **Checkout for agents**: structured controls + programmatic guidance for AI agents navigating checkout pages (currency, limits, next steps)
- **Address collection**: `billing_address_collection: 'required'` to always collect billing address; `shipping_address_collection.allowed_countries` for shipping (ISO two-letter codes); shipping details in `shipping_details` property + `checkout.session.completed` webhook
- **Shipping rates (2026-04-21 guide)**: `shipping_options` with a pre-created ShippingRate ID or inline `shipping_rate_data` on payment-mode Sessions; its fixed-rate examples charge one amount for the order rather than scaling by item count. The first option in the `shipping_options` array is pre-selected for the customer. Delivery estimates use `hour`/`day`/`business_day`; shipping tax can use `tax_code: 'txcd_92010001'`. That guide separately linked dynamic shipping-rate updates as a preview feature. See [[source-stripe-charge-shipping]] for the dated two-path guide and later variant index.
- **Payment method migration**: remove `payment_method_types` to use Dashboard-managed dynamic methods; non-default PMs (bank redirects) turn off on migration — re-enable in Dashboard; Apple Pay on by default, Google Pay off by default; Google Pay filtered when automatic_tax + no shipping address
- **Delayed notification PMs** (April 21, 2026 guide): if the integration plans to use Bacs, bank transfers, Boleto, Canadian PAD, Konbini, OXXO, Pay by Bank, SEPA, or ACH, its delayed-payment fulfillment flow needs to distinguish authorization from payment success. For webhook-driven automatic fulfillment, the guide says an update might be needed when adding the first delayed method: check `payment_status === 'paid'` before fulfilling on `checkout.session.completed`, and handle later `checkout.session.async_payment_succeeded` or `checkout.session.async_payment_failed`. See [[source-stripe-migrate-payment-methods-dashboard]].
- **Dynamic shipping options (historical Embedded Checkout path)**: `permissions.update_shipping_details: 'server_only'` and `onShippingDetailsChange` previously supported server recalculation, but `@stripe/stripe-js@9.14.0` deprecates the callback because dynamic shipping updates are deprecated in Embedded Checkout. Preserve older guidance for existing-version maintenance and verify the current replacement before new implementation.
- **Dynamic line items (dated UI scope)**: The 2026-04-20 shipping summary recorded hosted/embedded Checkout line-item updates as unsupported or in development. A separate 2026-04-21 guide demonstrates an Elements Checkout Session in subscription mode with a server `sessions.update` and client `runServerUpdate` pattern; its code sets `apiVersion: "2025-03-31.basil"`. The 2026-11-07 capture is a Full page/Embedded form variant index with no support matrix or implementation body. Do not infer current hosted, embedded, Elements, or payment-mode support from its labels. See [[source-stripe-checkout-custom-shipping-options]] and [[source-stripe-checkout-dynamic-line-items]].

- **Updating an active Checkout payment attempt**. The November 2026 [[source-stripe-api-checkout-sessions-update#PaymentIntent update restrictions|Checkout Session Update API]] documents that changing `payment_intent_data` on an active `elements` Session in `payment` mode abandons an attempt requiring customer action or confirmation and resets the Intent to `requires_payment_method`.

- **Manual approval** (CS only): run server-side logic (fraud, inventory, PM checks) before finalizing payment; compatible with dynamic line items; PI alternative is "finalize payments on server" — see [[source-stripe-checkout-manual-approval]]
- **Credits** (private access): pass available credit amount into session; applied after tax + shipping; Stripe doesn't track balances — merchant manages; retrieve session after completion for reconciliation; use cases: store credit, prepaid gift cards; CS API only — see [[source-stripe-checkout-redeem-credits]]
- **Mid-checkout customer attachment (November 7, 2026 preview)**: [[source-stripe-checkout-update-customer]] describes attaching a Customer to an already-created Checkout Session when a guest logs in during checkout; saved payment methods, email and billing information can populate without losing entered data. The November page requests preview access by email. Neither its new capture nor the April 21, 2026 prior capture specifies `checkout.sessions.update(...)` syntax, a particular initial `customer` value, API version or Checkout UI mode; an access request does not prove entitlement or payment success.
- **Adjustable quantities (2026-04-21 Elements example)**: Enable `adjustable_quantity` on Checkout Session `line_items` at server-side Session creation; the captured payment-mode example uses `ui_mode: 'elements'`. Defaults are minimum 0 and maximum 99, with configurable maximum up to 999999; the last item cannot be removed and adding line items is outside this quantity-only integration. For the captured Elements/custom Checkout client route, `actions.updateLineItemQuantity({ lineItem: id, quantity })` (React: `checkoutState.checkout.updateLineItemQuantity`) updates by Session line-item ID. After payment completes, the guide shows retrieving finalized quantities via `sessions.listLineItems(id, { limit: 100 })` and using metadata to reconcile internal IDs; its fulfillment handler is an unfinished TODO, not evidence of successful fulfillment. The 2026-11-07 capture is only a Full page/Embedded form variant index and does not verify that either variant uses these same calls. See [[source-stripe-checkout-adjustable-quantities]].
- **Pay-what-you-want / tips / donations**: `custom_unit_amount: { enabled: true }` on Price; optional `preset`/`minimum`/`maximum` bounds; single line item only (qty = 1); no promo codes, discounts, or recurring
- **Discounts**: `discounts: [{ coupon: 'ID' }]` (server-applied) or `allow_promotion_codes: true` (customer input field); max 1 per session; Coupon object supports `percent_off`/`amount_off`, `applies_to`, `max_redemptions`, `redeem_by`; Promotion Codes add customer/first-time/minimum-amount restrictions on top; client API: `actions.applyPromotionCode(code)` / `actions.removePromotionCode()` (removes ALL); codes permanently inactive once expired or depleted — cannot reactivate
- **Dynamic discounts** (private preview): `permissions.update_discounts: 'server_only'` + `runServerUpdate`; inline `coupon_data` (no pre-existing Coupon needed); remove via `discounts: []`; see [[source-stripe-checkout-dynamic-discounts]]
- **No-cost orders**: `unit_amount: 0` or 100% off coupon; requires API 2023-08-16+; no payment method collected; guest customers not supported (unit_amount=0 path); fulfill via `checkout.session.completed` only (no PaymentIntent on free sessions)
- **Setup mode** (`mode: 'setup'`) saves payment details without charging. The November 2026 [[source-stripe-api-checkout-sessions-create#Session mode and payment methods|Checkout Session Create reference]] requires `currency` when `allowed_payment_method_types` is unset. The April [[source-stripe-checkout-save-and-reuse|setup guide]] covers the default dynamic-method flow, SetupIntent retrieval, PaymentMethod attachment where needed, and later off-session charging.
- **Save during payment**: two strategies — (1) `payment_intent_data.setup_future_usage: 'off_session'` (saves, won't prefill, `allow_redisplay: 'limited'`); (2) `saved_payment_method_options.payment_method_save: 'enabled'` (customer checkbox, prefills, `allow_redisplay: 'always'`); requires `customer_creation: 'always'` if no existing customer; consult legal team (GDPR)
- **Optional items**: `optional_items` array (same structure as `line_items`); up to 10; supports `adjustable_quantity`; customers can always remove; incompatible with upsells, custom amounts, `setup` mode, recurring in payment mode; cross-sells (product catalog-based) auto-appear but disappear when `optional_items` is explicitly set
- **Phone number collection** — Set `phone_number_collection.enabled` to `true` when creating a `payment` or `subscription` Session. For Checkout Address Elements, this enables collection. The field stays hidden with the default `auto` or with `never`. Set `fields.phone` to `always` on one billing or shipping Element to display a required field. Checkout uses its value automatically. Clear a previously supplied number with `updatePhoneNumber(null)` before switching. Do not supply a competing update or a `phoneNumber` confirmation option. See [[source-stripe-changelog-endive-2026-12-16-add-address-element-phone-collection-to-checkout#December 29, 2026 · Adds phone number collection to the Address Element in Checkout Sessions|Session configuration]] and [[source-stripe-js-custom-checkout-update-phone-number#December 29, 2026 · Update the Customer's phone number|phone number updates]]. The general collection guide documents E.164 formatting except for wallets and retrieval from `Account.contact_phone`, `Customer.phone` or `CheckoutSession.customer_details.phone`.
- **Name collection**: `name_collection` with `business` and/or `individual` sub-objects; first-class top-level fields (separate from billing/shipping names); in the Elements integration a required business name may reposition or disable express checkout buttons ([[source-stripe-payments-advanced-collect-names]]); `Customer.name` auto-set from business_name or individual_name
- **Promotional email consent**: `consent_collection: { promotions: 'auto' }` adds a jurisdiction-aware checkbox; consent stored in `CheckoutSession.consent.promotions`; retrieve via `checkout.session.completed` webhook
- **Custom fields**: `custom_fields` array on session create; up to 3; types: `text` (255 chars), `numeric` (255 digits), `dropdown` (200 options); not in `setup` mode; optional, default values, min/max length; retrieved via `checkout.session.completed` webhook
- **Custom text**: `custom_text` param; 4 placements (`shipping_address`, `submit`, `after_submit`, `terms_of_service_acceptance`); up to 1200 chars; Markdown supported
- **ToS consent**: `consent_collection.terms_of_service: 'required'`; verified via `consent.terms_of_service = 'accepted'` in webhook; customize checkbox text with `custom_text.terms_of_service_acceptance`
- **Submit button.** Only `payment` and `subscription` Sessions accept `submit_type`. Omit it when `ui_mode=elements`. A blank or `auto` value defaults to `pay` for one-time payments and `subscribe` for subscriptions. See [[source-stripe-api-checkout-sessions-create#December 29, 2026 · Create a Checkout Session|Session creation]] and [[source-stripe-api-checkout-sessions-object#December 29, 2026 · The Checkout Session object|Session fields]].
- [[source-stripe-api-checkout-sessions-create#November 2024 Acacia recurring Checkout submit type|November 2024 Acacia recurring Checkout submit type]] — 2024-11-20.acacia changelog for subscription-mode submit buttons and separately scoped Payment Link Update support.
- **Payment method reuse agreement**: auto-shown in setup/subscription/payment+future_use; hide with `consent_collection.payment_method_reuse_agreement.position: 'hidden'`; replace with `custom_text.after_submit`
- **Policies**: return/refund, contact info, ToS/privacy links — configured in Dashboard Checkout Settings, not per-session API

- [[source-stripe-api-checkout-sessions-object#August 2022 Checkout PaymentIntent creation timing|August 2022 Checkout PaymentIntent creation timing]] — Dated API change for PaymentIntent creation timing in Checkout payment mode.
- [[source-stripe-api-checkout-sessions-create#August 2022 Checkout shipping rates parameter migration|August 2022 Checkout shipping rates parameter migration]] — Dated Checkout Session Create request migration from `shipping_rates` to `shipping_options`.
- [[source-stripe-api-checkout-sessions-create#August 2022 Checkout coupon parameter migration|August 2022 Checkout coupon parameter migration]] — Dated Checkout Session Create coupon parameter migration.
- [[source-stripe-api-checkout-sessions-object#September 2024 Acacia Checkout line item description|September 2024 Acacia Checkout line item description]] — Dated Checkout Session response optionality for a line item's `description`.

- [[source-stripe-how-checkout-works#September 2025 Clover Stripe.js regional card postal codes|September 2025 Clover Stripe.js regional card postal codes]] — The September 30, 2025 Clover change narrows automatic card postal code collection in three regions and gives separate Checkout and Payment Element paths when automatic tax is disabled.

- [[raw/stripe-js-custom-checkout-apply-promotion-code-2026-11-07]] — November 2026 raw reference — Apply a promotion code.

- [[raw/stripe-js-custom-checkout-update-phone-number-2026-11-07]] — November 2026 raw reference — Update the Customer's phone number.

- [[raw/stripe-js-custom-checkout-update-shipping-option-2026-11-07]] — November 2026 raw reference — Update the selected shipping option.

## Server SDK 23.2.0: Automatic-Tax Address Precision

`stripe@23.2.0` declares `automatic_tax.address_collection_precision` as `full` (default) or `minimal`. The generated comments limit it to `ui_mode: 'form'`, automatic tax enabled, automatic billing address collection, and the Session billing address as the resolved tax address source. Do not assume it controls an Elements flow or all address inputs. See [[source-github-stripe-node]].

## Server SDK 23.1.0: Update an Active Elements Session

`stripe@23.1.0` types a limited `payment_intent_data` subset on Checkout Session update. Its generated contract limits this to active `ui_mode: 'elements'` Sessions in payment mode. If the underlying intent requires action or confirmation, the update abandons the current attempt and returns it to `requires_payment_method`. Changes to `setup_future_usage` must be wrapped in and awaited through `runServerUpdate`. This is not a general replacement for PaymentIntent update or for other Checkout UI modes. See [[source-github-stripe-node]].

## Server SDK 23.0.0 Endive Boundary

Checkout Session create removes `payment_method_types` and adds `allowed_payment_method_types`; the new field filters the dynamically eligible set, not an unconditional static selection. Session response typing adds a nullable allowlist. The same package adds line-item product `tax_details`, BLIK mandate/off-session options, SeQura capture options and PayPay/SeQura enum values. Custom-field label comments now allow 100 characters. This does not establish account enablement, web/native UI support or geographic eligibility. Earlier API examples remain versioned references. Source: [[source-github-stripe-node]].

## PHP SDK 22.0.0 Endive Boundary

PHP `stripe-php@22.0.0` removes request-side `payment_method_types` from Checkout Session create and adds `allowed_payment_method_types`. The response still has its version-qualified method fields; Payment Links are not part of this removal. Generated Checkout comments now scope `permissions.update_shipping_details` to `ui_mode=elements`, not the earlier `custom` label. Treat these as version-specific contracts, not proof of universal feature rollout. Source: [[source-github-stripe-php]].

## PHP SDK 21.3.0 Additions

PHP `stripe-php@21.3.0` exposes `payment_method_options.card.restrictions.funding_types_blocked` on Checkout Session create/response definitions. This parallels the independently retained Node contract but does not prove merchant eligibility or a hosted rollout. Source: [[source-github-stripe-php]].

## Server SDK 22.6.0 Additions

`stripe@22.6.0` adds `payment_method_options.card.restrictions.funding_types_blocked` to Checkout Session create parameters and response typing, with documented values `credit`, `debit` and `prepaid`. Its generated `permissions.update_shipping_details` comments now limit that setting to `ui_mode=elements`, reinforcing the version boundary on the historical Embedded Checkout guidance above. SDK declaration availability does not establish merchant eligibility or hosted runtime rollout. Source: [[source-github-stripe-node]].

## Android 24.1.0 Google Pay and automatic tax

In private-preview Mobile Checkout Elements, a successful Google Pay address update can return a new total. Confirmation uses that total when present and otherwise the Checkout Session amount. A completed wallet step supplies a payment method, not proof of payment. A new card returned with an ID during Link sign-up can retain the buyer's save choice only when the session offers saving and the Intent is a PaymentIntent. See [[source-github-stripe-android]].

## Android 24.2.0 Discount labels

In private-preview Checkout Elements, `DiscountAmount.displayName` can be empty when there is neither a coupon name nor a promotion code. Display the amount even when the label is blank. The tagged change clarifies documentation, not discount calculation. See [[source-github-stripe-android]].

## Android 24.3.0 One-time item discounts

The private-preview order summary now exposes `OneTimePrice.Item.AmountDetails.discount` per item. Its subtotal is before discounts and exclusive tax. This is distinct from the aggregate discount label and does not make the restricted promotion-code method a public merchant API. See [[source-github-stripe-android]].

## React Native 0.86.0 Checkout Elements

The root again exports the **private-preview** Checkout Sessions integration, now as `createCheckoutElements` / `useCheckoutElements` and SDK-owned views. Configuration and eligibility determine the handles: check for null before rendering. The native Express Checkout Element now supports results on both platforms for eligible wallets (Apple Pay on iOS, Google Pay on Android, Link). Hiding a wallet in Payment Element is separate from configuring Express Checkout. Use the express `onResult` callback for its flow, not a second confirmation. Check payment status on the server before fulfillment. `clearLocalCustomerData()` clears persisted Checkout authentication on logout, not saved payment methods. This does not establish web parity or general availability. See [[source-github-stripe-react-native]] and [[stripe-react-native-sdk]].

## React Native 0.85.1 Android Express Checkout Boundary

The internal Android path now passes configuration to the native Checkout controller and mounts a measured view for an SDK-owned element. Creation requires configuration and a nonempty native availability list for the handle; the separately serialized per-wallet fields still use unavailable placeholders. The supplied JavaScript `onResult` is stripped before bridging, and the retained React Native source does not show it being invoked. iOS rejects Express configuration, and neither platform restores public Checkout exports. Do not treat this as a supported merchant integration or as web [[stripe-express-checkout-element]] parity. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## React Native 0.85.0 Internal Checkout Elements

The wrapper renames its internal factory/hook to `createCheckoutElements` and `useCheckoutElements`, without restoring package-root or types-barrel exports. Express Checkout is scaffolding: supplying its configuration is rejected before native creation, the element handle is null without it, and the view throws. Both bridge serializers report Apple Pay, Google Pay and Link as unavailable placeholders in the new Express Checkout field, not runtime eligibility checks. This is separate from ordinary PaymentSheet and web [[stripe-express-checkout-element]]. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## React Native 0.84.0 Public-Export Boundary

At `0.84.0`, the React Native package root removes `useCheckout`, `createCheckout` and both Checkout element-view exports, while its types barrel removes Checkout exports. Implementations remain internal/private preview; this is not removal of ordinary Intent-based PaymentSheet. Preserve the following earlier-version integration history, but do not treat its root imports as a supported 0.84.0 API or prescribe deep internal imports. Internal code adds shipping appearance and an iOS Apple Pay hide option, not general-availability access. See [[source-github-stripe-react-native]] and [[stripe-react-native-sdk]].

## React Native 0.83.0 Private Preview

The later `0.83.0` additive baseline adds an opt-in native Shipping Address Element: configure `shippingAddressElement: {}` and use its nullable controller/hook handle. Presentation resolves after request, not dismissal or selection; observe session changes separately. It also reorganizes preview configuration type namespaces and removes Checkout-only billing collection configuration/Apple Pay merchant-country input. Ordinary Intent-based PaymentSheet is separate; preview access and backend fulfillment remain required. This newer record does not replace the version-specific 0.82.0 findings below. See [[source-github-stripe-react-native]] and [[stripe-react-native-sdk]].

## React Native 0.82.0 Private Preview

`@stripe/stripe-react-native@0.82.0` adds an SDK-owned inline Currency Selector, enabled by creation configuration when Adaptive Pricing is available and exposed as a nullable controller/hook element. Render `CheckoutCurrencySelectorElementView` only for a non-null element; configure appearance through Checkout rather than generic view props. Availability is not universal, and the earlier removed CurrencySelectorElement placeholder is not the same implementation.

The Payment Element view now accepts only its element, not ordinary ViewProps/style; move surrounding layout/accessibility to a parent. Checkout-only Google Pay `testEnv` and save-payment-method opt-in configuration are removed, without removing ordinary PaymentSheet/Platform Pay options. Android gains default-phone and font/shape/embedded-appearance mapping. iOS email updates and Android null shipping clearing now delegate to native, unlike the version-qualified 0.81.0 limitations below. Preview access, backend authority and runtime/eligibility limits remain unchanged. See [[stripe-react-native-sdk]], [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## React Native 0.81.0 Private Preview

The native Checkout Session path is separate from web Checkout and ordinary Intent-based PaymentSheet. `@stripe/stripe-react-native@0.81.0` replaces the modal presentation/confirmation stubs present through 0.80.0 with native calls on both platforms. `paymentElement.present()` resolves after requesting presentation, not after dismissal/selection; `confirm()` returns completed/canceled/failed and retains paid/unpaid/noPaymentRequired status, while bridge errors can reject. A completed SDK flow is not proof of paid funds. Keep server creation/pricing/fulfillment authoritative.

The APIs remain private preview. Host visibility/resume and per-controller confirmation guards apply; destruction cancels bridge work, without proving a payment was canceled server-side. iOS email updates and Android null shipping-address clearing remain unsupported. Do not infer web feature parity, subscription/merchant eligibility, device-tested checkout or automatic retries. Versioned implementation and evidence limits: [[stripe-react-native-sdk]], [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

## Fulfillment Pattern

- **Dual trigger**: webhook (required) + landing page (optional, for immediate UX)
- **`fulfill_checkout` function**: idempotent; expand `line_items`; record fulfillment status. The retained `payment_status !== 'unpaid'` pattern includes orders that require no immediate payment; for paid digital credits, require `payment_status === 'paid'` before granting, or wait for `checkout.session.async_payment_succeeded` when payment is delayed.
- **Events**: `checkout.session.completed` (immediate) + `checkout.session.async_payment_succeeded` (delayed PMs like ACH)
- **Landing pages.** Hosted Checkout can use a static `success_url` or a query flag. To retrieve the Session on the landing page, include `{CHECKOUT_SESSION_ID}` in that URL as in the Next.js example. Embedded Checkout uses `return_url` and Payment Links uses `after_completion.redirect.url` for redirects. See [[source-stripe-checkout-quickstart#December 29, 2026 · Full hosted page|December 29 guide]].
- Hosted Checkout waits up to 10s for webhook response before redirect; not supported for organization webhook endpoints

## Key Webhooks

| Event | Trigger | Action |
| --- | --- | --- |
| `checkout.session.completed` | Checkout Session completed; payment may still be pending for a delayed method | For paid orders, require `session.payment_status === 'paid'` before fulfillment; otherwise await asynchronous success and handle failure. For no-cost orders, fulfill on completion under the no-payment-required rule above. |
| `checkout.session.async_payment_succeeded` | Async method (ACH/voucher) succeeded | Fulfill order |
| `checkout.session.async_payment_failed` | Async method failed | Notify customer |

> Always fulfill via webhook — redirect alone is unreliable.

## Checkout vs Payment Links

| | Stripe Checkout | Stripe Payment Links |
| --- | --- | --- |
| Requires website | Yes for the web integration. Native Mobile Checkout Elements are in private preview. | No |
| Integration | Checkout Sessions API. Studio supports no-code Dashboard configuration. The November launch checklist still includes Session creation and webhook setup for Full page and Embedded form. | No code |
| Customization | High (brand settings + Appearance API) | Limited (15 brand settings) |
| Dynamic pricing | Via API / Adaptive Pricing | Adaptive Pricing (always on) |
| Reusability | Session-based (one-time) | Reusable link |
| Subscription upsells | Via API | Dashboard-only |
| Custom fields | Via API | Up to 10 (text/number/dropdown) |

- [[source-stripe-checkout-receipts#July 2025 Basil post-payment invoice rendering templates|July 2025 Basil post-payment invoice rendering templates]] — July 2025 Basil changelog for selecting post-payment invoice templates on Checkout Sessions and ordinary Payment Links.

## Stripe Tax Integration

- Enable with `automatic_tax: { enabled: true }` on the session
- New customers: address auto-collected and saved; no extra config
- Existing customers: verify address validity (`tax.automatic_tax = 'supported'` for Customers v1; `automatic_indirect_tax.status = 'active'` for Accounts v2); use `customer_update.shipping/address: 'auto'` to propagate checkout-entered address
- Google Pay requires shipping address or existing customer with saved shipping; Apple Pay requires v12+ browser
- See [[stripe-tax]] for full Stripe Tax concept page

- [[source-stripe-api-checkout-sessions-update#September 2025 preview Checkout Session tax and invoice updates|September 2025 preview Checkout Session tax and invoice updates]] — The September 30, 2025 preview adds Checkout Session Update inputs for tax liability and invoice issuer settings and describes the custom Connect use case.

## Related Concepts

- [[stripe-payment-links]] — no-code peer product; shareable URLs, no website needed
- [[stripe-subscriptions]] — Stripe Subscriptions: full lifecycle, provisioning pattern, customer portal, flexible billing mode
- [[source-stripe-checkout-build-subscriptions]] — End-to-end subscription integration: product catalog, Checkout Session, webhooks, portal
- [[source-stripe-checkout-subscriptions-quickstart]] — May and November 2026 hosted subscription sample; recurring Price lookup key, portal identity and active-status check
- [[source-stripe-checkout-sessions]] — Checkout Sessions API deep dive
- [[source-stripe-products-prices]] — Catalog overview and management guides for Product and Price IDs, including how Checkout uses Price IDs.
- [[source-stripe-accept-a-payment]] — 2026-11-07 variant index plus retained 2026-04-20 guide: hosted and embedded Checkout, Checkout Sessions Elements, separate Payment Intents Elements, mobile PaymentSheet, and test examples
- [[source-stripe-build-payments-page]] — Checkout Page vs Elements comparison table

## Sources

- [[source-stripe-checkout-elements-quickstart#November 2026 · payments/quickstart]] — November 7, 2026 Checkout Elements web quickstart covering HTML and React confirmation, Account-based prefill and saving, and return-page status handling.

> [!warning] Contradiction
> The November quickstart used `useCheckoutElements()` and an initial status lookup. Its `complete` success message and `open` failure description oversimplify Session status. Paid fulfillment requires separate payment-success verification, including delayed outcomes. See [[source-stripe-checkout-elements-quickstart#November 2026 · payments/quickstart]].

- [[source-stripe-payments-checkout-studio#November 2026 · payments/checkout-studio/analytics]] — November 7, 2026 Checkout studio Performance guide covering metric definitions, integration exclusions, recurring revenue attribution, conversion funnel exceptions and peer benchmarks.
- [[source-stripe-payments-checkout-studio#November 2026 · payments/checkout-studio/how-it-works]] — November 7, 2026 Checkout studio setup guide covering API coexistence, integration attribution, launch requirements, payment method experiments and transaction privacy.

> [!warning] Contradiction
> The Dashboard’s no-code launch description needs qualification. Full page and Embedded form have a launch checklist that includes Checkout Session creation and webhook setup. Payment Links explicitly requires no API integration. See [[source-stripe-payments-checkout-studio#November 2026 · payments/checkout-studio/how-it-works]].

- [[source-stripe-payments-checkout-client]] — November 7, 2026 deprecated client-only Checkout guide for one-time card payments, browser redirects, webhook acknowledgement, shipping validation and duplicate Customer creation.

> [!warning] Contradiction
> The deprecated client-only guide uses `stripe.redirectToCheckout` despite its documented Clover removal. Its `shipping` field and new Customer creation on successful completion differ from the general Checkout concept’s `shipping_details` and guest-customer descriptions. Keep these claims specific to the historical integration. See [[source-stripe-payments-checkout-client]].

- [[source-stripe-how-checkout-works#November 2026 · payments/checkout/compliant-promotional-emails]] — November 7, 2026 Checkout guide to promotional email consent, recovery addresses, unsubscribe requests and privacy disclosures.
- [[source-stripe-payments-checkout-cross-sells]] — November 7, 2026 Dashboard guide to Checkout cross-sell eligibility, configuration, customer choices and fulfillment.
- [[source-stripe-checkout-embedded-analytics#November 2026 · payments/checkout/embedded-analytics]] — November 7, 2026 private-preview guide to Embedded Checkout analytics event payloads, campaign attribution and server-side conversion tracking.

> [!warning] Contradiction
> The analytics guide uses `checkout.session.completed` to record a purchase without checking payment status. For delayed methods, Session completion can precede payment success. See [[source-stripe-checkout-embedded-analytics#November 2026 · payments/checkout/embedded-analytics]].

- [[source-stripe-payments-checkout-fee-coverage]] — November 7, 2026 private-preview guide to optional processing-fee contributions for one-time nonprofit donations through Checkout Sessions and Payment Links.

> [!warning] Contradiction
> Key Capabilities and Checkout vs Payment Links describe Adaptive Pricing as always enabled for Payment Links. The November 7, 2026 private-preview guide excludes Adaptive Pricing from fee coverage (L43) while explicitly supporting fee coverage on Payment Links (L80–92). How Stripe reconciles these conditions remains undocumented in the guide. See [[source-stripe-payments-checkout-fee-coverage]].

- [[source-stripe-how-checkout-works#November 2026 · payments/checkout/guest-customers]] — November 7, 2026 Checkout guest customers guide covering Account and Customer associations, confirmation-time creation, shared-card grouping and Dashboard exports.

> [!warning] Contradiction
> The earlier Customer-only rule overlooks customer-configured Accounts. Guest payments require no specific customer association, even when the Session creates no new customer. See [[source-stripe-how-checkout-works#November 2026 · payments/checkout/guest-customers]].

- [[source-stripe-payments-checkout-metronome-credit-purchases]] — November 7, 2026 private-preview guide to prepaid Metronome commits through hosted Checkout or the embedded form, including credit schedules and entitlement webhooks.

> [!warning] Contradiction
> General Checkout payment-success fulfillment guidance is insufficient for Metronome credit purchases. Wait for Metronome’s `commit.create` webhook before granting credits, including for synchronous payments. See [[source-stripe-payments-checkout-metronome-credit-purchases]].

- [[source-stripe-payments-checkout-migrating-prices]] — November 7, 2026 Checkout Prices migration guide covering legacy plan compatibility, server-side line-item mappings and webhook item retrieval.

> [!warning] Contradiction
> The expansion example uses payment_method_types, which the Checkout concept records as removed from Session creation in the Endive Node 23.0.0 and PHP 22.0.0 SDKs. See [[source-stripe-payments-checkout-migrating-prices]].

- [[source-stripe-payments-checkout-migration]] — November 7, 2026 migration guide for six paths from legacy Checkout to hosted Checkout Sessions or Payment Links, including direct charges, payment setup and legacy parameter conversions.
- [[source-stripe-payments-checkout-multi-page-checkout]] — November 7, 2026 preview guide to saving and restoring Checkout Session details across pages or views before payment confirmation with Elements.
- [[source-stripe-checkout-save-and-reuse#November 2026 · payments/checkout/save-and-reuse?payment-ui=embedded-page]] — November 7, 2026 full embedded Checkout guide to setup-mode payment method collection, JavaScript and React mounting, off-session charging and payment-mode recovery.

> [!warning] Contradiction
> The earlier summary overstates the setup-mode currency requirement. The embedded guide shows USD as an example, and the Checkout concept scopes the Create reference’s requirement to requests with `allowed_payment_method_types` unset. See [[source-stripe-checkout-save-and-reuse#November 2026 · payments/checkout/save-and-reuse?payment-ui=embedded-page]].

- [[source-stripe-checkout-manual-approval#November 2026 · payments/custom/manual-approval]] — November 7, 2026 custom Checkout guide to the manual approval preview, server-side checks, dynamic line item compatibility and the Payment Intents alternative.

> [!warning] Contradiction
> The earlier source summary claims an implementation guide is available through the full Checkout Sessions integration path. The November guide documents development status and preview registration only. See [[source-stripe-checkout-manual-approval#November 2026 · payments/custom/manual-approval]].

> [!warning] Contradiction
> For the November 7 Elements integration, requiring a business name can move express checkout and one-click buttons to the bottom of the form or disable them. See [[source-stripe-payments-advanced-collect-names]].


- [[source-stripe-payments]] — Related navigation — November 7, 2026 Payments overview covering Checkout alongside other online payment options, Terminal, Connect business models and Global Payouts.
- [[source-stripe-payments-accept-a-payment-variant-66e2b44856]] — November 7, 2026 full embedded web Checkout guide covering `embedded_page` Session creation, Stripe.js and React mounting, return-page retries, webhook handling, wallet restrictions and saved-card consent. Session completion can precede payment success.

> [!warning] Contradiction
> Preserve the April 20, 2026 Accept a Payment guide and the November 7, 2026 base-page selector separately. This full embedded variant supplies implementation evidence only for its own web integration. The guide’s return-page status descriptions are narrower than the existing Checkout concept’s Session semantics. Retain the concept’s distinction between Session completion and payment success, including server-side verification of `payment_status=paid` for paid orders and separate asynchronous success and failure handling when pending. The return-page samples disagree on endpoint spelling, and the JavaScript sample checks the fetch response before parsing its JSON body. The existing concept’s Apple Pay browser version 12 or later appears in its Stripe Tax discussion. For this embedded web guide, preserve the separately documented Safari 17 or later or iOS 17 or later display requirement. Do not generalize either threshold across integrations. The introductory anonymous sandbox statement concerns a separate coding-agent workflow. The full embedded integration walkthrough explicitly starts with account registration. See [[source-stripe-payments-accept-a-payment-variant-66e2b44856]].

- [[source-stripe-payments-accept-a-payment-variant-4a413a7044]] — November 7, 2026 web implementation guide for Checkout Sessions with the Payment Element in HTML and React, including merchant-rendered order summaries, client confirmation and delayed payment tests.
- [[source-stripe-checkout-adjustable-quantities#November 2026 · payments/advanced/adjustable-quantity]] — November 7, 2026 advanced Checkout Elements guide covering server-configured quantity limits, client updates to existing line items and reconciliation after payment.
- [[source-stripe-payments-advanced-collect-names]] — The November 7, 2026 Checkout Elements guide covers name collection, Tax ID Element conflicts and retrieval. Requiring a business name can move express checkout and one-click buttons to the bottom of the form or disable them.
- [[source-stripe-checkout-dynamic-line-items#November 2026 · payments/advanced/dynamically-update-line-items]] — November 7, 2026 advanced Checkout Elements guide covering subscription price changes, full-array line-item updates, removal by ID omission and `runServerUpdate` failure handling.

> [!warning] Contradiction
> The [[source-stripe-payments-checkout-dynamically-update-amounts#December 29, 2026 · Dynamically update payment amounts with Elements|December 29 Node example]] sends only the new add-on. The November [[source-stripe-api-checkout-sessions-update|Update a Checkout Session reference]] requires the full `line_items` array, and the [[source-stripe-checkout-dynamic-line-items|advanced line item guide]] describes removal by ID omission. To add an item, include the IDs of all existing items you intend to keep.
- [[source-stripe-checkout-dynamic-trials#November 2026 · payments/advanced/dynamically-update-trials]] — November 7, 2026 private-preview guide to changing or removing subscription trials during Checkout, including server validation and client Session updates.
- [[source-stripe-checkout-dynamic-shipping#November 2026 · payments/advanced/shipping]] — November 7, 2026 web Checkout Elements guide to payment-mode dynamic shipping, server-only address validation and rate calculation, wallet restrictions and client updates through `runServerUpdate`.
- [[source-stripe-build-payments-page#November 2026 · payments/checkout]] — The November 7, 2026 website overview compares three Checkout Sessions UIs, distinguishes Embedded form from an embedded Full page, and rates maintenance for the recommended Full page as low.
- [[source-stripe-payments-checkout-studio]] — The November 7, 2026 Checkout studio guide documents a no-code Dashboard workflow for launching and monitoring integrations, replaying transactions, and running live A/B experiments.


- [[source-github-stripe-react-native]] - native 0.81.0 private-preview presentation/confirmation bridge and fulfillment/status boundary
- [[source-stripe-checkout-sessions]] — April and November 2026 Checkout Sessions API overviews cover hosted, embedded and custom Elements UI routes and built-in tax, discounts, shipping, subscriptions and Adaptive Pricing. Both include a dated server-side metadata example with literal `ui_mode=custom`. The separate version-qualified React custom path on this page uses `ui_mode='elements'`. The overview sample does not establish the React SDK contract or payment completion. Checkout Session creation under `2026-03-25.dahlia` rejects `hosted`, `embedded`, and `custom` and replaces them with `hosted_page`, `embedded_page`, and `elements`. The version adds `form` separately. See [[source-stripe-accept-a-payment]] for the dated decision guide and the distinct Form and full embedded page routes.
- [[source-stripe-how-checkout-works]] — April 20, 2026 full How Checkout Works guide: 26-row Hosted feature table (11 built-in and 15 customizable), mixed cart, Session expiry, saved methods, guest customers, and Checkout for agents; the November 7 capture is a four-target variant index only. Its `embedded-page` and `checkout-form` links do not establish linked-body behavior or Checkout Form SDK rollout.
- [[source-stripe-checkout-quickstart]] — April and November 2026 hosted redirect quickstart, with a separate April 2026 embedded sample; November adds server-owned price/availability and payment-success fulfillment cautions.
- [[source-stripe-checkout-form]] — Checkout form (custom path): single iframe, 100+ methods, built-in returning UI, Appearance API, 2 layouts
- [[source-stripe-checkout-appearance]] — Branding: branding_settings API, logo/icon logic (hosted), Connect override, 24-font compatibility table
- [[source-stripe-checkout-card-brands]] — Card brand blocking: brands_blocked param, 4 brands (discover_global_network covers Discover/Diners/JCB/UnionPay/Elo), filters Link/Apple Pay/Google Pay/saved PMs
- [[source-stripe-checkout-product-images]] — Product images: products.create images param, inline price_data.product_data, drives conversion
- [[source-stripe-build-payments-page]] — Checkout Page vs Elements: feature matrix, maintenance tradeoffs
- [[source-stripe-checkout-shipping]] — Charge for shipping: ShippingRate API, shipping_options, delivery estimates, shipping tax
- [[source-stripe-checkout-taxes]] — Collect taxes: automatic_tax param, new/existing customer flows, Accounts v2 + Customers v1, customer_update, wallet constraints
- [[source-stripe-checkout-custom-shipping-options]] — Historical 2026-04-20 Embedded Checkout payment-mode guide: server endpoint, `permissions.update_shipping_details`, and `onShippingDetailsChange`; the callback is deprecated in Stripe.js 9.14.0 (see version boundary above).
- [[source-stripe-checkout-dynamic-shipping]] — Separate April 21, 2026 Checkout Sessions `ui_mode: 'elements'` beta example: server_only permission, merchant validation/calculation endpoint, and client `runServerUpdate`; Payment Intents require a manual amount change or new Intent. The November 7 capture at that URL is only a Full page/Embedded form variant index and does not verify either linked implementation or renew the beta versions.
- [[source-stripe-checkout-dashboard-payment-methods]] — Dashboard payment methods: migration guide, Apple Pay/Google Pay defaults, delayed notification PM webhook pattern, test table
- [[source-stripe-adaptive-pricing]] — Adaptive Pricing: 150+ countries, 20 local PMs, presentment_details, testing, restrictions, 0% merchant / 2–4% customer fee
- [[source-stripe-checkout-discounts]] — Discounts: Coupon API, apply to session, promotion codes, all restriction params, uniqueness rules, lifecycle
- [[source-stripe-checkout-add-discounts]] — April and November 2026 Checkout Elements discounts guide: server Session coupon or promotion-code setup and client apply/remove actions; the dated React example changes from `useCheckout()` to `useCheckoutElements()` without establishing removal of the older hook.
- [[source-stripe-checkout-optional-items]] — Optional items: optional_items API, adjustable_quantity, cross-sells, limitations table
- [[source-stripe-checkout-save-and-reuse]] — Setup mode: session creation, SetupIntent retrieval, off-session charging, 402 handling
- [[source-stripe-checkout-save-during-payment]] — Save during payment: setup_future_usage vs payment_method_save, allow_redisplay, customer_creation, PM removal, GDPR note
- [[source-stripe-checkout-fulfillment]] — Fulfill orders: dual-trigger pattern, fulfill_checkout function, webhook handler, delayed PMs, landing page config
- [[source-stripe-checkout-receipts]] — Receipts + paid invoices: automatic setup, branding, invoice_creation param, invoice_data hash, delayed PM behavior, localization
- [[source-stripe-receipts]] — November 2026 general guide to Checkout and Payment Links paid invoices after successful one-time payments. The dated Checkout companion above scopes manual capture.
- [[source-stripe-checkout-custom-success-page]] — Redirect behavior: hosted success page, embedded return page + session status, redirect_on_completion (3 modes), onComplete callback
- [[source-stripe-checkout-abandoned-carts]] — Abandoned cart recovery: consent + after_expiration.recovery, checkout.session.expired, recovery URL, anti-spam, conversion tracking
- [[source-stripe-checkout-conversion-funnel]] — GA4 conversion funnel (hosted): gtag instrumentation, begin_checkout, Measurement Protocol, client ID linking
- [[source-stripe-checkout-embedded-analytics]] — Embedded analytics (private preview): onAnalyticsEvent, 6 event types, client_metadata, failureReason, TypeScript types
- [[source-stripe-elements-advanced-payments]] — Checkout Sessions vs Payment Intents for Elements: feature matrix, IC+ scenarios, integration effort comparison
- [[source-stripe-checkout-sessions-vs-payment-intents]] — Official comparison: 11-row feature matrix, session expiration, webhook lifecycle scope, Adaptive Pricing exclusivity
- [[source-stripe-checkout-elements-quickstart#December 29, 2026 · Build a customized payment page|Checkout Elements quickstart]] — The November and December React examples use `CheckoutElementsProvider` and `useCheckoutElements()`. See the separate historical React binding notes for `useCheckout`.
- [[source-stripe-web-elements-overview]] — Stripe Elements overview: 7 elements, API comparison diagram, features
- [[source-github-stripe-js]] — package-qualified `@stripe/stripe-js@8.11.0` through `9.16.0`, including Checkout transition, beta Link Signup and tiered/package pricing response types
- [[source-github-react-stripe-js]] — React provider, hook, component lifecycle, SSR, and package-compatibility evidence at `@stripe/react-stripe-js@6.8.0`
- [[changelog-github-react-stripe-js]] — package-qualified React Stripe.js release history
- [[stripe-elements]] — Stripe Elements concept page (all 7 elements, React integration patterns)
- [[source-stripe-checkout-custom-components]] — Custom fields (3 types), custom text (4 placements), ToS consent, payment method reuse agreement, localization, Dashboard policies
- [[source-stripe-inapp-digital-goods-checkout]] — captured US iOS digital-goods app-to-web flow: qualified Accounts v2 or retained Customers v1, Universal Links and StoreKit gate; paid-status or asynchronous-success server fulfillment
- [[source-stripe-managed-payments-setup]] — New Stripe-hosted Checkout setup, API `2025-03-31.basil` or later. April 23, 2026 requires all purchased products to be eligible for Managed Payments processing. November 7, 2026 calls for product eligibility and documents the per-Session opt-out.

- [[source-stripe-api-checkout-sessions-create|Create a Checkout Session]] — November 2026 REST reference for Session modes, recurring items, dynamic method filtering and UI-dependent URLs.
- [[source-stripe-checkout-sessions#List Checkout Sessions API|List Checkout Sessions]] — November 2026 API reference for Customer, Account and related-object filters.
- [[source-stripe-api-checkout-sessions-object|Checkout Session object]] — November 2026 REST reference for response status and payment status, UI fields, and Checkout-managed Intents.
- [[source-stripe-api-checkout-sessions-update|Update a Checkout Session]] — November 2026 REST reference for whole-array line-item changes and active Elements payment-mode Intent updates.

- [[source-stripe-checkout-shipping#November 2026 Shipping Rate Object]] — November 2026 object fields for new-purchase availability, fixed amounts and shipping tax.
- [[source-stripe-checkout-shipping#November 2026 Shipping Rate Update API]] — Update API and its fixed-amount wording alongside dated Checkout Dashboard guidance.

- [[raw/stripe-changelog-dahlia-2026-03-25-updates-available-checkout-session-ui-modes-2026-11-07]] — 2026-03-25.dahlia reference. Dated Checkout UI mode names and separate migration scope.

## December 2026 documentation

- [[source-stripe-js-custom-checkout-checkout-form-set-view#December 29, 2026 · Set the view on the embedded form|Set the view on the embedded form]] — December 29, 2026 Stripe.js reference for `checkoutForm.setView()` and view selection in the private-preview compact embedded form.
- [[source-stripe-js-custom-checkout-create-billing-address-element#December 29, 2026 · Create a Billing Address Element|Create a Billing Address Element]] — December 29, 2026 Stripe.js Checkout Elements reference for creating a Billing Address Element, configuring phone collection and choosing autocomplete settings.
- [[source-stripe-express-checkout-element#December 29, 2026 · Create an Express Checkout Element|Create an Express Checkout Element]] — December 29, 2026 Stripe.js Checkout Elements reference for creating an Express Checkout Element, configuring row limits and overflow, and choosing payment method settings.
- [[source-stripe-js-custom-checkout-create-form#December 29, 2026 · Create an embedded form|Create an embedded form]] — December 29, 2026 Stripe.js browser reference for `checkoutFormSdk.createForm()` and embedded Express Checkout settings for Klarna display and button styling.
- [[source-stripe-js-custom-checkout-element-events-on-availablepaymentmethodschange#December 29, 2026 · Available payment methods change event|Available payment methods change event]] — December 29, 2026 Stripe.js Checkout Elements reference for `availablepaymentmethodschange` on initial render and subsequent changes to available payment methods.
- [[source-stripe-js-custom-checkout-update-phone-number#December 29, 2026 · Update the Customer's phone number|Update the Customer's phone number]] — December 29, 2026 Stripe.js Checkout reference for setting or clearing the customer’s phone number with `actions.updatePhoneNumber` before confirmation.
- [[source-stripe-js-embedded-checkout#December 29, 2026 · Checkout|Checkout]] — December 29, 2026 Stripe.js browser reference for embedded Checkout page creation, client secret selection, completion callbacks and instance lifecycle.
- [[source-stripe-js-embedded-checkout-create#December 29, 2026 · Create an embedded Checkout instance|Create an embedded Checkout instance]] — December 29, 2026 Stripe.js browser reference for creating an embedded Checkout instance, choosing one client secret option and handling Session completion.
- [[source-stripe-js-embedded-checkout-destroy#December 29, 2026 · Destroy embedded Checkout|Destroy embedded Checkout]] — December 29, 2026 Stripe.js browser method reference for destroying embedded Checkout and creating a replacement with `stripe.createEmbeddedCheckoutPage`.
- [[source-stripe-js-react-stripe-js-checkout-billing-address-element#December 29, 2026 · BillingAddressElement|BillingAddressElement]] — December 29, 2026 React Stripe.js Checkout `BillingAddressElement` reference for billing address updates, phone collection and callback arguments.
- [[source-stripe-js-react-stripe-js-checkout-checkout-provider#December 29, 2026 · CheckoutElementsProvider|CheckoutElementsProvider]] — December 29, 2026 React Stripe.js `CheckoutElementsProvider` reference for nullable `stripe` inputs, saved payment method defaults and Adaptive Pricing setup.
- [[source-stripe-js-react-stripe-js-checkout-confirm#December 29, 2026 · Confirm the Checkout Session|Confirm the Checkout Session]] — December 29, 2026 React Stripe.js reference for confirming a Checkout Session, including phone collection prerequisites, the Address Element exception and redirect behavior.
- [[source-stripe-js-react-stripe-js-checkout-express-checkout-element#December 29, 2026 · ExpressCheckoutElement|ExpressCheckoutElement]] — December 29, 2026 React Stripe.js Checkout reference for `ExpressCheckoutElement` button layout, payment method configuration and event callbacks.
- [[source-stripe-js-react-stripe-js-checkout-shipping-address-element#December 29, 2026 · ShippingAddressElement|ShippingAddressElement]] — December 29, 2026 React Stripe.js Checkout reference for `ShippingAddressElement` phone collection and the `onReady` and `onLoaderStart` arguments.
- [[source-stripe-js-react-stripe-js-checkout-update-phone-number#December 29, 2026 · Update the Customer's phone number|Update the Customer's phone number]] — December 29, 2026 React Stripe.js Checkout reference for `updatePhoneNumber`, Session phone collection and avoiding conflicting phone sources at confirmation.
- [[source-stripe-js-react-stripe-js-checkout-use-checkout#December 29, 2026 · useCheckout|useCheckout]] — December 29, 2026 React Stripe.js `useCheckout` reference for the deprecated hook’s loading, error and success states and provider-specific replacements.
- [[source-stripe-js-react-stripe-js-checkout-form-checkout-form-provider#December 29, 2026 · CheckoutFormProvider|CheckoutFormProvider]] — December 29, 2026 React Stripe.js `CheckoutFormProvider` reference for embedded form setup, nullable `stripe` promises and the Checkout Session client secret.

- [[source-stripe-checkout-discounts#December 29, 2026 · Add discounts, upsells, and optional items|Add discounts, upsells, and optional items]] — December 29, 2026 Stripe Checkout promotions directory covering discounts, subscription offers, optional items, no-cost orders and the private-preview pricing experiments waitlist.
- [[source-stripe-payments-checkout-save-customer-payment-methods#December 29, 2026 · Save and retrieve customer payment methods|Save and retrieve customer payment methods]] — December 29, 2026 Payment Element guide to saving and redisplaying payment methods with Checkout Sessions, external consent and subscription removal safeguards.
- [[source-stripe-accept-a-payment#December 29, 2026 · Online payments|Online payments]] — December 29, 2026 Online payments guide to web and mobile checkout choices, API responsibilities and preview access labels.
- [[source-stripe-payments-use-cases-get-started#December 29, 2026 · Find your use case|Find your use case]] — December 29, 2026 use-case guide for choosing Payment Links, full-page Checkout, custom Elements, in-person payments, billing and platform integrations.
- [[source-stripe-products-prices#December 29, 2026 · How products and prices work|How products and prices work]] — December 29, 2026 Stripe catalog guide to Checkout line-item pricing and Payment Links compatibility for tiered Prices.
- [[source-stripe-products-prices#December 29, 2026 · Manage products and prices|Manage products and prices]] — December 29, 2026 Stripe catalog management guide covering Dashboard pricing models, one-time customer-chosen amounts through Checkout or Payment Links, API-only inline Prices, replacement Prices and deletion limits.
- [[source-stripe-changelog-endive-2026-10-28-adds-payment-intent-data-configuration-when-updating-checkout-sessions#December 29, 2026 · Adds payment intent data configuration when updating Checkout Sessions|Adds payment intent data configuration when updating Checkout Sessions]] — Stripe `2026-10-28.endive` changelog for configuring `payment_intent_data` on active payment-mode Checkout Session updates with Elements.

- [[source-stripe-charge-shipping#December 29, 2026 · Charge for shipping|Charge for shipping]] — December 29, 2026 guide to charging for shipping with the `Payment Intents API` and Stripe Elements, with Checkout as an alternative.
- [[source-stripe-checkout-dynamic-amounts#December 29, 2026 · Dynamically update payment amounts|Dynamically update payment amounts]] — December 29, 2026 web Payment Intents guide to server-validated amount changes while awaiting payment and Payment Element synchronization with `elements.fetchUpdates()` before confirmation.
- [[source-stripe-payments-checkout-studio#December 29, 2026 · Use Checkout studio to track analytics|Use Checkout studio to track analytics]] — December 29, 2026 Checkout studio Performance guide to individual checkout filters, Payment Intents-backed Elements metric exclusions, conversion and peer benchmarks.
- [[source-stripe-payments-checkout-dynamic-updates#December 29, 2026 · Dynamically update checkout|Dynamically update checkout]] — December 29, 2026 Checkout guide index for shipping, line items and Elements updates to amounts, subscription trials, discounts and customer attachment.

- [[source-stripe-checkout-quickstart#December 29, 2026 · Embed a checkout page in your site|Embed a checkout page in your site]] — December 29, 2026 full embedded Checkout page quickstart for server-created Sessions, browser mounting, return handling and optional local snapshot webhook forwarding with Stripe CLI v1.51.0 or later.

- [[source-stripe-payments-checkout-dynamically-update-amounts#December 29, 2026 · Dynamically update payment amounts with Elements|Dynamically update payment amounts with Elements]] — December 29, 2026 web Elements guide to server-validated amount changes on active Checkout Sessions awaiting payment, client refresh with `runServerUpdate` and separate handling of server and Stripe retrieval failures.

- [[source-stripe-checkout-quickstart#December 29, 2026 · Full hosted page|Full hosted page]] — December 29, 2026 full hosted page quickstart for redirecting customers to a server-created Checkout Session and waiting for payment success before fulfillment.
- [[source-stripe-js-custom-checkout-confirm#December 29, 2026 · Confirm the Checkout Session|Confirm the Checkout Session]] — December 29, 2026 Stripe.js confirmation reference for when to pass `phoneNumber` and when to let Checkout use the Address Element’s value.
- [[source-stripe-js-custom-checkout-create-payment-element#December 29, 2026 · Create a Payment Element|Create a Payment Element]] — December 29, 2026 Stripe.js Checkout Elements reference for creating a Payment Element, choosing its layout and ordering Checkout Session payment methods.
- [[source-stripe-js-custom-checkout-session-object#December 29, 2026 · The Session object|The Session object]] — December 29, 2026 Stripe.js browser Session reference for reading the latest Checkout state with `getSession` or `change` and checking `canConfirm` before confirmation.

- [[source-stripe-js-custom-checkout#December 29, 2026 · Elements with the Checkout Sessions API|Elements with the Checkout Sessions API]] — December 29, 2026 Stripe.js browser reference for Checkout Sessions with composed Elements or an embedded form, including phone collection, confirmation and component events.
- [[source-stripe-checkout-elements-quickstart#December 29, 2026 · Build a customized payment page|Build a customized payment page]] — December 29, 2026 web quickstart for Checkout Sessions with the Payment Element in HTML or React, including Session creation safeguards and delayed payment handling.
- [[source-stripe-api-checkout-sessions-create#December 29, 2026 · Create a Checkout Session|Create a Checkout Session]] — December 29, 2026 REST reference for Checkout Session creation, endpoint protection, payment method filters, attribution limits and submit-button defaults.
- [[source-stripe-api-checkout-sessions-object#December 29, 2026 · The Checkout Session object|The Checkout Session object]] — December 29, 2026 Checkout Session REST object reference for payment and subscription submit labels, the `ui_mode=elements` restriction on setting `submit_type` at creation, locale, environment and payment status.
- [[source-stripe-checkout-sessions-vs-payment-intents#December 29, 2026 · Compare the Checkout Sessions and Payment Intents APIs|Compare the Checkout Sessions and Payment Intents APIs]] — Stripe API comparison for on-session checkout, off-session charges to saved payment methods and failed-payment recovery
- [[source-stripe-build-payments-page#December 29, 2026 · Build a payments page|Build a payments page]] — December 29, 2026 website guide comparing three `Checkout Sessions` payment UIs and linking to the `Payment Intents` alternative for Elements.

- [[source-stripe-payments-accept-a-payment-variant-4a413a7044#December 29, 2026 · Accept a payment|Accept a payment]] — December 29, 2026 web guide to accepting payments with Stripe Checkout Sessions and the Payment Element in HTML and JavaScript or React, including endpoint protection and minimum SDK versions.

- [[source-stripe-payments-checkout-metronome-contracts#December 29, 2026 · Sign up customers for Metronome contracts with Checkout|Sign up customers for Metronome contracts with Checkout]] — Checkout Sessions `2026-12-16.preview` private preview guide for hosted Metronome contract sign-up, optional Stripe subscriptions and access webhooks.
- [[source-stripe-payments-checkout-metronome-credit-purchases#December 29, 2026 · Sell prepaid usage credits with Checkout|Sell prepaid usage credits with Checkout]] — December 29, 2026 private-preview guide to prepaid Metronome credits through Checkout, optional product mappings and entitlement verification.
- [[source-stripe-checkout-form-quickstart#December 29, 2026 · Build an integration with an embedded form|Build an integration with an embedded form]] — December 2026 Stripe embedded form quickstart for Checkout Sessions, payment method selection and client confirmation
- [[source-stripe-checkout-sessions#December 29, 2026 · The Checkout Sessions API|The Checkout Sessions API]] — December 2026 Checkout Sessions API overview distinguishes embedded full pages from forms and identifies native mobile checkout as a private preview.
- [[source-stripe-payments-checkout-client#December 29, 2026 · Deprecated One-time payments with Checkout|Deprecated One-time payments with Checkout]] — December 29, 2026 deprecated client-only Checkout guide for one-time card payments and local snapshot webhook testing with Stripe CLI v1.51.0 or later.
- [[source-stripe-payments-checkout-fee-coverage#December 29, 2026 · Let donors help cover processing fees|Let donors help cover processing fees]] — December 29, 2026 private-preview guide to optional fee coverage for one-time US nonprofit donations, including Dashboard setup at Payment Link creation.
- [[source-stripe-payments-checkout-migration#December 29, 2026 · Checkout migration guide|Checkout migration guide]] — December 29, 2026 migration guide for six paths from legacy Stripe Checkout to hosted Checkout Sessions or Payment Links and the alternative for full checkout control.
- [[source-stripe-checkout-save-and-reuse#December 29, 2026 · Set up future payments|Set up future payments]] — December 29, 2026 full embedded Stripe Checkout guide to saving payment methods, later off-session charges and recovery after HTTP 402.
