---
title: "Stripe: Set Up Thresholds"
type: source
date_ingested: 2026-05-05
date_updated: 2026-12-02
original_format: webpage
raw_files:
  - "stripe-changelog-basil-2025-07-30-billing-thresholds-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-reintroduce-billing-thresholds-2026-11-07.md"
  - "stripe-usage-based-billing-thresholds-setup-2025.md"
tags: [stripe, billing, usage-based, thresholds, invoicing, tiered-pricing]
---

## Summary

Implementation guide for billing thresholds: monetary (subscription-level) and usage (item-level) thresholds, billing cycle anchor reset, how tiers behave across threshold invoices, and the negative line item edge case with volume tiers.

## Key Details

**Monetary threshold** — set on a subscription:
- `billing_thresholds[amount_gte]=10000` (smallest currency unit; min 50 units)
- `billing_thresholds[reset_billing_cycle_anchor]=false|true`
- Configurable via Dashboard or API

**Usage threshold** — set on a subscription item:
- `billing_thresholds[usage_gte]=2000`
- **API only** — Dashboard not supported

**Billing cycle anchor behavior**: by default unchanged at threshold (subscription resets at natural period end). Set `reset_billing_cycle_anchor=true` to reset the cycle when the threshold is reached.

**Tiers across threshold invoices**: tiers are maintained across threshold invoices — they only reset at end of billing period. To reset tiers at threshold, must set `reset_billing_cycle_anchor=true`.

**Volume tiers + thresholds = negative line items**: volume tiers reprice *all* usage when a tier boundary is crossed. If a threshold invoice was already issued at the higher tier rate, the next invoice may include a negative "amount previously billed" line item to correct for the lower rate. Excess credit goes to customer balance for future invoices.

**Threshold invoices don't include grace period usage** — only usage accrued up to the invoice creation moment.

- [[source-stripe-billing-subscriptions-usage-based-legacy]] — Separate legacy Usage Records and threshold billing scope.

### May 2025 Basil billing thresholds restoration

The May 28, 2025 changelog says `billing_thresholds` is no longer deprecated after the March 31 Basil legacy usage-based billing change. Its Impact prose says threshold use is available again “as of version `2025-03-31.basil`.” The REST rows and direct upgrade header specify `2025-05-28.basil`. These are the two documented version scopes. `aggregate_usage`, legacy Usage Records endpoints, and legacy usage-based prices remain unavailable on newer API endpoints. See the [[source-stripe-billing-subscriptions-usage-based-legacy|legacy Usage Records guide]] for the separate older integration. (May raw lines 7–21 and 65–74.)

The May REST row adds `billing_thresholds` to the following paths and resources (line 21).

- The Subscription object and [[source-stripe-api-subscription-items-object|SubscriptionItem object]], Subscription Create and Update and their `items[]`, and rows labeled Subscription Item Create and Update. The latter two REST links point to the parent Subscription Create or Update `items` anchors. The Ruby binding row links to separate Subscription Item Create and Update URLs, while the PHP row lists only the Subscription and Subscription Item objects (raw lines 27 and 39). The SDK links provide navigation. The May changelog leaves standalone REST request behavior unresolved.
- Invoice Create Preview under `schedule_details.phases[]`, `schedule_details.phases[].items[]`, and `subscription_details.items[]`.
- Quote Preview Subscription Schedule under `default_settings`, `phases[]`, and `phases[].items[]`.
- Subscription Schedule Create and Update and the Subscription Schedule object under `default_settings`, `phases[]`, and `phases[].items[]`. See [[source-stripe-subscriptions-schedules#Phase attribute inheritance and tax|Subscription Schedule inheritance]] for separate schedule behavior.

- [[source-stripe-billing-subscriptions-usage-based-legacy#March 2025 Basil legacy usage billing retirement]] — Separate March Basil REST removals, legacy Price restrictions and pinned pre-Basil RawRequest route.

- [[source-stripe-subscriptions-billing-mode#June 2025 Basil flexible billing launch and migration]] — The June flexible subscription launch separately lists a billing-threshold incompatibility for its Create and Update route.

### July 2025 Basil flexible-billing thresholds

The July 30, 2025 Basil changelog makes usage-based billing thresholds compatible with flexible billing mode. It says flexible Subscription Create and Update no longer return HTTP 400 for this incompatibility. The direct REST upgrade header is `Stripe-Version: 2025-07-30.basil`. The note gives no threshold request example or invoice result. It leaves other validation and API surfaces outside this change. (Changelog raw lines 7–24.)

See the [[source-stripe-subscriptions-billing-mode#June 2025 Basil flexible billing launch and migration|June flexible billing launch]] for the earlier release conditions and the [[source-stripe-api-changelog#Named release families and preview companions|Stripe changelog]] for version navigation.

## Raw Sources

- [[raw/stripe-changelog-basil-2025-07-30-billing-thresholds-2026-11-07|July 30, 2025 Basil flexible-billing thresholds changelog]]
- [[raw/stripe-changelog-basil-2025-05-28-reintroduce-billing-thresholds-2026-11-07|May 28, 2025 Basil billing thresholds restoration changelog]]
- [[stripe-usage-based-billing-thresholds-setup-2025]] — verbatim webpage content (112 lines); fixed 4× `_italic_` → `*italic*`
