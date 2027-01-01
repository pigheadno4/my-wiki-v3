---
title: "Stripe — Specify product tax codes and tax behavior"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior"
raw_files:
  - "stripe-tax-products-prices-tax-codes-tax-behavior-2026-12-29.md"
  - "stripe-tax-products-prices-tax-codes-tax-behavior-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Specify product tax codes and tax behavior

Stripe Tax uses product and shipping tax codes to determine tax treatment. Set `tax_behavior` on a Price or choose a Dashboard default to control whether the displayed price includes tax.

- Set `tax_code` on the Product or inline `price_data.product_data`. The product preset applies when omitted. For subscription shipping, use a shipping line item with the shipping code. Checkout payment mode supports a shipping rate with its own code or the shipping preset (L27–38, L102–130).
- Automatic selects exclusive pricing for USD and CAD and inclusive pricing for other currencies. Configure the default currency with `tax_behavior` and additional currencies with `currency_options.<currency>.tax_behavior`. Customer location and jurisdiction cannot select the behavior. Explicit `inclusive` or `exclusive` settings cannot be changed through the API (L42–62, L70–84).

On November 7, 2026, the guide said explicit Price and currency-option tax behavior could not be changed, without specifying a channel (L62, L70). On December 29, 2026, it limited that warning to API changes, leaving Dashboard edits unresolved (L62, L70). December added that receipts might omit inclusive tax itemization (both captures L57–58) and replaced `{{TAXCODE_ID}}` with `txcd_10000000` in three examples (both L110, L122, L140). The currency rules and pricing examples stayed the same (both L56–60).

Evidence — [[raw/stripe-tax-products-prices-tax-codes-tax-behavior-2026-12-29|Specify product tax codes and tax behavior, December 29]] · L27–38 for presets and subscription shipping, L42–70 for pricing defaults and API restrictions, L84–98 for multi-currency and one-time Checkout pricing, L102–140 for Product, inline Checkout and shipping-rate examples.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide explained how Stripe Tax used product and shipping tax codes to determine tax treatment and how Price settings and account defaults controlled whether displayed prices included tax. It covered multi-currency pricing, subscription shipping, hosted Checkout payment examples and itemized exports.

## Key takeaways and detail locators

- Product tax codes stayed the same across jurisdictions, although local tax treatment could differ. The Dashboard product preset applied when neither the Product nor inline `product_data` specified `tax_code`. Stripe also used the preset for threshold monitoring. For products with different classifications by use, the guide recommended separate Products with the appropriate codes (L13–15, L23–27, L100–110).

> [!warning] Contradiction
> The concept describes `tax_code` as a Product or Price field. The guide placed it on the Product or inline `price_data.product_data` and placed `tax_behavior` on the Price or inline `price_data` (L27, L74–81, L107–110, L115–125).

- The shipping preset applied when the shipping rate lacked an explicit code. Stripe recommended retaining Shipping but allowed Nontaxable. Depending on the state or country, shipping fees were typically allocated by item value and taxed at each item’s rate, or taxed in full at the highest item rate (L29–36).
- For subscriptions, the guide described a shipping line item using a Product or `product_data` with the shipping code. For Checkout payment mode, it described setting the code on a shipping rate through the Dashboard or API. The example used an inclusive fixed USD shipping rate (L38, L128–141).
- Tax behavior had to be specified on the Price or through a Dashboard default. Stripe recommended Automatic, which selected exclusive pricing for USD and CAD and inclusive pricing for all other currencies, including on multi-currency Prices. The account default applied wherever behavior was unspecified (L42–44, L50–60).
- The top-level `tax_behavior` governed the default currency and `currency_options.<currency>.tax_behavior` governed each additional currency. Customer location and tax jurisdiction could not select the behavior. Merchants using different pricing approaches across markets had to select or create suitable Prices and currency configurations. Explicit `inclusive` or `exclusive` settings were immutable on both Prices and currency options (L60–62, L84).
- Exclusive pricing added tax to the subtotal. Inclusive pricing kept the customer’s payment constant even for reverse-charge sales. With no tax, the unit price equaled the inclusive price. With positive tax, the unit price excluded the tax amount (L46–48).
- The API examples separately showed a monthly recurring Price and one-time hosted Checkout Sessions in `payment` mode using inline `price_data` with either an existing Product or inline `product_data` (L72–98, L113–126).
- Itemized exports included `tax_behavior`. For inclusive prices, both `subtotal` and `total` included tax. Filing-currency fields supplied converted amounts for reconciliation (L64).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-products-prices-tax-codes-tax-behavior-2026-12-29|December 29, 2026 · Specify product tax codes and tax behavior]]

- [[raw/stripe-tax-products-prices-tax-codes-tax-behavior-2026-11-07|tax/products-prices-tax-codes-tax-behavior · 2026-11-07]]
