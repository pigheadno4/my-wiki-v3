---
title: "Stripe — Adds the Outbound Payments, Payout Intents, and Recipient Verifications APIs for programmatic outbound flows"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/outbound-flows-api-support"
raw_files:
  - "stripe-changelog-endive-2026-10-28-outbound-flows-api-support-2026-12-29.md"
---

## December 29, 2026 · Adds the Outbound Payments, Payout Intents, and Recipient Verifications APIs for programmatic outbound flows

Stripe’s `2026-10-28.endive` release adds `Payout Intents`, `Outbound Payments` and `Recipient Verifications` to Money Management API v2. Senders can plan payouts, verify recipients before sending funds and track payments through webhooks.

- `Payout Intents` support estimated fee and FX rate previews, scheduling and a confirmation step before funds move. `Outbound Payments` send funds from a financial account you own to another party’s payout method.
- `Recipient Verifications` support Confirmation of Payee for UK domestic payouts and Verification of Payee for intra-EU payouts.
- Check the API version in Workbench. Upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The language-specific SDK instructions describe a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-outbound-flows-api-support-2026-12-29|Adds the Outbound Payments, Payout Intents, and Recipient Verifications APIs for programmatic outbound flows, December 29]] · What’s new and Impact, lines 7–21. Changes, REST API resources, endpoints, events and errors, lines 25–48, and SDK tables, lines 50–222. Upgrade, REST API, lines 226–235, and language-specific instructions, lines 237–312.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-outbound-flows-api-support-2026-12-29|December 29, 2026 · Adds the Outbound Payments, Payout Intents, and Recipient Verifications APIs for programmatic outbound flows]]

