---
title: "Stripe — App for Salesforce Platform configuration"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/configuration"
raw_files:
  - "stripe-use-stripe-apps-stripe-app-for-salesforce-configuration-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 configuration guide described how to connect Stripe accounts to the Salesforce Platform app, build custom integrations with Salesforce Flows and Apex, or synchronize Stripe billing data into Salesforce using the app’s built-in capabilities. It also covered API extension compatibility, duplicate prevention and environment management (L17–L45, L68–L153).

## Key takeaways and detail locators

- Accounts v2 was generally available to Connect users and in public preview for other Stripe users. Preview participants needed to specify a preview API version in code. The guide directed users to enable **Reusable payment methods for Global Payouts** in Dashboard account previews to join. It recommended customer-configured Account objects for most use cases (L9–L15).
- Platform app version `2.4.0` onward supported the `2025-04-30` API extension. First installations selected it automatically. Upgrading users could install it through **Extensions** and needed to update action and Apex nodes referencing the older extension manually. The new extension added `performDMLSaveAfterCallouts` to control whether database saves occur after all callouts finish (L29–L39).
- The compatibility table reported no impact for `2022-11-30` through app version `1.2.6`. From `2.4.0` onward, `2022-11-30` limited Salesforce flows to a single API callout, while `2025-04-30` had no reported impact. Compatibility between `1.2.6` and `2.4.0` was undetermined (L41–L45).
- Merchants could extend the default mappings between Salesforce objects and Stripe billing objects. Each Stripe account could enable one sync mode at a time. Real-time sync used webhooks for object creation and updates, with all or selected objects monitored. **Update Sync** changed event subscriptions (L47–L82).
- Scheduled recurring sync used a global frequency and start time for all linked Stripe accounts, with separate enablement on each desired account. It synced all objects or none. The guide directed users to manage the schedule in the app wizard under **Stripe Billing** and warned against changing Salesforce **Scheduled Jobs** settings (L85–L95).
- Metadata mappings associated Salesforce fields with Stripe metadata keys. Users had to add custom fields manually in Salesforce before they appeared for mapping. **Custom Field Mappings** supported only Stripe Invoice (L97–L101).
- Transaction tracking flagged Salesforce-initiated Stripe transactions so synchronization ignored the resulting Stripe events. Users should include the idempotency key when creating new flows or activating existing packaged flows. **Stripe API Transactions** displayed the key associated with the Stripe account generating the events (L108–L112).
- Sandbox templates should exclude all `stripeGC` objects. The guide warned against copying connections or configurations across environments and called for independent setup in each Salesforce org. If data had already been copied, its Anonymous Apex cleanup script deleted all setup data, Stripe account, event, webhook endpoint and sync log records in the five listed objects in the clone (L114–L133).
- Admins could configure included or excluded events for recursion detection to prevent feedback loops between Salesforce and Stripe. **Record Retention** in the app wizard controlled automatic removal of `Stripe Event` and `Sync Log` records from the Salesforce org (L135–L153).

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-stripe-app-for-salesforce-configuration-2026-11-07|use-stripe-apps/stripe-app-for-salesforce/configuration · 2026-11-07]]
