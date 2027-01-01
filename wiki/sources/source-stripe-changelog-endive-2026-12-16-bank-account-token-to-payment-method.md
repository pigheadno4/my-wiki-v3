---
title: "Stripe — Makes us_bank_account.token parameter generally available"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-ach-direct-debit]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/bank-account-token-to-payment-method"
raw_files:
  - "stripe-changelog-endive-2026-12-16-bank-account-token-to-payment-method-2026-12-29.md"
---

## December 29, 2026 · Makes us_bank_account.token parameter generally available

Integrators can create a `us_bank_account` payment method from a bank account token obtained through manual entry in a Financial Connections Session. Stripe’s December 16, 2026 Endive changelog documents general availability of `us_bank_account.token` for API version `2026-12-16.endive`.

- Pass `us_bank_account.token` when creating a PaymentMethod. For PaymentIntent and SetupIntent creation, confirmation or update, pass `payment_method_data.us_bank_account.token`.
- The same nested field applies to test ConfirmationToken creation. Treasury for platforms v1 OutboundPayment creation uses `destination_payment_method_data.us_bank_account.token`.
- Check the API version in Workbench. Upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` with direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The SDK upgrade instructions give a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-bank-account-token-to-payment-method-2026-12-29|Makes us_bank_account.token parameter generally available, December 29]] · What’s new and Impact, lines 7–13. Changes, REST API and SDK tables, lines 15–63. Upgrade, lines 65–153.

## Related

[[stripe]] · [[stripe-ach-direct-debit]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-bank-account-token-to-payment-method-2026-12-29|December 29, 2026 · Makes us_bank_account.token parameter generally available]]

