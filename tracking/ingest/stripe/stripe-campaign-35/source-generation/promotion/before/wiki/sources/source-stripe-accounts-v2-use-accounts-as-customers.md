---
title: "Stripe — Represent Customers with Accounts v2"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/accounts-v2/use-accounts-as-customers"
raw_files:
  - "stripe-changelog-dahlia-2026-04-22-credential-reuse-with-accounts-v2-2026-11-07.md"
  - "stripe-accounts-v2-use-accounts-as-customers-2026-11-07.md"
tags: [stripe, accounts-v2, customers, billing, connect]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes representing a customer with an `Account` that has `configuration.customer`. Use its `acct_…` ID in `customer_account` on supported requests, such as Subscriptions and SetupIntents. The guide describes Accounts v2 as generally available for Connect users and in public preview for other Stripe users. Preview users need a preview API version. Its creation and subscription examples use `2026-10-28.preview`. Requesting the `automatic_indirect_tax` capability is optional when adding the customer configuration (raw lines 7–18 and 54–65).

- [[source-stripe-api-v2-core-accounts-update#April 2025 preview Stripe Tax identity address validation]] — Separate April preview identity-address validation and later Update restrictions.

- [[source-stripe-api-v2-core-accounts-create#Customer-only identity fields]] — The November Create API and the Preview customer guide differ on identity fields for customer-only Accounts. See their exact scopes.

- [[source-stripe-api-v2-core-accounts]] — Core Accounts v2 family and its separate Account configurations.

- [[source-stripe-api-v2-core-accounts-object]] — Core Account v2 object and its distinct role fields.

- [[source-stripe-api-v2-core-accounts-retrieve]] — Retrieve an Accounts v2 resource with its documented include options.

- [[source-stripe-api-v2-core-accounts-update]] — Update a Core Account v2 using its own request and include contract.

- [[source-stripe-api-v2-core-accounts-list#Configuration and closure filters]] — Accounts v2 List by configuration and closure, including the multiple-configuration discrepancy.

- [[source-stripe-balance-pay#November 2026 SaaS platform service fees with Balance Pay]] — Connect SaaS Balance Pay service fees and the dated Customer Account preview example.

## Interoperability and events

- When Accounts v2 is enabled, the guide says Stripe-hosted integrations such as Checkout create customer-configured Accounts. A supported request specifying `customer_account` returns both the `customer` and `customer_account` references. Customer-configured Accounts can also be retrieved or updated through `/v1/customers` using their Account ID (raw lines 44–52 and 67–87).
- Some functions still use Customers v1 paths with an Account ID, including cash balances and invoice credit balance transactions. For Accounts, the most recently finalized invoice’s `ending_balance` corresponds to the v1 Customer’s `invoice_credit_balance` (raw lines 102–131).
- Accounts v2 sends thin events. The guide maps customer creation to account creation and customer configuration events, billing address updates to the identity event (raw line 98), and deletion to account closure. Subscription actions still use the v1 event family (raw lines 89–100).

- [[source-stripe-api-v2-core-accounts-event-types]] — Accounts v2 thin event names and their documented Account triggers.

- [[raw/stripe-changelog-clover-2025-11-17-v2-accounts-payment-methods-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 customer-account filter for PaymentMethod listing.

- [[raw/stripe-changelog-clover-2025-12-15-accounts-v2-v1-api-support-2026-11-07]] — 2025-12-15.clover reference. See raw line 40 for the historical v1 REST surface and lines 11–22 for the SetupIntent example.

- [[source-stripe-connect-accounts-v2-migrate-integration#November 2026 Connect integration migration to Accounts v2]] — Dated Connect integration migration, interoperability and event testing paths.

- [[source-stripe-api-v2-core-accounts#November 2026 Accounts v2 SaaS payments and Billing]] — Dated SaaS payment routing and Billing integration example for Accounts v2.

## Preview enrollment and limits

The guide describes enabling **Reusable payment methods for Global Payouts** under **Account previews and features**. If the toggle is missing, the page directs users to request access. Opt-in also enables reusable Global Payouts credentials. It synchronizes existing Customers with corresponding customer-configured Accounts, subject to mapping exceptions. New customers created in the Dashboard are represented as customer-configured Accounts (raw lines 172–185).

Preview limitations include customer cloning, sharing customers and payment methods in an organization, and third-party tax integrations. Stripe Tax is supported in the described preview. Turning off the toggle does not revert Customers already associated with Accounts v2. The guide directs users to create new Customer objects if they need unsupported functionality for those customers (raw lines 187–197).

- [[source-stripe-api-v2-core-accounts#April 2025 Accounts v2 third-party tax preview]] — Separate April Accounts v2 third-party tax preview announcement and its evidence boundary.

- [[raw/stripe-changelog-dahlia-2026-04-22-accounts-v2-expanded-availability-2026-11-07]] — 2026-04-22.preview reference. Dated Accounts v2 public preview expansion and dated eligibility scope.

### April 2026 preview Accounts v2 payment credential reuse

The April 22, 2026 public-preview changelog describes reusing payment credentials for Global Payouts when the integration collects payments from and sends payouts to the same user. The feature requires Accounts v2 opt-in and a supported preview API version. Stripe says it synchronizes existing and new Customers with customer-configured Accounts after opt-in.

Stripe can reuse an eligible PaymentMethod already collected for that customer to create a PayoutMethod when the same Account is configured as a Global Payouts recipient. The release also describes reusing previously collected identity information. Initial support includes US debit cards and US bank accounts. The release leaves full eligibility, consent and ownership checks, synchronization timing, an exact request, and verification outcomes unspecified.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.preview`. See [[stripe-money-management-v2#Outbound Payments|Money Management v2 Outbound Payments]] for the separate payout workflow and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Detail locators

- The v1/v2 address fields and invoice-property mapping are at raw lines 46–52 and 102–111. The full property table at raw lines 133–170 describes synchronization and exceptions, including address and locale validation, unmapped fields, and no automatic association for Customers with a third-party tax provider.
- For subscription and product context, see [[stripe-subscriptions]] and [[source-stripe-billing-apis]].

- [[source-stripe-api-identity-verification-sessions-list]] — Separate backend Identity VerificationSession listing and reconciliation filters.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-04-22-credential-reuse-with-accounts-v2-2026-11-07|April 2026 preview Global Payouts credential reuse changelog]]
- [[raw/stripe-accounts-v2-use-accounts-as-customers-2026-11-07|Stripe Accounts v2 customer modeling guide, captured November 7, 2026]]
