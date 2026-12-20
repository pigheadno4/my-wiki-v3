---
title: "Stripe Build Subscriptions with Android Mobile Payment Element"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/build-subscriptions?payment-ui=mobile&platform=android"
raw_files:
  - "stripe-billing-subscriptions-build-subscriptions-variant-28eac89300-2026-11-07.md"
tags: [stripe, billing, subscriptions, android, payment-sheet]
---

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

- [[raw/stripe-billing-subscriptions-build-subscriptions-variant-28eac89300-2026-11-07|Stripe guide captured November 7, 2026]]
