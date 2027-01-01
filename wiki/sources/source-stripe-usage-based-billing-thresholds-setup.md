---
title: "Stripe: Set Up Thresholds"
type: source
date_ingested: 2026-05-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/thresholds"
raw_files:
  - "stripe-billing-subscriptions-usage-based-thresholds-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-thresholds-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-billing-thresholds-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-reintroduce-billing-thresholds-2026-11-07.md"
  - "stripe-usage-based-billing-thresholds-setup-2025.md"
tags: [stripe, billing, usage-based, thresholds, invoicing, tiered-pricing]
---

## December 29, 2026 · Set up thresholds

Stripe excludes a meter event reported after threshold invoice creation from that invoice and every later invoice if its timestamp falls within the interval already covered. The finalization grace period gives no extra reporting time, even when the billing cycle anchor stays unchanged.

- Set a subscription’s monetary threshold through the Dashboard or API using `billing_thresholds[amount_gte]`. Use a positive integer of at least 50 in the smallest currency unit and a multiple of the product’s unit cost. A threshold below the unit cost results in an invoice for every unit.
- Set a subscription item’s `billing_thresholds[usage_gte]` through the API. Stripe advises exceeding one unit to avoid frequent invoices. The Dashboard does not support this setting.
- By default, the billing cycle anchor stays unchanged and tiers carry across threshold invoices until the period ends. Set `billing_thresholds[reset_billing_cycle_anchor]=true` to reset the cycle and tiers at the threshold.
- If a lower volume rate reprices all usage after a threshold invoice, a later invoice can include a negative line for the amount previously billed. Stripe credits any remaining overpayment to the customer’s balance at period end for future invoices.

November 7, 2026, line 17 excluded grace-period usage from the threshold invoice and described the cutoff at creation. December 29, 2026, lines 17–19 retain that cutoff and explicitly exclude a late meter event timestamped within the covered interval from every later invoice too, even with an unchanged anchor. The guide now resolves whether that usage carries forward. It does not establish when Stripe began applying this rule. The subscription item ID placeholder changed spelling in the API example, with the same endpoint and `usage_gte` value (November lines 39–41, December lines 41–43).

Evidence — [[raw/stripe-billing-subscriptions-usage-based-thresholds-2026-12-29|Set up thresholds, December 29]] · December 29, 2026, Create billing thresholds, lines 13–19. Monetary and usage settings appear at lines 21–44, anchor and tier resets at lines 46–71, and volume pricing adjustments at lines 73–114.

Related — [[stripe]] · [[stripe-usage-based-billing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-subscriptions-usage-based-thresholds-2026-12-29|December 29, 2026 · Set up thresholds]]

- [[raw/stripe-billing-subscriptions-usage-based-thresholds-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-changelog-basil-2025-07-30-billing-thresholds-2026-11-07|July 30, 2025 Basil flexible-billing thresholds changelog]]
- [[raw/stripe-changelog-basil-2025-05-28-reintroduce-billing-thresholds-2026-11-07|May 28, 2025 Basil billing thresholds restoration changelog]]
- [[stripe-usage-based-billing-thresholds-setup-2025]] — verbatim webpage content (112 lines); fixed 4× `_italic_` → `*italic*`
