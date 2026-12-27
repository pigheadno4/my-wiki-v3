---
title: "Stripe — Configure and test the Full Connector for NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/configure-app"
raw_files:
  - "stripe-use-stripe-apps-netsuite-configure-app-2026-11-07.md"
tags: [stripe, netsuite]
---

## Overview

The November 7, 2026 guide covered configuration, sandbox testing, deposit automation and production onboarding for the Full Stripe Connector for NetSuite (SCN). Sandbox testing could begin before a Stripe contract, while access to full live-mode settings required confirmation of contract status. Free installation and SuiteSync migration had separate guides (L11–L15, L359–L369).

## Key takeaways and detail locators

- **Initial setup.** Install the SCN app in a Stripe sandbox and use its settings wizard to connect a NetSuite sandbox subsidiary or single-entity account. Even deposit-only reconciliation required individual Stripe payments to be created and linked in NetSuite. Stripe recommended unapplied customer payments with a global customer for that use case (L19–L32, L44–L46).
- **General settings.** Match the NetSuite preference time zone and set the base currency to the ISO code of the Stripe account’s primary settlement currency. Enable multiple currencies whenever NetSuite enables them, even for only some subsidiaries. Incorrect configuration blocked record creation (L54–L61).
- **Subsidiaries and fields.** Every workflow on a multi-subsidiary account required the paired subsidiary’s internal ID and additional mappings. The minimum static mappings assigned that ID to deposits and customers. Multi-subsidiary Stripe invoice automation or use of NetSuite Multi-Subsidiary Customer called for the invoice automation template instead. Check custom mandatory fields, including line items, before testing. SCN applied mappings only when creating records (L55, L96–L126).
- **Account mapping.** Map processing fees to an expense account, undeposited funds to NetSuite’s single Undeposited Funds account and each payout currency to an appropriate bank account. Accounts supporting different bank accounts by currency could begin testing with the primary currency alone (L83–L92).
- **Payment direction and customers.** Stripe objects could initiate synchronization to NetSuite. Payment Pages, NetSuite Auto Pay, Triggered Payments and NetSuite-initiated refunds could initiate Stripe record creation from NetSuite. For Stripe-initiated payments and invoice automation, SCN defaulted to individual NetSuite customers, with optional global customer reuse or deferred creation until the first transaction. Matching took precedence over creation, and `netsuite_customer_id` supplied at Stripe Customer creation took precedence over dynamic matching. NetSuite-initiated payments handled customer synchronization differently (L66–L79, L142, L185–L189, L314–L320).
- **Synchronization timing.** Only certain default webhook events triggered NetSuite actions, typically within 0–3 minutes in a sandbox. The mutually exclusive timing options included default triggers, a denylist that blocked selected payments and refunds using `netsuite_block_integration: true` at creation until changed or removed, and an allowlist that held charges, invoices, credit notes, customer balance transactions and customers until `netsuite_allow_integration: true` was added. Other records followed default triggers unless the refund-inclusive allowlist also held refunds (L197, L268–L277).
- **Payment and refund handling.** The guide described unapplied customer payments for charges without invoices and customer deposits for sales order charges. Duplicate and non-exact invoice payments required optional settings. Standard refund and dispute synchronization was always on, with relevant GL accounts configured separately. Initiating Stripe refunds from NetSuite credit memos required the Stripe Connector Add-ons SuiteBundle ID `502910` (L279–L298).
- **First sandbox test.** Enable SCN and automatic record sync. For a Free upgrade or NetSuite Payment Page, pay an open sandbox invoice or sales order with a test card. Other use cases could test an unapplied customer payment. Stripe required bank account information to simulate a payout. A sandbox copied from live mode had it prepopulated, while a new sandbox might require Dashboard entry. Both tests were expected to produce a sandbox payout within 1–2 business days, triggering SCN reconciliation and expected NetSuite bank deposit creation (L89–L90, L132–L136).
- **Verification and metadata.** Inspect linked NetSuite records and mapped values, or resolve reported errors and retry synchronization. Dynamic mappings required custom values before SCN acted on the webhook. Customized triggers required the local Stripe CLI. For a manually created Dashboard test payment, keep SCN enabled, temporarily disable automatic sync, add metadata and sync the payment ID through the Test tab (L191–L213, L231–L242).
- **Additional accounts.** Test at least one sandbox per distinct use case. Install and configure the app on each Stripe account and review subsidiary, workflow and accounting mappings. Saved credentials could be reused for additional accounts connecting to the same NetSuite sandbox or production instance (L350–L357).
- **Production onboarding.** Stripe advised contacting the SCN team at least two weeks before the target launch. Install the app on each live Stripe account and request full settings access from the team. After contract confirmation, connect to NetSuite production, reinstall all SuiteBundles, create new tokens and verify production IDs, GL accounts and subsidiary settings. Stripe test payment methods were unsupported in live mode. Enable live transaction sync after configuration and contract onboarding, then monitor errors (L40, L46, L359–L369).

## Related

- [[stripe]]
- [[stripe-netsuite]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-configure-app-2026-11-07|use-stripe-apps/netsuite/configure-app · 2026-11-07]]
