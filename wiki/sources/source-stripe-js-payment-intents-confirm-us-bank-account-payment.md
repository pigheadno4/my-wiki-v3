---
title: "Stripe — Confirm an ACH Direct Debit payment"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-ach-direct-debit]
canonical_url: "https://docs.stripe.com/js/payment_intents/confirm_us_bank_account_payment"
raw_files:
  - "stripe-js-payment-intents-confirm-us-bank-account-payment-2026-12-29.md"
  - "stripe-js-payment-intents-confirm-us-bank-account-payment-2026-11-07.md"
---

## December 29, 2026 · Confirm an ACH Direct Debit payment

For manually collected ACH Direct Debit details, Stripe.js documents `checking` and `savings` as the values of `data.payment_method.us_bank_account.account_type`, with `checking` as the default. Use `stripe.confirmUsBankAccountPayment` to record the customer’s authorization for a PaymentIntent.

Confirmation requires the PaymentIntent’s client secret and an attached PaymentMethod. Stripe recommends `stripe.collectBankAccountForPayment` for automatic collection and attachment. The optional `data.payment_method` can instead supply an existing PaymentMethod ID or manually collected details. For manual collection, `billing_details.name` is required, with at least two characters each for the first and last names. Providing `billing_details.email` lets the customer receive mandate and microdeposit emails.

On November 7, 2026, lines 66–67 listed “checkings or savings” but gave “checking” as the default. On December 29, 2026, lines 66–67 explicitly list `checking` and `savings`, retaining `checking` as the default. This resolves the spelling discrepancy for integrations supplying the account type. The edit does not establish a change in runtime validation.

Evidence — [[raw/stripe-js-payment-intents-confirm-us-bank-account-payment-2026-12-29|Confirm an ACH Direct Debit payment, December 29]] · Confirm an ACH Direct Debit payment, lines 7–22 and 24–43. See with self collected bank account information, lines 45–67, especially lines 51–57 and 66–67.

## Related

[[stripe]] · [[stripe-ach-direct-debit]]

## Raw Sources

- [[raw/stripe-js-payment-intents-confirm-us-bank-account-payment-2026-12-29|December 29, 2026 · Confirm an ACH Direct Debit payment]]

- [[raw/stripe-js-payment-intents-confirm-us-bank-account-payment-2026-11-07|Previous November 7 capture for comparison]]

