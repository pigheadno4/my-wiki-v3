---
title: "Stripe.js Update the Checkout Customer's business name"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/js/custom_checkout/update_business_name"
raw_files:
  - "stripe-js-custom-checkout-update-business-name-2026-11-07.md"
tags: [stripe, stripe-js, checkout-sessions, tax-id, elements]
---

## Session requirement

In [[stripe|Stripe]]'s [[source-stripe-js-custom-checkout#Customer and cart updates|Checkout Elements SDK]], `actions.updateBusinessName(businessName: nullable string)` sets the customer's business name when `name_collection.business.enabled` is true on the Checkout Session. The method lists the argument as nullable and leaves the effect of passing null unspecified (2026-11-07 raw lines 5–12).

## Who collects the business name

In the programmatic setter flow, [[source-stripe-js-custom-checkout-confirm|confirm]] throws `IntegrationError` if the mounted Tax ID Element shows its business-name input, because that Element collects the name. To supply the name through the action, create the Tax ID Element with `fields.businessName: "never"` (2026-11-07 raw line 9).

See the [[source-stripe-tax-id-element#November 2026 Checkout Tax ID Element options|dated Checkout Tax ID configuration]] and [[source-stripe-tax-id-element#April 21 Guide: API Path Examples|historical Tax ID integration examples]] for the Element scope. The [[stripe-checkout#Stripe.js 10.2.0 Checkout Elements Actions|10.2.0 Checkout Elements action declaration]] provides separate package evidence. The archived method example contains a title (2026-11-07 raw lines 14–18).

- [[raw/stripe-js-react-stripe-js-checkout-update-business-name-2026-11-07]] — November 2026 React Checkout Elements raw reference — update business name.

## Raw Sources

- [[raw/stripe-js-custom-checkout-update-business-name-2026-11-07|Stripe.js Update the Customer's business name (2026-11-07)]]
