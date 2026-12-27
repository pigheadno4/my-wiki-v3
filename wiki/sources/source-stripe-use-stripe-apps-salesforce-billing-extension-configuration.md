---
title: "Stripe — Salesforce Billing Extension configuration"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-billing-extension/configuration"
raw_files:
  - "stripe-use-stripe-apps-salesforce-billing-extension-configuration-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 guide described how to configure a Salesforce organization to integrate the Salesforce Billing Extension with Stripe Payments and Salesforce Payment Center. It covered permissions, managed picklists, page layouts, refunds, gateway linking and a separate flow for creating ACH payment methods.

## Key takeaways and detail locators

- The guide directed administrators to assign relevant Stripe permission sets to appropriate users and add `Salesforce Billing Admin`, `Stripe app Admin User`, `Stripe app Billing User`, `Stripe app Data User` and `Stripe app Integration User` (L13–L22).
- The managed Gateway Type picklist needed `Stripe (Universal Extension)`. The managed Bank Account Type picklist needed `Individual` and `Company`, each with a matching API name (L24–L41).
- On the Account layout, the guide added **New Payment Method ACH** to the Payment Methods related list. On the Payment Method layout, it placed **Verify Payment Method ACH** under Salesforce Mobile and Lightning Experience Actions for Lightning and under Custom Buttons for Classic (L43–L58).
- The guide assigned the CPQ Opportunity Layout and the corresponding Billing layouts for Account, Order, Order Product and Product to the Standard User and System Administrator profiles. Organizations using other profiles for those roles were to assign the layouts to those profiles instead (L60–L90).
- Salesforce Billing included the Refund UI flow, but the default configuration did not expose it. The heading named Payment Method objects, while the procedure directed administrators to open the **Payment** object and add **Refund** to the Mobile and Lightning Experience Actions section of **Payment Layout** (L92–L98).
- To link a pre-authenticated Stripe account, the guide directed administrators to open **Setup** > **Billing Settings** in the Stripe app for Salesforce Platform configuration and enable the account’s **Payment Gateways** toggle (L100–L104).
- With Stripe as the ACH gateway, the guide said creating an ACH payment method from the Payment Center screen for Accounts always failed. Payment Center charged immediately, while Stripe required an additional bank account verification step. The documented alternative was **New Payment Method ACH** from the Payment Method related list on the Salesforce `Account` object (L106–L113).

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-billing-extension-configuration-2026-11-07|use-stripe-apps/salesforce-billing-extension/configuration · 2026-11-07]]
