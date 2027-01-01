---
title: "Stripe — Service Bookings and Payments from Agents"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/sellers/use-cases/booking"
raw_files:
  - "stripe-agentic-commerce-sellers-use-cases-booking-2026-12-29.md"
  - "stripe-agentic-commerce-sellers-use-cases-booking-2026-11-07.md"
tags: [stripe, agentic-commerce, booking, mcp, ucp, shared-payment-token]
---

## December 29, 2026 · Accept service bookings and payments from agents

Service businesses can support agents through existing website checkout flows, booking APIs or MCP tools. With Link enabled, customers can authorize payments through Link Agent Wallet. In the typical wallet flow, the agent passes the approved credential to the business, which processes payment and confirms the booking.

- For direct integrations, return supported handlers, the final amount, currency and credential expiry before checkout completes. Agents can set expiry up to 365 days after issuance for non-recurring credentials or 5 years for recurring credentials, subject to country restrictions.
- Accept a Shared Payment Token (SPT) scoped to your Stripe profile or a tokenized card if you don’t accept SPTs. For third-party SPT resolution, contact your Stripe representative about availability and access requirements. In the sandbox SPT test, verify `PaymentIntent` success and receipt of the `shared_payment.granted_token.deactivated` event, and verify the webhook signature. The live SPT test charges the selected payment method.

November 7, 2026 listed a Stripe account and profile plus a booking API or MCP server as prerequisites and gave a single 180-day expiry maximum after issuance (lines 19–28, 168). December 29, 2026 adds a website route and distinguishes agent-set maxima of 365 days for non-recurring credentials and 5 years for recurring credentials after issuance, subject to country restrictions (lines 11–30, 198). Both retain the handler disclosure and payment result instructions (November lines 168, 228 and December lines 198, 258). December omits November’s explicit retry and minimum 24-hour retention guidance while retaining example idempotency headers (November lines 250, 297, 326–330 and December lines 280, 327, 360–364).

Evidence — [[raw/stripe-agentic-commerce-sellers-use-cases-booking-2026-12-29|Accept service bookings and payments from agents, December 29]] · December 29, 2026 lines 11–47, 69–89, 190–200, 256–276, 315–323 and 362–378.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-agentic-commerce-sellers-use-cases-booking-2026-12-29|December 29, 2026 · Accept service bookings and payments from agents]]

- [[raw/stripe-agentic-commerce-sellers-use-cases-booking-2026-11-07|Stripe service booking guide, captured November 7, 2026]]
