---
title: "Stripe — Collect tax with Elements"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/checkout/elements"
raw_files:
  - "stripe-tax-checkout-elements-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described automatic tax calculation for Checkout Sessions with `ui_mode=elements`, including address collection, tax display and optional business tax ID verification. Both Session creation examples used `mode=payment`. A separate no-code automatic tax preview was restricted to one-time payments processed through Stripe Checkout.

## Key takeaways and detail locators

- Tax collection required an active registration in each applicable jurisdiction. The guide directed merchants to enable `automatic_tax[enabled]=true` when creating the Checkout Session and supply tax codes and tax behavior per line item or through Dashboard defaults. Exclusive prices added tax separately, while inclusive prices included it. (L11–27, L38–74, L95–109)
- For minimum billing details in the Payment Element, the guide specified automatic tax, `billing_address_collection=auto` and omission of `shipping_address_collection`. Supplying shipping collection made shipping the tax address. Minimum country and postal code details could produce a different regional rate from a full address. Stripe recommended the Address Element where that mattered. Setting `billing_address_collection=required` required a full billing address through the Address Element or a custom form. (L76–93)
- With Payment Element tax address collection, `fields.billingDetails.address` set to `auto` or `if_required` collected the minimum fields. Setting it to `never` hid billing inputs and required another way to collect tax address details. Setting only `country=never` used the detected country. Setting `postalCode=never` returned an error because some countries might require it. Calling `action.updateBillingAddress` also returned an error because of a potential address conflict. (L111–119)
- The Session exposed `total_details.amount_tax`, and the Dashboard showed the payment’s tax outcome. React used `useCheckoutElements()` and `checkout.total`. HTML and JavaScript used the Checkout `change` event and `session.total`. Both examples displayed `taxExclusive.amount` and directed integrations to select `taxInclusive` or `taxExclusive` or both as appropriate. (L121–193)
- After enabling tax ID collection on the Session, the React example rendered `TaxIdElement` inside `CheckoutElementsProvider`. The HTML and JavaScript example initialized the Checkout Elements SDK with the Session client secret, then created and mounted the Tax ID Element. (L195–260)
- Real-time verification required a Tax Complete subscription or Tax Custom pricing. The guide listed Australian ABNs, EU VAT numbers and GB VAT numbers. With `verification.taxId.mode` set to `if_supported`, the example enabled government database checks as the customer typed, with results displayed before payment submission. If a database was unavailable, Stripe checked the format synchronously and performed full verification asynchronously. (L262–279)
- With verification enabled, the Tax ID Element’s `change` event reported `verification.taxId.status` as `pending`, `verified`, `unverified` or `unavailable`. The Element’s `complete` state reflected verification, without establishing payment completion. (L281)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-checkout-elements-2026-11-07|tax/checkout/elements · 2026-11-07]]
