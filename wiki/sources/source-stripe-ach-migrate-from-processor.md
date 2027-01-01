---
title: "Stripe: Migrate ACH Bank Accounts from Another Processor"
type: source
date_ingested: 2026-05-02
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/ach-direct-debit/migrating-from-another-processor"
raw_files:
  - "stripe-payments-ach-direct-debit-migrating-from-another-processor-2026-11-07.md"
  - "stripe-ach-migrate-from-processor-2025.md"
tags: [stripe, ach, us-bank-account, migration, processor, setup-intent, verification-skip]
date_updated: 2026-12-20
---

## November 2026 · payments/ach-direct-debit/migrating-from-another-processor

The November 7, 2026 guide describes how to migrate verified bank accounts previously used for ACH Direct Debit with another processor through the Payment Methods API. The business and Stripe share responsibility for maintaining proof of debit authorization and bank account verification. Stripe can coordinate the import, or the business can migrate each account with a SetupIntent after Stripe enables a temporary verification bypass.

- **Request a data migration with Stripe** — Select ACH on the intake form. Stripe works with the business and its current processor to import the data, then supplies a CSV or JSON file mapping old customer IDs to imported Stripe object IDs.
- **Manually migrate bank accounts from another payment processor**, L21–26 — Ask Stripe support for the temporary verification bypass and explain how the business collects customer authorization and verifies bank accounts. Wait for Stripe to enable the option before proceeding.
- **Manually migrate bank accounts from another payment processor**, L26–29 — Associate each bank account with a new or existing customer-configured Account or Customer. Create and confirm one `SetupIntent` per bank account using the saved bank details and the original debit authorization date. Confirmation indicates the customer intends to use the payment method and attempts to initiate steps with real-world side effects.
- **Accounts v2** and **Customers v1** — The examples use `customer_account` and `customer`, respectively. Both illustrate `verification_method=skip` for `us_bank_account` and offline mandate acceptance with the original authorization timestamp in `accepted_at`.
- **Customers v1**, closing instruction after the example — Store the `PaymentMethod` ID from the response for future payments. You can also retrieve it by listing the customer’s PaymentMethods.

See [[stripe-ach-direct-debit]].

> [!info] Earlier evidence
> The sections below retain the 2026-05-02 guide and its original scope. The November update above comes from [a separate URL](https://docs.stripe.com/payments/ach-direct-debit/migrating-from-another-processor).

## Summary

Guide for migrating verified ACH bank accounts from another payment processor to Stripe. Two options: Stripe-managed migration or self-service manual migration.

## Key Details

**Stripe-managed**: submit intake form; Stripe coordinates with old processor; provides CSV/JSON mapping of old→new IDs.

**Manual migration**: contact Stripe support to enable `verification_method: 'skip'` capability. Then create confirmed SetupIntent with:
- Raw bank details (`routing_number`, `account_number`, `account_holder_type`)
- `mandate_data.customer_acceptance.type: 'offline'` with original authorization timestamp
- `verification_method: 'skip'`

Store resulting PaymentMethod ID for future payments.

- [[source-stripe-get-started-data-migrations-payment-method-imports#November 2026 Stripe payment method imports]] — Managed payment-method import requirements and method-specific mappings.

## Related

- [[stripe]]

## Raw Sources
- [[raw/stripe-payments-ach-direct-debit-migrating-from-another-processor-2026-11-07|payments/ach-direct-debit/migrating-from-another-processor · 2026-11-07]]

- [[stripe-ach-migrate-from-processor-2025]] — verbatim webpage content
