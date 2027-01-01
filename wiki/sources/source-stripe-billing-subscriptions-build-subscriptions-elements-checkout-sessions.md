---
title: "Stripe Build Subscriptions with Elements and Checkout Sessions"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/build-subscriptions?payment-ui=elements&api-integration=checkout"
raw_files:
  - "stripe-billing-subscriptions-build-subscriptions-variant-4a413a7044-2026-12-29.md"
  - "stripe-billing-subscriptions-build-subscriptions-variant-4a413a7044-2026-11-07.md"
tags: [stripe, billing, subscriptions, checkout, elements]
---

## December 29, 2026 · Build a subscriptions integration

Build a fixed-price web subscription checkout with Stripe Elements and Checkout Sessions by creating a recurring Price for each plan, saving the customer identity and creating the Session on the server. The Payment Element collects payment details, then JavaScript calls `actions.confirm()` or React calls `checkoutState.checkout.confirm()` to submit payment.

- For businesses collecting sales tax, VAT or GST, set `automatic_tax[enabled]=true` when creating the Session. Stripe Tax returns zero without an active registration in the customer’s jurisdiction. The Product examples mark `tax_code` as required for Managed Payments and optional otherwise. The integrating business must disclose Stripe’s use of customer interaction data from Elements and obtain all necessary rights and consents (lines 110–126, 318–326 and 1184–1186).
- Verify webhook signatures. The integration guide’s Ruby handler leaves event actions as placeholders. Track subscription creation and updates, and revoke access on `customer.subscription.deleted`, skipping work already performed during API cancellation. With an anchor and `proration_behavior=none`, the initial period is free and the Session reports `no_payment_required`, so check invoice evidence before concluding that payment occurred (lines 654–668, 708–720, 738–748 and 1174–1176).

> [!warning] Contradiction
> The December 29, 2026 integration guide’s event table recommends provisioning on `invoice.paid` and requesting new card details on `invoice.payment_failed` (lines 662–663). Stripe’s *Using webhooks with subscriptions* guide for December 29, 2026 gives narrower instructions. After `invoice.paid`, retrieve the associated subscription and confirm it is `active` before extending access. After `invoice.payment_failed`, inspect the `PaymentIntent` status before requesting new details. Collect a payment method for `requires_payment_method`. For `requires_action`, the customer must complete authentication (lines 82 and 132).

On November 7, 2026, the guide listed Connect for Accounts v2 general availability, showed no dedicated tax step and used `2026-10-28.endive` Ruby Session examples returning `clientSecret` while both clients read `client_secret`. Its webhook example allowed unsigned parsing (lines 147–160, 280–284, 350–357, 373–436, 457–486 and 680–717). On December 29, 2026, it also lists Global Payouts, adds conditional tax instructions and uses `2026-12-16.endive` examples returning `client_secret` consistently. The handler verifies each signature and the local forwarding example requires Stripe CLI v1.51.0 or later with `--all-snapshot` (lines 110–126, 246–250, 318–326, 349–412, 434–462 and 656–731). Both captures retain the client confirmation flow, billing anchor restrictions and Elements disclosure and consent obligation (November lines 604–676, 1148–1210 and December lines 580–652, 1124–1186).

Evidence — [[raw/stripe-billing-subscriptions-build-subscriptions-variant-4a413a7044-2026-12-29|Build a subscriptions integration, December 29]] · December 29, 2026 lines 79–126, 242–257, 318–417, 423–462, 513–523, 580–652, 654–748, 797–801, 1105–1182 and 1184–1186. See also Using webhooks with subscriptions, December 29, 2026 lines 82 and 132.

Related December 29 guidance — [[source-stripe-subscriptions-webhooks#December 29, 2026 · Using webhooks with subscriptions|Using webhooks with subscriptions]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-4a413a7044-2026-12-29|December 29, 2026 · Build a subscriptions integration]]

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-4a413a7044-2026-11-07|Stripe guide captured November 7, 2026]]
