---
title: "Stripe Build Subscriptions with Elements and Payment Intents"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/build-subscriptions?payment-ui=elements&api-integration=paymentintents"
raw_files:
  - "stripe-billing-subscriptions-build-subscriptions-variant-57e95012f8-2026-12-29.md"
  - "stripe-billing-subscriptions-build-subscriptions-variant-57e95012f8-2026-11-07.md"
tags: [stripe, billing, subscriptions, elements, payment-intents]
---

## December 29, 2026 · Build a subscriptions integration

For fixed-price web subscriptions with Elements and Payment Intents, the server creates the Subscription before the browser renders the Payment Element. The browser confirms the first invoice’s PaymentIntent, and the server uses verified webhooks to manage access.

- Use a recurring Price and either `customer_account` or `customer`. Flexible billing requires `2025-06-30.basil` or later. For businesses collecting sales tax, VAT or GST, add `automatic_tax[enabled]=true` at Subscription creation. Without an active registration in the customer’s jurisdiction, Stripe calculates zero tax. Product `tax_code` is required for Managed Payments and optional otherwise (lines 83, 110–126, 242–250, 318–326, 366–400).
- Load Stripe.js directly from `js.stripe.com`. Disclose Stripe’s use of Elements interaction data and obtain the necessary rights and consents. On cancellation, revoke access and remove the stored Subscription ID. A canceled Subscription cannot be reactivated. Update billing information and the default payment method before creating a new Subscription on the existing customer record (lines 1246, 1414, 1547–1551, 1855–1857).

> [!warning] Contradiction
> The waiting-state prose says `inactive`, while the creation instruction and both responses say `incomplete` (lines 366, 402, 813, 1230). The Accounts v2 example uses `customer_account` on the Subscription and Invoice but `customer` on the nested PaymentIntent, leaving the mapping unresolved (lines 429, 540, 718). The access instructions equate `active` with payment, but the return-page and debit tests distinguish `processing` from success and show a possible later failure. Confirm payment success before granting paid access for delayed methods (lines 1378–1395, 1494–1496, 1561–1567).

November 7, 2026 described Accounts v2 as generally available for Connect and referred to saving the customer ID for a Checkout Session. December 29, 2026 adds Global Payouts to that availability statement and says to save the ID for later steps. Other users remain in public preview and need a preview API version (November lines 433–448, December lines 242–257). December adds conditional tax instructions and explicitly lists required webhook handling. Signature verification was already required, but the revised Ruby example removes the unsigned fallback. Local snapshot forwarding now specifies Stripe CLI v1.51.0 or later and `--all-snapshot` (November lines 304–318, 509–579, 1587–1665, December lines 110–126, 318–398, 1406–1484).

Evidence — [[raw/stripe-billing-subscriptions-build-subscriptions-variant-57e95012f8-2026-12-29|Build a subscriptions integration, December 29]] · December 29 lines 34–44, 242–257, 318–400, 1282–1316, 1404–1498 and 1547–1567.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] variant is titled **Elements with Subscriptions API**. It builds fixed-price subscriptions by creating the Subscription before rendering the Payment Element, then confirming its first invoice's PaymentIntent. The guide routes render-before-create, Checkout Sessions, hosted Checkout and mobile flows separately (raw lines 9–42 and 509–515).

## Customer identity and Subscription creation

Create a Product and recurring Price. On the server, use a customer-configured Account or a Customers v1 Customer. The guide describes Accounts v2 as generally available for Connect and in public preview for other Stripe users. Preview participants must use a preview API version. To join, the guide directs them to enable **Reusable payment methods for Global Payouts** under Dashboard account previews and features. The Account Create example pins `2026-04-22.preview` specifically on `POST /v2/core/accounts` (raw lines 274–296 and 400–507).

Both Subscription requests use `POST /v1/subscriptions`, with `customer_account` or `customer` according to identity, a recurring Price and `payment_behavior=default_incomplete`. For flexible billing mode, use `2025-06-30.basil` or later. Expand `latest_invoice.confirmation_secret` and pass `subscription.latest_invoice.confirmation_secret.client_secret` to the browser. `payment_settings.save_default_payment_method=on_subscription` saves the method on successful payment. For a multi-currency Price, an explicit `currency` selects a supported currency, and omission uses the default (raw lines 513–581).

> [!warning] Contradiction
> The waiting-state prose says `inactive`, although the setup instructions and both Subscription response fixtures use `incomplete` (raw lines 36, 547, 583, 994 and 1411). The customer creation paragraph mentions saving an ID for a Checkout Session, while the creation examples here call the Subscriptions API (raw lines 433 and 555–579). In the Accounts v2-labelled response, the parent uses `customer_account` but the nested PaymentIntent shows a Customers v1 `customer` field. The fixture leaves runtime mapping unresolved (raw lines 610, 721 and 899).

## Browser confirmation and server reconciliation

Mount the Payment Element with the invoice secret and use `stripe.confirmPayment` to confirm the first PaymentIntent. Handle immediate errors and any authentication or bank redirect before `return_url`. The return page can retrieve the PaymentIntent using the appended secret and display `succeeded`, `processing` or `requires_payment_method` distinctly. The guide describes Subscription activation after successful first payment. Use server-side invoice and Subscription events and check product, status and, where used, active Entitlements before provisioning (raw lines 34–38, 227–238, 1419–1587 and 1625–1679).

The guide explicitly calls for signature verification on incoming webhooks. Its Ruby sample has a conditional unsigned branch. Use signature-verified events for access changes (raw line 1587 and lines 1600–1624).

## Cancellation and later plan changes

The cancellation example ends the Subscription immediately. After `customer.subscription.deleted`, the merchant updates its database and limits service access. A later subscription uses the existing customer record and updated billing information to create a new Subscription. Plan updates, preview invoices and display of saved payment method details are distinct optional flows (raw lines 1681–1732 and 1756–2034).

## Related Pages

- [[stripe-subscriptions#Provisioning Pattern]] — Subscription provisioning and state.
- [[source-stripe-build-subscriptions-elements]] — Earlier Elements paths and parent selector.
- [[source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions]] — Separate November Elements with Checkout Sessions guide.
- [[stripe-payment-intents]] — PaymentIntent lifecycle.
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — Configured Account identity.
- [[source-stripe-subscriptions-webhooks]] — Billing events and server handling.

## Raw Sources

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-57e95012f8-2026-12-29|December 29, 2026 · Build a subscriptions integration]]

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-57e95012f8-2026-11-07|Stripe guide captured November 7, 2026]]
