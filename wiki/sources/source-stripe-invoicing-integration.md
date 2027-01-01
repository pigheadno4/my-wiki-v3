---
title: "November 2026 manual Stripe Invoicing API integration"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/integration"
raw_files:
  - "stripe-invoicing-integration-2026-12-29.md"
  - "stripe-invoicing-integration-2026-11-07.md"
tags: [stripe, invoicing, elements, webhooks]
---

## December 29, 2026 · Integrate with the Invoicing API

For a manual `send_invoice` invoice, set either `days_until_due` or `due_date` so Stripe can mark it past due. The December 29, 2026 guide covers creating and sending invoices, collecting payment with Elements and handling fulfillment through webhooks.

- Use `customer_account` for a customer-configured Account or `customer` for a Customer. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users. Preview participants must specify a preview API version (lines 57–76, 105–126).
- Attach up to 250 invoice items. Supply the correct regional amount and currency when using explicit amounts because Stripe does not calculate localized pricing automatically (lines 41–55, 129–151).
- Sending finalizes the invoice and emails the customer. Finalization locks monetary values and `collection_method`. Listen for `invoice.paid` on the server for reliable fulfillment. It also covers invoices marked paid out of band, which do not trigger `invoice.payment_succeeded` (lines 153–179, 552–556).

On November 7, 2026, the guide required `days_until_due` for past-due marking. On December 29, 2026, it documents `due_date` as an alternative while retaining the 30-day examples (both captures, lines 107–126). The December guide adds Global Payouts alongside Connect to the Accounts v2 general availability statement and changes the example version from `2026-10-28.preview` to `2026-12-16.preview` (both captures, lines 63, 76 and 618). The revised Card Element example adds the missing name input, listens for form submission and passes the mounted `card` variable to `stripe.confirmCardPayment`, resolving the earlier identifier mismatches (both captures, lines 480–499 and 529–540). These example edits establish no API migration requirement.

Evidence — [[raw/stripe-invoicing-integration-2026-12-29|Integrate with the Invoicing API, December 29]] · December 29, 2026, Create an invoice, lines 105–153, especially line 107. See Create a customer, lines 57–76, and Card Element, lines 480–499 and 524–550.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Create and finalize a manual invoice

The November 7, 2026 guide shows creating a manual `send_invoice` invoice with `days_until_due` for past-due marking. The v1 Invoice and Invoice Item samples use `customer_account` for a customer-configured Account or `customer` for a classic Customer. Its Accounts v2 creation example uses `2026-10-28.preview`. The guide describes general availability for Connect users and public preview for others, with a preview API version required for preview participants (raw lines 57–151).

Attach each item with the Invoice ID and `pricing[price]`, or supply an explicit amount and currency when creating an item without a Price. The guide gives a 250-item maximum and says the API does not calculate localized pricing for the amount and currency supplied (raw lines 37–55 and 129–151).

With `auto_advance=false`, edit the draft until finalization. Finalize through the Dashboard, send or pay it, or call the Finalize API. Sending finalizes it and emails the customer. The guide says sending an already-paid invoice email omits a reference to the payment. It points to voiding an incorrect invoice or marking it uncollectible (raw lines 153–173).

## Collect payment with Stripe Elements

The Elements walkthrough describes an associated PaymentIntent created at finalization. Use [[source-stripe-billing-apis#Billing object chain|the separate Billing object chain qualification]] for broader creation scope and [[source-stripe-api-invoices-object#Payments and line collections|the Invoice fields reference]] for the nullable expandable secret. In this walkthrough, the server expands `confirmation_secret` on finalization or later invoice retrieval or update and passes `confirmation_secret.client_secret` to the frontend. The guide disallows changing monetary values and `collection_method` after finalization, including monetary edits on the attached intent. It lists the PaymentIntent updates as `setup_future_usage`, `metadata`, `payment_method`, `description`, `receipt_email`, `payment_method_data`, `payment_method_options` and `shipping` (raw lines 175–195 and 392–406).

- Load Stripe.js directly from Stripe, with the browser publishable key. The recommended Payment Element uses the client secret when creating Elements and calls `stripe.confirmPayment` with `return_url`. It can handle required authentication and intermediate redirects. The return flow reads PaymentIntent status to display payment success, processing or a new payment-method request (raw lines 181–187 and 243–390).
- The Card Element example uses `stripe.confirmCardPayment` and handles input and confirmation errors. The guide's form and confirmation snippet use different submit and card element identifiers, leaving the surrounding setup necessary to run it (raw lines 454–550).

## Invoice events and fulfillment

Use a server listener for `invoice.paid` because the browser callback can be missed. A successful invoice payment triggers both `invoice.paid` and `invoice.payment_succeeded` with the same invoice data. Marking an invoice paid out of band triggers `invoice.paid` without `invoice.payment_succeeded`. The guide also calls out `payment_intent.processing` for initiated but pending payments and `invoice.payment_failed` for offering a further attempt. Browser status is for customer feedback, with fulfillment handled through the server event path (raw lines 334–390 and 552–565).

## Invoice custom field inheritance

Configure up to four invoice header name/value pairs through the editor, API or an invoice template. In the guide, customer-level settings apply to future drafts and can be modified on an invoice until finalization. The Account example sets `configuration.customer.billing.invoice.custom_fields`. The classic Customer example uses `invoice_settings.custom_fields`. The individual invoice examples use top-level `custom_fields` with the respective customer selector (raw lines 567–655).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[stripe-subscriptions-invoices#Working with the draft window|Subscription invoice draft window]]
- [[source-stripe-api-invoices-object#Payments and line collections|Invoice payments and confirmation secret]] and [[source-stripe-billing-apis#Billing object chain|Billing object chain and PaymentIntent creation scope]]
- [[source-stripe-invoicing-hosted-invoice-page#November 2026 Stripe Hosted Invoice Page|Hosted Invoice Page]]
- [Invoicing quickstart](https://docs.stripe.com/invoicing/integration/quickstart.md), [payment-method support](https://docs.stripe.com/payments/payment-methods/payment-method-support.md) and [post-finalization rules](https://docs.stripe.com/invoicing/integration/workflow-transitions.md#post-finalized)

## Raw Sources

- [[raw/stripe-invoicing-integration-2026-12-29|December 29, 2026 · Integrate with the Invoicing API]]

- [[raw/stripe-invoicing-integration-2026-11-07|November 2026 Invoicing API integration guide]]
