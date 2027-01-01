---
title: "Manual Currency Prices"
type: source
date_ingested: 2026-04-21
date_updated: 2026-11-15
canonical_url: https://docs.stripe.com/payments/custom/localize-prices/manual-currency-prices
original_format: webpage
raw_files:
  - "stripe-payments-custom-localize-prices-manual-currency-prices-2026-11-07.md"
  - "stripe-manual-currency-prices-2025.md"
tags: [stripe, checkout-sessions, currency, manual-currency, currency-options, localization, local-payment-methods]
---

## Summary

Manual multi-currency pricing lets merchants set exact amounts for additional currencies with `Price.currency_options` and pass that Price to a Checkout Session. It is not supported on the Payment Intents API. Manually defined options override Adaptive Pricing for those currencies, even if Adaptive Pricing is enabled; other currencies remain subject to that feature's availability and configuration. The November 7, 2026 guide adds a customer-configured Account as a test-email identity alternative to Customer, without establishing general Accounts v2 access or a live payment outcome.

## Key Facts

- **Checkout Sessions path** — manually defined multi-currency Prices are used in Checkout Sessions; the guide says manual currency prices are not supported on the Payment Intents API.
- **Manual override** — a configured Price currency option takes precedence over Adaptive Pricing for that currency; no automatic conversion of that manually fixed amount is established.
- **Default currency** — must match across all relevant prices, shipping rates, and discounts.
- **Testing** — use an ISO-country `+location_XX` suffix such as `test+location_FR@example.com` in Checkout Session `customer_email`, or in a Customer or a **new customer-configured Account** email as described in November. A location-formatted test email or test card demonstrates presentment, not payment success.

## Price Setup

The April 21, 2026 capture used this Node illustration. Dashboard setup selects a product, adds a Price and then adds currency-specific amounts; its first currency is the default. The November capture shows the same Price identity and USD/EUR/JPY amounts in curl, with `currency_options[eur][unit_amount]` and `[jpy][unit_amount]`.

```js
// API (April 21, 2026 Node example)
const price = await stripe.prices.create({
  currency: 'usd',
  unit_amount: 1000,
  currency_options: {
    eur: { unit_amount: 950 },
    jpy: { unit_amount: 1500 },
  },
  product_data: { name: 'My Product' },
});

// Dashboard: Product → Add price → +Add a price by currency
```

## Session Behavior

- Use the multi-currency Price ID in Checkout Session `line_items`. The April 21 Node and November 7 curl creation examples both use `mode=payment`, `ui_mode=elements`, and a `return_url`; those are example parameters, not evidence of a changed UI contract.
- When the local currency can be presented, the Checkout Session `currency`, `payment_method_types`, and `amount_total` reflect the localized price and compatible methods. Its availability depends on customer location and configured options; a Netherlands/EUR example shows iDEAL.
- An explicit Session `currency`, such as EUR in the guide's example, **forces that selected currency** regardless of customer location. It does not trigger the default-currency fallback branch.
- The April testing snippet uses `ui_mode=elements`; the November testing snippet uses `ui_mode=embedded_page`. Other November examples still use `elements`, so the snippet switch does not establish a support change.

## Requirements for Auto-Localization

All of the following must be true:
1. All prices, shipping rates, and discounts have `currency_options` for the relevant currency
2. If using Stripe Tax: `tax_behavior` specified for that currency on all items
3. `currency` param NOT set on session creation

If a relevant `currency_options` value or Stripe Tax `tax_behavior` is missing, Checkout presents the common default currency. If the Session instead sets an explicit `currency`, that requested currency overrides automatic localization; it is a separate branch.

## Restrictions

- Automatic price localization is unavailable for Sessions using manual tax rates.
- Automatic price localization is unavailable when `payment_intent_data.application_fee_amount` or `payment_intent_data.transfer_data.amount` is set.

## Fees

The guide lists standard payment-method fees, international-card/payment-method fees where applicable, and a currency-conversion fee **for automatically converted transactions**. It does not establish that every manually fixed Price incurs a conversion fee.

## Related Pages

- Company: [[stripe]]
- [[source-stripe-checkout-local-currency]] — hub page (all 3 approaches)
- [[stripe-adaptive-pricing]] — recommended alternative; this guide says it can support over 100 local currencies automatically, subject to business and checkout availability
- [[stripe-fx-quotes-api]] — alternative with rate control

## Raw Sources

- [[raw/stripe-payments-custom-localize-prices-manual-currency-prices-2026-11-07|November 7, 2026 manual currency prices guide]] — full capture with curl examples and customer-configured Account test alternative.
- [[raw/stripe-manual-currency-prices-2025|April 21, 2026 manual currency prices guide]] — full capture with Node examples and Customer test alternative.

## Related raw API references

The November 7, 2026 selectors below provide navigation only. They leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-checkout-localize-prices-manual-currency-prices-2026-11-07|payments/checkout/localize-prices/manual-currency-prices · 2026-11-07]]
  - Full hosted page `?payment-ui=stripe-hosted` (uncollected)
  - Full embedded page `?payment-ui=embedded-page` (uncollected)
  - Embedded form `?platform=web&payment-ui=checkout-form` (uncollected)
