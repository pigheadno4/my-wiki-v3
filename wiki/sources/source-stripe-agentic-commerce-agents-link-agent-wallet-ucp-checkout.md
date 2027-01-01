---
title: "Stripe — Enable in-agent shopping with Link CLI and Universal Commerce Protocol gateway"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-link-cli]
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/ucp-checkout"
raw_files:
  - "stripe-agentic-commerce-agents-link-agent-wallet-ucp-checkout-2026-12-29.md"
---

## December 29, 2026 · Enable in-agent shopping with Link CLI and Universal Commerce Protocol gateway

Stripe’s December 29, 2026 guide describes how invited developers can use Link CLI 1.7.1 or later with the private-preview Universal Commerce Protocol (UCP) gateway to let customers shop within an agent. Participating sellers must share their catalogs with Stripe and support UCP checkout.

- Using the service constitutes agreement to the Stripe Agentic Commerce Agent Services terms. Run `link-cli auth login` and ask the customer to approve the Link connection. Registering an OAuth client for branded approval prompts is optional.
- Use `--test` for sample catalog searches only. All checkout commands use live mode. Create checkout with the selected variant’s `profile_id` as `--business` and `merchant_sku` as the line-item ID.
- Save the checkout ID and inspect seller `messages` and `fulfillment`. If you omit `--buyer` and `--fulfillment`, Link uses saved contact details and the complete default shipping address when available. Include every item and quantity to retain in each update. Select any required shipping options from the latest response.
- Once checkout is `ready_for_complete`, create a shared payment token spend request using the latest final total in minor units, checkout currency, seller profile ID as `--network-id` and at least 100 characters of purchase context. Show the customer `approval_url` and poll for approval.
- After customer approval, complete checkout with the approved spend request ID, original checkout ID and same business. Link submits the token. Retrieve the checkout to check its final status.

Evidence — [[raw/stripe-agentic-commerce-agents-link-agent-wallet-ucp-checkout-2026-12-29|Enable in-agent shopping with Link CLI and Universal Commerce Protocol gateway, December 29]] · December 29, 2026 capture, lines 5–20 for seller eligibility, preview access and setup, 22–48 for the agent and Link sequence, 50–58 for sample catalog search and live checkout commands, 148–166 and 207–263 for checkout creation and fulfillment corrections, 274–293 for payment approval and 295–310 for completion and final status retrieval.

## Related

[[stripe]] · [[stripe-link-cli]]

## Raw Sources

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-ucp-checkout-2026-12-29|December 29, 2026 · Enable in-agent shopping with Link CLI and Universal Commerce Protocol gateway]]

