---
title: "Stripe — Deprecated automatic migration from ACH Credit Transfers to Bank Transfers"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/ach-ct-automigration"
raw_files:
  - "stripe-payments-customer-balance-ach-ct-automigration-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 capture of this deprecated guide describes automatic migration to USD Bank Transfers for accounts processing ACH Credit Transfers through invoices or subscriptions. Stripe separately required ACH Credit Transfer integrations to migrate to the Payment Methods API and superseded this guide with [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md) (L9–26).

## Key takeaways and detail locators

- Customers kept their existing bank account instructions and hosted invoice page or PDF layout. Open invoices and subscriptions with ACH Credit Transfer enabled switched to Bank Transfers. Stripe changed invoice defaults only for accounts that already enabled ACH Credit Transfer by default (L28–32, L104–111).
- Stripe replaced the linked ACH Credit Transfer method with USD Cash Balance and moved unreconciled funds into the customer’s cash balance. The old method became unusable. Merchants could use **Charge customer** with **Cash Balance** even for old ACH invoices without Bank Transfers enabled (L62, L91–102).
- Reconciliation first checked the invoice reference, then searched for an exact amount across one to five invoices. Without an exact match, Stripe funded as many invoices in full as possible, prioritizing the oldest due invoices (L113–124).
- The guide described an automatic refund attempt after 75 days of unreconciled cash balance. If the refund failed, Stripe held the funds for another 15 days before sweeping them to the merchant’s Stripe balance at day 90. Missing customer bank details were one example of failure (L152–165).
- After migration, ACH Credit Transfer events stopped for `source.transaction.created`, `source.chargeable`, `customer.source.created` and `source.refund_attributes_required`. Stripe advised checking dependencies, including installed apps and plugins, and contacting support if workflows relied on those events (L169–180).
- The guide described Stripe rewriting explicit `ach_credit_transfer` entries in invoice and subscription creation requests to `customer_balance` on the resulting objects. Stripe also replaced the old value in historical subscriptions that explicitly included it. The Accounts v2 and Customers v1 examples illustrate the migration and do not establish current API compatibility (L182–186, L188–282, L284–332).
- Stripe advised contacting support if code expected `ach_credit_transfer` in Invoice or Subscription `payment_settings.payment_method_types` or PaymentIntent `payment_method_types`. Detaching the old Sources could leave `Customer.default_source` as `null` in place of a `src_` ID (L334–340).
- The historical opt-out required contacting support for a manual migration deadline. It did not allow continued use of ACH Credit Transfers or establish that opting out remains available (L342–344).

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-ach-ct-automigration-2026-11-07|payments/customer-balance/ach-ct-automigration · 2026-11-07]]
