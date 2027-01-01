---
title: "Stripe — Deprecated EUR Bank Transfers migration guide for Standard Connect accounts"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/sepa-ct-connect-migration"
raw_files:
  - "stripe-payments-customer-balance-sepa-ct-connect-migration-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 capture documents a deprecated migration from legacy SEPA Credit Transfers to EUR Bank Transfers for platforms using direct charges on Standard connected accounts. Stripe identifies the [Payment Intents and Payment Methods migration guide](https://docs.stripe.com/payments/payment-methods/transitioning.md) as its replacement.

## Key takeaways and detail locators

- Stripe had deprecated the Sources API and planned to end support for local payment methods. The guide required migration of those methods to the Payment Methods API without specifying an end date. Its opening warning refers to ACH Credit Transfers and USD Bank Transfer despite the EUR scope. (L5–25)
- The guide identifies Standard Connect through enabled Standard accounts in live mode. Direct charges are created on the connected account using its ID in `Stripe-Account`, with proceeds after Stripe fees available in that account’s balance. Other Connect configurations fall outside this procedure. (L36–48)
- If the platform had not migrated, connected users upgrading a customer could have both a legacy SEPA virtual bank account number (VBAN) and an EU Bank Transfers VBAN. Users interacting directly with end customers through PaymentIntents and PaymentMethods or Billing were responsible for communicating the change. After migration, the platform had to notify existing users of their new bank details. The guide mentions handling accidental transfers to old accounts without specifying the outcome. (L27–34)
- The platform could build both integrations side by side. The sandbox procedure creates a test Standard account and customer, attaches a SEPA Credit Transfer Source, saves its `sepa_credit_transfer` details and creates and confirms a bank transfer PaymentIntent. Source creation, attachment and PaymentIntent creation require the connected account’s `Stripe-Account` header. (L50–60, L89–105)
- The guide describes Accounts v2 as generally available for Connect and in public preview for other users. Preview participants must specify a preview version. The example uses `2026-10-28.preview` and also shows a Customers v1 alternative. For activation checks involving a customer-configured Account, the guide specifies the Account ID in place of the Customer ID. (L62–97, L109–111)
- The guide says sandbox `customer_balance` PaymentIntent creation always succeeds. Live direct charges require the connected account itself to activate Bank Transfers. Before creating the PaymentIntent, the platform must check `sepa_bank_transfer_payments`. The guide describes a possible legacy fallback when inactive, without establishing its current availability. The Python example lacks a comma between arguments at L133–134 and does not demonstrate successful execution. (L107–145)
- After testing, the platform verifies migration by checking that the customer’s Dashboard **EUR Cash balance** bank details differ from the saved Source details. After production deployment and successful live traffic, the guide directs platforms to `usd-bank-transfers-connect-platforms@stripe.com` for verification and any necessary connected-account cleanup. (L148–158)

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-sepa-ct-connect-migration-2026-11-07|payments/customer-balance/sepa-ct-connect-migration · 2026-11-07]]
