---
title: "Stripe — Represent Customers with Accounts v2"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/accounts-v2/use-accounts-as-customers"
raw_files:
  - "stripe-accounts-v2-use-accounts-as-customers-2026-11-07.md"
tags: [stripe, accounts-v2, customers, billing, connect]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes representing a customer with an `Account` that has `configuration.customer`. Use its `acct_…` ID in `customer_account` on supported requests, such as Subscriptions and SetupIntents. The guide describes Accounts v2 as generally available for Connect users and in public preview for other Stripe users. Preview users need a preview API version. Its creation and subscription examples use `2026-10-28.preview`. Requesting the `automatic_indirect_tax` capability is optional when adding the customer configuration (raw lines 7–18 and 54–65).

## Interoperability and events

- When Accounts v2 is enabled, the guide says Stripe-hosted integrations such as Checkout create customer-configured Accounts. A supported request specifying `customer_account` returns both the `customer` and `customer_account` references. Customer-configured Accounts can also be retrieved or updated through `/v1/customers` using their Account ID (raw lines 44–52 and 67–87).
- Some functions still use Customers v1 paths with an Account ID, including cash balances and invoice credit balance transactions. For Accounts, the most recently finalized invoice’s `ending_balance` corresponds to the v1 Customer’s `invoice_credit_balance` (raw lines 102–131).
- Accounts v2 sends thin events. The guide maps customer creation to account creation and customer configuration events, billing address updates to the identity event (raw line 98), and deletion to account closure. Subscription actions still use the v1 event family (raw lines 89–100).

## Preview enrollment and limits

The guide describes enabling **Reusable payment methods for Global Payouts** under **Account previews and features**. If the toggle is missing, the page directs users to request access. Opt-in also enables reusable Global Payouts credentials. It synchronizes existing Customers with corresponding customer-configured Accounts, subject to mapping exceptions. New customers created in the Dashboard are represented as customer-configured Accounts (raw lines 172–185).

Preview limitations include customer cloning, sharing customers and payment methods in an organization, and third-party tax integrations. Stripe Tax is supported in the described preview. Turning off the toggle does not revert Customers already associated with Accounts v2. The guide directs users to create new Customer objects if they need unsupported functionality for those customers (raw lines 187–197).

## Detail locators

- The v1/v2 address fields and invoice-property mapping are at raw lines 46–52 and 102–111. The full property table at raw lines 133–170 describes synchronization and exceptions, including address and locale validation, unmapped fields, and no automatic association for Customers with a third-party tax provider.
- For subscription and product context, see [[stripe-subscriptions]] and [[source-stripe-billing-apis]].

- [[source-stripe-api-identity-verification-sessions-list]] — Separate backend Identity VerificationSession listing and reconciliation filters.

## Raw Sources

- [[raw/stripe-accounts-v2-use-accounts-as-customers-2026-11-07|Stripe Accounts v2 customer modeling guide, captured November 7, 2026]]
