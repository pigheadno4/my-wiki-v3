---
title: "Stripe Customer Portal Overview"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/customer-management"
raw_files:
  - "stripe-customer-management-2026-12-29.md"
  - "stripe-customer-management-2026-11-07.md"
tags: [stripe, customer-portal, subscriptions, connect, billing]
---

## December 29, 2026 · Provide a customer portal to your customers

Set up Stripe’s customer portal in the Dashboard or through the API so customers can manage billing details, payment methods, invoices and eligible subscriptions. For Connect, configure the customer portal for the platform account.

- Customers can cancel but cannot update subscriptions with multiple products, usage-based billing, Trial Offers API offers, invoices sent for collection or unsupported payment methods. Legacy free trials permit updates. When customers modify a `trialing` subscription in the portal, the trial ends and an invoice is created for immediate payment by default. Set `features.subscription_update.trial_update_behavior` to `continue_trial` to preserve the trial.
- A scheduled update blocks subscription updates while in place. If it disables cancellation, customers must remove it first. They can remove it in the portal if the configuration allows end-of-period updates. In the redesigned portal, customers who can pay an outstanding invoice in the portal cannot cancel, update or reactivate a `past_due` or `unpaid` subscription from its details page. They can still cancel if the portal cannot offer a payment method or through a `subscription_cancel` deep link without paying. This behavior is fixed. You can cancel on their behalf through the Dashboard or API.

On 2026-11-07, the guide grouped trial offers together, barred both updates and cancellation with a scheduled update and broadly prohibited defining Prices with matching products and intervals (lines 72–86). On 2026-12-29, it distinguishes legacy trials from Trial Offers API offers, qualifies scheduled cancellation restrictions, adds the redesigned portal’s outstanding-invoice rule and scopes the 10-product limit and restriction on offering matching Prices together to one configuration (lines 57–71). The November payment-method section visibility statement is absent in December (November line 85, December lines 69–72). December explicitly requires WeChat Pay recurring payments private preview access where November only marked a private preview (November lines 149–152, December lines 76 and 116).

Evidence — [[raw/stripe-customer-management-2026-12-29|Provide a customer portal to your customers, December 29]] · Lines 9–21, 41–49, 55–72, 74–80 and 104–116

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Customer Portal overview

The November 7 [[stripe|Stripe]] Customer Portal guide describes Dashboard and API setup. Configuration can let customers update billing details and tax IDs, change payment methods, manage subscriptions, and pay, view or download invoices. The guide also describes standalone invoice support and cancellation deflection with a coupon and optional cancellation feedback. On Connect, configure the portal on the platform account. An unused new session expires after five minutes. If the customer uses it within that period, the session expires within one hour of their most recent activity. [Setup and supported actions](../../raw/stripe-customer-management-2026-11-07.md#L9-L64)

### Subscription changes and presentation

- The guide lists multiple products, usage-based billing, trial offers, invoices sent for collection and unsupported payment methods as cancel-only. A subscription with an update already scheduled cannot be updated or canceled in the portal.
- Immediate changes use the Subscriptions API. End-of-period changes use Subscription Schedules. The tax behavior requirements depend on when the change takes effect.
- A separate bullet says modifying a `trialing` subscription ends the trial and creates an invoice for immediate payment by default. Where a modification is supported, `features.subscription_update.trial_update_behavior=continue_trial` keeps the trial active. The capture does not reconcile that statement with the trial-offer restriction.
- Plan switching supports up to ten products. The portal guide disallows multiple Prices for the same `product` and `recurring.interval` in this context, and disallows iframe display. A session configured for payment-method management can display its section even when the customer's default method is unsupported.

[Subscription and technical limits](../../raw/stripe-customer-management-2026-11-07.md#L66-L87)

### Payment methods and localization

The dated payment method table lists presentment currencies, business locations and restrictions. ACH customers cannot manually enter a new bank account in the portal. PayPal requires approval, and customers cannot add new PayTo or Vipps methods. Vipps, GoPay, the listed Nigeria methods, TrueMoney and WeChat Pay carry private-preview labels. Consult the date-scoped table for the particular method and location. The portal can localize to the customer's preferred language, and the guide lists supported locale variants, including US and UK English and distinct French, Portuguese, Spanish and Traditional Chinese variants. [Payment method table](../../raw/stripe-customer-management-2026-11-07.md#L89-L152) · [Localization](../../raw/stripe-customer-management-2026-11-07.md#L59-L61) · [Language list](../../raw/stripe-customer-management-2026-11-07.md#L154-L197)

## Related Pages

- [[stripe-subscriptions#Customer Portal]]
- [[source-stripe-api-customer-portal-sessions#Session lifecycle and event]]
- [[source-stripe-api-customer-portal-sessions-create#Session visibility and branding]]

## Raw Sources

- [[raw/stripe-customer-management-2026-12-29|December 29, 2026 · Provide a customer portal to your customers]]

- [[raw/stripe-customer-management-2026-11-07|Customer Portal product overview]]
