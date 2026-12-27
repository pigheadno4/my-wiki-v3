---
title: "Stripe — Testing the app for Salesforce Order Management"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-order-management/testing"
raw_files:
  - "stripe-use-stripe-apps-salesforce-order-management-testing-2026-11-07.md"
tags: [stripe, salesforce-commerce]
---

## Overview

The November 7, 2026 guide described how to test the Stripe app for Salesforce Order Management with orders from Salesforce B2C Commerce Cloud, verify integration and API access, and investigate payment and refund logs.

## Key takeaways and detail locators

- Switch the Stripe Dashboard from live mode to test mode and place an order in Salesforce B2C Commerce Cloud. Once the order reaches Salesforce Order Management, follow the mapped business process for fulfillment or refund, triggering `Ensure Funds Async` or `Ensure Refunds Async` as appropriate for the test case. (L11–L13)
- Verify payment status in the Stripe Dashboard and compare gateway logs with the order payment summary. Return to live mode only if the outcome is as expected. Reauthorize with Stripe if required and contact Stripe Support about issues. (L14–L16)
- For a Salesforce B2C-hosted storefront, the guide expected an `account.demandware.com` login and Business Manager access. It referenced screenshots for checking whether the Commerce Cloud cartridge could collect payments with Stripe or Salesforce Payments. In the Order Management org, check Order Management settings and Manage Cloud-to-Cloud Connections under Connect to B2C Commerce. (L18–L31)
- To check access to the CommercePayments API enabled by the `PaymentPlatform` org permission, verify assignment of a Salesforce Order Management, Salesforce B2B or Salesforce B2C license, or check the listed permission set licenses under Company Information in Setup. The guide linked to Salesforce help for checking the org API version without specifying a required version. (L33–L47)
- For transactions made through the Salesforce Platform, open the order summary, then the order payment summary, and find Gateway Logs on the Related tab. If missing, ask the Salesforce administrator to add the logs to the page layout. (L49–L51)
- Alternatively, query `PaymentGatewayLog` in the developer console or VS Code SOQL Builder. Filter as needed by `OrderPaymentSummaryId` or `ReferencedEntityId`. The latter can point to a payment or refund record. (L53–L59)

## Related

- [[stripe]]
- [[stripe-salesforce-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-order-management-testing-2026-11-07|use-stripe-apps/salesforce-order-management/testing · 2026-11-07]]
