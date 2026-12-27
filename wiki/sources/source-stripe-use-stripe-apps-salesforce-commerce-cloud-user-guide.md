---
title: "Stripe — Salesforce Commerce Cloud cartridge user guide"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/user-guide"
raw_files:
  - "stripe-use-stripe-apps-salesforce-commerce-cloud-user-guide-2026-11-07.md"
tags: [stripe, salesforce-commerce]
---

## Overview

The November 7, 2026 capture described how merchants and customers used the Stripe Salesforce Commerce Cloud cartridge after installation and configuration. It covered Business Manager jobs, storefront payments, stored data, service outages and upgrade precautions. The guide specified no cartridge version.

## Key takeaways and detail locators

- After merchants configured the cartridge and scheduled jobs, functionality ran on demand without ongoing merchant maintenance. The cartridge included **Stripe - Delete Custom Objects** and **Stripe - Process Webhook Notifications**. The guide directed merchants to enable the latter for the desired site (L13–L22).
- When authenticated customers selected a saved credit card on the payment page, they could see their Stripe-saved payment sources as radio buttons in place of the default SiteGenesis select options. Customers who saved their address and credit card information in their browser saw **Pay now** or an Apple Pay button depending on device and browser support (L24–L28).
- The LINK cartridge stored `stripeCustomerID` on the customer profile to retrieve customer information from the merchant’s Stripe account. Order and basket attributes `stripePaymentIntentID` and `stripeIsPaymentIntentInReview` recorded the PaymentIntent ID and review status (L32–L43).
- Payment transaction attributes covered charge details, the client secret, webhook JSON, order number, source chargeability, card and customer IDs, and payment preferences. The two attribute lists spelled the Stripe Source ID field `stripeSourceId` and `stripeSourceID` respectively (L45–L64). Business Manager listed `StripeWebhookNotifications` under **Merchant Tools > Custom Objects > Custom Objects** (L66–L68).
- If Stripe was unavailable, there was no failover. Transactions stopped, customers could not check out and users saw an error message. Merchants could monitor availability through Service Status in Salesforce Commerce Cloud. The guide gave no recovery steps (L32–L34, L70–L72).
- For upgrades, the guide recommended backing up files and custom dependencies, retaining a copy of code customizations, installing the latest LINK Marketplace version in a test environment and testing the storefront interface and back-end data integration. It also recommended porting customizations after upgrading and resolving potential conflicts (L74–L82).

## Related

- [[stripe]]
- [[stripe-salesforce-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-commerce-cloud-user-guide-2026-11-07|use-stripe-apps/salesforce-commerce-cloud/user-guide · 2026-11-07]]
