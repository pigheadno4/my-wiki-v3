---
title: "Stripe — Elements Appearance API"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-elements]
canonical_url: "https://docs.stripe.com/elements/appearance-api"
raw_files:
  - "stripe-elements-appearance-api-2026-12-29.md"
  - "stripe-elements-appearance-api-2026-11-07.md"
---

## December 29, 2026 · Elements Appearance API

Developers using Stripe Elements with the Payment Intents API can set `appearance` to customize colors, fonts, borders and spacing while preserving each Element’s layout. The guide shows how to pass `appearance` to `stripe.elements()` in JavaScript or the `Elements` provider in React.

- Start with `stripe`, `night` or `flat`, then adjust `inputs`, `labels` and shared `variables`. The guide’s three-theme list does not establish removal of `none`.
- For Checkout Sessions, follow the separate Checkout appearance guide. Individual payment method Elements such as `CardElement` require the `Style` object for customization.
- `colorPrimary`, `colorBackground`, `colorText`, `colorSuccess`, `colorDanger` and `colorWarning` accept neither `rgba()` nor `var(--myVariable)`. Stripe advises using at least 16px for mobile input fields.
- Use `rules` with public classes, supported states, pseudo-classes and pseudo-elements, and each class’s allowed CSS properties in camel case. Ancestor-descendant selectors are unsupported. `-webkit-text-fill-color` is incompatible with pseudo-classes. macOS system dropdowns such as the country selector cannot be styled with these rules.

On November 7, 2026, the page described matching Elements to a site’s design and offered separate Checkout Sessions API and Payment Intents API links (lines 7–14). On December 29, 2026, it retained that purpose and supplied the Payment Intents implementation directly, directing Checkout Sessions users to a separate Checkout appearance guide (lines 7–19). Developers can now find JavaScript and React examples, variable restrictions and CSS rule limits in this capture (lines 21–53, 81–88, 238–323 and 469–538). The earlier selector provides no implementation baseline from which to infer a feature launch, removal or changed default.

Evidence — [[raw/stripe-elements-appearance-api-2026-12-29|Elements Appearance API, December 29]] · December 29, 2026 lines 9–19 for scope and exclusions, 21–79 for themes, inputs and labels, 81–236 for variables, 238–325 for rules and selector limits, 327–467 for component states and platform restrictions, 469–538 for supported CSS properties and 540–558 for `disableAnimations`.

## Related

[[stripe]] · [[stripe-elements]]

## Raw Sources

- [[raw/stripe-elements-appearance-api-2026-12-29|December 29, 2026 · Elements Appearance API]]

- [[raw/stripe-elements-appearance-api-2026-11-07|Previous November 7 capture for comparison]]

