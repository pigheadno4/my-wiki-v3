---
title: "Stripe — Agentic tokens"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-agentic-commerce]
canonical_url: "https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens"
raw_files:
  - "stripe-agentic-commerce-concepts-agentic-tokens-2026-12-29.md"
---

## December 29, 2026 · Agentic tokens

Stripe’s December 29, 2026 private-preview guide describes how agent platforms create an issued Shared Payment Token (SPT) for a customer-approved purchase mandate. Resolving the SPT returns a platform-bound network token and a single-use cryptogram for the reserved amount.

- Select users must obtain preview access, set up a Stripe account and profile, and complete network enrollment with Stripe for token requestor IDs. Use the preview API version enabled for the account. The examples use `2026-12-16.preview`.
- Use a Visa or Mastercard through `issuing_card` or `payment_method`. Set a future `usage_limits[expires_at]` and provide `seller_details`, `customer_details` and `device_details` at creation or credential retrieval. Direct submission of raw card details requires contacting Stripe to provide a PCI Attestation of Compliance.
- If enrollment requires identity verification, handle `next_action` and retrieve the SPT to confirm `active` before resolving. Verify webhook signatures and retrieve the current SPT after status events.
- Resolve through `POST /v1/shared_payment/issued_tokens/:id/resolve`. Set `amount_reserved` to a positive integer in the smallest unit of the SPT currency. Omitting it reserves the entire remainder. Each resolve yields a fresh cryptogram. Reserving the full `max_amount` permanently deactivates the SPT.
- Never log credentials or expose them outside the payment flow. Revocation stops future resolves but leaves previously returned credentials and the underlying network token unaffected.
- Only `pm_card_visa` and `pm_card_mastercard` simulate agentic tokens in test mode. Stripe skips mandate-detail validation there, but send those fields anyway. Simulated credentials cannot be charged.

Evidence — [[raw/stripe-agentic-commerce-concepts-agentic-tokens-2026-12-29|Agentic tokens, December 29]] · December 29, 2026 capture, lines 7–47 for scope, prerequisites and enrollment, 49–92 for funding sources and mandate fields, 94–145 for creation and API version, 147–178 for verification, 180–231 for resolution and reservation limits, 233–276 for status, revocation, HTTP 400 errors and webhooks, and 278–310 for test-mode behavior.

## Related

[[stripe]] · [[stripe-agentic-commerce]]

## Raw Sources

- [[raw/stripe-agentic-commerce-concepts-agentic-tokens-2026-12-29|December 29, 2026 · Agentic tokens]]

