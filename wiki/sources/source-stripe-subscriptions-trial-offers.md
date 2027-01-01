---
title: "Stripe — Configure Trial Offers on Subscriptions"
type: source
date_ingested: 2026-05-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/trials"
raw_files:
  - "stripe-billing-subscriptions-trials-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-08-26-trial-offers-return-deleted-prices-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-trial-offer-ga-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-trial-offers-archiving-and-trial-end-behavior-settings-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-trial-offer-prices-expansion-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-trial-offers-on-subscription-items-2026-11-07.md"
  - "stripe-billing-subscriptions-trials-2026-11-07.md"
  - "stripe-billing-subscriptions-trials-compare-2026-11-07.md"
  - "stripe-api-product-catalog-trial-offer-list-2026-11-07.md"
  - "stripe-api-product-catalog-trial-offer-update-2026-11-07.md"
  - "stripe-api-product-catalog-trial-offer-create-2026-11-07.md"
  - "stripe-subscriptions-trial-offers-2026.md"
tags: [stripe, subscriptions, trial-offers, flexible-billing, preview, discounted-trial, item-level-trial]
---

## December 29, 2026 · Configure trial offers on subscriptions

When a Trial Offer ends, Stripe removes the offer and switches the recurring subscription item to its configured post-trial Price. To remove just that item at trial end, use the public preview schedule API with a timestamp offer and start a phase that omits the item while retaining the others.

- Use flexible billing and specify `2026-09-30.endive` or later for the general API integration. Create or update subscriptions in the Dashboard or through the Subscriptions API. Only invited accounts can use Stripe-hosted Checkout with flexible billing in private preview. Other Checkout Sessions integrations, Pricing Tables, Payment Links and Elements with Checkout Sessions are excluded. Do not combine offers with `trial_end` (lines 23–26 and 36–51).
- Configure two recurring Prices and a duration. The post-trial Price must differ from every Price already on the subscription. Attach the offer through `items.current_trial.trial_offer`. Trial length cannot be changed after subscription creation or scheduled for extension or reduction. Timestamp durations and schedule attachment through `phases.items.trial_offer` are public previews illustrated with `2026-03-25.preview` (lines 28–34, 59–63, 89–117, 135–159 and 244–283).
- Customers can view and cancel subscriptions in the portal and reactivate subscriptions scheduled to cancel. While an offer is active, they cannot update, pause or resume the subscription there (line 55).
- A paid trial requires immediate successful payment. Only subscriptions consisting entirely of zero-priced offers are `trialing`. For paid-trial opt-in renewal, set `cancel_at` to trial end to cancel the entire subscription (lines 295–340 and 376–381).
- At transition, `now` resets the anchor and invoices a full period by default. `unchanged` prorates to the existing anchor. If the customer lacks a payment method at each offer’s end, Stripe defaults to `create_invoice` and moves the subscription to `past_due` if payment fails. Alternatives are `cancel` and `pause`. Prebilling beyond trial end overrides this setting. Trials without a payment method exclude metered items (lines 397–406 and 436–448).

November 7, 2026 said there was no native way to schedule single-item deletion at trial end and described portal actions broadly (lines 44 and 51–52). December 29, 2026 distinguishes offer expiration from item removal and subscription cancellation. It explains how to omit the item in the next schedule phase and limits portal reactivation to subscriptions scheduled to cancel, with update, pause and resume restrictions while an offer is active (lines 53–63). Both guides describe API-only timestamp schedules in public preview (November lines 43 and 241–280, December lines 51 and 244–283). November’s two anchor requests used `unchanged` despite the full-period example. December uses `now` in both requests, matching the existing default and example (November lines 400–431, December lines 403–434). December also separates paid discounts from free trials and highlights Dashboard management already documented in November (November lines 10–21 and 63–82, December lines 10–21 and 66–85).

Evidence — [[raw/stripe-billing-subscriptions-trials-2026-12-29|Configure trial offers on subscriptions, December 29]] · December 29, 2026, lines 23–64 for prerequisites, transition and portal limits, 66–243 for creation and attachment, 244–283 for schedules, 295–340 for paid-trial cancellation, and 376–448 for status, events, billing anchors and missing payment methods.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 12, 2026 guide supplies the following preview overview.

Trial Offer API (public preview, `2026-03-25.preview`). A separate object that attaches a discounted/free price to a subscription item temporarily. Requires `billing_mode: flexible`. Four use cases: discounted, free, upgrade, and item-level trials.

## Prerequisites

The May 12, 2026 guide lists these prerequisites and limits (raw lines 22–35). See [[#November 2026 Create Trial Offer API]] for the separate non-live Create example with `2026-10-28.endive`.

- API version `2026-03-25.preview` in request header
- Subscription must use `billing_mode: flexible`
- Cannot use with Checkout (use legacy `trial_end` instead)
- Cannot combine with `trial_end` parameter

See [[#November 2026 trial-offer requirements]] for the November Endive floor and the invited hosted Checkout exception.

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

- [[source-stripe-subscriptions-trial-offers#September 2026 preview Trial Offer archiving and trial-end behavior]] — Dated September preview lifecycle and parser changes, with returned field requirements scoped separately.

### May 2026 preview Trial Offer phase Prices

The May 27, 2026 preview makes a Trial Offer’s `end_behavior.transition.price` expandable on Create and Retrieve. Request `expand[]=end_behavior.transition.price` to read the full [[source-stripe-api-prices-object|Price]] inline, including amount, currency and billing interval. Without expansion, the post-trial transition field continues to return a Price ID string. The during-trial `price` is a separate field.

The Create example submits Price IDs for both fields and requests expansion of the transition field. It shows no response. The example and direct REST upgrade use `Stripe-Version: 2026-05-27.preview`. The release leaves List, Update and absent transition branches unspecified. See [[stripe-subscriptions-trial-offers#Trial Offer Object]] and [[#November 2026 trial-offer requirements|the later integration guide]] for their separately dated scope.

### August 2026 preview Trial Offer deleted Price expansion

In the August 26, 2026 preview, expanding a Trial Offer’s `price` or `end_behavior.transition.price` can return a deleted Price object with `deleted: true` when the referenced Price has been deleted. The REST field types change from Price to deletable Price. Previously, expanding either field with a deleted reference returned an error. Code that reads an expanded field should handle both the full Price and deleted Price variants (changelog raw lines 9–25).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-08-26.preview` (raw line 75). The changelog leaves the prior error code, unexpanded value, deleted object fields beyond `deleted`, and effects on attaching an offer or transitioning a subscription item unspecified. See [[stripe-subscriptions-trial-offers#Trial Offer Object]].

### November 2026 List Trial Offers API

The [2026-11-07 API reference](https://docs.stripe.com/api/product-catalog/trial-offer/list) documents `GET /v1/product_catalog/trial_offers`. Omit `active` to list both active and archived offers. Pass `active=true` for active offers or `active=false` for archived offers. The `prices` filter matches Prices used during the trial period. Use `created` to filter by creation interval (lines 87–102).

`starting_after` and `ending_before` page through the results. `limit` ranges from 1 to 100 and defaults to 10. The `2026-10-28.endive` example asks for three results and shows three non-live active offers with distinct trial and transition Price fields. The reference covers offer listing. See the May guide below for subscription attachment (lines 11–85 and 95–109).

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-list-and-retrieve-api-methods-for-trial-offers-2026-11-07]] — 2026-07-29.preview reference. Dated preview Trial Offer List and Retrieve operations.

### November 2026 Update Trial Offer API

The [2026-11-07 API reference](https://docs.stripe.com/api/product-catalog/trial-offer/update) documents `POST /v1/product_catalog/trial_offers/{id}`. Supply the Trial Offer ID and optionally set `active` to control use for new purchases. Omitted parameters stay unchanged. Success returns the Trial Offer object (lines 5–7 and 42–52).

The `2026-10-28.endive` example requests `active=false` and returns a non-live offer with `active: false`, along with its duration, trial Price, and transition Price. The update reference lists only `active` as an update input and leaves the effect on subscriptions already using the offer unspecified (lines 11–40 and 42–48).

See [[#September 2026 Endive Trial Offers general availability|the September Endive announcement]] for its rule on trials already in progress.

- [[source-stripe-subscriptions-trial-offers#September 2026 Endive Trial Offers general availability]] — 2026-09-30.endive reference. Dated Trial Offers API scope and separate subscription behavior.

- [[source-stripe-subscriptions-trial-offers#September 2026 preview Trial Offer archiving and trial-end behavior]] — 2026-09-30.preview reference. Dated Trial Offer lifecycle and parser migration.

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

## Status During an Item-Level Trial

- Free ($0) → `trialing`
- Paid (>$0) → `active`/`incomplete`/`past_due`

The November implementation guide qualifies the free-trial row as a subscription with only zero-priced Trial Offers. A regular-price item also puts the subscription in the standard payment-state branch. See [[#Trial state, renewal and payment method]].

## Billing Cycle Anchor After Trial

Default: `now` (fresh cycle, no proration). Set `trial_settings.end_behavior.billing_cycle_anchor: 'unchanged'` to prorate instead.

## Cancel at Trial End (Opt-In Pattern)

Set `cancel_at` = trial end timestamp so customers aren't auto-renewed.

## November 2026 trial-offer requirements

The [November 7, 2026 implementation guide](https://docs.stripe.com/billing/subscriptions/trials) requires **`2026-09-30.endive` or later** in the request header for the general Trial Offer integration. It requires flexible billing for new subscriptions and upgrading existing classic subscriptions to flexible. Dashboard and Subscriptions API create/update support item-level offers. Stripe-hosted Checkout with flexible billing is a **private preview for invited accounts**. Other Checkout Sessions integrations, Pricing Tables, Payment Links and Elements with Checkout Sessions are excluded by the guide. Mixing a Trial Offer with legacy `trial_end` is unsupported. The older general preview guidance above applies to the May capture, while the separate November Create endpoint fixture uses `2026-10-28.endive` (November guide raw lines 23–43; see [[#November 2026 Create Trial Offer API]] for the endpoint fixture).

### September 2026 Endive Trial Offers general availability

The September 30, 2026 Endive changelog makes reusable item-level Trial Offers generally available for subscriptions in flexible billing mode. Offers cannot be combined with legacy subscription-level free trials. An offer specifies the recurring trial Price, the number of billing intervals, and the configured post-trial Price. Stripe automatically switches the item at trial end. A subscription can mix trial and regular items. Apply an offer at Subscription Create, add one to an existing item, or replace that item’s offer. Pricing and duration cannot change after creation. Archiving blocks new item use and leaves in-progress trials running. See [[#November 2026 Update Trial Offer API|the separate Update reference]] for the archive input (Endive changelog raw lines 5–27).

If the customer has no payment method at trial end, configure invoice creation, cancellation, or pause. The Subscription billing cycle anchor can reset at offer end. Stripe says it sends `customer.subscription.trial_will_end` before each offer ends and `customer.subscription.updated` when an item’s Price changes at trial end. The changelog gives no lead time, event fixture, delivery guarantee, or default for omitted end behavior. See [[#Trial state, renewal and payment method|the later implementation guide’s state and renewal rules]] (Endive changelog raw lines 23–27).

REST adds the Trial Offer Create, List, Retrieve, and Update operations. The `current_trial` row covers Invoice Create Preview `subscription_details.items[]`, Subscription Create and Update `items[]`, and Subscription Item Create, Update, and object. The table adds `billing_cycle_anchor` under `trial_settings.end_behavior` on Subscription Create, Update, and object, and makes `missing_payment_method` optional on Create and Update under that same branch. Direct REST uses `Stripe-Version: 2026-09-30.endive` for the upgrade. The changelog leaves Checkout, Quote, Subscription Schedules, and timestamp duration unspecified. Those surfaces have separately dated scopes (Endive changelog raw lines 43–60 and 187–196).

### September 2026 preview Trial Offer archiving and trial-end behavior

The September 30, 2026 preview lets you archive a Trial Offer with `active=false` on Create or Update. Archived offers cannot attach to new items. Existing subscriptions continue using the offer until the trial ends. The REST table adds Update and `active` on the object, Create, Update, and List. The internal, customer-hidden `nickname` replaces `name` on Trial Offer Create and the returned object. The returned `end_behavior.transition` can now be absent. Read `end_behavior.type` to determine the trial-end behavior. Compare the separately dated [[#November 2026 Create Trial Offer API|Create]] and [[#November 2026 Update Trial Offer API|Update]] operation references (preview raw lines 9–28 and 40–54).

Free and paid offers support `create_invoice`, `pause`, or `cancel` if the customer lacks a payment method when the offer ends naturally or ends early because the trialing item was changed or removed. The anchor resets by default. Set `billing_cycle_anchor=unchanged` to retain the existing billing date and prorate the post-trial period. See [[#Trial state, renewal and payment method|the November guide’s end-behavior conditions]] for its separate scope (preview raw lines 18 and 30–36).

The REST table marks returned `Subscription.trial_settings.end_behavior.billing_cycle_anchor` and `SubscriptionItem.current_trial` as changing from optional to required. It gives no matching required request input or field nullability rule. Direct REST uses `Stripe-Version: 2026-09-30.preview`. The capture gives no reactivation contract, universal eligibility, or evidence of application to a particular subscription. See the separate [[#September 2026 Endive Trial Offers general availability|stable Endive announcement]] (preview raw lines 40–55 and 161–170).

### Create and attach an offer

A Trial Offer uses two separate recurring Prices, one while an item is in trial and another after transition. A relative duration counts billing intervals. Timestamp durations and Trial Offers on Subscription Schedules are **public preview**. A schedule accepts only a timestamp offer and uses `phases.items.trial_offer` through the API, without Dashboard support. The November guide’s timestamp creation and schedule examples show `2026-03-25.preview` and separate `customer_account` and `customer` branches. This is a specific preview example, apart from the general Endive version floor. To prevent new use of an offer, archive it with `active=false` (raw lines 41–43, 48–61, 63–117 and 241–280).

For a new or existing Subscription, set `items.current_trial.trial_offer` to the Trial Offer ID. For new subscriptions the guide separately illustrates `customer_account` for a configured Account and `customer` for a Customers API record. Add a new trial item, convert a specific item by supplying its ID, or change the item quantity. The guide excludes changing the trial length after creation and scheduling native single-item deletion at trial end. The transition Price must differ from all Prices already on the subscription. At expiration, Stripe removes the offer from the Subscription. The customer portal can view or cancel offers and reactivate subscriptions with them. Its trial-offer route excludes subscription update, pause and resume (raw lines 41–61, 119–239 and 282–290).

### March 2026 preview subscription item trial offers

The March 25, 2026 preview introduces Product Catalog Trial Offers and labels a Create operation. Its Create row points to the object reference, leaving the exact Create URI unverified here. The announcement describes a Price during trial and a Price after trial, with duration by end timestamp or price-interval count. `current_trial` assigns an offer to a Subscription Item and can also specify its end timestamp where applicable. `trial_settings.end_behavior.billing_cycle_anchor` controls whether the Subscription anchor resets at trial end.

| REST addition | Versioned surfaces |
| --- | --- |
| `trial_offer` on schedule-related inputs and results | Invoice Create Preview `schedule_details.phases[].items[]` and `schedule_details.amendments[].item_actions[].add` or `.set`. Subscription Schedule Create, Update, and object `phases[].items[]`, plus Amend `amendments[].item_actions[].add` or `.set`. |
| `trial_offer` on Quote surfaces | Quote Create and Update `lines[].actions[].add_item` or `.set_items[]`, matching QuoteLine `actions[]` branches, and `QuotePreviewSubscriptionSchedule.phases[].items[]`. |
| `current_trial` | Invoice Create Preview `subscription_details.items[]`, Subscription Create and Update `items[]`, and Subscription Item Create, Update, and object. |
| `billing_cycle_anchor` | `trial_settings.end_behavior` on Subscription Create, Update, and object. |

The direct REST upgrade uses `Stripe-Version: 2026-03-25.preview`. The changelog leaves defaults and per-surface duration compatibility unspecified. See [[source-stripe-api-invoices-create-preview#Next invoice or recurring estimate|Invoice Preview]], [[source-stripe-subscriptions-schedules|Subscription Schedules]], and [[stripe-index#Stripe API changelog navigation|API changelog navigation]] for separate routes.

### Trial state, renewal and payment method

A Subscription containing only zero-priced Trial Offers is `trialing`. A Subscription with a regular item or a nonzero Trial Offer can be `active`, `incomplete` or `past_due`. A paid trial requires immediate successful payment to begin. During a trial, the offer item does not contribute to Billing Analytics MRR, while other items continue to contribute. To require opt-in renewal for a paid trial, the guide sets the **entire Subscription’s** `cancel_at` to trial end. A trial-price transition can emit `customer.subscription.updated` (raw lines 48–53 and 292–337 and 373–392).

Adding an offer starts the item’s billing cycle at `trial_start` independently of the existing Subscription anchor. Resetting the Subscription anchor to `now` during the trial aligns the item’s billing periods while leaving trial dates intact and handling adjustments according to `proration_behavior`. At transition, `trial_settings.end_behavior.billing_cycle_anchor=now` is the default and generates a full-period invoice. `unchanged` prorates to the natural anchor (raw lines 394–431).

The default `trial_settings.end_behavior.missing_payment_method=create_invoice` creates an invoice and moves the Subscription to `past_due` if the invoice can’t be paid. `cancel` and `pause` are alternatives. A discounted metered Price is shown with `recurring.usage_type=metered` and an existing Meter. The guide separately excludes metered items **for trials without a payment method**. Prebilling that extends past trial end overrides the missing-method setting, including `pause` and `cancel`. See [[source-stripe-subscriptions-free-trials#No-payment-method end behavior]] for the legacy route and [[source-stripe-subscriptions-prebilling]] for prebilling constraints (raw lines 339–369 and 433–445).

- [[source-stripe-subscriptions-trial-offers#September 2026 Endive Trial Offers general availability]] — 2026-09-30.endive reference. Dated Trial Offers API scope and separate subscription behavior.

- [[source-stripe-subscriptions-trial-offers#September 2026 preview Trial Offer archiving and trial-end behavior]] — 2026-09-30.preview reference. Dated Trial Offer lifecycle and parser migration.

## November 2026 trial-offer comparison

The [November 7, 2026 comparison](https://docs.stripe.com/billing/subscriptions/trials/compare) recommends Trial Offers for new integrations. A Trial Offer sets a free or paid introductory recurring Price per item, can be reused across subscriptions, and allows items to start and end trial independently. When an item’s offer ends, it moves to the configured post-trial Price, even while another item remains in trial. A legacy free trial covers recurring charges for the entire Subscription. One-time fees or add-ons can still be billed at the start (raw lines 7–30).

| Behavior | Trial Offer | Subscription-wide free period |
| --- | --- | --- |
| Billing mode and configuration | Flexible billing. The offer cannot combine with either `trial_end` or `trial_period_days`. | Classic or flexible. Set `trial_period_days` at creation or `trial_end` at creation or update. |
| Length and transition | A relative duration counts trial Price intervals. The offer’s duration is fixed after creation, and an active offer cannot be scheduled to extend or shorten. When the item transitions, the default resets the billing period at trial end; keeping the anchor prorates to it. | The free period can be expressed in days or by end timestamp. Update `trial_end` to end it early or add a new trial after one ends. Billing starts when the free period ends. |
| Subscription status and usage | All items must have zero-amount Trial Offers for `trialing`. A metered offer can bill at an introductory rate. | `trialing` during the free period. Usage recorded then is not billed. |
| Integration scope | General Dashboard and Subscriptions API guidance uses `2026-09-30.endive` or later. Invited Stripe-hosted Checkout with flexible billing is supported in private preview. See [[#November 2026 trial-offer requirements]] (implementation guide raw line 34). Pricing Tables, Payment Links and Elements with Checkout Sessions are excluded. Schedule support is API-only public preview. | Supports the Dashboard, API, named Checkout integrations and both Dashboard and API for adding a free period to a schedule phase. |

The customer portal can show and cancel subscriptions with Trial Offers and reactivate subscriptions **scheduled to cancel**. It cannot update, pause or resume a subscription while a Trial Offer is active. For a legacy trial, the portal can collect a payment method during trial and, if configured, let the customer resume a subscription paused at trial end due to a missing method (raw line 32).

Both can offer a free period without collecting a payment method first. The configured `trial_settings.end_behavior.missing_payment_method` can create an invoice, cancel or pause. For Trial Offers it applies when each item’s offer ends. Both can send `customer.subscription.trial_will_end` and must follow trial and promotion compliance requirements (raw lines 34–40).

For Billing Analytics, a new trial and its conversion count **per item** with a Trial Offer and **per Subscription** with a legacy free period. Revenue from items in either type of trial is excluded from MRR during that trial. This metric rule is distinct from the status of a Subscription with a paid Trial Offer (raw lines 26–28 and 39). See [[stripe-billing-analytics#Trial conversion rate]], [[source-stripe-billing-analytics#Metric definitions]] and [[source-stripe-subscriptions-free-trials#Trial period and first invoice]].

## Related Pages

- [[stripe-subscriptions-trial-offers]] — concept page
- [[stripe-subscriptions]] — subscriptions context

- [[source-stripe-subscriptions-trial-compliance#November 2026 trial compliance guidance]] — Billing subscriptions trials manage trial compliance.

## Raw Sources

- [[raw/stripe-billing-subscriptions-trials-2026-12-29|December 29, 2026 · Configure trial offers on subscriptions]]

- [[raw/stripe-changelog-dahlia-2026-08-26-trial-offers-return-deleted-prices-2026-11-07|August 2026 preview Trial Offer deleted Price expansion]]
- [[raw/stripe-changelog-endive-2026-09-30-trial-offer-ga-2026-11-07|September 30, 2026 Endive Trial Offers general availability changelog]]
- [[raw/stripe-changelog-endive-2026-09-30-trial-offers-archiving-and-trial-end-behavior-settings-2026-11-07|September 30, 2026 preview Trial Offer archiving and trial-end behavior changelog]]
- [[raw/stripe-changelog-dahlia-2026-05-27-trial-offer-prices-expansion-2026-11-07|May 2026 Trial Offer transition Price expansion changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-trial-offers-on-subscription-items-2026-11-07|March 2026 preview subscription item Trial Offers changelog]]
- [[raw/stripe-billing-subscriptions-trials-2026-11-07|November 2026 Trial Offer implementation guide (452 lines)]]
- [[raw/stripe-billing-subscriptions-trials-compare-2026-11-07|November 2026 Trial Offer and free trial comparison (40 lines)]]
- [[raw/stripe-api-product-catalog-trial-offer-list-2026-11-07|November List trial offers API, 2026-11-07]]
- [[raw/stripe-api-product-catalog-trial-offer-update-2026-11-07|November Update a trial offer API, 2026-11-07]]
- [[raw/stripe-api-product-catalog-trial-offer-create-2026-11-07|November 7, 2026 Create a trial offer API reference, 2026-11-07]]
- [[stripe-subscriptions-trial-offers-2026]] — verbatim trial offers guide (505 lines, 1 image)
