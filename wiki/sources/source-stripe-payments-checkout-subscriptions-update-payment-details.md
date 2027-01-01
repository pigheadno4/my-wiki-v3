---
title: "Stripe — Update subscription payment details with Checkout"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/subscriptions/update-payment-details"
raw_files:
  - "stripe-payments-checkout-subscriptions-update-payment-details-2026-12-29.md"
  - "stripe-payments-checkout-subscriptions-update-payment-details-2026-11-07.md"
tags: [stripe, subscriptions]
---

## December 29, 2026 · Update payment details

Use Stripe Checkout in `setup` mode to collect a new payment method, then update the Customer or Subscription default through the REST API for future invoices. A Subscription default takes precedence over the Customer default for that subscription.

- When creating the Session on the server, pass `currency`, usually the subscription’s currency, so Checkout can choose which methods to offer. To specify methods yourself, pass `allowed_payment_method_types` and omit `currency`. The example carries the existing subscription ID in `setup_intent_data.metadata`, but you can provide it to the server another way. (L31–48)
- Redirect the customer to the Session URL. After completion, obtain the Session from `checkout.session.completed` or retrieve it using the ID from `success_url`. Webhooks cover customers who close the tab before returning. Retrieve or synchronously expand `setup_intent` to obtain the PaymentMethod ID. (L51–57, L102–116, L154–193)
- Set `invoice_settings.default_payment_method` on the Customer for a customer-wide default or `default_payment_method` on the Subscription for a single subscription. The test-mode SetupIntent example shows successful setup, which does not establish invoice payment. (L163–188, L195–228)

On November 7, 2026, the guide specified `mode=setup` and showed neither `currency` nor an explicit payment method list in the Session request (L31–48). On December 29, 2026, it explains how to choose between passing `currency` for Checkout selection and passing `allowed_payment_method_types` without `currency` for explicit selection. The example uses `usd` (L31–49). The Subscription default still overrides the Customer default (November 7 L194–203, December 29 L195–204).

Evidence — [[raw/stripe-payments-checkout-subscriptions-update-payment-details-2026-12-29|Update payment details, December 29]] · Create a Checkout Session [Server-side], L31–49, especially L33 and L45. Set a default payment method [Server-side], L195–228.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-payments-checkout-subscriptions-update-payment-details-2026-12-29|December 29, 2026 · Update payment details]]

- [[raw/stripe-payments-checkout-subscriptions-update-payment-details-2026-11-07|payments/checkout/subscriptions/update-payment-details · 2026-11-07]]
