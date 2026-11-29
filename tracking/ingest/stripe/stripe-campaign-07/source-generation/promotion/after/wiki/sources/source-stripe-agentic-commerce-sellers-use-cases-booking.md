---
title: "Stripe — Service Bookings and Payments from Agents"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/sellers/use-cases/booking"
raw_files:
  - "stripe-agentic-commerce-sellers-use-cases-booking-2026-11-07.md"
tags: [stripe, agentic-commerce, booking, mcp, ucp, shared-payment-token]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes accepting agent bookings and payments through a seller’s existing API or MCP server. The seller needs a Stripe account and profile, plus a structured booking interface. Stripe specifies no mandatory endpoint names, tool names or payload schema. An agent partner can impose additional requirements (raw lines 9–28).

## Booking and payment flow

- Expose operations for searching availability, creating, retrieving, modifying, completing and canceling bookings. Use stable slot and booking identifiers. Return structured recoverable errors, such as a `409 slot_unavailable` in the guide’s example, so the agent can search again (raw lines 50–158).
- Before payment completion, return supported handlers, the final amount/currency and credential expiry. The guide states a maximum expiry of 180 days from issuance. It recommends the [[ucp|UCP]] handler specification while allowing provider or bespoke handlers. The handler and booking payloads are examples.
- Link Agent Wallet supplies either an SPT or a card credential for this flow (raw lines 160–164). An agent obtains a customer-approved credential and supplies the booking ID, handler ID, instrument type and credential. Process it, then return the booking and payment result. A Stripe [[stripe-shared-payment-tokens|SPT]] is scoped to the seller’s Stripe profile. The PaymentIntent example uses `payment_method_data[shared_payment_granted_token]` and `confirm=true`, with header `2026-09-30.preview`. For SPT resolution with another processor, the guide directs sellers to Stripe to discuss access. For a Stripe-tokenized card, use the Payment Intents API. If the seller’s or processor’s handler encrypted the credential, decrypt and process it according to that handler (raw lines 285–287). See raw lines 166–324 for the handler and booking examples.

## Retries and testing

For the seller booking interface, the guide recommends using an `Idempotency-Key`: repeat the original response for the same key and payload, return HTTP 409 if the payload differs, and keep records for at least 24 hours. This is guidance for the seller’s interface (raw lines 326–330).

A sandbox test helper can grant scoped test SPTs without an agent. The guide directs the seller to verify both the PaymentIntent outcome and the signed `shared_payment.granted_token.deactivated` event. Its live test uses a one-time SPT from the seller’s own Link account and charges the selected method (raw lines 332–348).

## Related

- [[stripe-agentic-commerce]] covers the other seller and agent-commerce paths.
- [[source-stripe-shared-payment-tokens]] covers the separate SPT model.

## Raw Sources

- [[raw/stripe-agentic-commerce-sellers-use-cases-booking-2026-11-07|Stripe service booking guide, captured November 7, 2026]]
