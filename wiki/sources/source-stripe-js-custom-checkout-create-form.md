---
title: "Stripe — Create an embedded form"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/custom_checkout/create_form"
raw_files:
  - "stripe-js-custom-checkout-create-form-2026-12-29.md"
  - "stripe-js-custom-checkout-create-form-2026-11-07.md"
---

## December 29, 2026 · Create an embedded form

Stripe.js now lists `expressCheckout.paymentMethods.klarna` for configuring Klarna display separately from `expressCheckout.buttonTheme.klarna` for styling. After calling `initCheckoutFormSdk`, developers can call `checkoutFormSdk.createForm()` with optional settings to create an embedded form.

- The form defaults to all available methods based on Dashboard and Checkout Session settings. It merges `expressCheckout.paymentMethods` preferences with that logic.
- Apple Pay and Google Pay default to `auto` on supported platforms when Stripe considers display advantageous for conversion. `always` requests display on supported platforms and is required for Apple Pay on non-Safari desktop browsers.
- `expanded` gives a single step. Multi-step `compact` requires private preview access. If omitted, Stripe chooses the layout it expects to convert best.
- `features.amountSummary.expanded` defaults to `auto`, initially collapsed when details exist. `always` keeps details open. Without details, only the total appears. `features.promotionCodeCollection` defaults to `auto` and shows the input if the Session enables `allow_promotion_codes`. `never` hides it.

On November 7, 2026, `klarna` appeared under `expressCheckout.buttonTheme` but was absent from `expressCheckout.paymentMethods` (lines 58–65 and 77–86). On December 29, 2026, the theme entry remains and the payment method list also includes `klarna` (lines 58–65 and 77–87). Both captures retain the same Dashboard and Checkout Session display logic (line 65). The addition documents a configuration option without establishing a rollout date or guaranteed display.

Evidence — [[raw/stripe-js-custom-checkout-create-form-2026-12-29|Create an embedded form, December 29]] · December 29, 2026, lines 7–16 cover creation and layout, 17–34 saved contacts, 35–51 amount summaries and promotion codes, 52–63 button height and themes, and 64–86 payment method display and wallet restrictions.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-custom-checkout-create-form-2026-12-29|December 29, 2026 · Create an embedded form]]

- [[raw/stripe-js-custom-checkout-create-form-2026-11-07|Previous November 7 capture for comparison]]

