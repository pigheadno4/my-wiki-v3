---
title: "Stripe — Pay with a Link balance"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-agentic-commerce]
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/balance-and-approval-policies"
raw_files:
  - "stripe-agentic-commerce-agents-link-agent-wallet-balance-and-approval-policies-2026-12-29.md"
---

## December 29, 2026 · Pay with a Link balance

Stripe’s Link Agent Wallet guide explains how an AI agent can spend a customer’s funded Link balance without individual approval when the purchase falls within the customer’s policy for that OAuth client. It also covers manual approval and payment recovery for paid Mercator tools.

- The guide covers customers in US states except New York. The agent needs a registered OAuth client and the customer’s access token. Account spend limits still apply.
- Check the available balance and per-purchase threshold in minor units. A policy lookup returning 404 means the customer has no policy for this agent. Send the setup URL only if `eligible_for_balance` is `true`, then recheck both settings after the customer returns.
- Create the balance spend request with `use_approval_policy: true`. On `retry_without_delegated_approval`, omit that flag and retry with `request_approval: true` and a new idempotency key to request customer approval.
- For an uncertain Mercator payment, reuse the same request body, idempotency key and credential. Reconcile the first payment before creating another spend request.

Evidence — [[raw/stripe-agentic-commerce-agents-link-agent-wallet-balance-and-approval-policies-2026-12-29|Pay with a Link balance, December 29]] · December 29, 2026, lines 19–39 for OAuth scope, eligibility and payment flow, lines 52–83 for SDK initialization and balance checks, lines 85–105 for setup and verification, lines 107–125 for spend requests and manual approval, and lines 129–190 for the Mercator example and payment recovery.

## Related

[[stripe]] · [[stripe-agentic-commerce]]

## Raw Sources

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-balance-and-approval-policies-2026-12-29|December 29, 2026 · Pay with a Link balance]]

