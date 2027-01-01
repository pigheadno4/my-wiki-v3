---
title: "Stripe Connector for NetSuite"
type: concept
category: technology
tags: [stripe, netsuite, accounting]
---

## Overview

The Stripe Connector for NetSuite automates accounting workflows that reconcile Stripe activity in NetSuite. Start with the connector overview for setup and testing. For an existing SuiteSync deployment, use the migration guides.

## Sources

- [[source-stripe-use-stripe-apps-netsuite-configure-app]] — Full SCN configuration guide covering account and field mappings, sandbox payment and deposit tests, and production onboarding.
- [[source-stripe-use-stripe-apps-netsuite-configure-taxes]] — Connector tax configuration guide covering calculation responsibilities, NetSuite invoice representation, reporting limits and custom Stripe Billing tax items.

> [!warning] Contradiction
> The guide’s rounding example contains an arithmetic discrepancy (L94), and its credit note wording leaves the affected tax representation unclear (L98). See [[source-stripe-use-stripe-apps-netsuite-configure-taxes]].

- [[source-stripe-use-stripe-apps-netsuite-field-mappings]] — Connector for NetSuite configuration guide covering static defaults, dynamic field mappings, required fields and customer entity ID overrides.

> [!warning] Contradiction
> The guide said the connector used the Stripe customer ID for uniqueness but advised users to choose a different unique ID (L68–L76). See [[source-stripe-use-stripe-apps-netsuite-field-mappings]].

- [[source-stripe-use-stripe-apps-netsuite-migration-get-started]] — SuiteSync migration guide covering the April 2027 deadline, account-specific setup, sandbox testing, bundle compatibility and coordinated live cutover.
- [[source-stripe-use-stripe-apps-netsuite-multiple-subsidiaries]] — Configuration guide for mapping Stripe accounts to NetSuite subsidiaries and selecting accounts across payment workflows.
- [[source-stripe-use-stripe-apps-netsuite-onboarding]] — Onboarding preparation guide for NetSuite connector testing, user and partner access, Billing prerequisites, and notification preferences.
- [[source-stripe-use-stripe-apps-netsuite-overview]] — Connector for NetSuite overview covering onboarding, release testing, security, accounting workflows and the free payment-link version’s lack of data sync.
- [[source-stripe-use-stripe-apps-netsuite-stripe-connector-add-ons]] — NetSuite installation guide for the Stripe Connector Add-ons bundle, per-account API secrets and key validation before workflow installation.
- [[source-stripe-use-stripe-apps-netsuite-stripe-prices-coupons-netsuite]] — Connector configuration guide for mapping Stripe prices and coupons to NetSuite items, including matching precedence, discount accounting and account-edit restrictions.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-use-stripe-apps-netsuite-custom-payment-application|custom payment application guide]] (L77) and [[source-stripe-use-stripe-apps-netsuite-stripe-prices-coupons-netsuite|prices and coupons guide]] (L48, L54) say price matching overrides `netsuite_service_sale_item_id` on a price. The latter also rules out metadata for one-time prices. The [[source-stripe-use-stripe-apps-netsuite-setup-invoice-automation|Invoice Automation setup guide]] (L180–L185) describes metadata links for both recurring and one-time prices and gives them priority over dynamic linking. The captures leave precedence and one-time metadata support unresolved where these workflows overlap.


## Related

- [[stripe-app-integrations]]
- [[stripe-netsuite-payments]]
- [[stripe-netsuite-reconciliation]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-use-stripe-apps-netsuite-sales-order-payment-page#December 29, 2026 · NetSuite sales order payment page|NetSuite sales order payment page]] — Stripe Connector for NetSuite sales order payment guide covering full payment on open orders, the free link’s stopping point, deposit sync and separate capture of authorize-only holds.

- [[source-stripe-use-stripe-apps-netsuite-migration-get-started#December 29, 2026 · Migrate from SuiteSync to the Stripe Connector for NetSuite|Migrate from SuiteSync to the Stripe Connector for NetSuite]] — SuiteSync migration guide covering the April 13, 2027 deadline, NetSuite access token application selection and coordinated live cutover.
