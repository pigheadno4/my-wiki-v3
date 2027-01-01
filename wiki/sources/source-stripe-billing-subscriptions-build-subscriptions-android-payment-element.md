---
title: "Stripe Build Subscriptions with Android Mobile Payment Element"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/build-subscriptions?payment-ui=mobile&platform=android"
raw_files:
  - "stripe-billing-subscriptions-build-subscriptions-variant-28eac89300-2026-12-29.md"
  - "stripe-billing-subscriptions-build-subscriptions-variant-28eac89300-2026-11-07.md"
tags: [stripe, billing, subscriptions, android, payment-sheet]
---

## December 29, 2026 · Build a subscriptions integration

Build fixed-price subscriptions with Stripe’s Android Mobile Payment Element and the Subscriptions API. The server creates the Customer and Subscription, and PaymentSheet confirms the first invoice’s PaymentIntent and handles required authentication.

- Create a Product and recurring Price. Use `payment_behavior=default_incomplete` and return `latest_invoice.confirmation_secret.client_secret`, the Customer ID, ephemeral key and Subscription ID. Flexible billing requires API version `2025-06-30.basil` or later. Confirm whether the business collects sales tax, VAT or GST before omitting `automatic_tax[enabled]=true`. Stripe calculates zero tax without an active registration in the customer’s jurisdiction. Product `tax_code` is required for Managed Payments and optional otherwise.
- Verify webhook signatures. Store the paid invoice status and check the active Subscription and Product for access. Request new card details after `invoice.payment_failed` and revoke access after `customer.subscription.deleted`, skipping work already done on API cancellation. A canceled subscription cannot be reactivated. Disclose Stripe’s use of interaction data and obtain necessary rights and consents.

> [!warning] Contradiction
> The guide calls the waiting Subscription `inactive`, but the creation instructions and response use `incomplete` (lines 363, 384 and 793). The provisioning section equates `active` with payment, while delayed methods can still fail after PaymentSheet completes. Verify payment success before fulfillment (lines 906, 922 and 1000–1006).

On November 7, 2026, the Android examples used SDK `23.25.1`, `rememberPaymentSheet`, an optional unsigned Ruby webhook branch and a plan update that sent `priceId` where the server read `newPriceId` (lines 171–173, 962, 1009–1046 and 1180–1218). On December 29, 2026, they use `24.2.0`, `PaymentSheet.Builder`, consistent signature verification and matching `newPriceId` fields. The guide adds conditional tax instructions and requires Stripe CLI `v1.51.0` or later for the illustrated `--all-snapshot` forwarding command (lines 65–67, 141–157, 320–328, 869, 916–991 and 1087–1125). Both captures retain the first-invoice confirmation flow, flexible billing version floor and delayed-payment fulfillment warning (November lines 456–472 and 999–1005, December lines 363–379 and 906–912).

Evidence — [[raw/stripe-billing-subscriptions-build-subscriptions-variant-28eac89300-2026-12-29|Build a subscriptions integration, December 29]] · December 29, 2026 lines 24–44, 65–91, 110–114, 141–157, 300–328, 336–384, 793–844, 857–912, 914–1008, 1044–1058, 1082–1133 and 1322–1324.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide uses Android Mobile Payment Element to sell fixed-price [[stripe-subscriptions|subscriptions]] in an app. Its Gradle fixture uses Stripe Android SDK `23.25.1` and shows the Financial Connections dependency at the same version for US bank accounts. Initialize the SDK with a publishable key in the app and use the account’s corresponding test or live environment (raw lines 21–48 and 152–197).

## Server creation and PaymentSheet configuration

Create a Product, recurring Price and Customers v1 Customer. Pass the Customer and Price to `POST /v1/subscriptions` with `payment_behavior=default_incomplete`. Flexible billing mode requires `2025-06-30.basil` or later in this guide. Expand `latest_invoice.confirmation_secret` and return its client secret. Set `payment_settings.save_default_payment_method=on_subscription` to save the method on a successful payment. The response fixture shows `status=incomplete`, although the paragraph above it calls the waiting state `inactive` (raw lines 217–239, 343–477 and 886). The definitions and optional invoice preview also cover customer-configured Accounts, separately from this Customers v1 create flow (raw lines 123–137 and 1259–1321).

The server ephemeral-key fixture pins `2025-06-30.basil` on its key request for that Customer. It returns the Subscription ID, invoice confirmation secret, ephemeral key and Customer ID. The app sets the Customer ID and ephemeral key in PaymentSheet and calls `presentWithPaymentIntent` with the invoice confirmation secret. The sheet creates a PaymentMethod and confirms the first invoice’s PaymentIntent, handling required SCA (raw lines 894–1005).

## Payment completion and access

The sheet callback distinguishes canceled, failed and completed UI states. With `allowsDelayedPaymentMethods`, the guide says final payment can still succeed or fail after the sheet completes. Fulfill after verified payment success. With delayed methods, sheet completion or an `active` Subscription alone does not establish that the invoice is paid. Reconcile invoice and subscription events on the server. Before provisioning, check the verified Subscription status together with the subscribed Product, or retrieve verified active Entitlements for feature-level access. The guide describes creating a Subscription for a Product with associated Features. That example establishes neither the timing of entitlement activation nor a sufficient access grant on creation alone (raw lines 123–150, 979–1009 and 1052–1101). See [[stripe-subscriptions#Extensions]] for the dated entitlement-timing discrepancy. The guide instructs signature verification, while its Ruby fixture includes a conditional unsigned branch. Use signature-verified events for access changes (raw lines 139–150, 979–999 and 1007–1101).

The cancellation example cancels immediately. After the deletion event, the merchant updates its stored subscription record and limits access. To sell again after cancellation, update billing details and create a new subscription on the existing Customer. The guide separately locates plan changes, invoice previews and payment method display. The optional update fixture sends `priceId` while its handler expects `newPriceId`. Its Apple App Store note and iOS appearance link are Apple/iOS-specific references (raw lines 27, 1001, 1103–1151 and 1175–1413).

## Related Pages

- [[stripe-subscriptions#Provisioning Pattern]] — Subscription state and product access.
- [[source-stripe-build-subscriptions]] — Earlier subscription build guidance and the separate mobile variants.
- [[source-stripe-subscriptions-webhooks]] — Subscription and invoice event handling.
- [[stripe-payment-intents]] — Payment confirmation and lifecycle.

## Raw Sources

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-28eac89300-2026-12-29|December 29, 2026 · Build a subscriptions integration]]

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-28eac89300-2026-11-07|Stripe guide captured November 7, 2026]]
