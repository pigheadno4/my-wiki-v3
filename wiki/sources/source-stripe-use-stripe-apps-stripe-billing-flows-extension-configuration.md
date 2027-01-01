---
title: "Stripe — Billing Flows Extension configuration for Salesforce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/stripe-billing-flows-extension/configuration"
raw_files:
  - "stripe-use-stripe-apps-stripe-billing-flows-extension-configuration-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 configuration guide described how the unmanaged Stripe Billing Flows Extension used Salesforce Orders and Contracts to create and amend Stripe subscription schedules. It covered account selection, flow activation, customizable defaults, discounts and phase consolidation.

## Key takeaways and detail locators

- The prebuilt flows defaulted to flat-rate recurring pricing, mapped OrderItems to schedule phases and synced subscription details back to the Order and Contract after creation. They required `price_id` instead of `price_data` and defaulted to the Salesforce Standard Price Book Entry as the price reference. Implementers could customize mappings and extend the flows for other pricing models (L9–L14, L20–L28).
- Every flow operation required a selected Stripe Account. Before activating the primary flow, implementers had to update its asynchronous Get Stripe Account query. The supplied query used the account name. Stripe recommended a custom lookup from the Order or Contract. Either approach required the Salesforce record ID of `Stripe_Account__c` in the Subscription Schedule Manager. Requests on behalf of a connected account also used that account’s Stripe ID in the separate Stripe Connected Account ID field (L35–L39, L79, L104).
- Sample record-triggered flows were disabled by default and could be activated directly or cloned for customization. Autolaunched subflows were enabled by default. Implementers who cloned subflows needed to update the calling flows to use the clones (L87–L93, L124–L126).
- On Order activation, the primary flow synchronously copied any Stripe Subscription Schedule ID from the associated Contract to the Order. It then asynchronously checked whether the Order had a schedule ID. A present ID led to a change-order amendment using `Amend`. An absent ID led to creation using the related Salesforce Account as the Stripe Customer and OrderItems to build phases (L95–L102, L128–L130).
- Changes to an OrderItem’s `Quantity`, `ServiceDate` or `EndDate` triggered a separate asynchronous check for a schedule on the parent Order. If one existed, the original-order subflow used `Replace` to resend the entire subscription to Stripe (L106–L110, L132).
- A nonzero `Discount Amount Off` or `Discount Percent Off` created a new Stripe Coupon with one maximum redemption for the phase or phase item. `Update` and `Amend` created new coupons from the supplied values and treated each value as the total discount for that phase or item (L44–L53).
- The flow consolidated overlapping OrderItems into consecutive phases without gaps or overlaps. It raised an error for gaps, conflicting properties on overlapping phases or different quantities of the same product in overlapping phases (L55–L73).
- API requests used Unix timestamps in seconds. Salesforce Date fields defaulted to midnight UTC, while DateTime fields used their UTC equivalent. Additional settings covered optional idempotency keys, suppression of Billing Data event imports for the operation and database saves after callouts (L29, L75–L82).

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-stripe-billing-flows-extension-configuration-2026-11-07|use-stripe-apps/stripe-billing-flows-extension/configuration · 2026-11-07]]
