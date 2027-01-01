---
title: "Stripe — Deprecated migration from Sources-based SEPA Credit Transfer to EUR bank transfers"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/migrating-from-sepa-credit-transfer"
raw_files:
  - "stripe-payments-customer-balance-migrating-from-sepa-credit-transfer-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 snapshot preserves a deprecated guide to migrating Sources-based SEPA Credit Transfer customers to EUR bank transfers. Stripe superseded the guide with its Payment Intents and Payment Methods API migration documentation. The historical guide describes customer cash balance conversion and replacement virtual bank accounts, but gives conflicting instructions about transfers to old accounts.

## Key takeaways and detail locators

- Stripe required users of local payment methods through the deprecated Sources API to migrate to the Payment Methods API. It planned to disable support and provide further information by email, without specifying an end date. The superseding guide is [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md). (L5–23)
- The guide directs merchants to migrate only customers actively paying by bank transfer. Stripe would clean up inactive customers’ Credit Transfer Sources later. Replacement virtual bank account numbers (VBANs) count toward allocation limits, and merchants must communicate the new destination to customers. (L25–33)
- Activating bank transfers automatically enables cash balance support on Customer objects. For customers without attached Credit Transfer Sources, Stripe provisions a new virtual account number. For those with attached Sources, Stripe consumes the Credit Transfer Source and moves its full remaining amount into the customer’s cash balance. (L48–53)
- Individual customer migration occurs automatically after a funding instructions request, confirmation of a `customer_balance` PaymentIntent, or creation of an invoice or subscription using bank transfers. Simulating a funding transaction is an additional trigger in sandboxes. The guide recommends the funding instructions request when upgrading an integration. (L54–58)
- The comparison lists PaymentIntents, cash balance funding, partially automated refunds and local VBANs in supported countries for Bank Transfers. Its international wire support entry applies to this historical comparison and does not resolve the bank transfer overview’s conflicting cross-border guidance. (L35–46)
- Separate implementation guides cover Invoicing or Billing, direct Sources integrations without Invoicing or Billing, and Connect platforms using Standard connected accounts. The comparison and sandbox trigger also link to hosted Checkout, Elements and direct API testing documentation. (L39–40, L58, L61–71)

> [!warning] Contradiction
> The customer impact section says Stripe rejects transfers to dormant SEPA Credit Transfer VBANs without redirecting funds or notifying the merchant (L27). The customer migration section says new transfers to the Source bank account appear in cash balance (L53) and guarantees future credit to the correct customer for funds sent to the virtual account (L59). The guide does not reconcile these statements or establish when the old account stops accepting funds.

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-migrating-from-sepa-credit-transfer-2026-11-07|payments/customer-balance/migrating-from-sepa-credit-transfer · 2026-11-07]]
