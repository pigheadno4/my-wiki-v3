---
title: "Stripe Billing Retention Rules"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/retention/rules"
raw_files:
  - "stripe-billing-retention-rules-2026-12-29.md"
  - "stripe-billing-retention-rules-2026-11-07.md"
tags: [stripe, billing, retention, customer-portal, subscriptions]
---

## December 29, 2026 · Configure retention rules

Stripe Billing retention rules let you offer a discount, downgrade or pause when a customer attempts to cancel through the customer portal. Enabling rules in the Dashboard Rules tab automatically disables existing retention coupons for cancellation flows. Disable rules there to use retention coupons again.

- A price can belong to only one active specific-price rule. Stripe checks that rule before the all-prices default and offers the first branch whose conditions all match. If neither rule applies or no branch matches, cancellation proceeds without an offer.
- Each subscription can redeem one retention discount. Further discount offers stop for that subscription, while other subscriptions can still receive offers. A branch cannot combine a discount and a downgrade. Add product marketing features before offering a downgrade. Acceptance schedules the switch for the end of the current billing period.

November 7, 2026 restricted discount coupons redeemed through retention offers to a single use per customer and said the same offer would not reappear on the subscription where the customer redeemed it (lines 56–60). December 29, 2026 specifies one retention discount per subscription, suppresses all further discount offers on that subscription and allows offers on others (lines 54–58). November described discount and downgrade only (lines 52–70). December also lists pause, with up to three months as an example (lines 49–52).

Evidence — [[raw/stripe-billing-retention-rules-2026-12-29|Configure retention rules, December 29]] · December 29, 2026 lines 11–24, 28–43 and 45–68 cover enablement, rule selection, branch evaluation and offer limits.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes [[stripe-billing-retention|Billing Retention rules]] for targeted offers during subscription cancellation in Customer Portal. Enabling rules automatically disables the legacy retention coupon configuration and stops previously configured retention coupons from applying to cancellation flows. To revert to legacy coupons, disable rules in the Dashboard Rules tab (raw lines 5–17).

- [[source-stripe-api-customer-portal-configurations-object#November 2026 Customer Portal cancellation and retention settings]] — Portal cancellation feedback, coupon configuration and the separate Retention Rules option.

## Rule and branch selection

A price can have one active rule. Select the specific-price rule when one applies to the price. Use the all-prices default for a price without its own applicable rule. Within the selected rule, evaluate branches in order and show the first offer whose conditions all match. If no branch matches, continue the standard cancellation flow without an offer. The same standard flow applies when neither rule type applies. Conditions include reason, tenure, billing spend, status, and Subscription or Customer metadata (raw lines 19–50).

## Offer behavior

Each branch can offer one discount or one downgrade. Discounts are percentage or fixed-amount coupons for future billing cycles. The guide restricts coupons redeemed through retention offers to one use per customer and says a customer who has redeemed the discount on a given subscription will not see the same offer again. An accepted downgrade schedules a move to the lower-priced plan at the current period end in place of cancellation. The guide instructs merchants to add product marketing features before using downgrade offers. It separately says a customer does not see a feature list if the product has none (raw lines 52–70).

## Related Pages

- [[stripe-billing-retention]] — Retention rule selection and migration.
- [[stripe-subscriptions#Customer Portal]] — Customer Portal subscription management.
- [[source-stripe-billing-retention-performance]] — Separate rule performance and voluntary churn metrics.
- [[source-stripe-billing-retention-migrate-from-managed-operations]] — Managed Operations retention-settings migration.

## Raw Sources

- [[raw/stripe-billing-retention-rules-2026-12-29|December 29, 2026 · Configure retention rules]]

- [[raw/stripe-billing-retention-rules-2026-11-07|Stripe guide captured November 7, 2026]]
