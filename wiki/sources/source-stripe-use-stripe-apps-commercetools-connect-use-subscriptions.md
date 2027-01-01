---
title: "Stripe — Using Stripe Billing for Commercetools subscriptions"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/commercetools-connect/use-subscriptions"
raw_files:
  - "stripe-use-stripe-apps-commercetools-connect-use-subscriptions-2026-11-07.md"
tags: [stripe, app-integrations]
---

## Overview

The November 7, 2026 guide described how merchants could configure recurring product variants and manage subscriptions through Stripe Billing using the Stripe app for Composable Commerce. It excluded the Checkout App integration (L5–L11).

## Key takeaways and detail locators

- Merchants needed the Stripe Payment app for Composable Commerce installed, Stripe Billing enabled in their Stripe account, and products and variants created with the app-generated `payment-app-subscription-information` type. Their webhook endpoint had to handle `invoice.paid` and `invoice.payment_failed` (L13–L20).
- Merchants configured one-time and recurring products in the Commercetools merchant center. Applying the custom type to a subscription variant let them define its description, billing interval and count, off-session use and collection method. Publishing recurring products on the storefront automatically enabled subscriptions (L27–L35).
- Collection could use `charge_automatically` or `send_invoice`. The optional `days_until_due` applied only to `send_invoice`. Other optional settings covered cancellation, billing anchors, trials, what to do if a payment method was missing at trial end, and proration (L35–L45).
- When a customer bought a subscription product, the integration registered a recurring payment against the order. Stripe managed the subscription and attempted collection according to the Commercetools settings. Merchants could configure Stripe to notify customers of failed payments and request updated billing details. Successful payments triggered a webhook to the merchant’s website (L11).
- The app recalculated shipping and tax for each recurring product before each cycle and automatically created a new Commercetools order for each renewal (L11).
- With proration enabled on the variant, a downgrade automatically generated a refund recorded against the original order. An upgrade requiring additional payment triggered a new order for the prorated amount remaining in the billing period (L61–L64).
- The app supported mixed carts. Its service table listed `POST /setupIntent` for optional payment method capture during a trial, `POST /subscription/withSetupIntent` for creation with a trial, `POST /subscription` for creation without a trial, and `POST /subscription/confirm` for payment confirmation and finalization (L68–L75).
- The table listed `GET /subscription-api/:customerId` to retrieve a customer’s subscriptions and `POST` on the same path to upgrade or downgrade using another Commercetools product. It listed `DELETE /subscription-api/:customerId/:subscriptionId` to cancel a specific subscription. The table described service purposes without specifying request bodies or establishing successful execution (L70–L78).

## Related

- [[stripe]]
- [[stripe-app-integrations]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-commercetools-connect-use-subscriptions-2026-11-07|use-stripe-apps/commercetools-connect/use-subscriptions · 2026-11-07]]
