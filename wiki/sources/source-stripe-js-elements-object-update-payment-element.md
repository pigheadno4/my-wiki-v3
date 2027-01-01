---
title: "Stripe — Update a Payment Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-elements]
canonical_url: "https://docs.stripe.com/js/elements_object/update_payment_element"
raw_files:
  - "stripe-js-elements-object-update-payment-element-2026-12-29.md"
  - "stripe-js-elements-object-update-payment-element-2026-11-07.md"
---

## December 29, 2026 · Update a Payment Element

In Stripe.js browser code, call `element.update({layout: 'auto'})` on an existing Payment Element to let Stripe choose its layout. The method shallow-merges options into the existing configuration. Use `elements.fetchUpdates()` to retrieve PaymentIntent or SetupIntent changes.

- Passing only a layout type uses its associated defaults. Only accordion supports `radios`, `spacedAccordionItems` and `visibleAccordionItemsCount`. The default limit is five methods before “More”. Set the count to `0` to show all available methods.
- Supply billing data disabled with `never` to `stripe.confirmPayment` or Stripe will reject the payment. Optional address fields omitted by `if_required` need no resubmission. Disabling address collection can adversely affect authorization rates and network fees for users on network cost plus pricing.
- Wallet contact requests operate independently of billing field settings. PayPal supplies no phone number. Google Pay and Link provide one on a best-effort basis.
- Consult legal and compliance advisors before changing agreement text. Using `terms` to control display leaves Stripe agreement, policy, legal and scheme obligations in force.
- For Apple Pay deferred requests, supplying either `freeCancellationDate` or `freeCancellationDateTimeZone` requires the other.

November 7, 2026 listed `'accordion'` and `'tabs'` for instance updates. December 29, 2026 explicitly adds `'auto'` to the documented choices so developers can delegate layout selection to Stripe. Both retain the selected layout’s defaults when only its type is passed (both captures, line 19). Both already defaulted accordion `radios` to `'auto'` (lines 24–32). December shortens the descriptions of recurring, deferred and automatic reload Apple Pay requests without changing the listed fields or cancellation date pairing (both captures, lines 206–252, especially 209, 228 and 245). The edits establish no new layout default or runtime rollout date.

Evidence — [[raw/stripe-js-elements-object-update-payment-element-2026-12-29|Update a Payment Element, December 29]] · Update a Payment Element, lines 7–14 for instance updates and Intent refresh, 16–40 for layout, 41–87 for defaults and ordering, 88–171 for billing collection and confirmation, 172–192 for read-only mode and agreements, 193–205 for wallet contact requests and 206–252 for Apple Pay.

## Related

[[stripe]] · [[stripe-elements]]

## Raw Sources

- [[raw/stripe-js-elements-object-update-payment-element-2026-12-29|December 29, 2026 · Update a Payment Element]]

- [[raw/stripe-js-elements-object-update-payment-element-2026-11-07|Previous November 7 capture for comparison]]

