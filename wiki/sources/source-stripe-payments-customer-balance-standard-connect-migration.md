---
title: "Stripe — Deprecated Standard Connect migration from ACH Credit Transfers to USD Bank Transfers"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/standard-connect-migration"
raw_files:
  - "stripe-payments-customer-balance-standard-connect-migration-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 capture documents a deprecated migration for platforms using ACH Credit Transfers with direct charges on Standard connected accounts. It describes running both integrations during migration, checking that customers retain their bank details and coordinating the final rollout with Stripe. The guide identifies [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md) as its successor.

## Key takeaways and detail locators

- The guide identifies Standard Connect through enabled Standard accounts in live mode. Direct charges are created on the connected account using `Stripe-Account`, with proceeds less Stripe fees available in that account’s balance. Other Connect configurations fall outside this guide (L38–53).
- Before migration, existing connected users could not request Bank Transfers through the Dashboard. Users who had already used Bank Transfers with at least one customer could not connect to the platform. The guide describes retaining existing customer bank details during migration (L27–36).
- The platform was to build the new integration alongside the legacy one, test with a sandbox Standard connected account and migrate all existing ACH Credit Transfer customers of its connected accounts (L55–61).
- The guide describes Accounts v2 as generally available for Connect users and in public preview for other users. Preview participants must specify a preview version. The account creation examples use `2026-10-28.preview`. For customer-configured Accounts, the activation instructions specify an Account ID instead of a Customer ID. The legacy invoice and subscription examples use `customer_account` for Accounts v2 and `customer` for Customers v1 (L69–104, L118, L172–207, L209–309, L323).
- The guide says sandbox creation of `customer_balance` PaymentIntents, invoices and subscriptions always succeeds. For live direct charges, the connected account itself must have activated Bank Transfers. The platform must check activation before creating those objects on the connected account. The examples allow a legacy fallback when inactive. Sandbox creation establishes neither live eligibility nor successful payment (L108–159, L317–353, L365–403).
- For Sources, save the attached Source’s `ach_credit_transfer` bank details, create and confirm the connected account’s bank transfer PaymentIntent, then compare the saved details with Cash balance in the customer’s Dashboard record (L106–112, L162–166).
- For Invoicing or Billing, record the legacy invoice’s bank details from its PDF or hosted page. For a subscription, wait for the first invoice to be generated and finalized. Compare those details with the new bank transfer invoice after testing (L209–235, L311–319, L405–407).
- After production deployment and successful live traffic, the guide asks platforms to [contact Stripe](mailto:usd-bank-transfers-connect-platforms@stripe.com). It describes Stripe verifying the integration, lifting restrictions and activating Bank Transfers for all connected accounts before the platform retires legacy support (L409–411).

> [!warning] Contradiction
> The deprecation notice says existing ACH Credit Transfer integrations must migrate to the Payment Methods API and announces planned removal of Sources support for local payment methods. The older guidance says legacy use can continue without new functionality and describes fallback to it. No removal date is given (L9–17, L25–36, L114, L319). The PaymentIntent prose names `bank_transfer_payments`, while its code and the Billing instructions use `us_bank_transfer_payments`. The guide leaves the capability name unresolved (L114, L127–133, L319, L332–338, L368–373).

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-standard-connect-migration-2026-11-07|payments/customer-balance/standard-connect-migration · 2026-11-07]]
