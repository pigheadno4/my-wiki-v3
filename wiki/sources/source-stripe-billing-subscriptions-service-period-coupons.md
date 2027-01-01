---
title: "Stripe — Service Period Coupons"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/service-period-coupons"
raw_files:
  - "stripe-billing-subscriptions-service-period-coupons-2026-12-29.md"
  - "stripe-billing-subscriptions-service-period-coupons-2026-11-07.md"
tags: [stripe, billing, subscriptions, coupons, private-preview]
---

## December 29, 2026 · Service period coupons

Stripe service period coupons discount subscription service that overlaps a configured window regardless of invoice timing or billing cadence. The December 29, 2026 private-preview guide explicitly excludes Checkout Sessions.

- Request private-preview access. The guide also excludes metered prices with `max` or `last` aggregation or tiers, draft invoices and script coupons (lines 9–35).
- Set `duration=service_period` and configure the interval and iterations. `percent_off` applies to overlapping service. Each `amount_off` iteration has its own allowance, which Stripe does not prorate by eligible days. Credit prorations restore consumed allowance to the same iteration (lines 43–45, 50–78).
- On subscription updates, `current_period_start` creates prorations without discounting previously consumed service. `now` starts eligibility immediately and `current_period_end` defers it until renewal. Later subscription anchor changes leave the coupon anchor unchanged. Separate service periods can produce more invoice lines (lines 34–35, 84–109).

The November 7, 2026 limitations list did not mention Checkout Sessions (lines 25–34). The December 29, 2026 guide explicitly excludes them (lines 25–35). This newly documented restriction rules out Checkout Sessions for this coupon type. The wording changes for `current_period_start` and the custom anchor preserve the earlier guidance (November 7, lines 89 and 108, December 29, lines 90 and 109).

Evidence — [[raw/stripe-billing-subscriptions-service-period-coupons-2026-12-29|Service period coupons, December 29]] · Before you begin, lines 25–35, especially line 29. Apply a service period coupon, lines 80–117.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Discount by service dates

The November 7, 2026 [[stripe|Stripe]] guide marks service period coupons as **private preview**. They discount the portion of a subscription line item whose service dates overlap a coupon iteration. The overlap calculation follows service dates even when invoice timing or billing cadence differs (raw lines 7–11 and 36–47).

## Schedule and calculation

Create with `duration=service_period`. Set `service_period.interval`, `interval_count` and finite or indefinite `iterations`. The example specifies three two-month iterations for a 20 USD amount-off allowance each time, for a maximum 60 USD over six months (raw lines 49–65).

- **Percent-off** applies to the overlapping service portion. In the guide’s example, two months of a USD 240 annual line are worth USD 40, and a 50% coupon discounts USD 20.
- **Amount-off** grants a separate upper allowance per iteration. The allowance itself is not prorated by eligible service days. Eligible charges, including debit prorations, use remaining allowance. Credit prorations restore previously consumed allowance to the same iteration (raw lines 40–44 and 67–77).

## Attach a discount, choose a start, and align iterations

Applying the coupon creates a `Discount` with its own schedule. Set `discounts[].settings.start_date` on the illustrated update. The choices below describe the Subscription Item service period (raw lines 79–101).

| `start_date` | Documented effect |
| --- | --- |
| `current_period_start` | Aligns eligibility to the current service period start and creates prorations. Service consumed before the update is still undiscounted. |
| `now` | Starts on the update date and creates prorations for eligible service on or after that date. |
| `current_period_end` | Creates the Discount now but leaves the current period undiscounted. The guide calculates the amount at renewal. |

If a line spans the discount start, Stripe creates prorations for eligible overlap. Use `proration_behavior` to keep adjustments pending or invoice them immediately, such as with the guide’s `always_invoice` example. The same capture describes the conventional discount-only update as taking effect at a future billing event. Retain that rule within the classic coupon scope (raw lines 40–47 and 83–101).

The default on direct attachment uses the Subscription service cycle anchor, which can shorten the first iteration. A custom calendar anchor can retain a full first iteration when it aligns with the start. The guide links to preview API references including `2025-11-17.preview`. Its request examples omit a Stripe API-version header, leaving the required version for a particular account unspecified (raw lines 83–116).

## Limitations

The capture excludes metered Prices with `max` or `last` aggregation and metered Prices with tiers. It does not extend that second exclusion to other pricing models. Adding these coupons to draft invoices and creating them as script coupons are unsupported. Later Subscription service cycle anchor changes leave the coupon anchor as set. Separate service periods can produce more invoice line items because Stripe does not aggregate their lines. The registration form requests access and offers no evidence of eligibility or a live invoice outcome (raw lines 9–34).

## Related Pages

- [[stripe-subscriptions-coupons#Stackable Discounts]] — conventional discount rules and the dated exception.
- [[source-stripe-subscriptions-coupons#Customer portal and stacking]] — standard discount-only updates.
- [[source-stripe-subscriptions-prorations]] — subscription proration behavior.
- [[source-stripe-billing-subscriptions-script-coupons]] — separately scoped coupon scripts.

## Raw Sources

- [[raw/stripe-billing-subscriptions-service-period-coupons-2026-12-29|December 29, 2026 · Service period coupons]]

- [[raw/stripe-billing-subscriptions-service-period-coupons-2026-11-07|Stripe guide captured November 7, 2026]]
