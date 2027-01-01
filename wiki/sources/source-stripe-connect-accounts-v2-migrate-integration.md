---
title: "November 2026 Connect integration migration to Accounts v2"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/accounts-v2/migrate-integration"
raw_files:
  - "stripe-connect-accounts-v2-migrate-integration-2026-12-29.md"
  - "stripe-connect-accounts-v2-migrate-integration-2026-11-07.md"
tags: [stripe, connect, accounts-v2, migration, webhooks]
---

## December 29, 2026 · Use the Accounts v2 API in your existing integration

Existing Connect platforms can adopt Accounts v2 in stages or keep Accounts v1 and Customers v1 if they don’t need v2 features. Disabling Accounts v1 support blocks creation through `POST /v1/accounts` while preserving other v1 endpoints and v1 events for v2 Accounts.

- Stripe recommends configuring v2 event delivery before switching Create, Update and Retrieve calls. A new v1 Account might take up to 10 minutes to become ready for v2 requests. Watch for `v2.core.account.created`.
- Close a v2 Account with `POST /v2/core/accounts/{id}/close`. `DELETE /v1/accounts/{id}` also closes it unless it has the `customer` configuration or Global Payouts capabilities. Either condition produces `v2_account_deletion_only` and requires the v2 route.

> [!warning] Contradiction
> The balance payment example describes updating an existing subscription but shows Subscription Create. The step labeled Retrieve shows `POST`. Neither example establishes the corresponding update or retrieval procedure (lines 29–35, 58–71, 84–95).

On November 7, 2026, the guide recommended v2 event endpoints and directed cross-border payouts generally to Global Payouts (lines 130–134, 202–204). On December 29, 2026, it adds destination-specific verification, clarifies v1 creation policy and closure exceptions, and distinguishes Connect cross-border payouts from Global Payouts by recipient and country (lines 130–145, 212–216). The Account examples move from `2026-10-28.preview` to `2026-12-16.preview` without changing the active merchant `card_payments` prerequisite (both captures, lines 38–63).

Evidence — [[raw/stripe-connect-accounts-v2-migrate-integration-2026-12-29|Use the Accounts v2 API in your existing integration, December 29]] · Lines 19–33, 58–95 and 97–132 cover readiness, customer configuration, staged migration and closure. Webhook events, lines 134–197, covers verification and scope. Accounts API v2 limitations, lines 199–216, covers remaining v1 cases and payout routing.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-accounts-v2-migrate-integration-2026-12-29|December 29, 2026 · Use the Accounts v2 API in your existing integration]]

- [[raw/stripe-connect-accounts-v2-migrate-integration-2026-11-07|Connect integration migration to Accounts v2, 2026-11-07]]
