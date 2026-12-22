---
title: "Stripe — Design a no-code integration"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/get-started"
raw_files:
  - "stripe-no-code-get-started-2026-11-07.md"
tags: [stripe, payment-links]
---

## Overview

The November 7, 2026 guide explains how to choose and configure Payment Links, subscriptions, quotes, invoices and in-person payments through the Stripe Dashboard. It distinguishes one-time customer-chosen amounts from recurring donations, explains how quote pricing determines conversion options and lists device and country requirements for Tap to Pay.

## Key takeaways and detail locators

- **Account and product prerequisites** (`# Design a no-code integration`, `## No-code components`). Register for a Stripe account and verify your email before using these solutions. Payment Links and subscriptions require products. Invoices can be created without a product catalog. Hosted links work without a website. Embedded buy buttons and pricing tables are low-code options that require pasting code into a website. Pricing tables also require Checkout.
- **Customer-chosen amounts** (`## Sell and get paid online` → `#### Customers choose what to pay`, `### Payment Links on mobile`). Add a title, description and image in the Dashboard. A suggested amount and minimum and maximum amounts are optional. The guide gives a default maximum of 10,000.00 USD and directs merchants to Stripe Support to request an increase. The Dashboard iOS app supports creating product and subscription links but cannot create customer-choice links.
- **Tips and donations** (`## Accept tips and donations`, `### Accept recurring donations`, `### Customize the button` under that section). Pay-what-you-want links allow one line item with quantity 1 and exclude promotion codes, discounts, optional items and recurring payments. For an embedded customer-choice link, select the card style. For recurring donations, choose **Products or subscriptions**, add or select a recurring product and set the call to action to **Donate**.
- **Payment methods and fulfillment** (`### Configure payment methods`). Merchants can enable, disable and review payment methods in the Dashboard. The guide separately shows how to specify `payment_method_types` when creating a link through the API. Wallet display depends on device activation and browser support. Bank debits and vouchers can take 2–14 days to confirm. Stripe recommends webhook notifications so fulfillment can begin when payment clears.
- **Subscriber self-service and recovery** (`### Set up a self-service customer portal`, `### Recover failed payments`). Activate, configure and share the portal login link. Stripe emails a session link using `contact_email` for Accounts v2 or `email` for Customers v1. For a shared address, Stripe selects the most recently created matching customer with an active subscription. Customers cannot change their email through this link. The guide also covers Smart Retries, failed-payment emails and recovery automations.
- **Quote preparation and conversion** (`### Send a quote`, `### Turn a quote into an invoice`, `### Convert a quote to an invoice`). The walkthrough requires a name and account email when adding a new customer, plus a product and expiration date for the quote. Finalize the quote and send its PDF by external email for review. After customer acceptance, only a quote containing exclusively one-time prices can become a one-off draft invoice. Any recurring price requires conversion to a subscription.
- **Subscription timing** (`### Convert a quote to a subscription`). For an immediate start, Stripe creates an active subscription and a draft invoice for the initial payment, then automatically finalizes that invoice in one hour. A future start takes effect on the scheduled date. Payment terms determine whether Stripe charges the payment method on file or sends an invoice.
- **Direct invoicing** (`### Create and send an invoice`, `### Automatic reconciliation`). When adding a new customer directly in the invoice editor, a name is required and email is optional. Exiting the editor saves a draft. Delivery options include charging a stored payment method, manually sharing a payment link or emailing a PDF with or without a payment page. The guide describes scheduled finalization and automatic matching of incoming payments to outstanding invoices on Invoicing Plus.
- **In-person payments** (`## Accept in-person payments`, `### Accept contactless payments using Tap to Pay`). Options include standalone mode on compatible Terminal readers and the Stripe Dashboard mobile app. Tap to Pay requires location permissions, NFC enabled and either an iPhone XS or later with a passcode and iCloud sign-in or a supported Android device. Consult the captured **Supported countries** table for geographic coverage. Tap to Pay excludes iOS in Gibraltar and Android in Japan. If Tap to Pay is unavailable, the guide offers manual card entry or a Payment Link QR code.

> [!warning] Contradiction
> The November 7 quote-conversion flow has different timing. If the subscription starts immediately, its initial invoice remains in draft for an hour before automatic finalization.

## Related

- [[stripe-subscriptions-invoices]]
- [[stripe]]
- [[stripe-payment-links]]

## Raw Sources

- [[raw/stripe-no-code-get-started-2026-11-07|no-code/get-started · 2026-11-07]]
