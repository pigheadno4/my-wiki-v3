---
title: "Let Customers Pay in Their Local Currency"
type: source
date_ingested: 2026-04-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/currencies/localize-prices"
raw_files:
  - "stripe-payments-currencies-localize-prices-2026-11-07.md"
  - "stripe-checkout-local-currency-2025.md"
tags: [stripe, checkout-sessions, currency, adaptive-pricing, fx-quotes, manual-currency-prices, localization]
date_updated: 2026-12-21
---

## November 2026 · payments/currencies/localize-prices

The November 7, 2026 guide compares Adaptive Pricing, the FX Quotes API and manual currency prices across integrations, availability, fees and exchange rate risk. It also explains how currency conversion affects disputes and refunds.

> [!warning] Contradiction
> The earlier summary says all three approaches use Elements with the Checkout Sessions API. The November comparison lists that combination under Adaptive Pricing, lists Payment Intents, Transfers and Connect for FX Quotes, and lists all Stripe integrations for manual prices (L45–53).

- **Adaptive Pricing** is the recommended option in the comparison. It also supports Payment Links and Checkout. The guide lists global availability and automatic conversion into [over 100 currencies](https://docs.stripe.com/payments/currencies/localize-prices/adaptive-pricing.md?payment-ui=stripe-hosted#supported-currencies). Stripe manages exchange rate risk and delivers transactions in the business’s preferred currency without back-office changes. The comparison lists a 0% user fee and a 2–4% conversion fee included in the customer’s exchange rate at checkout (L22–31, L38–49, L54–63).
- **FX Quotes API** is listed for businesses in supported regions, with automatic conversion into over 135 currencies and extended quotes for 114 local currencies. Businesses can display localized prices on their website and at checkout and manage multiple currencies through the API. Conversion fees depend on location and use case. Extended quotes cost extra, and businesses can pass that fee to customers (L38–44, L59–63).
- The comparison lists FX rate locks of 5 minutes, 1 hour and 24 hours without establishing that every duration applies in every region or use case. A rate change of more than 3.5% expires the lock. A webhook can help handle expired quotes (L54–56).
- **Manual currency prices** are listed globally with a 0% user fee. Businesses set static product prices, absorb exchange rate fluctuations and handle multiple currencies in their back office. Standard transaction fees apply to all three options (L18, L35–44, L56–65).
- **Exchange rates** generally use the midpoint between buy and sell prices from third-party providers. Stripe may use its own sourcing rate when a government mandates a new rate or providers’ rates differ substantially. Stripe says it will give additional notice if it takes other rare risk mitigation measures (L67–69).
- **Disputes and refunds** on converted payments use the current rate to convert funds back to the presentment currency. The merchant balance deduction can exceed or fall below the original proceeds. Customers receive the original amount and currency on refund. In the guide’s example, a 60 USD payment yields 52.80 EUR before fees at 0.88 EUR per USD, while a refund at 0.86 deducts 51.60 EUR (L71–75).

See [[stripe-currencies]].

- [[stripe]]

## Summary

Navigation/hub page for Stripe's three approaches to multi-currency pricing. All three use Elements + Checkout Sessions API.

## The Three Approaches

| Approach | Description | Status in wiki |
| --- | --- | --- |
| **Adaptive Pricing** | Auto-converts to customer's local currency; 0% merchant / 2–4% customer fee; 150+ countries | ✓ Documented — [[stripe-adaptive-pricing]] |
| **FX Quotes API** | Determine which currencies to localize; control fee pass-through; establish exchange rates | ✓ Documented — [[stripe-fx-quotes-api]] |
| **Manual currency prices** | Statically set prices per currency; same price regardless of FX changes | ✓ Documented — [[source-stripe-manual-currency-prices]] |

## FX Quotes API

Now documented — see [[stripe-fx-quotes-api]]. It allows merchants to:

- Determine which currencies to display
- Choose whether to pass FX fees to customers
- Establish fixed exchange rates

## Manual Currency Prices

Now documented — see [[source-stripe-manual-currency-prices]]. A static alternative to Adaptive Pricing: merchants set prices per currency explicitly. No dynamic conversion.

## Related Pages

- [[stripe-adaptive-pricing]] — Adaptive Pricing concept page
- [[source-stripe-adaptive-pricing]] — Adaptive Pricing source
- [[stripe-currency-selector-element]] — UI component for currency selection

## Raw Sources

- [[raw/stripe-payments-currencies-localize-prices-2026-11-07|payments/currencies/localize-prices · 2026-11-07]]

- [[stripe-checkout-local-currency-2025]] — verbatim hub page (12 lines)

## Related raw API references

- [[raw/stripe-payments-checkout-localize-prices-2026-11-07|payments/checkout/localize-prices · 2026-11-07]]
