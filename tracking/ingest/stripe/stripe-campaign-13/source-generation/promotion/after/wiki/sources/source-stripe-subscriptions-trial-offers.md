---
title: "Stripe — Configure Trial Offers on Subscriptions"
type: source
date_ingested: 2026-05-12
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-api-product-catalog-trial-offer-list-2026-11-07.md"
  - "stripe-api-product-catalog-trial-offer-update-2026-11-07.md"
  - "stripe-api-product-catalog-trial-offer-create-2026-11-07.md"
  - "stripe-subscriptions-trial-offers-2026.md"
tags: [stripe, subscriptions, trial-offers, flexible-billing, preview, discounted-trial, item-level-trial]
---

## Summary

The May 12, 2026 guide supplies the following preview overview.

Trial Offer API (public preview, `2026-03-25.preview`). A separate object that attaches a discounted/free price to a subscription item temporarily. Requires `billing_mode: flexible`. Four use cases: discounted, free, upgrade, and item-level trials.

## Prerequisites

The May 12, 2026 guide lists these prerequisites and limits (raw lines 22–35). See [[#November 2026 Create Trial Offer API]] for the separate non-live Create example with `2026-10-28.endive`.

- API version `2026-03-25.preview` in request header
- Subscription must use `billing_mode: flexible`
- Cannot use with Checkout (use legacy `trial_end` instead)
- Cannot combine with `trial_end` parameter

## Create a Trial Offer

```js
stripe.productCatalog.trialOffers.create({
  price: priceId,                          // $0 for free, >$0 for paid
  duration: { type: 'relative', relative: { iterations: 1 } },
  // OR: { type: 'timestamp' }  (required for subscription schedules)
  end_behavior: { transition: { price: regularPriceId } }
})
```

- [[raw/stripe-api-product-catalog-trial-offer-2026-11-07]] — Trial Offers API family with create, list, retrieve, and update endpoints.

- [[raw/stripe-api-product-catalog-trial-offer-object-2026-11-07]] — Trial Offer object and archive flag. See the separate update reference for mutation.

- [[raw/stripe-api-product-catalog-trial-offer-retrieve-2026-11-07]] — Retrieve a Trial Offer by ID from the November API.

- [[source-stripe-subscriptions-trial-offers#November 2026 Update Trial Offer API]] — Separate Trial Offer Update and archive-state operation.

### November 2026 Create Trial Offer API

The [2026-11-07 API reference](https://docs.stripe.com/api/product-catalog/trial-offer/create) documents `POST /v1/product_catalog/trial_offers`. The required inputs are the `duration` of one trial service period, its `end_behavior`, and the `price` configuration during the trial. Optional `active` controls use for new subscriptions and defaults to true. The customer-hidden `nickname` has a maximum length of 255 characters. Success returns a Trial Offer object (lines 5–7 and 51–72).

The `2026-10-28.endive` example first creates a monthly USD Price, then submits two relative iterations and a transition Price. The request uses the same Price placeholder in both fields, while the test-mode response has distinct trial and transition Price IDs. The illustration leaves the relationship between permissible trial and transition IDs unresolved (lines 9–49).

The preview prerequisite above reflects the earlier guide. The November version header belongs to the Create example. This capture leaves general availability and subscription attachment requirements unspecified.

### November 2026 List Trial Offers API

The [2026-11-07 API reference](https://docs.stripe.com/api/product-catalog/trial-offer/list) documents `GET /v1/product_catalog/trial_offers`. Omit `active` to list both active and archived offers. Pass `active=true` for active offers or `active=false` for archived offers. The `prices` filter matches Prices used during the trial period. Use `created` to filter by creation interval (lines 87–102).

`starting_after` and `ending_before` page through the results. `limit` ranges from 1 to 100 and defaults to 10. The `2026-10-28.endive` example asks for three results and shows three non-live active offers with distinct trial and transition Price fields. The reference covers offer listing. See the May guide below for subscription attachment (lines 11–85 and 95–109).

### November 2026 Update Trial Offer API

The [2026-11-07 API reference](https://docs.stripe.com/api/product-catalog/trial-offer/update) documents `POST /v1/product_catalog/trial_offers/{id}`. Supply the Trial Offer ID and optionally set `active` to control use for new purchases. Omitted parameters stay unchanged. Success returns the Trial Offer object (lines 5–7 and 42–52).

The `2026-10-28.endive` example requests `active=false` and returns a non-live offer with `active: false`, along with its duration, trial Price, and transition Price. The update reference lists only `active` as an update input and leaves the effect on subscriptions already using the offer unspecified (lines 11–40 and 42–48).

## Attach to Subscription

```js
// Create
stripe.subscriptions.create({ customer, billing_mode: { type: 'flexible' },
  items: [{ current_trial: { trial_offer: 'to_xxx' }, quantity: 1 }] })

// Update existing
stripe.subscriptions.update(id, { items: [{ id: itemId, current_trial: { trial_offer: 'to_xxx' } }] })
```

## Subscription Schedules

Only `timestamp` duration trials work with subscription schedules. Use `phases.items.trial_offer: 'to_xxx'`.

## Status After Trial

- Free ($0) → `trialing`
- Paid (>$0) → `active`/`incomplete`/`past_due`

## Billing Cycle Anchor After Trial

Default: `now` (fresh cycle, no proration). Set `trial_settings.end_behavior.billing_cycle_anchor: 'unchanged'` to prorate instead.

## Cancel at Trial End (Opt-In Pattern)

Set `cancel_at` = trial end timestamp so customers aren't auto-renewed.

## Related Pages

- [[stripe-subscriptions-trial-offers]] — concept page
- [[stripe-subscriptions]] — subscriptions context

## Raw Sources

- [[raw/stripe-api-product-catalog-trial-offer-list-2026-11-07|November List trial offers API, 2026-11-07]]
- [[raw/stripe-api-product-catalog-trial-offer-update-2026-11-07|November Update a trial offer API, 2026-11-07]]
- [[raw/stripe-api-product-catalog-trial-offer-create-2026-11-07|November 7, 2026 Create a trial offer API reference, 2026-11-07]]
- [[stripe-subscriptions-trial-offers-2026]] — verbatim trial offers guide (505 lines, 1 image)
