---
title: "Stripe — App for Salesforce Order Management"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-order-management"
raw_files:
  - "stripe-use-stripe-apps-salesforce-order-management-2026-11-07.md"
tags: [stripe, salesforce-commerce]
---

## Overview

The November 7, 2026 guide described a managed package for capturing payments and issuing refunds in supported Salesforce Order Management servicing scenarios. It covered synchronous and asynchronous adapters and explained how to trace transactions across storefront and Order Management records (L11, L31–L72).

## Key takeaways and detail locators

- The guide required a Salesforce B2C Commerce Cloud storefront integrated with Salesforce Order Management on the Salesforce Core Platform. The storefront needed either the Commerce Cloud cartridge for collecting Stripe payments or Salesforce payments on Commerce Cloud (L15–L17).
- CommercePayments API access required the `PaymentPlatform` org permission. The guide limited CommercePayments to orgs on API version 49.0 or later and to Lightning Experience (L18–L19).
- When the Stripe LINK cartridge authorized a payment at checkout, Order Management created a payment authorization record. Its `GatewayRefNumber` held the Stripe PaymentIntent ID and its `ProcessingMode` was `External` (L31–L38).
- With the LINK cartridge set to `Capture`, the storefront captured the payment from the customer. The Order Management payment record held the Stripe Balance Transaction ID in `GatewayRefNumber` and used `External` processing (L42–L51).
- When the storefront authorized the payment and Order Management captured it later, the payment record instead held the Salesforce Payment Gateway ID in `GatewayRefNumber` and used `Salesforce` processing. Refunds initiated in Order Management had the same field mapping on the refund record (L51–L65).
- To trace a transaction, open the Order Payment Summary from the Order Summary and check the Related tab for Payment Authorizations, Payments or Refunds. The authorization and payment layout instructions both referred to missing `Refunds` while naming different lists for the administrator to add. The refund instructions specifically named the Refunds list (L33–L35, L44–L46, L58–L62).
- For Salesforce Platform transactions, the guide directed readers to Gateway Logs on the same Related tab. If logs were missing, it suggested asking a Salesforce administrator to add the list or running the supplied `PaymentGatewayLog` SOQL query in Developer Console or SOQL Builder in VS Code (L67–L72).

## Related

- [[stripe]]
- [[stripe-salesforce-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-order-management-2026-11-07|use-stripe-apps/salesforce-order-management · 2026-11-07]]

## Related raw API references

- [[raw/stripe-use-stripe-apps-salesforce-order-management-operations-and-maintenance-2026-11-07|use-stripe-apps/salesforce-order-management/operations-and-maintenance · 2026-11-07]] — Salesforce Order Management payment records and gateway logs for Stripe LINK authorization and capture in Salesforce B2C Commerce Cloud, later capture in Order Management and refunds initiated in Order Management.
