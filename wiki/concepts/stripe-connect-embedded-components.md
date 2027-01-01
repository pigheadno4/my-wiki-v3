---
title: "Stripe Connect Embedded Components"
type: concept
category: technology
tags: [stripe, stripe-connect-embedded-components]
---

## Overview

Stripe Connect embedded components let a platform add connected-account dashboard functionality to its website using an `AccountSession` and Connect.js. See [[source-stripe-connect-embedded-payments-quickstart#December 29, 2026 · Integrate with Connect embedded components|Integrate with Connect embedded components]].

Stripe Connect embedded components are user interfaces embedded in a website that developers can style across the application using Stripe’s supported `appearance` properties. See [[source-stripe-connect-embedded-appearance-options#December 29, 2026 · Supported appearance options|Supported appearance options]].

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-10-28-connect-embedded-components-ordering-terminal-hardware#December 29, 2026 · Adds Connect embedded components for buying Terminal hardware|Adds Connect embedded components for buying Terminal hardware]] — Stripe Connect `2026-10-28.endive` release note on embedding Terminal hardware shopping and order management for connected accounts.
- [[source-stripe-changelog-endive-2026-11-18-documents-account-session-parameters-and-responses-for-additional-connect-embedded-components#December 29, 2026 · Documents the Account Session configuration for additional embedded components|Documents the Account Session configuration for additional embedded components]] — Stripe Connect `2026-11-18.preview` release note on Account Session request parameters, response properties and upgrade steps for additional embedded components.

- [[source-stripe-api-account-sessions-object#December 29, 2026 · Balance report|Balance report]] — Stripe Connect Balance report guide for embedding connected-account balance summaries, activity and payout exports through Account Sessions v1 or private-preview v2.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Balances|Balances]] — Stripe Connect Balances guide for displaying connected-account balances and configuring payout actions through Account Sessions v1 or private-preview v2, with separate private-preview currency management.
- [[source-stripe-capital-embedded-component-integration#December 29, 2026 · Capital application component|Capital application component]] — Stripe Connect Capital application component guide for enabling financing applications for eligible connected accounts through Account Sessions v1 or private-preview v2 and selecting a default offer.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Disputes for a payment|Disputes for a payment]] — Stripe Connect guide to embedding disputes for one payment and configuring connected-account actions through Account Sessions v1 features or private-preview v2 scopes.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Disputes list|Disputes list]] — Stripe Connect Disputes list guide for embedding connected-account dispute filtering, export and management through Account Sessions v1 features or private-preview v2 scopes.
- [[source-stripe-connect-supported-embedded-components-documents#December 29, 2026 · Documents|Documents]] — Stripe Connect Documents guide for enabling downloadable tax invoices for connected accounts through Account Sessions v1 or private-preview v2 and rendering the list with ConnectJS.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Export tax transactions|Export tax transactions]] — Stripe Connect private-preview guide for platforms enabling summarized tax report exports for connected accounts through Account Sessions v1 or private-preview v2.
- [[source-stripe-api-account-sessions#December 29, 2026 · Financial Account|Financial Account]] — Stripe Connect Financial Account guide for displaying one account through a v1 Account Session with connected-account-wide access and Accounts v1 and v2 authentication controls.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Financial account rewards|Financial account rewards]] — Stripe Connect private-preview guide for showing connected accounts their financial account rewards through Account Sessions v1 or private-preview v2.
- [[source-stripe-api-account-sessions#December 29, 2026 · Financial account transactions|Financial account transactions]] — Stripe Connect Financial account transactions guide for enabling the component through Account Sessions v1 and displaying one Financial Account’s transactions to users with connected-account-wide Financial Account access.
- [[source-stripe-connect-instant-payouts#December 29, 2026 · Instant Payouts promotion|Instant Payouts promotion]] — Stripe Connect guide to enabling Instant Payouts promotion for connected accounts through Account Sessions v1 or private-preview v2 and checking when it renders.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Issuing card|Issuing card]] — Stripe Connect Issuing card guide for displaying one card to users with account-wide card access and configuring spending controls through Account Sessions v1 or private-preview v2.
- [[source-stripe-connect-network-cost-passthrough-platforms#December 29, 2026 · Network cost passthrough report|Network cost passthrough report]] — Stripe Connect private-preview guide for embedding the Network cost passthrough report through Account Sessions v1 or private-preview v2 and ConnectJS.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Payout details|Payout details]] — Stripe Connect Payout details guide for embedding an individual payout overlay through Account Sessions v1 or private-preview v2 and viewing contributing transactions for automatic payouts only.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Payout reconciliation report|Payout reconciliation report]] — Stripe Connect guide for embedding automatic payout reconciliation and CSV exports for connected accounts through Account Sessions v1 or private-preview v2.
- [[source-stripe-connect-supported-embedded-components-payouts-list#December 29, 2026 · Payouts list|Payouts list]] — Stripe Connect Payouts list guide for platforms embedding a filterable payout list through Account Sessions v1 or private-preview v2 and ConnectJS.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Tax registrations|Tax registrations]] — Stripe Connect Tax registrations guide for software platforms whose connected accounts collect tax, covering Account Sessions v1 or private-preview v2 and embedded registration limits.
- [[source-stripe-api-account-sessions-object#December 29, 2026 · Tax settings|Tax settings]] — Stripe Connect Tax settings guide for software platforms to enable head office and preset product tax code editing for tax-liable connected accounts through Account Sessions v1 or private-preview v2.
- [[source-stripe-terminal-order-and-return-readers#December 29, 2026 · Terminal hardware orders|Terminal hardware orders]] — Stripe Connect guide to embedding connected-account Terminal hardware order history with Account Sessions v1 or private-preview v2.

- [[source-stripe-connect-using-v2-account-sessions#December 29, 2026 · Use the Account Sessions v2 API|Use the Account Sessions v2 API]] — Stripe Connect Account Sessions v2 guide for enabling eligible components on connected accounts and setting shared top-level scopes for accounts with the `merchant` configuration. The example uses `2026-12-16.preview`.

- [[source-stripe-api-account-sessions-object#December 29, 2026 · The Account Session object|The Account Session object]] — Use the Stripe Connect Account Session object reference to check a connected account’s session permissions, handle the client secret securely and distinguish live from non-live objects.

- [[source-stripe-connect-embedded-appearance-options#December 29, 2026 · Supported appearance options|Supported appearance options]] — Stripe Connect web appearance reference for choosing shared styling variables, supported base font sizes and overlay types while retaining required authentication popups.
- [[source-stripe-connect-supported-embedded-components-account-management#December 29, 2026 · Account management|Account management]] — Enable `account_management` in a Stripe Connect Account Session to let connected accounts edit their details through Connect.js. Account Sessions v2 is in private preview.
- [[source-stripe-connect-supported-embedded-components-business-profile-management#December 29, 2026 · Business profile management|Business profile management]] — Stripe Connect private-preview guide for enabling profile creation and editing for connected accounts under platform controls using Account Sessions v1 or private-preview v2.
- [[source-stripe-connect-supported-embedded-components-payment-details#December 29, 2026 · Payment details|Payment details]] — Use Stripe Connect Payment details to open a payment overlay and configure connected-account actions through Account Sessions v1 features or private-preview v2 scopes.
- [[source-stripe-connect-supported-embedded-components-payment-method-settings#December 29, 2026 · Payment method settings|Payment method settings]] — Enable Payment method settings through Account Sessions v1 or private-preview v2 so connected accounts can customize checkout methods within platform controls.
- [[source-stripe-connect-supported-embedded-components-reporting-chart#December 29, 2026 · Reporting chart|Reporting chart]] — Stripe Connect Reporting chart guide for enabling volume charts through Account Sessions v1 or private-preview v2 and rendering them with ConnectJS.

- [[source-stripe-connect-embedded-payments-quickstart#December 29, 2026 · Integrate with Connect embedded components|Integrate with Connect embedded components]] — Stripe Connect web quickstart for creating an `AccountSession` on the server and rendering Payments for a connected account with Connect.js.
