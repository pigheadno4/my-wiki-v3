---
title: "Stripe — Get an Address Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-address-element]
canonical_url: "https://docs.stripe.com/js/elements_object/get_address_element"
raw_files:
  - "stripe-js-elements-object-get-address-element-2026-12-29.md"
  - "stripe-js-elements-object-get-address-element-2026-11-07.md"
---

## December 29, 2026 · Get an Address Element

Stripe.js callers can omit `options` when retrieving a single previously created Address Element with `elements.getElement('address')`. Whenever callers supply `options`, they must include `mode` to identify the Element.

To select among multiple Address Elements, pass `options` with the desired `mode`. The requirement also applies when supplying an options object for a single Element.

November 7, 2026 described `mode` as required when using multiple Address Elements (lines 14–19). December 29, 2026 explicitly permits omitting `options` for a single Element and requires `mode` whenever `options` is supplied (lines 14–18). The method signature and retrieval purpose remain unchanged (both dates, lines 7–9). The wording clarifies the single-Element case without establishing a runtime change.

Evidence — [[raw/stripe-js-elements-object-get-address-element-2026-12-29|Get an Address Element, December 29]] · Get an Address Element, lines 7–18

## Related

[[stripe]] · [[stripe-address-element]]

## Raw Sources

- [[raw/stripe-js-elements-object-get-address-element-2026-12-29|December 29, 2026 · Get an Address Element]]

- [[raw/stripe-js-elements-object-get-address-element-2026-11-07|Previous November 7 capture for comparison]]

