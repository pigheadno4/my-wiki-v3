---
title: "Stripe — Accept one-time payments from agents"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-agentic-commerce]
canonical_url: "https://docs.stripe.com/agentic-commerce/sellers/one-time-payments"
raw_files:
  - "stripe-agentic-commerce-sellers-one-time-payments-2026-12-29.md"
---

## December 29, 2026 · Accept one-time payments from agents

Stripe’s December 29, 2026 seller guide explains how to use an existing Payment Intents integration to accept a single agent-initiated purchase through an API or MCP server. The seller receives a purchase-specific Shared Payment Token (SPT), creates and confirms a PaymentIntent on its server and returns the payment result to the agent.

- Agents use the seller’s Stripe profile ID to grant SPTs. The seller passes the token in `payment_method_data[shared_payment_granted_token]` with `confirm=true`. The examples use `Stripe-Version: 2026-09-30.preview`.
- Use a restricted key with Payment Intents write permission. Store it in an environment variable or secrets manager and keep it out of code.
- On confirmation, Stripe creates a new PaymentMethod from the customer’s original payment method and assigns its ID to `payment_method`. Handle `requires_action` through the usual customer authentication flow.
- Verify the signature before acting on `shared_payment.granted_token.deactivated`, which signals that access to the SPT has ended. Live-mode tests charge the selected payment method.

Evidence — [[raw/stripe-agentic-commerce-sellers-one-time-payments-2026-12-29|Accept one-time payments from agents, December 29]] · Lines 5–20 cover seller prerequisites and purchase scope. Lines 22–80 give API and MCP examples. Lines 82–98 cover server credentials, the preview request and PaymentMethod creation. Lines 100–106 cover payment outcomes and token deactivation. Lines 108–124 distinguish sandbox and live-mode testing.

## Related

[[stripe]] · [[stripe-agentic-commerce]]

## Raw Sources

- [[raw/stripe-agentic-commerce-sellers-one-time-payments-2026-12-29|December 29, 2026 · Accept one-time payments from agents]]

