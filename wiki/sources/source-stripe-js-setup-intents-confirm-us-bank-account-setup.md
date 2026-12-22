---
title: "Stripe — Confirm an ACH Direct Debit setup"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_us_bank_account_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-us-bank-account-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## Overview

The November 7, 2026 Stripe.js reference documents `stripe.confirmUsBankAccountSetup` for recording a customer’s authorization for future ACH Direct Debit payments. Confirmation requires the SetupIntent’s client secret and an attached PaymentMethod. Stripe recommends `stripe.collectBankAccountForSetup` for automatic collection and attachment.

## Key takeaways and detail locators

- **Confirm an ACH Direct Debit setup, L7–22** — The `data` argument is optional. To reuse an existing PaymentMethod, pass its ID as `data.payment_method`. For manually collected bank details, pass an object instead.
- **with self collected bank account information → Data argument properties, L49–57** — `payment_method.billing_details.name` is required. First and last names must each contain at least two characters. Providing `email` allows the customer to receive ACH Direct Debit mandate and microdeposit emails.
- **with self collected bank account information → Data argument properties, L58–67** — `payment_method.us_bank_account` covers the account number, routing number, account holder type (individual or company) and account type. The reference describes account types as “checkings or savings” and gives “checking” as the default when omitted.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-us-bank-account-setup-2026-11-07|js/setup_intents/confirm_us_bank_account_setup · 2026-11-07]]
