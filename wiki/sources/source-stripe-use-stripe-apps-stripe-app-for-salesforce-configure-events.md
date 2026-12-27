---
title: "Stripe — Configuring events in the app for Salesforce Platform"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/configure-events"
raw_files:
  - "stripe-use-stripe-apps-stripe-app-for-salesforce-configure-events-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 guide described how the Stripe app for Salesforce Platform could automatically create webhooks for a selected Stripe account, configure a listener for the Salesforce organization and store incoming events as Salesforce records for automation. It used the Customer object as an example. (L15–L27, L36–L37)

## Key takeaways and detail locators

- In **App Launcher > Stripe Universal Connector for Salesforce**, the user selected the Stripe account, opened **All Webhook Events**, chose a Stripe object, toggled the desired events and clicked **Save**. The guide directed the user to **Developers > Webhooks** in that same account’s Stripe Dashboard to check for the new **Hosted Endpoint**. Seeing the endpoint did not establish successful delivery. (L17–L23)
- The package stored webhook events in the **Stripe Events** custom object. Its tab was under **App Launcher > Stripe for Salesforce Platform Lightning app**. Salesforce record-triggered flows and Apex triggers could automate interactions using these records. (L25–L27, L40–L42)
- The record-triggered flow example selected **Stripe Event** (`stripeGC__Stripe_Event__c`) and used `stripeGC__Event_Name__c` to set the entry condition for `customer.created`. The package also included **cast to** flow actions. (L29–L38)
- Separately, Stripe recommended customer-configured Account objects for most use cases. The guide described Accounts v2 as generally available to Connect users and in public preview for other Stripe users. To join the preview, users were directed to enable **Reusable payment methods for Global Payouts** under **Account previews and features** in the Dashboard. Preview participants had to specify a preview version in their code. (L7–L13)

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-stripe-app-for-salesforce-configure-events-2026-11-07|use-stripe-apps/stripe-app-for-salesforce/configure-events · 2026-11-07]]
