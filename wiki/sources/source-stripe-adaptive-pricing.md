---
title: "Stripe Adaptive Pricing"
type: source
date_ingested: 2026-04-20
date_updated: 2026-12-02
original_format: webpage
raw_files:
  - "stripe-changelog-dahlia-2026-03-25-add-presentment-details-for-subscriptions-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-remove-checkout-session-currency-conversion-field-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-add-presentment-details-2026-11-07.md"
  - "stripe-checkout-local-currency-2025.md"
  - "stripe-checkout-adaptive-pricing-2025.md"
tags: [stripe, adaptive-pricing, local-currency, checkout, payment-links, presentment-currency, international]
---

## Summary

Comprehensive reference for Stripe Adaptive Pricing — the ML-based feature that automatically presents prices in customers' local currencies across 150+ countries. Covers enablement, local payment methods unlocked, presentment_details reporting, testing, restrictions, pricing model, and refunds.

## Key Takeaways

- **150+ countries** supported; machine learning selects presentment currency; exchange rate guaranteed 24 hours from session creation
- **Merchant pays 0%**; customers pay 2–4% conversion fee (Stripe-determined, varies to optimize conversion)
- **Always enabled for Payment Links**; for Checkout managed in Dashboard (dashboard.stripe.com/settings/adaptive-pricing)
- **20 local PMs unlocked**: iDEAL, Bancontact, EPS, P24, Pix, BLIK, Klarna (EU+UK), Amazon Pay, PayPal, Revolut Pay, Samsung/Naver/Kakao/PAYCO Pay, TWINT, WeChat Pay, MB WAY, UPI
- **Cross-border subscriptions**: only cards, Link, Apple Pay, Google Pay supported
- **Objects still reflect integration currency** — `amount_total` + `currency` on session/PaymentIntent remain in your settlement currency
- **`presentment_details`** hash added to `checkout.session.completed` + `payment_intent.succeeded`: `presentment_amount` + `presentment_currency`
- **Refunds**: refund in integration currency → Stripe refunds customer in local currency at original exchange rate, no extra cost

- [[source-stripe-api-checkout-sessions-create#November 2024 Acacia Adaptive Pricing override]] — 2024-11-20.acacia reference. Checkout Session Adaptive Pricing override of Dashboard setting.

## Local Payment Methods Requiring Local Currency

iDEAL, Bancontact, BLIK, EPS, P24, Pix, Amazon Pay, Link, South Korean cards, MB WAY, Naver Pay, Kakao Pay, PAYCO, PayPal, Revolut Pay, Samsung Pay, TWINT, WeChat Pay, Klarna (EU+UK only), UPI

> Cross-border subscriptions: cards + Link + Apple Pay + Google Pay only.

## Reporting

`presentment_details` appears in:
- `checkout.session.completed` (one-time + subscription first payment)
- `payment_intent.succeeded` (each payment including recurring)
- `customer.subscription.created` (contains `presentment_currency` for future off-session charges)

```json
"presentment_details": {
  "presentment_amount": 1370,
  "presentment_currency": "cad"
}
```

### March 2025 Basil Adaptive Pricing presentment details

The `2025-03-31.basil` changelog adds `presentment_details` to the [[source-stripe-api-checkout-sessions-object#Detail locators|Checkout Session object]] for the currency and amount presented to the customer when Adaptive Pricing is used. In that scope, Session `currency` represents the integration currency. Previously `currency` represented the customer’s currency and `currency_conversion` described the integration currency. (Changelog raw lines 5–13 and 67–74.)

The note anticipates removing `currency_conversion` in a future release. For integration-side values, Stripe directs readers from `currency_conversion.source_currency` to Session `currency` and from `currency_conversion.amount_total` to Session `amount_total`. Use `presentment_details` for the buyer-facing currency and amount. The REST row also lists `presentment_details` on Charge, PaymentIntent and Refund. The replacement instructions concern Checkout Session fields. The [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] provides release navigation. (Changelog raw lines 9–23.)

### September 2025 Clover Checkout currency conversion removal

The September 30, 2025 Clover changelog says it removes `currency_conversion` from the [[source-stripe-api-checkout-sessions-object#Detail locators|Checkout Session object]] starting with `2025-09-30.clover`. The REST and SDK tables label the field `Changed`. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`.

The Impact section directs Adaptive Pricing readers to top-level Checkout Session fields for Sessions created before March 30, 2025, and to `presentment_details` for Sessions created on or after March 30, 2025. The breaking-change explanation instead says `presentment_details` is populated for Sessions created after March 30 that use Adaptive Pricing. The two phrasings leave the exact boundary-day behavior unresolved. This primary also gives no cutoff time, list of older top-level fields, or historical response fixtures. The earlier Basil field map above and the [[source-stripe-adaptive-pricing-elements|dated Elements reporting and testing guidance]] retain their own scope.

### March 2026 Dahlia Adaptive Pricing Subscription currency

The March 25, 2026 Dahlia changelog announces Adaptive Pricing availability for Subscriptions and adds `presentment_details` to the [[source-stripe-api-subscriptions-object#Overview|Subscription object]]. When the Subscription uses Adaptive Pricing, `presentment_details.presentment_currency` records the customer’s chosen currency. This is Subscription object readback. The release does not name a Subscription presentment amount or define settlement currency, renewal conversion or existing-subscription migration (changelog raw lines 9–21).

The direct REST upgrade specifies `Stripe-Version: 2026-03-25.dahlia`. The earlier Checkout reporting fields above have their own object and date scope. See [[stripe-adaptive-pricing#Reporting|Adaptive Pricing reporting]] for the related source routes (changelog raw lines 67–74).

## Testing

Pass `customer_email: 'test+location_XX@example.com'` when creating a Checkout Session (replace `XX` with ISO country code). For Payment Links, use `prefilled_email` URL parameter.

Example: `test+location_FR@example.com` → French customer experience.

## Restrictions

Not available for:
- Elements + Payment Intents API integrations
- Indian businesses
- Sessions with `capture_method: 'manual'`
- Custom amounts (`custom_unit_amount`)
- When local currency already in price's `currency_options` (Adaptive Pricing skips that currency but still converts to others)
- Price currency must be a settlement currency; for platforms, integration currency must be merchant of record's settlement currency

## Supported Countries (150+)

North America (23), South America (9), Europe (44), Asia (39), Oceania (5), Africa (38). Full list in raw file.

## Pricing Model

- Merchant: 0% additional fee
- Customer: 2–4% conversion fee embedded in exchange rate (Stripe determines exact %)
- Customer can avoid fee by choosing integration currency (but their bank may apply exchange fees)
- Exchange rate: mid-market + fee, guaranteed 24 hours through settlement

## Related Pages

- [[stripe-adaptive-pricing]] — Stripe Adaptive Pricing concept page
- [[stripe-checkout]] — Stripe Checkout (Adaptive Pricing is a built-in feature)
- [[stripe-payment-links]] — Payment Links (Adaptive Pricing always enabled)

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-03-25-add-presentment-details-for-subscriptions-2026-11-07|March 25, 2026 Dahlia Adaptive Pricing Subscription presentment currency changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-remove-checkout-session-currency-conversion-field-2026-11-07|September 30, 2025 Clover Checkout currency conversion removal changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-add-presentment-details-2026-11-07|March 2025 Basil Adaptive Pricing presentment details changelog]]
- [[stripe-checkout-local-currency-2025]] — Navigation index: Adaptive Pricing, FX Quotes API, Manual currency prices
- [[stripe-checkout-adaptive-pricing-2025]] — Full Adaptive Pricing reference: 150+ countries, 20 local PMs, presentment_details, testing, restrictions, pricing, refunds

## Related raw API references

The November 7, 2026 selectors below provide navigation only. They leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-checkout-localize-prices-adaptive-pricing-2026-11-07|payments/checkout/localize-prices/adaptive-pricing · 2026-11-07]]
  - Full hosted page `?payment-ui=stripe-hosted` (uncollected)
  - Full embedded page `?payment-ui=embedded-page` (uncollected)
  - Embedded form `?platform=web&payment-ui=checkout-form` (uncollected)

- [[raw/stripe-payments-currencies-localize-prices-adaptive-pricing-2026-11-07|payments/currencies/localize-prices/adaptive-pricing · 2026-11-07]]
  - Full hosted page `?payment-ui=stripe-hosted` (uncollected)
  - Full embedded page `?payment-ui=embedded-page` (uncollected)
  - Embedded form `?platform=web&payment-ui=checkout-form` (uncollected)
  - Elements `?payment-ui=embedded-components` (uncollected)
  - Hosted invoice page `?payment-ui=invoices` (uncollected)
