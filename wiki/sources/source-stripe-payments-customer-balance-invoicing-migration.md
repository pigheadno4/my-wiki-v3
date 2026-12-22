---
title: "Stripe — Migrating from ACH Credit Transfers to USD bank transfers with Invoicing or Billing (deprecated)"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/invoicing-migration"
raw_files:
  - "stripe-payments-customer-balance-invoicing-migration-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 capture preserves a deprecated migration guide for Invoicing and Billing integrations using legacy ACH Credit Transfers. It describes how to identify affected integrations, verify that a customer's bank details remain unchanged and roll out USD bank transfers. Stripe superseded this guide with its Payment Intents and Payment Methods APIs migration guide.

## Key takeaways and detail locators

- Stripe deprecated the Sources API and announced plans to remove support for local payment methods. The guide directs ACH Credit Transfer users to [migrate to the Payment Methods API](https://docs.stripe.com/payments/payment-methods/transitioning.md). It does not establish that removal had occurred or that legacy access remains available. (L9–19)
- For Dashboard integrations and API requests without explicit payment method types, the legacy indicator was the ACH Credit Transfer toggle in Invoice Template Settings. For explicit API requests, it was `ach_credit_transfer` in `payment_settings.payment_method_types`. The guide applies only to integrations using ACH Credit Transfers. (L21–34)
- The guide locates USD bank transfer activation in Payment methods settings and describes an optional single-customer test through the Dashboard or API. Its API examples cover customer-configured Accounts v2 and Customers v1. Accounts v2 was generally available for Connect users and in public preview for others. Preview participants needed a preview version, with `2026-10-28.preview` shown in the example. (L36–94)
- The test compares legacy and replacement invoice bank details for the **same customer** using the invoice PDF or hosted page. For subscriptions, the API procedure requires waiting for the first invoice to be generated and finalized. Billing test clocks can accelerate this step. Matching details establish the guide's customer migration check, without demonstrating payment execution. (L46–53, L94–196)
- After testing one customer in a sandbox, the guide describes attaching bank transfers to individual live invoices or subscriptions. For a broader rollout, it directs users to enable Bank transfers and disable ACH credit transfer in Invoice Template Settings. (L198–200)
- The optional check for Sources usage outside Billing examines request volume for Source update, creation, attachment, detachment and retrieval. If those endpoints generated no volume, the guide treated Sources as unused and directed users to create or retrieve funding instructions to display bank details before the customer's first payment. (L202–212)

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-invoicing-migration-2026-11-07|payments/customer-balance/invoicing-migration · 2026-11-07]]
