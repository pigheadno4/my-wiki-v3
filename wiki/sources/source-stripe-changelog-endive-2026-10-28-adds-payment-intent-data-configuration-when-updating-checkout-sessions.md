---
title: "Stripe — Adds payment intent data configuration when updating Checkout Sessions"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/adds-payment-intent-data-configuration-when-updating-checkout-sessions"
raw_files:
  - "stripe-changelog-endive-2026-10-28-adds-payment-intent-data-configuration-when-updating-checkout-sessions-2026-12-29.md"
---

## December 29, 2026 · Adds payment intent data configuration when updating Checkout Sessions

Stripe’s `2026-10-28.endive` release adds `payment_intent_data` to Checkout Session updates for active Sessions with `mode=payment` and `ui_mode=elements`. Integrations can configure selected PaymentIntent fields after Session creation and before payment confirmation.

- Supported fields are `description`, `metadata`, `setup_future_usage`, `statement_descriptor` and `statement_descriptor_suffix`. Stripe applies their values when it creates the PaymentIntent at confirmation time and omits them from the Checkout Session response.
- When changing `setup_future_usage`, wrap the Session update in `runServerUpdate` on the client and await it before continuing payment to keep the payment method list and terms synchronized.
- To adopt this release, check the API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK upgrade instructions describe a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-adds-payment-intent-data-configuration-when-updating-checkout-sessions-2026-12-29|Adds payment intent data configuration when updating Checkout Sessions, December 29]] · What’s new, lines 9–13. Impact, line 17. Changes, lines 21–67. Upgrade, lines 69–157.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-adds-payment-intent-data-configuration-when-updating-checkout-sessions-2026-12-29|December 29, 2026 · Adds payment intent data configuration when updating Checkout Sessions]]

