---
title: "Stripe — Save Bacs Direct Debit bank details"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/bacs-debit/save-bank-details"
raw_files:
  - "stripe-payments-bacs-debit-save-bank-details-2026-11-07.md"
tags: [stripe, bacs-direct-debit]
---

## Overview

The November 7, 2026 guide describes how to use hosted web Checkout in `setup` mode to collect Bacs Direct Debit bank details and mandate consent before the final amount or payment date is known. Retrieve the saved PaymentMethod ID through the Session’s SetupIntent, monitor mandate changes, and create and confirm a separate PaymentIntent for a later debit. Checkout completion records setup progress but does not establish bank acceptance of the mandate or payment success.

## Key takeaways and detail locators

- `## Create or retrieve a customer [Server-side]` — Attach the reusable method to a customer-configured Accounts v2 Account or a Customers v1 Customer. Associate its ID with your internal customer record. The guide describes Accounts v2 as generally available to Connect users and in public preview for other Stripe users. Preview participants must specify a preview version. The Account creation example uses `2026-10-28.preview` and sets `configuration.customer` to `{}`.
- `## Create a Checkout Session [Client-side] [Server-side]` — Enable Bacs Direct Debit in the Dashboard. Checkout automatically displays eligible methods. Have the website call a server endpoint to create a `setup` Session with `customer_account` for Accounts v2 or `customer` for Customers v1. Redirect the customer to the returned URL to provide bank details and authorize debits. The custom-form link directs readers to sales.
- `## Retrieve the payment method [Server-side]` → `#### Webhooks` and `#### Success URL` — From `checkout.session.completed`, retrieve the SetupIntent identified by the Session’s `setup_intent` and read its `payment_method` ID. Alternatively, include `session_id={CHECKOUT_SESSION_ID}` in `success_url`, then retrieve the Session on the server with `expand[]=setup_intent`. The webhook avoids losing the result when the customer closes the tab before returning. The success URL can also be visited directly. The webhook payload is a non-live example with API version `2019-03-14`.
- `## Handle post-setup events [Server-side]` — After Checkout completes, the details go to the bank as a mandate. On `mandate.updated`, check `mandate.status` after rejection, cancellation or reactivation by the Bacs network. Continue using the mandate only if the new status is `active`. A `payment_method.automatically_updated` event indicates changed bank details and permits continued payment. Monitor these events in the Dashboard or through a webhook.
- `## Use the payment method for future payments [Server-side]` — Create and confirm a PaymentIntent for the later debit. The GBP examples pair the saved `payment_method` with the corresponding `customer_account` or `customer`.
- `## Create a Checkout Session [Client-side] [Server-side]` and `## Test the integration` — Bacs requires an email when payment details are collected. The guide describes Stripe sending collection and upcoming-debit emails by default and links to self-managed notifications. Sandboxes omit these emails.
- `## Test the integration` — In the sandbox, an invalid account number prevents collection and has no synthetic token. Bank refusal can leave a successfully created PaymentMethod with an immediately `inactive` mandate. Both `debit_not_authorized` and `insufficient_funds` move a PaymentIntent from `processing` to `requires_payment_method`. The former makes the mandate `inactive` and prevents reuse. The latter leaves it `active` and allows reuse.
- `## Test the integration` — The test table also covers immediate and delayed success, success followed by an immediate dispute, and weekly and per-transaction volume limits. Stripe recommends three-minute delayed simulations to approximate payments that take several days to process live.

## Related

- [[stripe]]
- [[stripe-bacs-direct-debit]]

## Raw Sources

- [[raw/stripe-payments-bacs-debit-save-bank-details-2026-11-07|payments/bacs-debit/save-bank-details · 2026-11-07]]
