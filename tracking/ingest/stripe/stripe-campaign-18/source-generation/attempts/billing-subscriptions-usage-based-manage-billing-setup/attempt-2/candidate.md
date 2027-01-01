---
title: "Stripe: Manage Your Usage-Based Billing Setup"
type: source
date_ingested: 2026-05-05
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-billing-subscriptions-usage-based-manage-billing-setup-2026-11-07.md"
  - "stripe-usage-based-billing-manage-setup-2025.md"
tags: [stripe, billing, usage-based, subscriptions, pricing, cancellation]
---

## Summary

Covers post-setup management tasks for UBB: transform_quantity for package pricing, mid-cycle price updates (flexible vs classic behavior), backdated subscriptions, and cancellation.

## Key Details

**Transform quantity** — divide reported usage before pricing:

```js
transform_quantity: { divide_by: 60, round: 'up' }
```

Not compatible with tiered pricing.

**Mid-cycle price updates:**

The table below includes the May guide’s at-swap line-item wording. See [[#November 2026 manage billing setup]] for November’s separately documented invoice timing.

| Mode | Behavior on price change |
| --- | --- |
| `billing_mode=flexible` | Creates invoice item for prior metered usage immediately. `proration_behavior='none'` skips billing the removed price. |
| `billing_mode=classic` | Only usage after the update is billed at new price. Pre-update usage is lost unless you re-report it or reset `billing_cycle_anchor=now`. |

Classic exception: threshold invoices issued at old price are still charged; they don't offset end-of-period usage at the new price.

Adding a new subscription item mid-period (classic): only usage from the add date is captured.

**Backdated subscriptions** — record usage before subscription exists, then create subscription with `backdate_start_date` (Unix timestamp):
- Flexible: backdated usage appears on first invoice
- Classic: backdated usage appears on next cycle invoice

**Cancellation**:
- No proration supported with UBB
- Canceled subscriptions can't be reactivated — create a new subscription
- `cancel_at_period_end=true` can be reversed by setting it to `false` before period end
- Final invoice on cancellation includes all metered usage from last billing period

## November 2026 manage billing setup

The [November 7, 2026 guide](https://docs.stripe.com/billing/subscriptions/usage-based/manage-billing-setup) covers transforming usage, swapping metered Prices, backdating and ending usage-based subscriptions. The existing [May 5 capture](https://docs.stripe.com/billing/subscriptions/usage-based/manage-billing) is a distinct URL; both capture paths are retained. Divide reported usage by the package size and round up or down before pricing. The transform is incompatible with tiered pricing. The guide's hourly rental example divides minutes by 60 and rounds up (November raw lines 5–40; May raw lines 1–14).

### Mid-cycle metered Price swaps

For flexible billing the November guide rates pre-swap usage at the old Price and post-swap usage at the new Price. The pre-swap charge follows `proration_behavior` (November raw lines 42–57).

| Behavior | Pre-swap usage |
| --- | --- |
| `none` | Creates no line item and skips the pre-swap charge. |
| `create_prorations` | Places the pre-swap line item on the next or period-end invoice. |
| `always_invoice` | Generates the line item and issues an invoice immediately at the swap. |

The May example above places creation of the Item at swap time in its flexible example. The November comparison specifies line-item inclusion and invoice issuance by setting. It leaves the internal line-item creation time open where it describes placement only. The descriptions do not establish a change in runtime behavior (May raw lines 53–61; November raw lines 46–57).

In classic billing, future invoices only include post-swap reported usage at the new Price. An old-price threshold invoice already generated before the swap remains chargeable and does not offset usage on the period-end invoice at the new Price. A new Meter Price item added mid-cycle includes usage from its addition onward. The classic guide routes preserving prior usage through re-reporting the aggregate at the new Price or resetting `billing_cycle_anchor=now` to close the current period and bill usage reported so far at the old Price. Its delete example concerns omission of the deleted item’s usage from the invoice, leaving general data retention unspecified (November raw lines 59–89).

### Backdating and cancellation

Record usage for the Customer before creating a Subscription with `backdate_start_date` earlier than the first report. The flexible path includes the backdated usage on the first invoice, while classic includes it on the next cycling invoice (November raw lines 91–105).

Shortening the service period bills usage accrued in the shortened period. The cancellation section says usage-based billing does not support proration. That statement is scoped separately from the mid-cycle `proration_behavior` handling of accrued usage above. Completed cancellation requires a new Subscription on the existing Customer to sell again. Before a scheduled period-end cancellation takes effect, clear `cancel_at_period_end` to keep the Subscription. If it ends as scheduled, the period-end final invoice includes the last period’s metered usage. See [[source-stripe-subscriptions-cancel#Cancellation paths]] (November raw lines 107–117).

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-manage-billing-setup-2026-11-07|November 2026 Manage usage-based billing setup guide (117 lines)]]
- [[stripe-usage-based-billing-manage-setup-2025]] — verbatim webpage content (138 lines)
