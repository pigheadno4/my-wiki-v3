---
title: "Stripe — Adapter for SAP Digital Payments add-on"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/sap-digital-payments"
raw_files:
  - "stripe-use-stripe-apps-sap-digital-payments-2026-11-07.md"
tags: [stripe, app-integrations]
---

## Overview

The November 7, 2026 guide described the certified Stripe Adapter for SAP Digital Payments add-on (DPA), its setup for SAP S/4HANA, payment and reconciliation workflows, and the external payment processes supported by the V2 adapter.

## Key takeaways and detail locators

- The adapter worked with Payment Elements and supported more than 40 payment methods. SAP S/4HANA Private or Public Cloud required no additional configuration for compatibility. Installation still required installing and configuring DPA directly from SAP, then onboarding the DPA tenant on the Stripe app. L9–L17
- For online orders placed through e-commerce platforms or an ERP, DPA automated payment authorization, capture and reconciliation. Businesses could optionally store default payment methods for SAP business partners to enable transactions without customer action. L21–L25
- For orders managed outside SAP, DPA reconciled external payments with SAP Accounting. For payments authorized outside SAP through e-commerce, a customer portal or a terminal, DPA linked SAP fulfillment to payment capture. L27–L29
- The guide distinguished external payments made through external channels, bank debits or redirects from card payments. Direct capture charged the payer’s account without prior authorization. Manual capture required authorization before charging the account. L33–L35
- The V2 adapter’s listed processes covered external payment direct capture, separate authorization and capture, authorization, settlement, refunds, preparation for authorization or direct capture, and digital payment advice. L37–L46
- The adapter was free, with no setup, monthly or other adapter fees. New Stripe users had to create a Stripe account separately from installing the extension. SAP charged for DPA usage. L48–L50

## Related

- [[stripe]]
- [[stripe-app-integrations]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-sap-digital-payments-2026-11-07|use-stripe-apps/sap-digital-payments · 2026-11-07]]
