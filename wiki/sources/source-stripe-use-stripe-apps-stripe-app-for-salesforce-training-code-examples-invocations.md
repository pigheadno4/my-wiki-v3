---
title: "Stripe — Salesforce Platform app invocation examples"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/training/code-examples-invocations"
raw_files:
  - "stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-invocations-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 guide for the Stripe app for Salesforce Platform showed how to invoke Stripe API calls directly from Salesforce to create a Customer, create a payment-mode Checkout Session and list customers. It described custom Apex classes and labeled the code blocks as Java (L5–L7, L19–L23, L49–L55, L73, L82–L86).

## Key takeaways and detail locators

- Each example used `accountRecordId` to select the Stripe Account record to connect to and passed a collection of parameters to the invocation (L24–L30, L45–L46, L56–L62, L77–L78, L87–L97).
- The Customer example set metadata, name and email and called `stripeGC.v01_CreateCustomers.createCustomers_2022_11_15`. Its comment instead named `stripeGC.v01_PostCustomers.postCustomers_2022_11_15` (L32–L46).
- Separately, the guide recommended customer-configured Account objects for most use cases. It described Accounts v2 as generally available to Connect users and in public preview for other Stripe users. Preview participants had to specify a preview version in code. To join, the guide directed users to enable **Reusable payment methods for Global Payouts** under **Account previews and features** in the Dashboard (L11–L19).
- The Checkout example used one Stripe Price with quantity 1, `payment` mode, a success URL and a client reference ID. It called `stripeGC.v01_CreateCheckoutSessions.createCheckoutSessions_2022_11_15`. The comment capitalized the method’s initial `C` (L64–L78).
- The listing example called `stripeGC.v01_ListCustomers.listCustomers_2022_11_15` and logged `results[0]` (L82–L98).
- In all three examples, the initialization comments included `v01_` in the parameter class names, while the declarations omitted it. The dated method names reflect the captured examples (L24–L26, L45–L46, L56–L58, L77–L78, L87–L89, L96–L97).

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-invocations-2026-11-07|use-stripe-apps/stripe-app-for-salesforce/training/code-examples-invocations · 2026-11-07]]
