---
title: "Stripe — Update subscription payment details with Checkout"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/subscriptions/update-payment-details"
raw_files:
  - "stripe-payments-checkout-subscriptions-update-payment-details-2026-11-07.md"
tags: [stripe, subscriptions]
---

## Overview

The November 7, 2026 guide explains how to collect a new payment method for an existing subscription through setup-mode Checkout, then use the REST API to change the default for future invoices at the Customer or Subscription level.

## Key takeaways and detail locators

- The server creates a Checkout Session with `mode=setup` and includes `{CHECKOUT_SESSION_ID}` in the `success_url`. The example passes the existing subscription ID through `setup_intent_data.metadata`, but the server can receive it another way. The client redirects the customer to the returned Session URL. (L31–56)
- After Checkout completes, the server can obtain the Session from a `checkout.session.completed` webhook or retrieve it using the Session ID from the success URL. Webhooks cover customers who close the tab before the redirect. (L101–115)
- Retrieve the SetupIntent using the Session’s `setup_intent` ID to obtain the PaymentMethod ID, Customer ID and, in this example, the subscription ID from metadata. A synchronous Session request can expand the SetupIntent to avoid a second request. (L153–192)
- Update `invoice_settings.default_payment_method` through `/v1/customers/:id` for the customer’s future invoices, or update `default_payment_method` through `/v1/subscriptions/:id` for one subscription. The subscription setting takes precedence over the customer default for that subscription’s future invoices. (L194–230)
- The example webhook and SetupIntent payloads use test mode. The successful setup example does not establish that a live invoice was paid or that a failed payment was recovered. (L117–148, L162–188, L234–236)

## Related

- [[stripe]]
- [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-payments-checkout-subscriptions-update-payment-details-2026-11-07|payments/checkout/subscriptions/update-payment-details · 2026-11-07]]
