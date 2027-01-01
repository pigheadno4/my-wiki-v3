---
title: "Stripe — Create a Financial Connections Session"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/sessions/create"
raw_files:
  - "stripe-financial-connections-relink-api-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-financial-connections-session-defaults-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-rename-financial-connections-countries-filter-to-country-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-financial-connections-advanced-session-config-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-financial-connections-hosted-relink-api-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-financial-connections-relink-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-financial-connections-additional-filters-2026-11-07.md"
  - "stripe-api-financial-connections-sessions-create-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, sessions, permissions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents server-side `POST /v1/financial_connections/sessions`. Pass the returned Session's `client_secret` to Stripe.js to launch the Financial Connections authorization flow (raw lines 5–7, 18–27 and 97–99).

- [[source-stripe-api-financial-connections-sessions-object#November 2025 Clover Financial Connections client secret]] — 2025-11-17.clover reference. Hosted Session client_secret omission and the nullable response schema.

## Permissions and client return

The required `permissions` array lists the access features to request. The documented values are `balances`, `ownership`, `payment_method` and `transactions`. The optional `prefetch` array asks Stripe to retrieve balances, ownership or transaction data upon account creation. Requested permissions and prefetch do not establish a grant or completed data retrieval. The optional `return_url` applies to webviews and returns the user to the app after OAuth login in the native browser (raw lines 58–95).

The capture labels `account_holder`, `filters`, `limits` and `manual_entry` optional at the top level. Its linked parameter details are separate references (raw lines 70–80).

- [[source-stripe-financial-connections#November 2026 Stripe Financial Connections overview]] — Financial Connections product availability, use cases and integration access.

- [[source-stripe-financial-connections-ach-direct-debit-payments#November 2026 Financial Connections for ACH Direct Debit]] — Bank-account connection, verification and ACH Direct Debit integration scope.

- [[source-stripe-financial-connections-deployment-checklist#November 2026 Financial Connections deployment checklist]] — Web deployment, environment, client and connection integration checks.

- [[source-stripe-financial-connections-fundamentals#November 2026 Financial Connections integration fundamentals]] — Account linking, permissions and data refresh fundamentals.

- [[source-stripe-financial-connections-pre-collected-consent#November 2026 Financial Connections pre-collected consent]] — Provider consent requirements and scope of related SDK and API flow.

- [[source-stripe-financial-connections-relink#November 2026 Financial Connections relink route selection]] — Relink eligibility, hosted and API route selection and account-state guidance.

- [[source-stripe-financial-connections-relink-api-payments-or-payouts#November 2026 Financial Connections relink for payments or payouts]] — Relink flows to restore payment or payout account access.

### September 2024 Acacia standalone Session subcategory filters

In `2024-09-30.acacia`, the REST change table adds `account_subcategories` under `filters` on the standalone Financial Connections Session Create request and on the [[source-stripe-api-financial-connections-sessions-object#Configuration, requests and collected accounts|Session object's filters]]. The release adds `mortgage`, `line_of_credit` and `credit_card` alongside the previously supported `checking` and `savings`. It leaves filter combinations, empty selections and eligibility for payment use unspecified (Changelog raw lines 5–17 and 59–66).

The binding table lists additions for Python, Java, Node.js, Go and .NET, with no binding change for Ruby or PHP. The role of the filter here is account selection in a standalone Session. See [[source-stripe-ach-direct-debit#September 2024 Acacia Financial Connections payment-method filters|ACH Direct Debit]] for the separate payment-method collection path (Changelog raw lines 19–55 and 147–149).

### January 2026 preview Financial Connections relinking

The January 28, 2026 Clover changelog documents `relink_options` for reconnecting deactivated Financial Connections Accounts and, where applicable, their Tokenized Account Numbers. Pass `relink_options.authorization` for all Accounts covered by one Authorization. Add `relink_options.account` to target a specific Account under that Authorization.

On the Account or Authorization, `status_details.inactive.action` indicates whether relinking is possible. A completed Session’s `relink_result` indicates whether the user relinked the expected Authorization or failed to complete authentication. The changelog says successful authentication returns the Authorization and associated Accounts to `active`. It separately says the Accounts associated with previously deactivated Tokenized Account Numbers return to `transactable`. The capture leaves the relationship between those status descriptions and the action/result enum values unspecified.

The REST change table adds the Authorization resource and Retrieve operation, `authorization` and `status_details` on Account, `relink_options` on Session and Session Create, and `relink_result` on Session. The same table changes Session Create `account_holder` from required to optional. It leaves the conditions for omitting that field unspecified. The upgrade instruction pins `Stripe-Version: 2026-01-28.preview`.

See [[source-stripe-api-financial-connections-sessions-object#Configuration, requests and collected accounts|Session object configuration]], [[source-stripe-api-financial-connections-accounts-object#Link status and permissions|Account link status and permissions]], and [[source-stripe-api-changelog#Named release families and preview companions|API changelog preview navigation]].

- [[source-stripe-financial-connections-relink-api-data-products#November 2026 Financial Connections relink for data products]] — Data product relink sessions, identity and permission restoration.

### November 2026 Financial Connections API relink outcomes

For embedded relink, the November 7 guide creates a Session on the server with `relink_options.authorization`, then passes the returned `client_secret` to the client for `stripe.collectFinancialConnectionsAccounts`. The Authorization scopes reauthentication to an institution and lets the customer relink any eligible account there. The request example associates an existing Customer and asks for `payment_method` and `balances` permissions. The guide gives no Stripe API version for its examples (raw lines 9–35).

Handle a returned SDK error first. If the SDK returns a Session, the example treats `relink_result.authorization` as success and directs the integration to use the Session’s accounts on the server. If `relink_result.failure_reason` is set, `no_account` means the customer authenticated without linking an eligible account, `no_authorization` means the customer did not successfully authenticate with the institution, and `other` means an unexpected failure. The guide mentions optional webhook handling for successful relinks and leaves specific event names unspecified (raw lines 11–17 and 35–64).

For payments or payouts, the guide points to [[source-stripe-financial-connections-relink-api-payments-or-payouts#November 2026 Financial Connections relink for payments or payouts|account-selection controls]] such as `filters.account_subcategories` and `limits.accounts`. For data products, see [[source-stripe-financial-connections-relink-api-data-products#November 2026 Financial Connections relink for data products|reconciliation across Authorization accounts]]. See [[source-stripe-financial-connections-relink#November 2026 Financial Connections relink route selection|the route comparison]] for hosted versus embedded relink (raw lines 66–74).

### March 2026 preview Financial Connections hosted relink

The March 25, 2026 preview changelog lets integrations configure hosted relink when creating a Financial Connections Session. Previously, hosted relink configuration was available only through the Dashboard. An integration can include the hosted-page link in its own email or notification. The release directs integrations to email `financial-connections-beta+hosted-relink-api@stripe.com` to request preview access.

The REST table adds `hosted` and `ui_mode` to both Session Create and the returned Session object. It lists `url` only on the [[source-stripe-api-financial-connections-sessions-object#Configuration, requests and collected accounts|Session object]]. The direct REST upgrade uses `Stripe-Version: 2026-03-25.preview`. The release leaves nested options, URL lifetime and reuse, access approval, and relink outcomes unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[source-stripe-financial-connections-relink-hosted#November 2026 Financial Connections hosted relink]] — Dashboard-hosted relink workflow with dates and scope.

### July 2026 Dahlia Financial Connections advanced session configuration

The July 29, 2026 Dahlia changelog documents explicit Financial Connections Session Create controls where account holder type had previously determined behavior (changelog raw lines 9–23).

- `filters.require_payment_method_support=all` requires every linked account to be payment-eligible. `at_least_one` requires at least one payment account and allows others. `none` applies no payment-eligibility restriction.
- `limits.accounts` sets the maximum number a user can link in the session.
- `manual_entry.mode=automatic` leaves the manual-entry fallback to Stripe. `disabled` removes it. When the user completes manual entry, the returned Session has `bank_account_token`.

The REST table lists `limits`, `manual_entry` and the new filter on Create and the returned object. It lists `bank_account_token` on the object only. The separate `financial_connections.account.supported_payment_method_types_updated` event notifies subscribers when account payment eligibility is confirmed after account number retrieval. REST lists the Account event, `Event.type` and WebhookEndpoint Create and Update `enabled_events` (changelog raw lines 17–43). Direct REST upgrade uses `Stripe-Version: 2026-07-29.dahlia` (lines 147–154).

The release leaves numeric bounds, omitted-option defaults, cases that trigger the automatic fallback, validation errors, the event payload or delivery order, and any successful debit unspecified. See [[source-stripe-api-financial-connections-sessions-object#Configuration, requests and collected accounts|Session response fields]] and [[source-stripe-api-events-types#Trigger distinctions|event trigger distinctions]].

- [[source-stripe-api-financial-connections-sessions-create#September 2026 Endive Financial Connections Session defaults]] — 2026-09-30.endive reference. Dated Financial Connections Session default settings.

### September 2026 Endive Financial Connections Session defaults

The September 30, 2026 Endive changelog standardizes the defaults for omitted Financial Connections Session Create options across account holder types (changelog raw lines 9–15).

| Omitted option | Default |
| --- | --- |
| `limits[accounts]` | No maximum on the number of accounts the user can link. |
| `manual_entry[mode]` | `disabled`. |
| `filters[require_payment_method_support]` | `none`. Linked accounts need neither payment support nor successful retrieval of account and routing numbers. |
| `filters[account_subcategories]` | All supported subcategories: `checking`, `savings`, `mortgage`, `line_of_credit` and `credit_card`. |
| `filters[country]` | The requesting merchant’s country when supported, otherwise the US. |

Some earlier connected-account Sessions could default to one checking or savings account, required payment support, automatic manual entry, and the connected account’s country. That was an example of holder-specific behavior. Set the needed options explicitly to preserve former behavior. For payment-eligible accounts and successful account and routing number retrieval, set `filters[require_payment_method_support]` to `all` or `at_least_one`. `manual_entry[mode]=automatic` requires one of those payment-support settings (raw lines 17–27).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 31–38). The note gives no complete supported country list, past defaults for every holder, or validation error. See [the separately documented country filter rename](https://docs.stripe.com/changelog/endive/2026-09-30/rename-financial-connections-countries-filter-to-country.md).

## Example and related routes

The sample first creates a Customer. Its authenticated request uses `Stripe-Version: 2026-10-28.endive`, selects that Customer as the holder, requests `payment_method` and `balances`, and sends `filters[country]=US`. Its non-live response shows singular `filters.country` and an empty accounts list. The separate [[source-stripe-api-financial-connections-sessions-object|Session object example]] instead shows a `filters.countries` array. Keep the examples scoped to their captures. They do not establish a universal nested filter shape or a completed authorization (Create raw lines 9–56, Session object capture lines 25–30).

- [[stripe-ios-sdk#Financial Connections and Identity]] — native Session-based linking in the iOS SDK.
- [[stripe-ach-direct-debit#Verification]] and [[source-stripe-ach-accept-payment]] — separate ACH bank linking and permission context.
- [[source-stripe-api-financial-connections-accounts]] — the linked Account resource and data refresh operations.

- [[source-stripe-financial-connections-use-cases#November 2026 Financial Connections use cases]] — Use-case routes with product-specific account data and integration bounds.

### September 2026 Endive Financial Connections country filter rename

The September 30, 2026 Endive changelog renames Financial Connections Session Create’s `filters.countries` array to `filters.country`, a single country-code string. The old array used only its first element. Update Create requests to use the singular key with a string. Stripe says the old key or an array value now produces an error and gives no exact HTTP status, error code, supported-country list, or omission rule. Direct REST uses `Stripe-Version: 2026-09-30.endive` for the upgrade (changelog raw lines 9–17 and 77–86).

The REST table adds `country` to the Create request filter and removes `countries` on both the Create request and returned Session object. It gives no corresponding singular addition on the returned object. Consult the separately scoped Create example above and [[source-stripe-api-financial-connections-sessions-object#Example and related routes|standalone Session object example]]. The changelog leaves the complete response shape and a successful account-linking outcome unresolved (changelog raw lines 21–26).

## Related raw API references

- [[raw/stripe-api-financial-connections-sessions-2026-11-07|Financial Connections Sessions API family]]

## Raw Sources

- [[raw/stripe-financial-connections-relink-api-2026-11-07|November 2026 capture]]

- [[raw/stripe-changelog-endive-2026-09-30-financial-connections-session-defaults-2026-11-07|September 2026 Endive Financial Connections Session defaults]]
- [[raw/stripe-changelog-endive-2026-09-30-rename-financial-connections-countries-filter-to-country-2026-11-07|September 30, 2026 Endive Financial Connections country filter rename changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-financial-connections-advanced-session-config-2026-11-07|July 2026 Dahlia Financial Connections advanced session configuration changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-financial-connections-hosted-relink-api-2026-11-07|March 2026 preview Financial Connections hosted relink changelog]]
- [[raw/stripe-changelog-clover-2026-01-28-financial-connections-relink-2026-11-07|January 2026 preview Financial Connections relinking changelog]]
- [[raw/stripe-changelog-acacia-2024-09-30-financial-connections-additional-filters-2026-11-07|Standalone Financial Connections Session subcategory filters, API 2024-09-30.acacia]]
- [[raw/stripe-api-financial-connections-sessions-create-2026-11-07|Create a Session, captured 2026-11-07]]
