---
title: "Stripe — Adds support for account funding transactions on PaymentIntents"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-account-funding-transactions]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/account-funding-transactions-on-payment-intents"
raw_files:
  - "stripe-changelog-endive-2026-12-16-account-funding-transactions-on-payment-intents-2026-12-29.md"
---

## December 29, 2026 · Adds support for account funding transactions on PaymentIntents

Stripe’s `2026-12-16.preview` release documents how eligible businesses can request card-funded account transfers through `PaymentIntents` alongside regular payments on the same account. After processing, the `Charge` shows whether the card network treated the payment as account funding or a standard purchase.

- The public preview requires eligibility, an access request and completed onboarding. Additional compliance and regulatory requirements apply.
- When creating a `PaymentIntent`, set `payment_details.money_services.transaction_type` to `account_funding` and supply the sender and recipient details required by the card networks. For crypto purchases, `payment_method_options.card.payment_details.money_services.account_funding.digital_asset_category` is optional.
- Check the API version in Workbench. Upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-12-16.preview`. Upgrade webhook endpoint API versions and test the integration, including Connect if used. The language-specific instructions list beta SDK versions and a 72-hour rollback window after the Workbench API upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-account-funding-transactions-on-payment-intents-2026-12-29|Adds support for account funding transactions on PaymentIntents, December 29]] · What’s new, lines 9–15. Impact, line 19. Changes, lines 23–85. Upgrade, REST API lines 89–98 and language-specific SDK instructions lines 100–175.

## Related

[[stripe]] · [[stripe-account-funding-transactions]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-account-funding-transactions-on-payment-intents-2026-12-29|December 29, 2026 · Adds support for account funding transactions on PaymentIntents]]

