---
title: "Stripe Billing Retention Rules"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/retention/rules"
raw_files:
  - "stripe-billing-retention-rules-2026-11-07.md"
tags: [stripe, billing, retention, customer-portal, subscriptions]
---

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

- [[raw/stripe-billing-retention-rules-2026-11-07|Stripe guide captured November 7, 2026]]
