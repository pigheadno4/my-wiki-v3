---
title: "Stripe — Handle retail orders from agents"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/checkout/orders"
raw_files:
  - "stripe-agentic-commerce-sellers-use-cases-retail-checkout-orders-2026-11-07.md"
tags: [stripe, agentic-commerce, retail, fulfillment, manual-capture, refunds, disputes]
---

## Summary

The November 7, 2026 capture describes order operations for the Stripe-managed agentic retail checkout. When an agent completes an order, Stripe sends `checkout.session.completed` to the seller's endpoint. Verify its signature before using it. The guide also lists Dashboard monitoring and batch processing. See [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout]] for the fulfillment workflow (raw lines 7–9).

## Capture

Immediate capture is the default described in this guide. To capture later, set manual capture in the Dashboard's Agentic commerce settings. The capture example calls `POST /v1/payment_intents/{PAYMENTINTENT_ID}/capture` (raw lines 11–18). See [[source-stripe-auth-and-capture]] for general authorization windows and capture rules. The historical [[source-stripe-agentic-commerce-for-sellers|May seller integration guide]] remains available separately.

## Refunds and disputes

For cancellation through the seller's website or customer service after checkout succeeds, the guide directs the seller to initiate a refund. It says existing Checkout Sessions API and Payment Intents API refund flows carry over to agentic checkouts. It points to Dashboard Transactions for managing refunds and disputes, the Refunds API for programmatic refund handling, and Stripe's dispute response guide for responses (raw lines 20–22). See [[source-stripe-refunds]] for payment-state-specific rules, including PaymentIntent cancellation.

## Related Pages

- [[stripe]]
- [[stripe-agentic-commerce]]

## Raw Sources

- [[raw/stripe-agentic-commerce-sellers-use-cases-retail-checkout-orders-2026-11-07|Handle orders from agents, captured 2026-11-07]]
