---
title: "Stripe Billing Retention"
type: concept
category: technology
tags: [stripe, billing, retention]
---

## Retention rules

- [[source-stripe-api-customer-portal-configurations-object#December 29, 2026 · Add a cancellation page to the customer portal|Add a cancellation page to the customer portal]] — December 29, 2026 Stripe customer portal guide to cancellation surveys, lost-benefit messages, retention rules and existing coupons.

Retention rules present targeted offers in the Customer Portal cancellation flow. Enabling them disables the legacy retention coupon setting. A specific-price rule takes priority over the all-prices default. Within a rule, the first branch whose conditions all match determines the offer. See [[source-stripe-billing-retention-rules]].

- [[source-stripe-billing-retention-migrate-from-managed-operations]] — Billing retention migrate from managed operations.

- [[source-stripe-billing-retention-performance]] — Billing retention performance.

- [[source-stripe-api-customer-portal-configurations-object#November 2026 Customer Portal cancellation and retention settings]] — Portal cancellation feedback, coupon configuration and the separate Retention Rules option.

## Migration and performance

Stripe’s November 2026 guide schedules deprecation of Managed Operations retention settings for January 1, 2027 and directs users to migrate messages, surveys and discount offers beforehand. See [[source-stripe-billing-retention-migrate-from-managed-operations]] for the destination of each setting.

Retention performance limits voluntary churn to Customer Portal cancellations. Product or price filters change the churn-rate unit to subscription items. The save rate counts one decision per subscription with a provisional seven-day window, while the retention funnel counts visits. See [[source-stripe-billing-retention-performance]].

## Sources

- [[source-stripe-billing-retention-rules]] — November 2026 Dashboard guide to rule precedence, targeting and offers.

## December 2026 documentation

- [[source-stripe-billing-retention#December 29, 2026 · Retention|Retention]] — December 2026 Stripe Billing overview of customer portal retention offers targeted by standard or custom cancellation reasons, performance analytics and the Managed Operations migration private preview.

- [[source-stripe-billing-retention-rules#December 29, 2026 · Configure retention rules|Configure retention rules]] — December 2026 Stripe Billing Dashboard guide to customer portal cancellation rules, pause offers and per-subscription discount limits.
