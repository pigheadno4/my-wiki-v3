---
title: "November 2026 Climate Orders quickstart"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/climate/orders/quickstart"
raw_files:
  - "stripe-climate-orders-quickstart-2026-12-29.md"
  - "stripe-climate-orders-quickstart-2026-11-07.md"
tags: [stripe, climate, orders, checkout, invoicing, webhooks]
---

## December 29, 2026 · Accept carbon removal payments

Creating a Stripe Climate Order reserves carbon removal, deducts the total from your Stripe balance and tracks the order through delivery. Calculate the amount using the latest Climate Product price.

- Create the order after the customer pays the invoice or completes Checkout payment, or after a successful top-up from your linked bank account. The bank account must allow Stripe debits and have sufficient funds. Sending an invoice finalizes it and can make certain fields unalterable.
- The Checkout example checks for a paid Session and Climate Product metadata on both completion and delayed payment success. In production, create orders offline and handle duplicate events. Check the Dashboard to confirm order creation.

On November 7, 2026, the Checkout example handled only `checkout.session.completed` and checked `session.metadata.climate_product` alone (lines 448–458). On December 29, 2026, it also handles `checkout.session.async_payment_succeeded` and requires `session.payment_status === 'paid'` alongside the metadata in both cases (lines 464–475). Both guides already instructed readers to wait for Checkout payment completion, create orders offline in production and handle duplicate events (November lines 219–223, December lines 235–239). December also adds Dashboard API key directions to library setup (November lines 13–157, December lines 13–173).

Evidence — [[raw/stripe-climate-orders-quickstart-2026-12-29|Accept carbon removal payments, December 29]] · December 29, 2026, lines 179–199, 203–245, 303–305 and 445–486.

Related — [[stripe]] · [[stripe-climate]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Climate Orders quickstart

The November 7, 2026 guide attaches carbon-removal purchases to a payments integration. Fetch the applicable Climate Product price and calculate an amount. The guide says creating a Climate Order reserves the product, deducts the order amount from the Stripe balance, and tracks delivery (raw lines 159–169, 207–229). The direct fixture calls Climate Order Create with `metric_tons` and `product` (lines 429–436). See [[source-stripe-api-climate-order-create#Overview]] for the API contract.

### Payment and top-up paths

- **Invoice:** Create an invoice with `collection_method=send_invoice` and the Climate Product ID in metadata. Add the invoice item with the price and relevant customer identity. The guide supports Customer or customer-configured Account for the invoice-item association. Sending the invoice finalizes it, while the example creates the order from `invoice.paid` (lines 167–185, 215–217, 367–407, 437–447).
- **Checkout:** Put the Climate Product ID in Session metadata, supply public return URLs, and redirect to the returned hosted Checkout URL. The prose calls for order creation after payment completes. The sample handles `checkout.session.completed` and checks the metadata without inspecting `payment_status` or showing a delayed-payment success branch. See [[source-stripe-checkout-fulfillment#Key Takeaways]] for payment verification (lines 187–201, 219–223, 332–366, 448–458).
- **Bank top-up:** Create a top-up carrying the Climate Product ID in metadata. The linked account must allow Stripe debits and have funds available. Create the order after `topup.succeeded` (lines 203–205, 225–229, 408–428, 459–469).

### Order handling and verification

The three event examples use `amount`, `currency`, and the metadata-derived `product`. The guide calls for moving order creation to an offline process and handling duplicate events in production. Its snippets do not give a complete deduplication implementation. Return-page query values select a customer message. The Dashboard step tells readers to verify order creation, while [[source-stripe-api-climate-order#Order events]] describes separate delivery events. The examples leave actual creation and delivery unverified (lines 211–229, 247–249, 287–300, 437–473).

## Related Pages

- [[stripe]] and [[stripe-index#Climate Orders and products]] — provider and Climate Orders navigation.
- [[source-stripe-api-climate-order#Order events]] and [[source-stripe-api-climate-order-create#Overview]] — event catalog and order-create contract.
- [[source-stripe-checkout-fulfillment#Key Takeaways]] — Checkout payment-status and fulfillment handling.

## Raw Sources

- [[raw/stripe-climate-orders-quickstart-2026-12-29|December 29, 2026 · Accept carbon removal payments]]

- [[raw/stripe-climate-orders-quickstart-2026-11-07|Climate Orders quickstart, 2026-11-07]]
