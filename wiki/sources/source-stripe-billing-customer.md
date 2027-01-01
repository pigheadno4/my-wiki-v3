---
title: "Stripe Billing Customers"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/customer"
raw_files:
  - "stripe-billing-customer-2026-12-29.md"
  - "stripe-billing-customer-2026-11-07.md"
tags: [stripe, billing, customers, invoices, currencies]
---

## December 29, 2026 · Customers

Stripe Billing can bill the same Customer in other currencies, but that Customer can’t have two active subscriptions in different currencies. The default currency remains permanently fixed once assigned or when an invoice, invoice item or credit balance is created.

- Create a `Customer` before creating a subscription in the v1 flow. The guide also describes customer-configured Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users (lines 13–15, 59–71 and 149–155).
- Stripe collects payments through payment methods. Customer invoice balance credits reduce the amount to collect and are distinct from billing credit grants and cash balances. Credit and debit adjustments apply to future invoices (lines 107–109 and 170–172).
- Use `tax_exempt` values `none`, `exempt` and `reverse` for normal taxation, exemption and explicit reverse charge respectively. Stripe Tax can automatically apply reverse charge to a taxable customer based on the tax ID and jurisdictions involved (lines 131–143).

On November 7, 2026, the guide called Customers single-currency and directed businesses to create a Customer per currency (lines 107–116 and 167–169). On December 29, 2026, it directs businesses to multi-currency customers while retaining the default currency lock and ruling out two active subscriptions in different currencies for one Customer (lines 107–113 and 178–180). It also separates invoice credits from payment methods, explains automatic reverse charge for taxable customers and adds Global Payouts to the Accounts v2 general availability statement (November 7 lines 13–15, 109–112, 128–132 and 159–161, December 29 lines 13–15, 109, 125–143 and 170–172).

Evidence — [[raw/stripe-billing-customer-2026-12-29|Customers, December 29]] · Payment, lines 107–113, and Set the currency for a customer, lines 178–180. See Choose a customer’s tax status, lines 131–143, for reverse charge.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-customer-2026-12-29|December 29, 2026 · Customers]]

- [[raw/stripe-billing-customer-2026-11-07|Stripe guide captured November 7, 2026]]
