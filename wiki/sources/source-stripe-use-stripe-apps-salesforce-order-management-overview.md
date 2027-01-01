---
title: "Stripe — How the App for Salesforce Order Management works"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-order-management/overview"
raw_files:
  - "stripe-use-stripe-apps-salesforce-order-management-overview-2026-11-07.md"
tags: [stripe, salesforce-commerce]
---

## Overview

The November 7, 2026 guide described the managed package components for the Stripe app for Salesforce Order Management, how to verify them after installation and how the app handled authentication and authorization.

## Key takeaways and detail locators

- After installation, administrators could use the developer console or SOQL Builder in VS Code to check the `StripeAPI` named credential and its endpoint (L9–L17) and look up the required Apex classes and their namespace prefixes (L19–L25). These queries alone did not establish successful authorization or payment execution.
- `StripeAdapter` handled synchronous payment processing and `StripeAsyncAdapter` handled asynchronous payment processing between the Salesforce Payments Platform and the Stripe Payment Gateway (L19).
- The guide called for protected custom settings where required to store authentication secrets for transactional gateway calls. It identified the invocable Apex method `getAccesToken` for obtaining the integration’s OAuth token (L27–L29).
- Lightning Pages were required to authorize the Salesforce app in the subscribing org and the Stripe Payment Gateway (L31).

## Related

- [[stripe]]
- [[stripe-salesforce-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-order-management-overview-2026-11-07|use-stripe-apps/salesforce-order-management/overview · 2026-11-07]]
