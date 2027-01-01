---
title: "Stripe — Install the NetSuite connector invoice payment link"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/invoice-payment-link/installation"
raw_files:
  - "stripe-use-stripe-apps-netsuite-invoice-payment-link-installation-2026-12-29.md"
  - "stripe-use-stripe-apps-netsuite-invoice-payment-link-installation-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## December 29, 2026 · Install the NetSuite connector invoice payment link

Install the Stripe Connector for NetSuite to collect invoice payments through Stripe Checkout. Only Free offers self-serve onboarding, and it does not sync payments or other data to NetSuite.

- Free setup requires administrator or equivalent access to both accounts and familiarity with NetSuite invoicing. Enable SOAP web services and token-based authentication. If SuiteSync was previously configured in NetSuite, select `SuiteSync` as the token’s application name because the integration record retains its original name.
- Install payment page bundle `449983`. Transactions created before installation need GUIDs to use the page. Install backfill bundle `581482` or consult its update instructions if it is already installed and GUIDs are still missing.

> [!warning] Contradiction
> The plan table reserves multiple subsidiaries for Full, while the self-serve guide includes OneWorld setup for two or more subsidiaries without establishing Free eligibility. Even if only one subsidiary uses the link, accounts with subsidiaries require the `Stripe Limited Access` role to have access to all subsidiaries, cross-subsidiary record viewing and subsidiary View permissions.

On November 7, 2026, the token instructions listed `Stripe Connector for NetSuite` without a SuiteSync exception, and the backfill step was labeled optional despite requiring GUIDs for older transactions that use the page (L76–89, L109). On December 29, 2026, the guide specified `SuiteSync` for prior SuiteSync configurations, removed the optional label and added an update reference for an installed backfill bundle when GUIDs are still missing (L74–87, L107). The Dashboard settings link changed, while enabling the page, saving and checking Checkout creation stayed the same (November 7 L135–141, December 29 L133–139).

Evidence — [[raw/stripe-use-stripe-apps-netsuite-invoice-payment-link-installation-2026-12-29|Install the NetSuite connector invoice payment link, December 29]] · Compare plans L11–22, prerequisites and account setup L24–68, token and credentials L70–97, payment page and subsidiary mapping L99–121, validation and enablement L123–139.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 installation guide described self-serve setup of the free Stripe Connector for NetSuite to collect NetSuite invoice payments through Stripe. It covered account credentials, subsidiary permissions, payment link configuration and validation through Stripe Checkout page creation.

## Key takeaways and detail locators

- Both plans supported invoice payment collection. Only Free supported self-serve onboarding. Full added automatic Stripe data sync to NetSuite, Stripe Billing integration, cash reconciliation automation and advanced features including multiple subsidiaries and currencies. Free did not sync payments or other data to NetSuite. L9–L28
- Free setup required Stripe and NetSuite accounts, administrator or equivalent access to both and familiarity with NetSuite invoice creation. The installer needed each case-sensitive Stripe account ID. For multiple accounts, the guide directed the installer to give Stripe sales all account IDs and install the app for each account. L30–L50
- In NetSuite, enable SOAP web services and token-based authentication. Some services could take a day to propagate. Install authentication bundle `178262` and assign its `Stripe Limited Access` role to an employee. Stripe recommended a dedicated employee. L52–L65
- Even if only one subsidiary used the link, a NetSuite account with subsidiaries required the role to have access to **All Subsidiaries**, cross-subsidiary record viewing and subsidiary View permissions under **Permissions** > **Lists**. These permissions were distinct from selecting subsidiaries for payment links. L67–L74, L119–L121
- Create a NetSuite access token for the connector using the selected employee and `Stripe Limited Access` role. Save it and keep the window open. Enter the case-sensitive NetSuite account ID, token ID and token secret in the connector’s Stripe Dashboard settings. L76–L99
- Install the `Stripe Invoice Payment Page` bundle `449983`. Using the page for transactions created before installation required a GUID as a security measure. The optional backfill bundle `581482` applied GUIDs to all applicable transactions and sent a confirmation email on completion. L101–L109
- For one subsidiary, set the payment page field’s default formula to use the Stripe account ID in the chosen test or live mode. For two or more subsidiaries in a OneWorld account, the guide specified bundle `218349` and a formula that dynamically read the corresponding Stripe account ID from each participating subsidiary’s entity record. The plan table listed multiple subsidiaries as Full-only, and the guide did not establish whether Free users could use this OneWorld configuration. L22–L28, L111–L121
- Add both `Stripe Payment Page` and `Stripe Payment Page GUID` to the invoice forms used for collection. Create an invoice and check that the link appears, contains the correct Stripe account ID and test or live mode, and follows the illustrated URL structure. L123–L133
- Enable **NetSuite invoice payment page** in the connector’s Stripe Dashboard settings and save. Open the invoice link to verify that it creates a Stripe Checkout page. This check did not establish that a payment succeeded. L135–L141

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-invoice-payment-link-installation-2026-12-29|December 29, 2026 · Install the NetSuite connector invoice payment link]]

- [[raw/stripe-use-stripe-apps-netsuite-invoice-payment-link-installation-2026-11-07|use-stripe-apps/netsuite/invoice-payment-link/installation · 2026-11-07]]
