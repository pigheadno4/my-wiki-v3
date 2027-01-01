---
title: "Stripe — Configure the Stripe app for Salesforce Billing"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-billing/configuration"
raw_files:
  - "stripe-use-stripe-apps-salesforce-billing-configuration-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 capture documented how to configure the Stripe app for Salesforce CPQ & Billing, including user permissions, page layouts, refund and ACH actions, and authorization of the Salesforce organization to use the Stripe Payment Gateway. The guide specified no package version or release status.

## Key takeaways and detail locators

- **Permissions.** The guide assigned Salesforce Billing Admin, Salesforce CPQ Admin and Stripe Payment Gateway Admin to all administrators. Standard users who processed payments needed Salesforce CPQ User and Stripe Payment Gateway User. Their Salesforce Billing permissions had to be granted manually following Salesforce’s separate Billing Permissions Requirements documentation. (L9–L23)
- **Page layouts.** The guide assigned the CPQ Opportunity Layout and the corresponding Billing layouts for Account, Order, Order Product and Product to both System Administrator and Standard User profiles, or their equivalents in the organization. (L28–L114)
- **Refunds.** Salesforce Billing included the Refund UI flow, but the default configuration did not expose it. The section heading named Payment Method objects, while the instructions placed the Refund action on the Payment object’s Payment Layout. (L123–L137)
- **ACH verification and creation.** ACH required bank account verification. The Stripe managed package supplied this capability, which Salesforce Billing lacked. The guide added Verify to the Payment Method Layout and the New Payment Method ACH button to the Payment Methods related list on the Billing Account Layout. (L142–L182)
- **Picklists.** The Stripe API required a bank account type when creating an ACH payment method. The guide added Individual and Company to the Payment Method object’s Bank Account Type field and Stripe to the Payment Gateway object’s Gateway Type field, applying both changes to all record types. (L187–L211, L216–L240)
- **Gateway authorization.** The packaged Setup Assistant authorized the Salesforce organization to use the Stripe Payment Gateway. The operator could stay in Test Mode for testing or enable Live Mode when ready to process payments, then select Authorize and sign in to their Stripe account. A green Authorized message on System Connections confirmed authorization. Selecting Finish completed setup. (L245–L269)
- **Mode changes.** Moving from an authorization in Test Mode to Live Mode required reauthorization. Switching from Live Mode back to Test Mode did not. (L271)

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-billing-configuration-2026-11-07|use-stripe-apps/salesforce-billing/configuration · 2026-11-07]]
