---
title: "Stripe apps for Salesforce Platform and Billing"
type: concept
category: technology
tags: [stripe, salesforce, billing]
---

## Overview

Choose the guide for your Salesforce product and installed package. The Salesforce Platform app, the Billing app and their extensions have separate setup instructions. Check which base app an extension requires before following its configuration steps.

## Sources

- [[source-stripe-use-stripe-apps-salesforce-billing-extension]] — Salesforce Billing Extension overview covering the Salesforce Platform app dependency, customizable payment flows, UI and developer API operations, and supported payment methods.
- [[source-stripe-use-stripe-apps-salesforce-billing-extension-configuration]] — Salesforce Billing Extension configuration guide covering Salesforce permissions, layouts, refunds, Stripe gateway linking and ACH payment method creation.
- [[source-stripe-use-stripe-apps-salesforce-billing-extension-install]] — Salesforce Billing Extension installation guide covering prerequisite packages, CPQ settings, installation audiences and verification.
- [[source-stripe-use-stripe-apps-salesforce-billing-bestpractices]] — Salesforce Billing best practices guide for customer and payment method imports, Payment Center restrictions and payment creation batch size.

> [!warning] Contradiction
> The existing-account import step said to insert the Account, while its explanation described updating an existing Account. L37–L38 See [[source-stripe-use-stripe-apps-salesforce-billing-bestpractices]].

- [[source-stripe-use-stripe-apps-salesforce-billing-configuration]] — Salesforce Billing configuration guide covering CPQ and Billing permissions, page layouts, ACH verification and Stripe Payment Gateway authorization.
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-configuration]] — Salesforce Platform app configuration guide covering API extension compatibility, Stripe Billing sync, transaction tracking, sandbox cleanup, recursion detection and record retention.
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-configure-events]] — Salesforce Platform app guide to account-specific webhook setup, Stripe Events records and Salesforce flow triggers.
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-installation-guide]] — Salesforce Platform app installation guide covering first-use setup, extension version selection and migration from OAuth.
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-overview]] — Salesforce Platform app overview covering Flow Builder and Apex access, data synchronization, and required and optional extensions.
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-agnostic]] — Salesforce Platform AgnosticInvocable training examples for v1 Customer and PaymentIntent requests, result handling and Accounts v2 guidance.
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-invocations]] — Salesforce Platform app training guide with direct invocation examples for Customer creation, payment-mode Checkout Sessions and customer listing.
- [[source-stripe-use-stripe-apps-stripe-billing-flows-extension]] — Billing Flows Extension overview for the Salesforce Platform app, covering Order activation and subscription schedule management.
- [[source-stripe-use-stripe-apps-stripe-billing-flows-extension-configuration]] — Configuration guide for the Stripe Billing Flows Extension covering Salesforce Order triggers, account selection and subscription schedule updates.
- [[source-stripe-use-stripe-apps-stripe-billing-flows-extension-install]] — Installation guide for the Salesforce Platform Billing Flows Extension, covering the API Extension prerequisite, package access and installation verification.

## Related

- [[stripe-app-integrations]]
- [[stripe-salesforce-commerce]]
- [[stripe]]
