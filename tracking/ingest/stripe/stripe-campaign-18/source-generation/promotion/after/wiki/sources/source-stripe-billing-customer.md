---
title: "Stripe Billing Customers"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/customer"
raw_files:
  - "stripe-billing-customer-2026-11-07.md"
tags: [stripe, billing, customers, invoices, currencies]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Billing Customers guide covers Customers v1 as a store for billing profiles, payment methods, tax information, subscriptions and invoices. It presents customer-configured Accounts v2 as an alternative and describes that API as generally available for Connect users and in public preview for other Stripe users (raw lines 7–15).

## Customer profile and billing

For a minimal Billing profile, the guide recommends an email address, name and an internal customer reference in metadata. Dashboard creation instructions call for at least name and account email. The API example uses a Customer and an invoice default payment method. Consult the separate Create API for parameter requirements. Billing address, shipping address, ordered `preferred_locales`, invoice customization and tax settings have independent fields (raw lines 25–37, 59–105 and 118–132).

## Billing currency and balance

For this Customers v1 Billing path, the guide says the Customer’s recurring billing currency locks when it is explicitly set or when an invoice, invoice item or credit balance is created. It directs merchants billing one entity in multiple currencies to use a Customer for each currency (raw lines 107–116 and 167–169).

A Customer credit balance records credit and debit adjustments and applies the resulting balance to future invoices. See the separate balance guide for available credit and cash balance flows (raw lines 159–161). The Billing guide separately covers subscription setup, manual one-off invoices and tax IDs (raw lines 134–165).

## Related Pages

- [[stripe-subscriptions#Customer Models]] — Customers v1 and customer-configured Accounts v2.
- [[source-stripe-api-customers-object]] — Customers v1 object fields.
- [[source-stripe-api-customers-create]] — Customers v1 Create parameters.
- [[source-stripe-customer-balance]] — Invoice credit and the distinct cash balance.
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — Accounts v2 customer modeling.

## Raw Sources

- [[raw/stripe-billing-customer-2026-11-07|Stripe guide captured November 7, 2026]]
