---
title: "Stripe Payment Element"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-21
original_format: notes
canonical_url: "https://docs.stripe.com/payments/payment-element"
raw_files:
  - "stripe-payments-payment-element-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-disallow-booleans-for-radios-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-stripejs-deprecated-elements-removal-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-default-layout-of-payment-element-2026-11-07.md"
  - "stripe-payment-element-2025.md"
tags: [stripe, payment-element, elements, dynamic-payment-methods, appearance-api, link, express-checkout, layout]
---

## November 2026 · payments/payment-element

The November 7, 2026 web guide described the Payment Element as an embeddable component that supported more than 100 payment methods, validated input and handled errors. It recommended Checkout Sessions for most integrations and described Payment Intents for businesses that needed to manage their own checkout logic.

- Checkout Sessions supported basic payments with `price_data` and full checkout with line items, tax, discounts, shipping and subscriptions. Adaptive Pricing was exclusive to Checkout Sessions. With Payment Intents, the business supplied the final amount and implemented checkout features itself, including currency conversion. (L9, L13–29)
- With Checkout Sessions and `ui_mode: "elements"`, the client secret initialized Checkout. The React example imported from `@stripe/react-stripe-js/checkout`, passed the secret to `CheckoutElementsProvider` and confirmed with `checkout.confirm()`. The HTML example used `stripe.initCheckoutElementsSdk({clientSecret: promise})`, created and mounted the Payment Element, then awaited `checkout.loadActions()` and called `actions.confirm()` on the returned actions. (L9)
- The separate layout and appearance examples used `stripe.elements({ clientSecret, appearance })`, while the business-name example used `stripe.elements(appearance, clientSecret)`. These examples did not establish that the two signatures were interchangeable. (L80–82, L144–146, L162–165)
- Stripe enabled some payment methods by default and said it might enable others after notifying the business. Businesses could enable or disable methods in the Dashboard. Dynamic payment methods could prioritize options using customer location, currency and transaction amount. (L45–53)
- The November form illustration labeled the contact component Contact Details Element. The earlier example used Link Authentication Element. The illustration did not establish a rename or replacement. (L34–39)
- Automatic error handling covered localized messages shown to customers during client confirmation for the 17 listed decline codes. The guide directed readers to separate error-code and error-handling references for other errors. (L182–202)
- Both migration routes replaced the Card Element or individual payment method Elements. Stripe recommended the Checkout Sessions route for built-in checkout features. Businesses retaining their own checkout logic could continue with Payment Intents or Setup Intents, with separate paths for accepting payments and saving details for future use. (L206–208)

> [!warning] Contradiction
> The earlier source called its table “All 8 Options.” The November guide explicitly said the list was incomplete. The eight entries describe selected options only. (L153, L168–178)

- [[stripe]]

## Summary

Reference page for the Stripe Payment Element — the primary UI component for accepting 100+ payment methods. Covers layout options, Appearance API, all 8 options, combining with other elements, dynamic payment methods, and auto-handled error codes.

- [[raw/stripe-js-element-payment-element-2026-11-07]] — November 2026 raw reference — The Payment Element.

## Key Takeaways

- **100+ payment methods** with auto-validation and error handling
- **3 layout options**: `tabs`, `accordion` (with/without radio buttons) — set via `layout.type`
- **Appearance API**: themes (`stripe`, `night`, `flat`, `none`) + CSS-level variables
- **8 options**: `layout`, `defaultValues`, `business`, `paymentMethodOrder`, `fields`, `readOnly`, `terms`, `wallets`
- **Dynamic payment methods**: Dashboard-managed; auto-selects by location/currency/amount; auto-hides methods unsupported for the current transaction (wrong currency or payment type)
- **Finland/Sweden regulation**: debit methods must appear before credit methods at checkout
- **Combines with**: Link Authentication Element (contact info) + Address Element (shipping); or Express Checkout Element (wallets only there to avoid duplication)
- **Link legal agreement cannot be removed** — required for compliance
- **17 auto-handled error codes**: card_declined, insufficient_funds, expired_card, etc.

### September 2025 Clover Stripe.js deprecated Element removal

The September 30, 2025 Clover Stripe.js release removes six legacy Elements and says references to them cause integration failures.

- For payment collection, replace `epsBank`, `fpxBank`, `p24Bank`, and `idealBank` with the Payment Element.
- For buy now, pay later messaging, replace `affirmMessage` and `afterpayClearpayMessage` with the [[source-stripe-payment-method-messaging-element|Payment Method Messaging Element]], which shows relevant installment options.

The removal applies to the named Stripe.js Elements. The note gives no package threshold, error signature, full migration example, or change to payment-method availability.

- [[raw/stripe-js-payment-methods-create-payment-method-2026-11-07]] — November 2026 raw reference — Create a PaymentMethod.

## Layout Options

```javascript
const options = {
  layout: {
    type: 'tabs',       // 'tabs' | 'accordion'
    defaultCollapsed: false,
  }
};
```

| Layout | Description |
| --- | --- |
| `tabs` | Payment methods displayed horizontally as tabs |
| `accordion` (with radio) | Vertically listed with radio buttons |
| `accordion` (no radio) | Vertically listed, no radio buttons |

- [[raw/stripe-js-elements-object-collapse-payment-element-2026-11-07]] — November 2026 raw reference — Collapse a Payment Element.

### March 2025 Basil Payment Element layout defaults

On March 31, 2025, the Basil changelog changes the omitted Payment Element layout from `tabs` to `accordion`. It also says leaving `defaultCollapsed` undefined now collapses when multiple payment methods are displayed. The migration guidance applies to integrations relying on the old default. Set the layout explicitly to `tabs` to keep that layout, or adapt the design to `accordion`. (Changelog raw lines 5–13.)

For integrations that left `defaultCollapsed` undefined, Stripe’s note says to set it to `true` to restore the previous behavior. The note gives no complete state table or minimum Stripe.js package version. It describes a possible mobile conversion benefit and gives no measurement. The separate [[source-stripe-payment-element-customize-payment-methods|payment method customization guide]] covers accordion visibility controls. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 9–19.)

### March 2026 Dahlia Stripe.js Payment Element radio values

The March 25, 2026 Dahlia Stripe.js changelog removes boolean values from Payment Element `options.layout.radios`. Replace an existing `true` or `false` with one of the supported values: `always`, `auto`, `if_multiple`, or `never`. Passing any value outside that list throws an integration error.

This change applies to the Stripe.js client layout option. The note leaves the default, the mapping from old booleans, the exception type, and the package version unspecified. See [[stripe-elements#Payment Element — Details|Payment Element details]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Appearance API

```javascript
const appearance = {
  theme: 'flat',   // 'stripe' | 'night' | 'flat' | 'none'
  variables: { colorPrimaryText: '#262626' }
};
```

## All 8 Options

| Option | Description |
| --- | --- |
| `layout` | Layout type (tabs or accordion); accordion default shows 5 methods, rest behind "More"; `visibleAccordionItemsCount: 0` shows all |
| `defaultValues` | Initial customer info to prefill |
| `business` | Business info (e.g., `{ name: "RocketRides" }`) |
| `paymentMethodOrder` | Custom order; `apple_pay` and `google_pay` are valid values; specified methods shown first, rest get dynamic ordering; ignored if method unavailable |
| `fields` | Control billing details collection: `fields.billingDetails.address` (and `name`, `email`) accepts `'auto'` (default), `'never'` (hide + must pass manually at confirm), `'if_required'` (PM-specific; may increase network fees) |
| `readOnly` | Whether payment details can be changed |
| `terms` | Mandate/legal agreement display (default: only when necessary) |
| `wallets` | Show Apple Pay / Google Pay (default: when possible) |

- [[source-stripe-how-checkout-works#September 2025 Clover Stripe.js regional card postal codes]] — 2025-09-30.clover Stripe.js release. Dated card postal collection changes in two integration paths.

## Combining Elements

```text
Link Authentication Element → contact info (email) + Link autofill
Address Element             → shipping address + Link saved addresses
Payment Element             → payment method selection + details
```

When combined with **Express Checkout Element**: wallets (Apple Pay, Google Pay) appear only in Express Checkout to avoid duplication.

## Auto-Handled Error Codes (17)

`card_declined`, `card_velocity_exceeded`, `expired_card`, `fraudulent`, `generic_decline`, `incorrect_cvc`, `incorrect_number`, `incorrect_zip`, `insufficient_funds`, `invalid_cvc`, `invalid_expiry_month`, `invalid_expiry_year`, `live_mode_test_card`, `lost_card`, `processing_error`, `stolen_card`, `test_mode_live_card`

## Related Pages

- [[stripe-elements]] — Stripe Elements concept page (all 7 elements)
- [[source-stripe-web-elements-overview]] — Elements overview + API comparison

## Raw Sources

- [[raw/stripe-payments-payment-element-2026-11-07|payments/payment-element · 2026-11-07]]

- [[raw/stripe-changelog-dahlia-2026-03-25-disallow-booleans-for-radios-2026-11-07|March 2026 Dahlia Stripe.js Payment Element radio values changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-stripejs-deprecated-elements-removal-2026-11-07|September 30, 2025 Clover Stripe.js deprecated Element removal changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-default-layout-of-payment-element-2026-11-07|March 2025 Basil Payment Element layout defaults changelog]]
- [[stripe-payment-element-2025]] — Payment Element: layout (3 options), Appearance API, 8 options, element combining, dynamic payment methods, 17 auto-handled error codes (4 CDN images)
- [[stripe-payment-element-billing-details-2025]] — Billing details control: auto/never/if_required modes, never requires manual confirm injection, if_required trade-offs
- [[stripe-payment-element-saved-payment-methods-2025]] — Saved PMs: allow_redisplay, CVC re-collection, subscription removal warning, unspecified legacy PMs, consent override

## Related raw API references

- [[raw/stripe-payments-advanced-payment-methods-manage-2026-11-07|payments/advanced/payment-methods/manage · 2026-11-07]]
