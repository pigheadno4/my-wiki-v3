---
title: "November 2026 Accounts v2 API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts"
raw_files:
  - "stripe-connect-accounts-v2-saas-platform-payments-billing-2026-12-29.md"
  - "stripe-connect-accounts-v2-2026-12-29.md"
  - "stripe-api-v2-core-accounts-2026-12-29.md"
  - "stripe-connect-saas-2026-11-07.md"
  - "stripe-connect-accounts-v2-2026-11-07.md"
  - "stripe-connect-accounts-v2-saas-platform-payments-billing-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-accounts-v2-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-accounts-v2-3p-api-ref-2026-11-07.md"
  - "stripe-api-v2-core-accounts-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## December 29, 2026 · Compare SaaS platform configurations for Accounts v1 and Accounts v2

A SaaS Connect platform can use one Accounts v2 `Account` with the Merchant configuration for shopper payments and the Customer configuration for billing the connected business. Accounts v1 requires a separate `Customer` and an ID mapping for subscription billing.

- Stripe recommends Accounts v2 for new platforms. Adding a configuration preserves previously supplied identity requirements. Adding Customer leaves the platform’s ability to collect application fees from a Merchant account intact (lines 9–19, 55–83).
- Use Accounts v1 for connected-account OAuth, recipient service agreements and requesting or managing `treasury`, `card_issuing_*`, deprecated capabilities such as `legacy_payments`, deprecated payment methods and certain public or private preview payment methods. New Connect integrations might first need to enable Accounts v1 support (lines 85–98).
- Use Connect cross-border payouts for connected accounts in supported destination countries. Use Global Payouts for other recipients or destinations without Connect cross-border payout support (lines 100–102).

November 7, 2026 directed platforms to Global Payouts for cross-border payouts (lines 103–105). December 29, 2026 distinguishes connected accounts in supported destination countries from other recipients and unsupported destinations and adds a comparison link (lines 100–102). The v1-only cases remain, but the OAuth link now points to Connect Standard accounts and new Connect integrations might need to enable v1 support before using the API (November lines 90–101, December lines 85–98). The revised headings and reformatted requirements table leave the field mappings and billing configurations unchanged (November lines 27–88, December lines 27–83). These edits establish no rollout date or universal v1 enablement requirement.

Evidence — [[raw/stripe-connect-accounts-v2-saas-platform-payments-billing-2026-12-29|Compare SaaS platform configurations for Accounts v1 and Accounts v2, December 29]] · The Accounts v2 API, lines 11–36, including property and requirement mappings at lines 27–34. Use Connect and Billing in API v1 with Accounts and Customers, lines 38–51. Use Connect and Billing in API v2 with Accounts, lines 53–83. Accounts API v2 limitations and Cross-border payouts, lines 85–102.

## December 29, 2026 · Connect and the Accounts v2 API

Connect platforms must supply `contact_email` when creating an Accounts v2 `Account` with `recipient`, regardless of the capabilities requested. Closing an `Account` is permanent and requires an exact match to its current `applied_configurations` in any order.

- Platforms can add configurations without collecting previously supplied requirements again. `merchant` enables payment acceptance, `customer` lets the platform charge the Account, and `recipient` enables transfers. Indirect charges require `stripe_balance.stripe_transfers` (lines 24–34).
- Use `customer_account` for a v2 Account configured as a customer. Attaching an eligible `PaymentMethod` automatically makes it available as a `PayoutMethod`. Global Payouts reuse requires recipient setup and activation (lines 86–107).
- Before closing, retrieve the Account and read `applied_configurations`. Omitting the parameter or listing missing or extra configurations causes `configs_must_match_to_close` (lines 117–135).
- Accounts v1 remains required for connected-account OAuth, recipient service agreements and the listed unsupported capabilities and payment methods. New Connect integrations might need to enable v1 support first (lines 137–150).
- Use Connect cross-border payouts for connected accounts in supported destination countries. Use Global Payouts for other recipients or destinations without Connect cross-border payout support (lines 152–154).

November 7, 2026 described Recipient transfers and the indirect-charge capability without specifying a creation email requirement (line 32). December 29, 2026 explicitly requires `contact_email` for every Recipient configuration at creation (line 34), adds conditional Global Payouts credential reuse (lines 101–105) and documents permanent closure with an exact configuration check (lines 117–135). November directed all cross-border payouts to Global Payouts (lines 121–123). December distinguishes connected-account transfers in supported countries from other recipients and unsupported destinations (lines 152–154). The v1 limitations remain, with a revised OAuth link and a new possible v1 enablement step (November lines 108–119, December lines 137–150). The Create example moves from `2026-10-28.preview` to `2026-12-16.preview`, and the SetupIntent example adds `pm_card_visa` (November lines 43, 88–96, December lines 45, 90–99). These edits do not establish a rollout date, mandatory preview version or required payment method.

Evidence — [[raw/stripe-connect-accounts-v2-2026-12-29|Connect and the Accounts v2 API, December 29]] · Use the Accounts v2 API to represent connected accounts, lines 22–84. Use Accounts as customers, lines 86–109. Existing Connect platforms using Accounts v1 and Customers v1, lines 111–115. Close an account, lines 117–135. Accounts API v2 limitations and Cross-border payouts, lines 137–154.

## December 29, 2026 · Accounts

The Stripe Accounts v2 reference now lists separate Reject and Unreject operations alongside Create, Update, Retrieve, List and Close. An Account represents a company, individual or other entity and combines identifying information with one or more product configurations.

The reference describes broad availability for Connect platforms, preview access for other users and support for the Global Payouts preview. Consult the individual operation references for rejection prerequisites and outcomes.

November 7, 2026 listed five operations ending with Close (lines 7–27). December 29, 2026 retains those five and adds `POST /v2/core/accounts/:id/reject` and `POST /v2/core/accounts/:id/unreject` (lines 7–35). The Account definition and preview scope are unchanged (November line 29, December line 37). The added listings establish no rollout date or change to request or response rules.

Evidence — [[raw/stripe-api-v2-core-accounts-2026-12-29|Accounts, December 29]] · Endpoints, lines 7–35, especially Reject an account and Unreject an account, lines 29–35. Account definition and availability, line 37.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Accounts and product configurations

An Accounts v2 Account represents a company, individual or other entity. It combines identifying information with configuration and settings for product capabilities. One Account can have multiple configurations, for example to act as a customer and a merchant. The November reference says Accounts v2 is broadly available to Connect platforms and available to other users in preview. It also describes Global Payouts preview support. These are dated product-level statements. (Raw line 29.)

### April 2025 Accounts v2 third-party tax preview

The April 30 changelog documents third-party tax calculation alongside Stripe Tax for v2 Accounts and points to the public preview guide for Connect and Billing. The REST instructions pin `Stripe-Version: 2025-04-30.preview`, even though the release URL is under Basil. The note gives no supported provider or Account-configuration list, request fields, activation steps or execution results (changelog raw lines 9–26).

> [!warning] Preview scopes differ
> The separate November 7, 2026 [[source-stripe-accounts-v2-use-accounts-as-customers#Preview enrollment and limits|Represent Customers with Accounts v2 guide]] lists third-party tax integrations as unsupported in the preview described there, with Stripe Tax supported (customer representation raw lines 172–193). The April release and November guide leave the availability boundary between their respective preview scopes unresolved.

See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

### December 2025 Clover Accounts v2 Connect rollout

The December 15, 2025 Clover release announces Accounts v2 availability for new Connect users. One Account can represent connected-account and customer activity using customer, merchant and recipient configurations in combination. Stripe describes shared KYC in this model, replacing the need for separate Accounts v1 and Customers v1 records for the same user in the examples it discusses. Stripe recommends Accounts v2 for new Connect integrations. Existing platforms can keep their existing integration. Those interested in Accounts v2 for new or existing connected accounts are directed to register in the Dashboard. The note gives no automatic migration, registration outcome, eligibility matrix or measured conversion. (December changelog lines 9–21.)

The REST and SDK tables list Account, Account Link, Account Person, Account Person Token, and Account Token resources. These tables give resource coverage without an operation-level migration contract. The direct REST upgrade uses `Stripe-Version: 2025-12-15.clover`. See [[stripe-accounts-v2#Accounts and configurations|Accounts v2 configurations]], [[source-stripe-accounts-v2-use-accounts-as-customers#Overview|customer representation guide]], and [[source-stripe-api-changelog#Named release families and preview companions|Clover release navigation]]. (Lines 25–82.)

### November 2026 Connect Accounts v2 guide

The November 7, 2026 Connect guide reuses identity and already-collected requirements when adding another configuration to a v2 Account. `merchant` enables payment acceptance, with `card_payments` and `stripe_balance.payouts`. `recipient` enables transfers with `stripe_balance.stripe_transfers`, which the guide requires for indirect charges. `customer` allows the platform to charge the Account as a customer and use `customer_account` for applicable payments, subscriptions and invoices (guide raw lines 9–32, 84–100). The capture shows a v1 SetupIntent request with `customer_account`. For the legacy v1 Account model, an Account ID cannot stand in for a Customer ID and the guide calls for creating a separate Customer to bill a connected account through subscriptions (lines 84–98).

The Create fixture pins `Stripe-Version: 2026-10-28.preview`, requests merchant card payments, and includes `configuration.merchant`, `identity`, and `requirements`. The guide says some v2 response properties default to `null` regardless of stored value unless requested through `include`. This example does not establish a general preview requirement or activation outcome (lines 34–82).

The guide says a v2 Account ID can be passed to an Accounts v1 endpoint, which returns a v1-shaped response and applies updates to corresponding v2 properties. For an existing v1 platform, it also describes using Accounts v2 to manage accounts created in v1, including assigning `customer`, and discourages indefinitely maintaining both versions. Treat these as guide-level migration statements. Use [[source-stripe-api-v2-core-accounts-retrieve#Identifier and access errors|the exact Retrieve endpoint reference]] for its own restrictions (lines 18, 102–106).

The guide directs readers to stay on Accounts v1 for connected-account OAuth, recipient service agreements, and requesting or managing `treasury`, `card_issuing_*`, deprecated capabilities such as `legacy_payments`, deprecated payment methods, and certain public/private preview methods. It points to Global Payouts for cross-border payouts (lines 108–123).

- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts#November 2026 Connect cross-border and Global Payouts comparison]] — Dated comparison of Connect cross-border payouts and Global Payouts.

- [[source-stripe-issuing-connect-v2]] — November 2026 Stripe guide — Set up an Issuing and Connect integration.

### November 2026 Accounts v2 SaaS payments and Billing

The November 7, 2026 guide recommends Accounts v2 for new SaaS Connect platforms that charge businesses for platform services. In v1, a platform billing a connected business through a subscription maintains a separate connected `Account` and `Customer` and maps their IDs. In v2, `merchant` lets that business collect shopper payments, while adding `customer` lets the platform collect payments, including subscription fees, from the same Account. Shared identity retains already-collected requirements. The platform can continue to collect application fees from the Merchant-configured Account after adding its Customer configuration. The diagrams distinguish shopper direct payments and their application fees from the connected business's subscription to the platform (guide raw lines 9–25, 43–88).

The guide maps v1 `business_profile.url` to `defaults.profile.business_url`, `business_profile.support_url` to `configuration.merchant.support.url`, and `business_profile.product_description` to `defaults.profile.product_description`. It contrasts v1 `currently_due`, `eventually_due`, and `past_due` arrays with one v2 requirements array, per-entry `requirements.entries.minimum_deadline.status`, and earliest-due `requirements.summary.minimum_deadline.status` (lines 27–41).

The guide retains Accounts v1 for connected-account OAuth, recipient service agreements, `treasury`, `card_issuing_*`, deprecated capabilities such as `legacy_payments`, deprecated payment methods, and certain public/private preview methods. Global Payouts is the guide's separate cross-border payout route. For supported request shapes and event scope, see [[source-stripe-accounts-v2-use-accounts-as-customers#Interoperability and events]] (lines 90–105). The guide contains no full setup contract or observed charge, fee collection, or subscription outcome.

- [[raw/stripe-connect-saas-essential-tasks-2026-11-07]] — Connect SaaS essential tasks navigation and implementation checklist.

#### November 2026 Connect SaaS platform payment and billing paths

The November 7, 2026 SaaS overview uses Accounts v2 for platforms that extend Stripe products or payment processing to connected merchants. The connected merchants accept payments from their own customers and receive payouts from their Stripe balances. In the guide, selling the SaaS platform’s own subscriptions directly to its customers does not by itself require Connect. [Raw lines 5–13.](../../raw/stripe-connect-saas-2026-11-07.md#L5-L13)

| SaaS model in the guide | Charge and merchant of record | Fees and negative balances |
| --- | --- | --- |
| Stripe-owned pricing | The connected merchant is merchant of record and accepts customer payments via direct charges. | The merchant pays Stripe and assumes liability for its negative balance in this model. The guide says Stripe does not charge the platform in this model. Qualifying platforms can earn revenue share if connected accounts meet product activation targets. |
| Buy rate | The connected merchant remains merchant of record and accepts direct or destination `on_behalf_of` charges. | The platform purchases and white-labels Stripe processing and pays Stripe. The merchant is liable to the platform for its negative balance. |

Both models can monetize through platform subscription fees or per-transaction application fees. The buy-rate guide points to the Platform Pricing Tool to automate application-fee logic. The diagrams illustrate money movements and prices. They establish no actual fee, revenue-share entitlement or general configuration compatibility. See [[source-stripe-connect-accounts-v2-connected-account-configuration#Fees and losses|connected-account fee and loss configuration]] and [[source-stripe-connect-cost-passthrough#November 2026 Connect cost passthrough|the separate cost passthrough guide]] for their respective scopes. [Raw lines 15–65.](../../raw/stripe-connect-saas-2026-11-07.md#L15-L65)

## Account operations

| Operation | Accounts v2 endpoint |
| --- | --- |
| Create | `POST /v2/core/accounts` |
| Update | `POST /v2/core/accounts/{id}` |
| Retrieve | `GET /v2/core/accounts/{id}` |
| List | `GET /v2/core/accounts` |
| Close | `POST /v2/core/accounts/{id}/close` |

Use the individual references for request, visibility and failure details. (Raw lines 7–27.)

- [[raw/stripe-changelog-clover-2025-11-17-accounts-v2-tokens-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 Account Token and Person Token preview.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Overview|Stripe Accounts v2]]
- [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]]
- [[source-stripe-api-v2-core-accounts-create|Create an Accounts v2 Account]]
- [[source-stripe-api-v2-core-accounts-close|Close an Accounts v2 Account]]
- [[source-stripe-api-accounts|Connect Accounts v1 API]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]

## Raw Sources

- [[raw/stripe-connect-accounts-v2-saas-platform-payments-billing-2026-12-29|December 29, 2026 · Compare SaaS platform configurations for Accounts v1 and Accounts v2]]

- [[raw/stripe-connect-accounts-v2-2026-12-29|December 29, 2026 · Connect and the Accounts v2 API]]

- [[raw/stripe-api-v2-core-accounts-2026-12-29|December 29, 2026 · Accounts]]

- [[raw/stripe-connect-accounts-v2-2026-11-07|Connect and the Accounts v2 API, 2026-11-07]]
- [[raw/stripe-connect-accounts-v2-saas-platform-payments-billing-2026-11-07|Accounts v1 and v2 SaaS platform configurations, 2026-11-07]]
- [[raw/stripe-changelog-clover-2025-12-15-accounts-v2-2026-11-07|December 15, 2025 Clover Accounts v2 Connect rollout changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-accounts-v2-3p-api-ref-2026-11-07|April 30, 2025 Accounts v2 third-party tax preview changelog]]
- [[raw/stripe-api-v2-core-accounts-2026-11-07|November 2026 Accounts v2 family reference]]
- [[raw/stripe-connect-saas-2026-11-07|November 7, 2026 Build a SaaS platform overview]]
