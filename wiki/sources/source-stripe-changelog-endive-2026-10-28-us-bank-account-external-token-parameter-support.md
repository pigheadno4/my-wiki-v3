---
title: "Stripe — Adds Plaid processor tokens for ACH Direct Debit payment methods"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-ach-direct-debit]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/us-bank-account-external-token-parameter-support"
raw_files:
  - "stripe-changelog-endive-2026-10-28-us-bank-account-external-token-parameter-support-2026-12-29.md"
---

## December 29, 2026 · Adds Plaid processor tokens for ACH Direct Debit payment methods

Stripe’s October 28, 2026 preview release documents how integrations can pass a Plaid processor token to create a verified ACH Direct Debit payment method. Stripe retrieves and verifies the bank account details from Plaid before creating the `us_bank_account` payment method.

- On `2026-10-28.preview`, set `us_bank_account.external_token.type` to `plaid_processor_token` and supply the token in `us_bank_account.external_token.plaid_processor_token` when creating a PaymentMethod. For PaymentIntent and SetupIntent creation, confirmation or update, nest `us_bank_account` under `payment_method_data`.
- The REST change table also lists ConfirmationToken test-helper creation and Treasury OutboundPayment creation. The latter uses `destination_payment_method_data.us_bank_account`.
- Check the API version in Workbench. Upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if used. The language-specific upgrade instructions give a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-us-bank-account-external-token-parameter-support-2026-12-29|Adds Plaid processor tokens for ACH Direct Debit payment methods, December 29]] · What’s new, lines 9–13. Impact, line 17. Changes, REST API line 25 and SDK tables lines 27–67. Upgrade, REST API lines 71–80 and language-specific instructions lines 82–157.

## Related

[[stripe]] · [[stripe-ach-direct-debit]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-us-bank-account-external-token-parameter-support-2026-12-29|December 29, 2026 · Adds Plaid processor tokens for ACH Direct Debit payment methods]]

