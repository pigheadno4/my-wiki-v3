---
title: "Stripe — App for Salesforce Platform overview"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/overview"
raw_files:
  - "stripe-use-stripe-apps-stripe-app-for-salesforce-overview-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 overview described the Stripe app for Salesforce Platform as an integration builder for Salesforce Flow Builder and Apex. Stripe recommended it for Salesforce instances on core clouds such as Sales, Revenue, Service, Commerce, and Experience Cloud (L5–L11).

## Key takeaways and detail locators

- The app exposed Stripe API `2025-04-30.basil` through custom Apex classes and prebuilt Flow actions. Apex also provided direct access to Stripe objects and methods. Developers could use `AgnosticInvocable` for endpoints missing from the API extensions pack or unavailable through Stripe API actions (L21, L36).
- Salesforce users could map Stripe events to Salesforce objects and fields, trigger flows with those events, and combine API actions with their own business logic. The app also supported payment processing and reconciliation within Salesforce (L22–L25, L30–L33).
- The app represented Stripe Billing objects as Salesforce custom objects with prebuilt layouts and default mappings to Sales Cloud objects. Users could enable real-time or scheduled billing data sync from Stripe to Salesforce. The overview separately described configurable bidirectional synchronization (L16–L17, L24).
- Users could convert negotiated or complex Salesforce quotes into active Stripe Billing subscriptions and use the helper mapper to create, upgrade, downgrade or cancel subscriptions from Salesforce (L19–L20).
- Extensions were separate packages. The API Extension was a required core package that powered API actions and objects. Other extensions depended on the use case (L40–L42).
- The Salesforce Billing Extension supported ACH and credit card payments through Salesforce Billing and Payment Center (L44).
- The Stripe Billing flows Extension supplied templates that users could extend in Salesforce Flow or Apex. Activating an order in Salesforce triggered the templates to create or update a Stripe subscription automatically (L18, L46).

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-stripe-app-for-salesforce-overview-2026-11-07|use-stripe-apps/stripe-app-for-salesforce/overview · 2026-11-07]]

## Related raw API references

- [[raw/stripe-use-stripe-apps-stripe-app-for-salesforce-training-2026-11-07|use-stripe-apps/stripe-app-for-salesforce/training · 2026-11-07]] — Stripe app for Salesforce Platform training examples for object sync, payment pages, invoices from opportunities, and Salesforce Apex calls using direct class invocations or AgnosticInvocable.
