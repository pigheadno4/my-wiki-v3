---
title: "Stripe — Represent Customers with Accounts v2"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/accounts-v2/use-accounts-as-customers"
raw_files:
  - "stripe-global-payouts-credential-reuse-2026-12-29.md"
  - "stripe-accounts-v2-use-accounts-as-customers-2026-12-29.md"
  - "stripe-global-payouts-credential-reuse-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-credential-reuse-with-accounts-v2-2026-11-07.md"
  - "stripe-accounts-v2-use-accounts-as-customers-2026-11-07.md"
tags: [stripe, accounts-v2, customers, billing, connect]
---

## December 29, 2026 · Reuse payment credentials for Global Payouts

Eligible integrations can reuse a customer’s saved payment credentials to send Global Payouts to that same customer. Stripe creates a `PayoutMethod` asynchronously, but the integration must enable it and confirm that the requested recipient capability is `active` before sending a payout.

- Use customer-configured Accounts v2 and the latest compatible preview API version, starting with `2026-04-22.preview`. Customers API integrations must migrate first. Enabling **Reusable payment methods for Global Payouts** projects existing Customers to Accounts. Read `customer_account` for the Account ID. The preview keeps associated objects synchronized so migration can proceed in stages.
- India-based Stripe accounts are excluded regardless of customer, recipient or card location. Supported credentials include US, EU and UK debit cards and US ACH bank accounts. Digital-wallet cards and legacy Cards or Sources are excluded. Only the collecting account can reuse credentials shared within an organization.
- Enable the desired payment method types and configure creation and update notifications before collection. Verify webhook signatures and use Stripe’s public IP address list. Sandbox secret keys work. Live requests require a limited-permission secret key with all six grants listed at lines 43–48, even when using the **Send payouts to recipients** template.
- Use any payment flow that attaches a supported `PaymentMethod` to the customer’s v2 `Account`. No payment is required. Read `related_object.id` from `v2.money_management.payout_method.created` or list methods in the customer Account’s `Stripe-Context` and match `alternative_reference.id` to the `PaymentMethod` ID. Filter unsupported types as Stripe adds coverage.
- Payments and transfers start disabled. Create an `OutboundSetupIntent` with the customer Account’s `Stripe-Context` and the `PayoutMethod` ID in `payout_method`. Inspect the returned method’s usage statuses. Separately add the `recipient` configuration and request the relevant payout capability.
- Update the underlying `PaymentMethod`. Relevant changes propagate to the `PayoutMethod`, which cannot be edited directly. For `v2.money_management.payout_method.updated`, use `related_object.id` to identify the method and the notification’s `id` to retrieve the full event’s `changes`. The December detach example shows an archived method with both usages ineligible.

November 7, 2026 described public-preview opt-in, Customer projection and a `SetupIntent` or `PaymentIntent` collection flow (lines 16–22, 46–75 and 141–187). December 29, 2026 explicitly requires Customers API integrations to migrate to Accounts v2, explains staged synchronization and permits any payment flow that attaches a supported `PaymentMethod`. Creating a payment is optional (lines 18–22, 127–133 and 383–402). The examples move from `2026-10-28.preview` to `2026-12-16.preview` while both guides retain `2026-04-22.preview` as the minimum (November lines 22 and 80, December lines 22 and 88). December adds guidance on filtering automatically appearing types and checking template permissions while retaining the collecting-account restriction and the same six grants (November lines 24–44, December lines 24–48). November’s detach example mixed a card response with bank-account archival and still showed both usages as `eligible` (lines 360–457). December’s consistent US bank account example shows top-level `archived` becoming true and both usages becoming `ineligible` in the full event and updated method (lines 282–381). This resolves the example’s ambiguity without establishing a service rollout date.

Evidence — [[raw/stripe-global-payouts-credential-reuse-2026-12-29|Reuse payment credentials for Global Payouts, December 29]] · December 29 lines 16–48 cover eligibility, supported types and keys. Lines 50–133 cover preparation, Account roles and collection. Lines 135–280 cover lookup, enablement and the active capability check. Lines 282–381 cover updates and detachment. Lines 383–402 cover Customers API migration.

Related — [[stripe]] · [[stripe-global-payouts]]

## December 29, 2026 · Represent customers using Account objects

Assign `configuration.customer` to an `Account` and pass its `acct_…` ID as `customer_account` on supported requests. Stripe returns both `customer` and `customer_account` references, and the guide specifies how to manage the Account’s cash balance through Customers v1.

- The December 29 guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other users. Preview users must specify a preview API version. Requesting `automatic_indirect_tax` is optional for customer configuration but required to set the tax location.
- Use `GET /v1/customers/acct_xxxxx/cash_balance` to retrieve the balance and `POST` on the same path to update it. Restricted keys require `customer_read` and `customer_write` respectively. These instructions concern the cash balance itself, separate from cash balance transactions.

November 7, 2026 listed Connect users as generally available and showed `cash_balances` and `cash_balances/:id` without restricted-key guidance (lines 9, 115–120). December 29, 2026 also names Global Payouts and specifies GET and POST on singular `cash_balance` with operation-specific restricted-key permissions (lines 9, 113–117). Both retain the preview-version requirement and customer configuration rules (lines 9–13 in both). The example version, name fields and ID placeholders changed without establishing new requirements (November lines 18–25, 61–62, 85 and December lines 18–26, 61–62, 85).

Evidence — [[raw/stripe-accounts-v2-use-accounts-as-customers-2026-12-29|Represent customers using Account objects, December 29]] · Lines 9–13, 45–56 and 69–85 cover configuration and references. Lines 113–119 distinguish cash balances, transactions and invoice credit. Lines 123–158 and 160–185 cover mapping exceptions, preview enrollment and opt-out.

Related — [[stripe]] · [[stripe-accounts-v2]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[source-stripe-india-accept-international-payments#November 2026 Stripe India international payments]] — India export payment setup, transaction data and customer-model scope.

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

- [[source-stripe-accounts-v2-use-accounts-as-customers#November 2026 Global Payouts credential reuse]] — Dated Global Payouts credential reuse, eligibility and resource boundaries.

### November 2026 Global Payouts credential reuse

The November 7 guide describes public-preview inbound-to-outbound reuse of eligible credentials attached to an Accounts v2 customer-configured Account. It names `2026-04-22.preview` as the earliest supported version. Its version-pinned HTTP examples use `2026-10-28.preview`. The eligibility check excludes Stripe accounts based in India, independently of customer location, recipient country or the card's issuing country. The guide lists US, EU and UK debit cards and US ACH bank accounts. It excludes cards collected through digital wallets and legacy Card or Source objects (raw lines 16–33 and 77–80).

With shared payment methods, reuse is scoped to the Stripe account that collected the credential. The guide's collecting-account rule describes reuse of an already shared credential. It gives no broader compatibility assurance about the organization-sharing limits in the separate Accounts v2 enrollment guide above (raw lines 18–33).

Sandbox secret keys work for the Global Payouts APIs. The guide requires a restricted key in live mode. Its standard grants are write on Recipient Configuration, Merchant Configuration, Money Management Payout Methods, Outbound Payments and Payout Intents, and read on Money Management Financial Accounts (raw lines 35–44).

#### Projection and payout activation

Use a v2 Account with `customer` and `recipient` configurations. Direct Accounts v2 creation with the customer configuration creates an associated v1 Customer. The preview opt-in projects existing Customers to customer-configured Accounts and creates a corresponding Account for later Customers. For the Customer route, use `customer_account` to identify the Account and check `v2.core.account.created` for a matching `related_object.id` (raw lines 46–75 and 119–139).

1. Collect through a SetupIntent or PaymentIntent using `customer_account`. Stripe asynchronously projects an eligible `pm_` PaymentMethod to a distinct PayoutMethod. Register and verify the `v2.money_management.payout_method.created` webhook and read the new ID from `related_object.id`. Alternatively, list payout methods with the customer Account in `Stripe-Context` and match `alternative_reference.id` to the original PaymentMethod (raw lines 141–216 and 233–288).
2. The projected method starts with `payments` and `transfers` disabled. Create an OutboundSetupIntent for the PayoutMethod in the customer Account's `Stripe-Context`. The fixture sets `usage_intent=payment` and illustrates a successful response with both usage statuses eligible (raw lines 216–230 and 291–324).
3. Separately, request the necessary Account recipient capability. When retrieving the Account, include `configuration.recipient` in `include`. Omitting it returns the property as `null`. Verify that the relevant recipient capability is `active` before sending a payout. See [[source-stripe-global-payouts-recipient-creation#November 2026 Global Payouts recipient creation]] and [[source-stripe-global-payouts-send-money#November 2026 sending Stripe Global Payouts]] for the separate steps (raw lines 326–358).

Relevant underlying PaymentMethod updates propagate to the PayoutMethod and emit `v2.money_management.payout_method.updated`. Verify the webhook signature and use the customer Account's `Stripe-Context` when retrieving the updated PayoutMethod. The detach fixture returns a `card` PaymentMethod, while the event shows bank-account archival and the retrieved bank-account example remains marked `eligible` for both usages. These fixture fields leave post-detach payout eligibility and cross-object type correspondence unresolved (raw lines 360–457).

## Detail locators

- The v1/v2 address fields and invoice-property mapping are at raw lines 46–52 and 102–111. The full property table at raw lines 133–170 describes synchronization and exceptions, including address and locale validation, unmapped fields, and no automatic association for Customers with a third-party tax provider.
- For subscription and product context, see [[stripe-subscriptions]] and [[source-stripe-billing-apis]].

- [[source-stripe-api-identity-verification-sessions-list]] — Separate backend Identity VerificationSession listing and reconciliation filters.

## Raw Sources

- [[raw/stripe-global-payouts-credential-reuse-2026-12-29|December 29, 2026 · Reuse payment credentials for Global Payouts]]

- [[raw/stripe-accounts-v2-use-accounts-as-customers-2026-12-29|December 29, 2026 · Represent customers using Account objects]]

- [[raw/stripe-global-payouts-credential-reuse-2026-11-07|November 2026 Global Payouts credential reuse guide]]
- [[raw/stripe-changelog-dahlia-2026-04-22-credential-reuse-with-accounts-v2-2026-11-07|April 2026 preview Global Payouts credential reuse changelog]]
- [[raw/stripe-accounts-v2-use-accounts-as-customers-2026-11-07|Stripe Accounts v2 customer modeling guide, captured November 7, 2026]]
