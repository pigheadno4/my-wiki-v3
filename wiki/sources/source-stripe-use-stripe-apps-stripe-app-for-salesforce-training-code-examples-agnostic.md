---
title: "Stripe — Salesforce Platform AgnosticInvocable examples"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/training/code-examples-agnostic"
raw_files:
  - "stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-agnostic-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 guide for the Stripe app for Salesforce Platform showed how to use custom Apex classes and `stripeGC.AgnosticInvocable.callStripeEndpoint` to create Stripe Customers and PaymentIntents from Salesforce. Both code blocks were labeled Java despite the guide’s Apex description (L5–L9, L23–L25, L46–L53, L60–L65, L91–L95).

## Key takeaways and detail locators

- The Customer example sent `POST /v1/customers`. It set `parameters.accountId` to the Stripe Account ID from Salesforce and separately supplied `email`, `name` and `metadata[AccountId]` in the request body. On successful creation, the guide identified the first result string as the new Customer ID (L26–L53).
- For most use cases, the guide recommended customer-configured Accounts v2 objects instead of the Customer objects used in the example. It described Accounts v2 as generally available for Connect users and in public preview for other Stripe users. To join the preview, users were directed to enable **Reusable payment methods for Global Payouts** under **Account previews and features** in the Dashboard. Preview participants had to specify a preview version in code (L13–L21).
- The PaymentIntent example sent `POST /v1/payment_intents`. It assumed the caller supplied the Stripe Account ID from Salesforce and mentioned a SOQL query as an alternative. It mapped `StripeAccountID` to `parameters.accountId` and `onBehalfOf` to `parameters.connectAccount` (L63–L78).
- The request body supplied the amount in the currency’s smallest unit, currency, customer ID and `metadata[order_id]`. The example explicitly enabled automatic payment methods (L80–L89).
- The PaymentIntent method returned the first string for a non-null, nonempty result list and otherwise returned `null`. The example did not identify that string as a PaymentIntent ID or establish payment success (L91–L95).

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-agnostic-2026-11-07|use-stripe-apps/stripe-app-for-salesforce/training/code-examples-agnostic · 2026-11-07]]
