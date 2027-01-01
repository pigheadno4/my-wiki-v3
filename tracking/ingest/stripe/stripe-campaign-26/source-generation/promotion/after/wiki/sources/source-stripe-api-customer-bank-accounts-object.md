---
title: "Stripe — Customer Bank Account object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_bank_accounts/object"
raw_files:
  - "stripe-api-customer-bank-accounts-object-2026-11-07.md"
tags: [stripe, bank-accounts, ach, payouts, connect, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference describes the `bank_account` object. The expandable `customer` identifies an associated Customer. The separate nullable, expandable `account` field is available only when the object is returned as an External Account and `controller.is_controller` is true. The response fixture shows a Customer-linked US bank account with `status: new` (raw lines 9–26, 28–37, 63–70).

- [[raw/stripe-changelog-2015-10-01-accounts-specify-additional-fields-bank-accounts-2026-11-07]] — October 2015 archived replacement of the `fields_needed` value `bank_account` with `external_account`.

- [[raw/stripe-changelog-2016-02-19-renames-name-field-bank-accounts-account-holder-name-2026-11-07]] — 2016-02-19 historical Stripe API note. Renames the name field on Bank Accounts to account_holder_name.

## Customer bank account verification

The general bank-account status description uses `new` before activity or validation, and `validated` when Stripe can determine that the account exists. That validation does not always run. Successful customer bank account verification gives `verified`; failed verification, including failed microdeposits, gives `verification_failed`. A tokenized account number can expire or be revoked. The reference says a bank account with `tokenized_account_number_deactivated` needs reverification before it can continue to be used for money movement (raw lines 87–88).

- [[raw/stripe-changelog-2014-09-08-bank-accounts-include-status-enum-2026-11-07]] — 2014-09-08 historical Stripe API change. Bank Accounts now include a status enum that replace multiple fields.

- [[raw/stripe-changelog-2014-09-08-2026-11-07]] — Historical 2014-09-08 release navigator and linked change notes.

## External Account payouts and remediation

External Accounts have their own status list: `new`, `errored`, `verification_failed`, and `tokenized_account_number_deactivated`. A failed payout sets `errored` and stops scheduled payouts until bank details are updated. In the US and India, failure to verify the bank-account owner sets `verification_failed`. The reference says other validations do not run on these payout-only accounts (raw line 90).

- [[source-stripe-api-financial-connections-accounts-object#November 2025 Clover tokenized account number lifecycle]] — 2025-11-17.clover reference. Tokenized account number deactivation as an External Bank Account payout status.

For payout creation, pass a `method` from the bank account's `available_payout_methods` set. `default_for_currency` describes the default **External Account** for that currency (raw lines 48–52, 66–67). Raw lines 39–85 also locate account type, fingerprint, routing number, metadata, and outstanding or future requirements.

- [[source-stripe-api-cards-object#January 2018 Connect fingerprint scope]] — Separate January 2018 platform view of legacy Card and Bank Account fingerprints.

## Related

- [[stripe-ach-direct-debit]] — Customer bank account payments and verification
- [[source-stripe-ach-migrate-bank-accounts]] — saved Customer BankAccount migration routes
- [[stripe-payouts#Supported Bank Account Types]] — bank account and card payout destinations

## Raw Sources

- [[raw/stripe-api-customer-bank-accounts-object-2026-11-07|2026-11-07 Customer Bank Account object API reference]]
