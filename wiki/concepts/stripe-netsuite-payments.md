---
title: "Payment collection with Stripe and NetSuite"
type: concept
category: technology
tags: [stripe, netsuite, payments]
---

## Overview

Choose the workflow by where the payment starts and how it should be associated with an invoice or order. For payment matching, see the Payment Linker setup guide. Existing SuiteSync users should check the migration instructions first.

## Sources

- [[source-stripe-use-stripe-apps-netsuite-auto-pay-setup]] — Setup guide for NetSuite Auto Pay and Triggered Payments using Stripe Connector Add-ons bundle `502910` for invoices and sales orders.

> [!warning] Contradiction
> The guide gives conflicting instructions for the invoice card-reference input in Stripe Payment Method ID (L42, L160). See [[source-stripe-use-stripe-apps-netsuite-auto-pay-setup]].

- [[source-stripe-use-stripe-apps-netsuite-custom-payment-application]] — Custom payment application guide for NetSuite record matching, sync timing, single-line invoices from Stripe charges and payment add-ons.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-use-stripe-apps-netsuite-custom-payment-application|custom payment application guide]] (L77) and [[source-stripe-use-stripe-apps-netsuite-stripe-prices-coupons-netsuite|prices and coupons guide]] (L48, L54) say price matching overrides `netsuite_service_sale_item_id` on a price. The latter also rules out metadata for one-time prices. The [[source-stripe-use-stripe-apps-netsuite-setup-invoice-automation|Invoice Automation setup guide]] (L180–L185) describes metadata links for both recurring and one-time prices and gives them priority over dynamic linking. The captures leave precedence and one-time metadata support unresolved where these workflows overlap.

- [[source-stripe-use-stripe-apps-netsuite-customer-payment-page]] — NetSuite customer payment page guide covering balance payments, invoice allocation, page reuse, payment method consent and email receipts.

> [!warning] Contradiction
> The guide identified both customer creation and invoice creation as the trigger for generating the customer payment page link. See [[source-stripe-use-stripe-apps-netsuite-customer-payment-page]].

- [[source-stripe-use-stripe-apps-netsuite-customer-payment-page-setup]] — Customer Payment Page setup guide for single-account and multi-subsidiary NetSuite configurations, activation and Checkout link validation.
- [[source-stripe-use-stripe-apps-netsuite-invoice-automation]] — Guide to syncing Stripe Billing and Invoicing invoices into NetSuite, applying payments and reconciling refunds and settled deposits.
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-installation]] — Installation guide for self-serve NetSuite invoice payment links, including connector credentials, subsidiary account mapping and Checkout validation.
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-overview]] — Overview of the free NetSuite invoice payment link, Checkout flow, receipt options, currency rules and paid connector syncing.
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-payment-method-rules]] — Setup guide for payment method visibility rules on Stripe Connector for NetSuite invoice payment links.
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-page]] — NetSuite invoice payment page guide covering full-balance Checkout payments, optional payment method saving, deposit reconciliation and testing.
- [[source-stripe-use-stripe-apps-netsuite-netsuite-initiated-refunds-setup]] — Stripe Connector for NetSuite setup guide for initiating Stripe refunds from NetSuite credit memos, customer refunds and cash refunds.
- [[source-stripe-use-stripe-apps-netsuite-paid-out-of-band-setup]] — Stripe Connector for NetSuite setup guide for deploying and validating the Paid Out of Band workflow for invoices paid outside Stripe.
- [[source-stripe-use-stripe-apps-netsuite-payment-linker-setup]] — NetSuite Payment Linker setup guide covering up-front payment matching, authorization capture, deployment and testing.

> [!warning] Contradiction
> The Payment Linker guide’s invoice option lists the sales order as the payment destination at L182, while L35, L130 and L146 specify the invoice. See [[source-stripe-use-stripe-apps-netsuite-payment-linker-setup]].

- [[source-stripe-use-stripe-apps-netsuite-setup-invoice-automation]] — SCN Invoice Automation setup guide for Stripe Billing and Invoicing, covering NetSuite record synchronization, tax mappings, revenue recognition and out-of-band payments.
- [[source-stripe-use-stripe-apps-netsuite-setup-netsuite-initiated-payments]] — Setup and testing guide for NetSuite-initiated payment pages, deferred capture, Auto Pay and Triggered Payments with SCN.
- [[source-stripe-use-stripe-apps-netsuite-setup-stripe-initiated-payments]] — Stripe Connector for NetSuite setup and testing guide for Stripe-initiated stand-alone payments, Payment Linker and custom metadata mapping.

## Related

- [[stripe-netsuite]]
- [[stripe-netsuite-reconciliation]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-use-stripe-apps-netsuite-setup-invoice-automation#December 29, 2026 · Set up invoice automation|Set up invoice automation]] — Stripe Connector for NetSuite Invoice Automation setup for Stripe Billing and Invoicing, including customer invoice balance credits.
- [[source-stripe-use-stripe-apps-netsuite-customer-payment-page#December 29, 2026 · NetSuite customer payment page|NetSuite customer payment page]] — Stripe Connector for NetSuite customer payment page guide covering balance payments, URL generation and reuse, invoice allocation and payment method consent.
- [[source-stripe-use-stripe-apps-netsuite-customer-payment-page-setup#December 29, 2026 · Set up the NetSuite Customer Payment Page|Set up the NetSuite Customer Payment Page]] — Stripe Connector for NetSuite Customer Payment Page setup guide covering GUID backfill, single-account and multi-subsidiary formulas, activation and Checkout validation.
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-installation#December 29, 2026 · Install the NetSuite connector invoice payment link|Install the NetSuite connector invoice payment link]] — Stripe Connector for NetSuite invoice payment link installation guide covering self-serve setup, SuiteSync token selection, GUID backfill and Checkout validation.
