---
title: "Stripe — Makes Terminal server-driven surcharging available in public preview"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/terminal-server-driven-surcharging-preview"
raw_files:
  - "stripe-changelog-endive-2026-12-16-terminal-server-driven-surcharging-preview-2026-12-29.md"
---

## December 29, 2026 · Makes Terminal server-driven surcharging available in public preview

Stripe’s December 16, 2026 release note describes the move from private to public preview for Terminal server-driven surcharging in API version `2026-12-16.preview`. Integrations can provide a surcharge notice during card collection, check the collected payment method’s eligibility and maximum surcharge, then configure the amount and consent at confirmation.

- During card collection, use `collect_config.surcharge_notice` to provide a notice. After collection, check the Reader’s `action.collect_payment_method.surcharge.status` and `action.collect_payment_method.surcharge.maximum_amount` before setting the surcharge.
- Private-preview integrations should replace `confirm_config.amount_surcharge` with `confirm_config.surcharge.amount` when confirming the PaymentIntent. Configure consent with `confirm_config.surcharge.consent`.
- With surcharge data present, the Reader reports currency in `action.collect_payment_method.currency` or `action.confirm_payment_intent.currency` after the corresponding action. The `terminal.reader.action_updated` and `terminal.reader.action_succeeded` events also include it. If the PaymentIntent belongs to a connected account, retrieve the PaymentIntent separately for currency.
- Adoption is optional. To try the preview, use the corresponding preview SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-terminal-server-driven-surcharging-preview-2026-12-29|Makes Terminal server-driven surcharging available in public preview, December 29]] · What’s new, lines 9–18. Impact, lines 22–29. Changes, lines 31–103. Upgrade, lines 105–193.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-terminal-server-driven-surcharging-preview-2026-12-29|December 29, 2026 · Makes Terminal server-driven surcharging available in public preview]]

