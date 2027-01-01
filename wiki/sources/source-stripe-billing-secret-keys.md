---
title: "Stripe — Use a Stripe API key with Metronome"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-api-keys]
canonical_url: "https://docs.stripe.com/billing/secret-keys"
raw_files:
  - "stripe-billing-secret-keys-2026-12-29.md"
---

## December 29, 2026 · Use a Stripe API key with Metronome

For a new Metronome account, use your Stripe sandbox secret key as a bearer token to authenticate Metronome API requests. The first request automatically creates a Metronome account linked to your Stripe account without separate signup or another API token.

- If your company already has a Metronome account, contact Metronome support before using a Stripe secret key.
- A sandbox secret key (`sk_test_...`) grants full sandbox API access. Restricted keys (`rk_test_...` and `rk_live_...`) are unsupported. Store the secret key in an environment variable or secrets manager and keep it out of code.
- Before activation, a live secret key (`sk_live_...`) can only list production customers. All other production requests return `403`. Open the Metronome app in the Stripe Dashboard, choose a plan and activate the account, then use your live secret key for production requests.
- Skip account creation when completing the billing integration. Configure pricing, customers, usage reporting and payment collection.

Evidence — [[raw/stripe-billing-secret-keys-2026-12-29|Use a Stripe API key with Metronome, December 29]] · Lines 7–14 cover automatic account creation and eligibility. Lines 16–25 identify supported keys and environment access. Lines 27–43 show bearer authentication, secret storage and the first customer-list response. Lines 45–55 cover activation, production restrictions and remaining billing setup.

## Related

[[stripe]] · [[stripe-api-keys]]

## Raw Sources

- [[raw/stripe-billing-secret-keys-2026-12-29|December 29, 2026 · Use a Stripe API key with Metronome]]

