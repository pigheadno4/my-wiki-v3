---
title: "Metronome Define Subscription Pricing"
type: source
date_ingested: 2026-07-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.metronome.com/guides/pricing-packaging/subscription/define-subscription-pricing"
raw_files:
  - "metronome/guides/pricing-packaging/subscription/define-subscription-pricing-2026-12-29.md"
  - "metronome/guides/pricing-packaging/subscription/define-subscription-pricing-2026-07-13.md"
tags: [metronome, subscriptions, pricing, rate-cards, entitlements, seat-based-billing]
---

## December 29, 2026 · Define subscription pricing

Create one Metronome subscription product per offering and add it to a rate card to set the list price for quantity `1`. Set the actual quantity and associated credits when creating the contract.

- For seat-based credits, set `seat_id` as a presentation group key on every applicable usage product so Metronome can determine usage by product and seat.
- When adding a rate through the API, use `flat` and specify `price`, `billing_frequency` and the entitlement state. For multiple subscription rates on one card, Metronome recommends setting `entitled` to `false` by default and enabling applicable rates during contract provisioning.
- For custom pricing, first configure a conversion rate for the unit on the rate card. Set `credit_type_id` to identify the unit and express `price` in that unit. The invoice shows the subscription in that unit. If a commit or credit in the same unit falls short, a conversion line item converts the uncovered amount to the card’s fiat currency.

The 2026-07-13 API instructions ended with entitlement setup and a flat-rate example (lines 41–60). The 2026-12-29 guide adds the custom pricing unit fields, conversion prerequisite and invoice treatment of any uncovered amount (lines 54 and 70). Both captures place the list price for quantity `1` on the rate card and defer quantity and credits to contract creation (2026-07-13 line 39, 2026-12-29 line 47).

Evidence — [[raw/metronome/guides/pricing-packaging/subscription/define-subscription-pricing-2026-12-29|Define subscription pricing, December 29]] · 2026-12-29 lines 21–27 cover product creation and seat-based credits. Lines 45–54 cover rate setup and line 70 explains invoice conversion.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This guide defines Metronome's list-price setup for subscription offerings: create a subscription product for each offering, then add it to a rate card. It also documents the conditional seat-based-credit prerequisite for applicable usage products and a narrow rate-setup example; it is not a complete subscription-contract or API-schema reference.

## Key takeaways

- Create one subscription product for each subscription offering, such as Good, Better, and Best plans.
- For a seat-based credit model, all applicable usage products need a `seat_id` presentation group key so Metronome can determine usage per product and seat.
- A rate card supplies a subscription offering's list price at quantity `1`; quantity amount and associated credits are configured later during contract creation.
- The illustrated API request sets `rate_type` to `flat`, specifies `price`, `billing_frequency`, and an entitlement state, and uses `entitled: false`.
- When a rate card has more than one subscription rate, Metronome recommends defaulting those rates to `false` and enabling the applicable rate or rates when provisioning a contract.

## Subscription products and seat-based credits

The guide directs an implementer to create a subscription product for each kind of subscription it sells, either in the Metronome app or through the product-create API. Its seat-based-credit guidance is conditional and applies to applicable **usage** products: configure `seat_id` as a presentation group key. The example usage event includes that property, and the guide says it lets Metronome determine usage on a per-product, per-seat basis. It does not define the seat identifier's format, uniqueness, lifecycle, or how seat usage changes affect a contract.

## Rate-card list pricing and entitlement setup

A rate card acts as the list price for a subscription offering at quantity `1`; subscription quantity amount and associated credits are configured later during contract creation. For the API rate setup, the guide says to add the subscription as a `flat` rate, then specify a `price`, `billing_frequency`, and entitlement state. In the displayed request, `rate_type` has the value `flat`, while the request includes `price: 500`, `billing_frequency: "MONTHLY"`, `starting_at`, and `entitled: false`.

If a rate card has more than one subscription rate, Metronome recommends defaulting those rates to `false` and enabling the applicable rate or rates when provisioning a contract. The guide does not define a singular selection rule, exclusivity, or how multiple applicable rates are resolved.

## Documentation boundaries

- The guide links to product creation and rate-card add-rate APIs but does not provide complete request or response schemas, validation rules, idempotency behavior, or error handling.
- It does not define permitted `billing_frequency` or entitlement values, price denomination or precision, `starting_at` billing-cycle behavior, or non-`flat` rate behavior.
- It does not document contract request fields for quantity or associated credits, seat additions or removals, proration, invoicing, cancellation, or entitlement changes after provisioning.

## Related

- Company: [[metronome]]
- Concepts: [[metronome-subscriptions]], [[metronome-products-and-rate-cards]], [[metronome-customers-and-contracts]]
- Related sources: [[source-metronome-guides-pricing-packaging-subscription-subscription-overview]], [[source-metronome-guides-implement-metronome-core-concepts-create-manage-rate-cards]]

## Raw Sources

- [[raw/metronome/guides/pricing-packaging/subscription/define-subscription-pricing-2026-12-29|December 29, 2026 · Define subscription pricing]]

- [[raw/metronome/guides/pricing-packaging/subscription/define-subscription-pricing-2026-07-13|2026-07-13 snapshot — verbatim subscription-pricing guide]]
