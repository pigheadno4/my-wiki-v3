---
title: "Stripe — Retrieve an Issuing card"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-issuing]
canonical_url: "https://docs.stripe.com/js/issuing/retrieve_issuing_card"
raw_files:
  - "stripe-js-issuing-retrieve-issuing-card-2026-12-29.md"
  - "stripe-js-issuing-retrieve-issuing-card-2026-11-07.md"
---

## December 29, 2026 · Retrieve an Issuing card

Stripe.js integrations can use `stripe.retrieveIssuingCard` without a beta flag when initializing Stripe.js without betas. If the integration specifies any `betas`, it must include `issuing_elements_2` in that list.

Pass an existing Issuing card ID with the API’s `ephemeralKeySecret` and the `nonce` returned by `stripe.createEphemeralKeyNonce`. Both must correspond to that same card ID. Use `expand` for one or more of `number`, `cvc` and `pin.number` as needed for the intended Elements. After retrieval, display the card details separately in Elements.

November 7, 2026 required passing `issuing_elements_2` to the Stripe instance to access the method (line 11). December 29, 2026 says the method needs no beta flag unless Stripe.js is initialized with any `betas`, in which case the list must include `issuing_elements_2`. Connect is an example of that condition (line 11). Both captures retain the separate display step and matching card ID requirements (lines 9–10 and 19–27).

Evidence — [[raw/stripe-js-issuing-retrieve-issuing-card-2026-12-29|Retrieve an Issuing card, December 29]] · Retrieve an Issuing card, lines 7–12 for the method and initialization guidance, lines 14–27 for the card ID and options.

## Related

[[stripe]] · [[stripe-issuing]]

## Raw Sources

- [[raw/stripe-js-issuing-retrieve-issuing-card-2026-12-29|December 29, 2026 · Retrieve an Issuing card]]

- [[raw/stripe-js-issuing-retrieve-issuing-card-2026-11-07|Previous November 7 capture for comparison]]

