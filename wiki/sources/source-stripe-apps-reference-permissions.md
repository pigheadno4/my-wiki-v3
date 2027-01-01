---
title: "Stripe — Apps permissions reference"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/reference/permissions"
raw_files:
  - "stripe-stripe-apps-reference-permissions-2026-12-29.md"
  - "stripe-stripe-apps-reference-permissions-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · Permissions reference

Stripe App developers request permissions in the `permissions` array of `stripe-app.json` or through the CLI. Installing users must accept them before using the app, and an unauthorized action may raise an invalid request error.

- Request at least one corresponding permission for each API object the app reads, writes or expands and each event it subscribes to. The captured Event permissions section supplies no event-by-event mapping. (L66–68, L156–163)
- `webhook_read` covers listing and retrieving destination configurations. `webhook_write` covers creating, updating and deleting webhook endpoints and event destinations, listing and retrieving all `Event` objects and receiving payloads, including object snapshots in snapshot events. (L155)

> [!warning] Contradiction
> How Stripe Apps work requires an app to have read permission on an object to listen for its webhook events. Permissions reference says destinations can subscribe across the account and deliver payloads even when the key lacks read access to the triggering resource. The guides do not explain how these conditions interact or establish that `webhook_write` alone satisfies every app subscription requirement. Subsequent API calls require permission from the relevant API. (December 29, 2026, How Stripe Apps work L117–118, Permissions reference L155–158)
>
> Secrets describes retrieval but lists only `secret_write`. Accounts, Object Definitions, Money Management Payout Intents and Recipient Verifications describe write operations but list only read permissions. The table does not identify which permissions authorize those additional operations. (L94, L121, L136–137, L145)

On November 7, 2026, Stripe described account-wide webhook subscriptions, endpoint listing and destination management. On December 29, 2026, it explicitly documented destination payload delivery when the key lacks underlying resource read access, destination configuration retrieval, deletion and `webhook_write` access to all `Event` objects and snapshot payloads. (Permissions reference, November L154, December L155) How Stripe Apps work separately requires object read permission for an app to listen for webhook events. The interaction remains unresolved. (December 29, 2026, L117) December removed the unsupported Account Links read description and explicitly included report generation under Financial Reports read access, with equivalent write access. November had described report creation under write access alone. (Permissions reference, November L86, L143, December L86, L144)

Evidence — [[raw/stripe-stripe-apps-reference-permissions-2026-12-29|Permissions reference, December 29]] · Manage permissions L26–62, Object permissions L64–155, especially Invoices L76, Checkout Sessions L84, Accounts L94, Customers L102, Payment Methods L112, Payment Retry Evaluations L114, Tokens L120, Provisioning L140–142, Financial Reports L144 and Webhook Endpoints L155, Event permissions L156–158.

Related December 29 guidance — [[source-stripe-apps-how-stripe-apps-work#December 29, 2026 · How Stripe Apps work|How Stripe Apps work]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps reference documented how developers requested permissions through the app manifest or CLI, how installing users accepted them, and which permissions applied to API objects, expanded responses and event subscriptions.

## Key takeaways and detail locators

- Developers listed permissions in the `permissions` array of `stripe-app.json`. The CLI command `stripe apps grant permission` took a permission name and an explanation shown during installation. Developers repeated it for each permission and could remove one with `stripe apps revoke permission`. Installing users had to accept the listed permissions before using the app. An unauthorized action could raise an invalid request error. (L17–61)
- Apps had to request at least one corresponding permission for every API object they read or wrote and for each object they expanded in a response. The resource table listed permission names and operations by product. Prices used `plan_read` and `plan_write`, for example. (L64–77, L69–154)
- `balance_transaction_source_read` allowed expansion of the Balance Transaction `source` attribute and implied read access to Application Fees, Balance, Financing Transactions, Payouts, Transfers and Balance Transfers. (L97)
- The reference listed `confirmation_token_client_read` and `confirmation_token_client_write` for client-side confirmation tokens and `confirmation_token_read` for server-side retrieval. It scoped `issuing_read` and `issuing_write` to the Issuing Dashboard interface. (L99–100, L127)
- `event_read` allowed listing and retrieving all event types. Subscribing required at least one corresponding permission for each event. The captured Event permissions section supplied no event-by-event mapping. (L103, L155–162)
- Stripe marked webhook endpoint and event destination access as sensitive because it allowed account-wide event subscriptions. `webhook_read` allowed listing endpoints and `webhook_write` allowed creating and managing destinations. (L154)
- The reference described Accounts v2 as generally available to Connect users and in public preview for other Stripe users. It directed preview participants to enable **Reusable payment methods for Global Payouts** under Account previews and features in the Dashboard and specify a preview version in code. Stripe recommended customer-configured Account objects for most use cases. (L9–15)

> [!warning] Contradiction
> Account Links and Secrets listed only `account_link_write` and `secret_write`, respectively, while describing read access too. Accounts, Object Definitions, Money Management Payout Intents, Recipient Verifications and Financial Reports listed only read permissions while describing write operations. The reference did not resolve which permissions authorized those additional operations. (L86, L94, L120, L135–136, L143–144)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-reference-permissions-2026-12-29|December 29, 2026 · Permissions reference]]

- [[raw/stripe-stripe-apps-reference-permissions-2026-11-07|stripe-apps/reference/permissions · 2026-11-07]]
