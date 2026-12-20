---
title: "Stripe Build Subscriptions with Elements and Checkout Sessions"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/build-subscriptions?payment-ui=elements&api-integration=checkout"
raw_files:
  - "stripe-billing-subscriptions-build-subscriptions-variant-4a413a7044-2026-11-07.md"
tags: [stripe, billing, subscriptions, checkout, elements]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] variant uses Elements and Checkout Sessions for a custom fixed-price [[stripe-subscriptions|subscription]] flow. It starts with a Product and recurring Price for each plan and optionally a one-time Price for a setup fee. Checkout Sessions can provide built-in tax, discount, shipping and currency features (raw lines 21–42 and 117–139).

## Customer and Session setup

Create and save either a Customers v1 Customer ID or a customer-configured Accounts v2 Account ID. The guide describes Accounts v2 as generally available for Connect users and in public preview for other Stripe users. Preview participants need a preview API version and the guide directs them to enable **Reusable payment methods for Global Payouts** under Dashboard account previews and features. The Account creation example uses `2026-04-22.preview`, while both Ruby Checkout Session fixtures use `2026-10-28.endive`. The Session uses `customer_account` or `customer` for the corresponding identity, `ui_mode=elements`, `mode=subscription`, a recurring Price in `line_items` and `return_url`. Pass the Session client secret back to the browser (raw lines 243–441).

## Client confirmation and sample differences

For HTML and JavaScript, initialize `initCheckoutElementsSdk` with the secret, load actions and invoke `actions.confirm()`. For React, use `CheckoutElementsProvider`, `useCheckoutElements` and the Checkout object's `confirm()`. Mount the Payment Element for payment details and reflect `canConfirm` in the pay control. Live use requires HTTPS. The guide advises avoiding a nested iframe and says an iframe used for Apple Pay or Google Pay needs `allow="payment *"` (raw lines 443–676).

> [!warning] Contradiction
> Both Ruby fixtures return `clientSecret`, while the JavaScript and React fetch snippets read `client_secret`. The guide also instructs the server to verify webhook signatures, while its Ruby fixture includes a conditional unsigned branch. Align the response key in your integration and use signature-verified webhook delivery (raw lines 396, 436, 457–462, 484–493 and 678–717).

## Subscription state and access

Handle `invoice.paid` and `invoice.payment_failed` alongside subscription creation, update and deletion events. The guide uses saved identity, product and subscription state to make access decisions and separately points to active Entitlements. Check the invoice for payment evidence. In this capture, Checkout can also complete with no initial payment required when prorations are disabled (raw lines 70–81, 723–772 and 1198–1200).

The cancellation example ends the subscription immediately. Upon `customer.subscription.deleted`, update the local record and limit access. A canceled subscription requires a new subscription on the existing customer record after updating billing details. Price changes and invoice previews are optional follow-on routes (raw lines 774–825 and 849–1032).

## Checkout billing cycle anchor

`subscription_data.billing_cycle_anchor_config` applies to monthly and yearly intervals. The guide handles short months and leap years and defaults omitted hour, minute and second to the creation request time in UTC. A direct `subscription_data.billing_cycle_anchor` can set a future Unix timestamp within the first recurring period. Config, timestamp and trial settings are mutually exclusive. If the Session's active period passes the set anchor date before the customer attempts payment, the guide says Checkout charges the full period from that anchor in place of the pre-anchor prorated period (raw lines 1129–1180).

The default `create_prorations` generates an initial prorated invoice. With `proration_behavior=none`, the initial period is free, there is no zero-value invoice, Session amounts are zero and `payment_status=no_payment_required`. Checkout excludes one-time Prices with `none` and `amount_off` coupons with default `create_prorations` (raw lines 1138 and 1182–1206).

- [[raw/stripe-changelog-dahlia-2026-06-24-checkout-sessions-billing-cycle-anchor-config-2026-11-07]] — 2026-06-24.dahlia reference. Dated Checkout billing cycle anchor configuration.

## Related Pages

- [[stripe-subscriptions]] — Customer models, status and access.
- [[source-stripe-build-subscriptions-elements]] — Separate April Elements variants and November selector.
- [[source-stripe-subscriptions-billing-cycle]] — General Billing cycle anchors.
- [[source-stripe-checkout-fulfillment]] — Separate Checkout fulfillment evidence.
- [[source-stripe-subscriptions-webhooks]] — Subscription state and webhook handling.

## Raw Sources

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-4a413a7044-2026-11-07|Stripe guide captured November 7, 2026]]
