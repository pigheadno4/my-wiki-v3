---
title: "Stripe Trial Offers"
type: concept
category: technology
tags: [stripe, subscriptions, trial-offers, flexible-billing, preview, discounted-trial]
---

## Overview

In the May 2026 preview guide, a Trial Offer attaches a discounted or free introductory price to a subscription item for a limited time. The underlying Product and Price stay in place. The guide excludes combining Trial Offers with `trial_end` and directs Checkout integrations to use legacy free trials with `trial_end` (raw lines 33–41).

The May 2026 guide describes the Trial Offers public preview with `2026-03-25.preview` and flexible billing for subscription use. The [[source-stripe-subscriptions-trial-offers#November 2026 Create Trial Offer API|November Create API example]] uses `2026-10-28.endive` for offer creation. The example leaves general availability and subscription attachment requirements unspecified.

The [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer requirements|November Trial Offer guide]] requires `2026-09-30.endive` or later and flexible billing for general subscription integration, with separate recurring Trial and transition Prices. Invited flexible-billing Stripe-hosted Checkout is private preview. The schedule API is a separate timestamp-only public preview shown on `2026-03-25.preview`. Preserve the May prerequisites and the distinct November Create fixture as dated evidence.

- [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer comparison]] — Billing subscriptions trials compare.

- [[source-stripe-subscriptions-trial-compliance#November 2026 trial compliance guidance]] — Billing subscriptions trials manage trial compliance.

## 4 Use Cases

| Use case | Description |
| --- | --- |
| **Discounted trial** | Reduced introductory price (e.g., $1 for first week) |
| **Free trial** | $0 price on subscription item |
| **Upgrade trial** | Trial at basic rate to access premium features; auto-converts at end |
| **Item-level trial** | Trial for one line item; other items billed at regular price |

## Trial Offer Object

```js
stripe.productCatalog.trialOffers.create({
  price: priceId,
  duration: { type: 'relative', relative: { iterations: 1 } },
  // OR: { type: 'timestamp' }  ← required for subscription schedules
  end_behavior: { transition: { price: regularPriceId } }
})
```

- [[source-stripe-subscriptions-trial-offers#May 2026 preview Trial Offer phase Prices|May 2026 preview Trial Offer phase Prices]] — The May 2026 preview documents Create and Retrieve expansion of the post-trial Price and the unexpanded ID response.

- [[source-stripe-subscriptions-trial-offers#August 2026 preview Trial Offer deleted Price expansion]] — 2026-08-26.preview reference. Dated deleted Price readback when expanding Trial Offer phases.

## Attach via `items[].current_trial.trial_offer`

```js
items: [{ current_trial: { trial_offer: 'to_xxx' }, quantity: 1 }]
```

## Status During an Item-Level Trial

- A Subscription containing only zero-priced Trial Offers is `trialing`.
- A Subscription with a regular item or a nonzero Trial Offer can be `active`, `incomplete` or `past_due`.

## Billing Cycle Anchor Post-Trial

Default: `now` (new cycle, no proration). Set `trial_settings.end_behavior.billing_cycle_anchor: 'unchanged'` for prorated continuation.

## Opt-In Renewal

To cancel the entire subscription at the end of a paid trial, set `cancel_at` to the trial end timestamp. If the offer simply expires, the item stays on the subscription at its post-trial price. To remove only that item, start a schedule phase that omits it and retains the others. Trial offers with schedules require timestamp offers and are in API-only public preview. See [[source-stripe-subscriptions-trial-offers#December 29, 2026 · Configure trial offers on subscriptions|December 29 trial offers]].

## Limitations

- Recurring items only (no non-recurring)
- Cannot modify trial length after creation
The [[source-stripe-subscriptions-trial-offers#November 2026 trial-offer comparison|November comparison]] excludes combining an item-level Trial Offer with either `trial_end` or `trial_period_days`. It excludes revenue from trial items from MRR during either type of trial. A paid Trial Offer can affect Subscription status independently of the MRR rule.
- Only `timestamp` duration works with subscription schedules

## Sources

- [[source-stripe-payments-checkout-trial-offers]] — November 2026 private preview guide for paid item-level Trial Offers in Stripe-hosted Checkout with flexible billing.

> [!warning] Contradiction
> The Checkout private preview guide specifies both `subscription_write` and `trial_offer_write` for offer creation without resolving which permission is required. See [[source-stripe-payments-checkout-trial-offers]].

- [[source-stripe-subscriptions-trial-offers]] — full API guide, 4 use cases, status behavior, billing anchor, opt-in pattern
- [[source-stripe-subscriptions-trial-compliance]] — Visa compliance: 7-day reminder emails, statement descriptor 22-char limit + `* TRIAL OVER`, manual path
- [[source-stripe-subscriptions-trial-compliance#November 2026 trial compliance guidance]] — November Stripe guidance for card-network documentation, trial reminder and cancellation routes, and descriptor text. The Visa-linked wording belongs to the May capture.

- [[raw/stripe-api-product-catalog-trial-offer-2026-11-07]] — November Trial Offers endpoint map and subscription attachment overview.

- [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] — `2026-09-30.endive` lists Trial Offer general availability as a non-breaking Billing API entry. Use the dated November integration guide above for hosted Checkout and schedule preview eligibility.

## December 2026 documentation

- [[source-stripe-subscriptions-trial-offers#December 29, 2026 · Configure trial offers on subscriptions|Configure trial offers on subscriptions]] — December 29, 2026 guide to item-level Trial Offers in the Dashboard and Subscriptions API with flexible billing on `2026-09-30.endive` or later, including separate public preview schedule guidance.

- [[source-stripe-payments-checkout-trial-offers#December 29, 2026 · Use Trial Offers with Checkout|Use Trial Offers with Checkout]] — December 2026 private preview guide for free or paid item-level Trial Offers in Stripe-hosted Checkout with flexible billing on `2026-09-30.preview`.
