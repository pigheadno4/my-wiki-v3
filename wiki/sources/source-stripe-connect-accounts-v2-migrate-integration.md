---
title: "November 2026 Connect integration migration to Accounts v2"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/accounts-v2/migrate-integration"
raw_files:
  - "stripe-connect-accounts-v2-migrate-integration-2026-11-07.md"
tags: [stripe, connect, accounts-v2, migration, webhooks]
---

## November 2026 Connect integration migration to Accounts v2

The November 7, 2026 guide allows existing Connect platforms to keep Accounts v1 and Customers v1 or transition in stages. It recommends setting up v2-event delivery first, then changing Create, Update and Retrieve calls to Accounts v2. The guide says existing v1 Accounts can use v2 endpoints and that new v1 Accounts might take up to ten minutes before the `v2.core.account.created` readiness event. The separately scoped [[source-stripe-api-v2-core-accounts-retrieve#Identifier and access errors|Retrieve reference]] lists HTTP 400 `v1_account_instead_of_v2_account` and `account_not_yet_compatible_with_v2`. The captures do not resolve when an identifier can be used for each operation (guide raw lines 9–23, 97–114 and Retrieve raw lines 123–131).

### Customer configuration and balance payments

Pass a customer-configured Account ID in `customer_account` on eligible customer operations. The guide describes v2 data in a v1 Account response shape on v1 Accounts endpoints, and a v1 Customer shape with both customer and customer-account IDs on v1 Customers endpoints. A v1 Customer ID cannot be used directly in Accounts v2. Move its data into a new customer-configured Account or add `customer` to an existing connected Account as applicable (lines 25–33, 115–128).

The Account fixtures use `Stripe-Version: 2026-10-28.preview`. Their `include` lists determine response fields and do not control writes. An active merchant `card_payments` capability is required in the documented flow to use `stripe_balance` as a payment method. The SetupIntent example sends `allowed_payment_method_types[]=stripe_balance`, `confirm=true`, and `usage=off_session`, followed by a separate Subscription Create example using `customer_account`. The step labeled Retrieve uses a POST example, and the introduction says an existing subscription is updated while the later sample calls Subscription Create. These sample/prose differences leave method and migration behavior to the exact operation references. The capture does not show payment success (lines 29–95).

### Event formats and scopes

The guide distinguishes v1 snapshot and v2 thin events. Its v1 mapping depends on configuration: updating Merchant properties can emit `account.updated`, while updating Customer properties can emit `customer.updated`. For the connected-account object itself, v2 events for a v2 Account are **Your account** scoped and v1 events for it are **Connected accounts** scoped. Updates to an existing v1 Account object describing the connected account use **Connected accounts**. Updates to a v1 Customer representing the connected account use **Your account** (lines 130–161).

Customers of connected accounts paying direct charges use **Connected accounts** for the specified customer events and for direct charges and associated invoice/subscription updates. For indirect charges created on the platform the corresponding rows use **Your account**. Direct charges created on the platform use **Your account**. Workbench uses **Your account** to configure a destination for v2 events from Account objects representing connected accounts. The guide distinguishes configuration- or identity-specific v2 updates from `v2.core.account.updated` for top-level changes (lines 154–187).

### Remaining v1 routes

The guide reserves connected-account OAuth, recipient service agreements, `treasury`, `card_issuing_*`, deprecated capabilities such as `legacy_payments`, deprecated payment methods and certain preview payment methods for Accounts v1. It points to Global Payouts for cross-border payouts (lines 189–204).

- [[source-stripe-connect-api-onboarding#November 2026 Connect v1 service agreement types]] — Connect v1 service agreement choice, capability and version scope.

## Related Pages

- [[stripe]] and [[stripe-accounts-v2#Accounts and configurations]] — provider and configuration routes.
- [[stripe-index#Core Accounts API (v2)]] and [[source-stripe-api-v2-core-accounts-retrieve#Identifier and access errors]] — operation references.
- [[source-stripe-accounts-v2-use-accounts-as-customers#Interoperability and events]] — related interoperability and customer event authority.
- [[stripe-event-destinations#Testing and events]] — destination and testing scope.

## Raw Sources

- [[raw/stripe-connect-accounts-v2-migrate-integration-2026-11-07|Connect integration migration to Accounts v2, 2026-11-07]]
