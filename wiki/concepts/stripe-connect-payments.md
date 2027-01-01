---
title: "Stripe Connect Payments"
type: concept
category: technology
tags: [stripe, stripe-connect-payments]
---

## Overview

For marketplace destination charges, Stripe Connect lets a platform create a charge on its own account and direct some or all of the funds to a connected account. See [[source-stripe-connect-marketplace-tasks-accept-payment-destination-charges#December 29, 2026 · Accept a payment using destination charges|Accept a payment using destination charges]].

Stripe Connect lets SaaS platforms charge connected accounts a share of each payment as an application fee. See [[source-stripe-connect-saas-tasks-app-fees#December 29, 2026 · Collect application fees|Collect application fees]].

## December 2026 documentation

- [[source-stripe-connect-charges#December 29, 2026 · Share payment methods across multiple accounts for direct charges|Share payment methods across multiple accounts for direct charges]] — Clone saved Stripe Connect platform payment methods for one-time and recurring direct charges and check when the platform must recreate e-mandates on connected accounts.
- [[source-stripe-connect-integrate-billing-connect#December 29, 2026 · SaaS platform quickstart|SaaS platform quickstart]] — December 29, 2026 Connect SaaS quickstart for hosted Checkout, direct shopper payments, one-time and subscription application fees, and separate platform billing.
- [[source-stripe-connect-disputes#December 29, 2026 · Handle refunds and disputes|Handle refunds and disputes]] — Handle refunds and disputes for Stripe Connect SaaS direct charges, including platform refunds of application fees on disputed payments.
- [[source-stripe-balance-pay#December 29, 2026 · Charge SaaS fees to your connected accounts|Charge SaaS fees to your connected accounts]] — Charge connected accounts recurring SaaS fees with Stripe Billing and compare the `2025-04-30.preview` custom Stripe balance and embedded Checkout examples, including failure handling for balance-funded subscriptions.

- [[source-stripe-connect-accept-payments#December 29, 2026 · Accept payments with Connect|Accept payments with Connect]] — Choose a Stripe Connect charge type by who charges the customer and where funds go, then check the merchant of record for payment method setup and negative balance responsibility for disputes.

- [[source-stripe-connect-charges#December 29, 2026 · Understand how charges work in a Connect integration|Understand how charges work in a Connect integration]] — Compare Stripe Connect charge types to choose how to transfer funds and check regional restrictions and insufficient-balance refund outcomes.

- [[source-stripe-connect-saas-tasks-app-fees#December 29, 2026 · Collect application fees|Collect application fees]] — Collect Stripe Connect SaaS application fees per transaction and check eligibility before deferring collection under the gross settlement private preview.

- [[source-stripe-connect-marketplace-tasks-accept-payment-destination-charges#December 29, 2026 · Accept a payment using destination charges|Accept a payment using destination charges]] — Use Stripe-hosted Checkout for marketplace destination charges and check when the platform must set `on_behalf_of` for a connected account.
