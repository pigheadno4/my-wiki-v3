---
title: "Stripe — Adds Apple Pay as a supported payout method for Global Payouts"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-global-payouts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/apple-pay-global-payouts"
raw_files:
  - "stripe-changelog-endive-2026-11-18-apple-pay-global-payouts-2026-12-29.md"
---

## December 29, 2026 · Adds Apple Pay as a supported payout method for Global Payouts

Stripe’s `2026-11-18.preview` release documents Apple Pay as a payout method for receiving Global Payouts. Integrators can register the method through an Outbound Setup Intent and use its ID when creating a Payout Intent.

- Set `payout_method_data.type` to `apple_pay` on the Outbound Setup Intent. The resulting Payout Method’s `apple_pay` property includes card details such as the last four digits, expiration date, fingerprint and supported currencies.
- After setup, set the Payout Intent’s `to.payout_method` to the registered Payout Method ID.
- Check the API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, include `Stripe-Version: 2026-11-18.preview` in requests. Upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK instructions allow 72 hours to roll back the API version after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-apple-pay-global-payouts-2026-12-29|Adds Apple Pay as a supported payout method for Global Payouts, December 29]] · What’s new, lines 9–15. Changes, lines 17–89, covers REST and SDK fields. Upgrade, lines 91–179, lists REST instructions, SDK versions and rollback guidance.

## Related

[[stripe]] · [[stripe-global-payouts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-apple-pay-global-payouts-2026-12-29|December 29, 2026 · Adds Apple Pay as a supported payout method for Global Payouts]]

