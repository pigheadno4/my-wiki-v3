---
title: "Stripe — Best practices for using Stripe with Salesforce Billing"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-billing/bestpractices"
raw_files:
  - "stripe-use-stripe-apps-salesforce-billing-bestpractices-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 guide covered Salesforce Billing data imports, a Payment Center restriction on saving new payment methods while charging them, and the recommended batch size for payment creation.

## Key takeaways and detail locators

- Across all three import scenarios, the Salesforce Admin needed the Payment Gateway record ID, the Active checkbox set to True and the Payment Gateway Token for each payment method. These were the only required fields listed for a payment-method-only import. L23–L31, L35–L43, L47–L52
- When importing customers and payment methods together, the admin also needed Account Name and Stripe Customer ID on the customer records. L23–L31
- For existing Salesforce Accounts, the guide described matching an Account by ID or Account Name and updating it with the Stripe Customer ID. It also listed the Stripe Customer ID as required on the payment method records. L35–L43

> [!warning] Contradiction
> The existing-account step said to insert the Account, but its explanation described updating an existing Account. L37–L38

- Salesforce users could create a payment in Payment Center. The app did not support creating and charging a payment method simultaneously when a user entered a new payment and selected the option to save it for later use. L56–L58
- Stripe recommended setting the Salesforce Billing Payment creation batch size to 70, the upper limit at capture time. The setting was on the Payment tab in the installed Salesforce Billing package configuration. L60–L67

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-billing-bestpractices-2026-11-07|use-stripe-apps/salesforce-billing/bestpractices · 2026-11-07]]
