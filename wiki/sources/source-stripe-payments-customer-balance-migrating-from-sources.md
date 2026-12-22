---
title: "Stripe — Migrating Sources-based ACH Credit Transfers to USD Bank Transfers (deprecated)"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/migrating-from-sources"
raw_files:
  - "stripe-payments-customer-balance-migrating-from-sources-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 capture of this deprecated guide documents how Stripe described migrating Sources-based ACH Credit Transfers to USD Bank Transfers, including customer cash balances and continuity of virtual account numbers. The guide was superseded by [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md).

## Key takeaways and detail locators

- Stripe required Sources users handling ACH Credit Transfers to migrate to the Payment Methods API. The guide announced plans to withdraw support and gave no completion date. It said funds sent to outdated accounts without migration would automatically return to the sender. (L9–17, L23–29)
- The comparison moves payment handling from Sources to PaymentIntents and incoming funds from the Source to the customer’s cash balance. It describes refunds as partially automated and lists Checkout, Payment Element and dynamic payment method support. (L31–42)
- Activating bank transfers enabled cash balances on Customer objects. Stripe provisioned a new virtual account number for a customer without attached Credit Transfer Sources. For a customer with an attached Source, Stripe consumed the Source, moved its full remaining amount to the cash balance and kept the existing virtual account number for future transfers. (L45–50)
- Individual migration triggers included requesting Customer Balance Funding Instructions, confirming a `customer_balance` PaymentIntent, or creating an invoice or subscription using bank transfers. Simulating a funding transaction was a sandbox-only trigger. Stripe recommended the funding instructions route for integration upgrades. (L50–54)
- Once migration finished, the customer could no longer be deleted. The guide guaranteed that future transfers to the virtual account would reach that customer’s cash balance. (L55)
- Separate guides cover Connect platforms using Standard connected accounts and merchants using Invoicing or Billing. The direct integration heading mentions Sources and Charges, but the linked instructions explicitly address Sources users. (L57–67)

> [!warning] Contradiction
> The migration table says unreconciled bank transfer balances are returned to the customer (L43). The November 7 bank transfers overview describes a return attempt after more than 75 days and a sweep to the merchant’s Stripe balance if Stripe cannot determine bank account details by 90 days. A customer return is therefore conditional.

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-migrating-from-sources-2026-11-07|payments/customer-balance/migrating-from-sources · 2026-11-07]]
