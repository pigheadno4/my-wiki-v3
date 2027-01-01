---
title: "Stripe — Set up Stripe-initiated payments in Stripe Connector for NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/setup/stripe-initiated-payments"
raw_files:
  - "stripe-use-stripe-apps-netsuite-setup-stripe-initiated-payments-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 guide described how Stripe Connector for NetSuite (SCN) synchronized charges from native Stripe accounts to NetSuite. It covered choosing and testing a stand-alone payment workflow or applying payments to NetSuite transactions through Payment Linker or custom metadata mapping. Charge synchronization was the minimum requirement for Deposit automation (L5–L23, L37–L49, L98–L118, L146–L164).

## Key takeaways and detail locators

- Before setup, the guide required installing the SCN Stripe App, connecting it to NetSuite and configuring general settings and workflows. It directed SuiteSync users to separate migration instructions. Each workflow required Stripe-to-NetSuite customer synchronization controls, required account mappings and minimum field mappings. Currency configuration was required if NetSuite had multiple currencies enabled (L9–L14, L31–L35, L55–L58, L82–L88, L124–L126, L159–L162).
- For stand-alone payments, the default created an unapplied NetSuite customer payment for each Stripe payment. The alternative created a one-line invoice for the payment total, then created and applied a customer payment to close the invoice and post the payment to an income account. Stand-alone synchronization supported webhook events, allowlisting or denylisting (L37–L53, L69–L75).
- Leaving the optional item linking fields blank created and reused one global item for all invoices in that workflow. Dynamic linking to existing NetSuite items required exact matching values in the configured Stripe charge and NetSuite item fields. The guide did not specify what happened on a mismatch (L69, L77–L80).
- To test either stand-alone option, the guide instructed users to submit a payment in the Stripe Dashboard test environment and verify the NetSuite payment and customer matching or creation. For invoices, users also checked payment application and the invoice item, supplying the matching Stripe field value when testing dynamic linking (L60–L65, L90–L96).
- Transaction workflows could run concurrently for different integration processes. Allowlisting was most common, but running a Stripe invoice workflow simultaneously in the same Stripe account required denylisting (L98–L106).
- All three Payment Linker workflows required installing and configuring Stripe Connector Add-ons, `SuiteBundle ID 502910`. When a separate system captured payment up front, SCN created a customer payment applied to a separately created NetSuite invoice or a customer deposit associated with a separately created sales order. When the external system created a Stripe PaymentIntent for authorization, SCN created and applied the customer payment to the resulting invoice after the sales order was billed (L110–L126).
- For automated Payment Linker tests, users deployed the NetSuite script and started a website order that initiated record creation in both systems. For manual tests, users copied the Dashboard test payment’s `Payment ID` into `Stripe Associated Charge ID` on a NetSuite transaction meeting the saved search criteria. Both procedures called for running the single event deployment or waiting for the scheduled deployment, then verifying records in both systems (L128–L144).
- For systems incompatible with Payment Linker, custom metadata mapping could create NetSuite payment records and apply them to invoices or sales orders, or link existing NetSuite payment records to Stripe payments. Linking also supported user-created unapplied customer deposits or cash sales for Deposit automation reconciliation (L146–L158).
- Metadata setup called for selecting keys and process flows, setting metadata on the chosen Stripe objects at the appropriate time through a script or third-party plugin, and enabling the applicable allowlist or denylist. The guide tested both workflows with Stripe API charges carrying metadata for the corresponding NetSuite test records (L154–L164).

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-setup-stripe-initiated-payments-2026-11-07|use-stripe-apps/netsuite/setup/stripe-initiated-payments · 2026-11-07]]
