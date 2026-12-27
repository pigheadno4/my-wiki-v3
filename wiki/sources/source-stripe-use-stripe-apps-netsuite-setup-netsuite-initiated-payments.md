---
title: "Stripe — Set up NetSuite-initiated payment workflows"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/setup/netsuite-initiated-payments"
raw_files:
  - "stripe-use-stripe-apps-netsuite-setup-netsuite-initiated-payments-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite (SCN) created Stripe charges from NetSuite transactions and synchronized payment records back to NetSuite. It covered payment pages, deferred capture, Auto Pay and Triggered Payments, including their setup and validation. The full SCN integration included refunds, disputes and deposit automation. The guide separately identified a limited free version of the invoice and sales order payment page. (L5–L9, L23–L27, L39–L45, L60–L77, L99–L127)

## Key takeaways and detail locators

- Initial setup required installing the SCN Stripe app, connecting it to NetSuite and configuring general settings and workflows. The guide directed existing SuiteSync users to separate migration instructions. (L9–L19)
- Each workflow required an existing NetSuite customer record. SCN automated Stripe customer matching or creation. The workflows could run alongside one another, all used deposit automation and most applied payments automatically by default. Currency configuration was required when NetSuite had multiple currencies enabled. (L23–L37)
- Setup checks included applicable General settings, especially Stripe-to-NetSuite customer synchronization controls, required account mapping and minimum field mapping. (L49–L52, L68–L70, L85–L88, L113–L117)
- The standard invoice or sales order page offered a Pay Now button on a transaction PDF or email. Payment created a customer payment applied to an invoice or a customer deposit linked to a sales order. The in-app wizard provided setup and testing instructions. (L45–L56)
- The authorization-only sales order page deferred capture until the configured criteria for the order or resulting invoice were met. Setup required enabling sales order pages in the wizard, installing the Stripe Connector Add-ons bundle and configuring Payment Linker’s authorize-only workflow. Testing covered both the page wizard and Payment Linker capture validation. (L60–L77)
- The customer balance page supported a statement payment button or a unique link requiring no login. Payments were unapplied by default. Field mapping could instead apply them to the oldest open receivable. Testing required at least one open customer invoice, checking Checkout branding and payment methods, confirming the amount could be lowered, paying with a Stripe test method and verifying both systems’ records. (L81–L97)
- Auto Pay charged previously saved Stripe payment methods for outstanding invoice or sales order balances. A configurable saved search selected transactions as often as every 15 minutes. Triggered Payments allowed manual or programmatic initiation through a script or workflow. Both required installing and configuring Stripe Connector Add-ons, SuiteBundle ID `502910`. (L105–L117)
- For Auto Pay and Triggered Payments tests, the guide called for deploying the NetSuite script, meeting customer matching and saved payment method requirements, creating a qualifying transaction and copying applicable Stripe IDs into NetSuite. After a single or scheduled run, testers checked both systems’ payment records, transaction status, amount due and payment association. Failure checks included the transaction’s `Memo` field and the Auto Pay success and failure saved searches under Stripe > Add-ons. (L119–L127)

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-setup-netsuite-initiated-payments-2026-11-07|use-stripe-apps/netsuite/setup/netsuite-initiated-payments · 2026-11-07]]
