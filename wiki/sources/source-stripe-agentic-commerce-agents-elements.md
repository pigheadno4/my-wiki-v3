---
title: "Stripe — Collect cards for agentic tokens with Elements"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-agentic-commerce]
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/elements"
raw_files:
  - "stripe-agentic-commerce-agents-elements-2026-12-29.md"
---

## December 29, 2026 · Collect cards for agentic tokens with Elements

Agent platforms using Elements with the Intents APIs can collect and save a Visa or Mastercard through a SetupIntent without charging the customer. After successful setup and server-side validation, the platform uses the saved PaymentMethod to enroll the card for agentic tokens.

- Complete the agentic token prerequisites, use a Customer on the agent platform’s Stripe account and collect consent to save and reuse the card. Checkout Sessions integrations have a separate guide.
- Create a SetupIntent on the server with `customer` and `allowed_payment_method_types: ['card']`. Send its `client_secret` to the browser and retain its ID against the customer on the server.
- Block `american_express` and `discover_global_network` in Elements and disable Link because its cards bypass the filter. Apple Pay merchant tokens are unsupported for shared payment tokens (SPTs), so skip merchant token request options.
- Call `stripe.confirmSetup` with Elements and a `return_url`. Stripe handles any required authentication. On the server, verify that the SetupIntent belongs to the expected Customer and has status `succeeded`. Retrieve its PaymentMethod and verify the same Customer, `type` of `card` and `card.brand` of `visa` or `mastercard` before creating an SPT.
- Use the verified PaymentMethod ID for enrollment, provide mandate details and handle customer verification if required.

Evidence — [[raw/stripe-agentic-commerce-agents-elements-2026-12-29|Collect cards for agentic tokens with Elements, December 29]] · December 29, 2026 capture, lines 7–20 for integration scope and prerequisites, 22–33 for server-side SetupIntent creation, 35–57 for Payment Element restrictions, 59–76 for setup confirmation, 78–84 for server-side validation and enrollment, and 86–90 for positive and rejection tests.

## Related

[[stripe]] · [[stripe-agentic-commerce]]

## Raw Sources

- [[raw/stripe-agentic-commerce-agents-elements-2026-12-29|December 29, 2026 · Collect cards for agentic tokens with Elements]]

