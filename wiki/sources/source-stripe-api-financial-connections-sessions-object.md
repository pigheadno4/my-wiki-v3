---
title: "Stripe — Financial Connections Session object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/sessions/object"
raw_files:
  - "stripe-api-financial-connections-sessions-object-2026-12-29.md"
  - "stripe-changelog-clover-2025-11-17-financial-connections-client-secret-2026-11-07.md"
  - "stripe-api-financial-connections-sessions-object-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, sessions, permissions]
---

## December 29, 2026 · The Session object

A Stripe `financial_connections.session` lists the accounts collected for an account holder and records the permissions requested for those accounts. When present, `client_secret` lets the client launch authentication.

- `permissions` records requests for balances, ownership, payment method creation or transactions. Nullable `prefetch` separately records data requested for retrieval upon account creation.
- Only webview integrations use `return_url` to return the user to the app after OAuth login in the native browser.

On 2026-11-07, the example used `filters.countries` with `["US"]`, and the `livemode` description identified test mode as `false` (lines 25–30, 64–65). On 2026-12-29, the example uses `filters.country` with `"US"`, and the description explicitly includes sandbox objects among all non-live objects with `livemode=false` (lines 25–28, 62–63). Both captures describe `filters` as nullable and set `livemode=true` for live objects (2026-11-07 lines 58–59, 64–65 and 2026-12-29 lines 56–57, 62–63). The example alone establishes no version-specific migration requirement.

Evidence — [[raw/stripe-api-financial-connections-sessions-object-2026-12-29|The Session object, December 29]] · The Session object, lines 9–34. Attributes, lines 44–63, 68–96.

Related — [[stripe]] · [[stripe-financial-connections]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `financial_connections.session`. The nullable `account_holder` identifies the holder, and `accounts` lists accounts collected during the Session. The nullable `bank_account_token` holds account information if the user entered details manually. The nullable `client_secret` goes to the client to launch authentication (raw lines 38–56).

- [[source-stripe-ach-direct-debit#September 2024 Acacia Financial Connections payment-method filters]] — 2024-09-30.acacia reference. Financial Connections subcategory filters for payment-method creation.

## Configuration, requests and collected accounts

The nullable `filters`, `limits` and `manual_entry` describe collection restrictions, Session limits and manual-entry settings. `permissions` records requests for balances, ownership, payment method creation or transactions. The separate nullable `prefetch` field records data requested upon account creation. Use the Account object to inspect its granted permissions (Session object raw lines 58–95, Account object capture lines 94–107).

`return_url` is nullable and applies only to a webview integration. After OAuth login in the native browser it returns the user to the app (raw lines 97–98).

- [[source-stripe-api-financial-connections-sessions-create#September 2024 Acacia standalone Session subcategory filters]] — 2024-09-30.acacia reference. Acacia standalone Financial Connections Session filter scope.

- [[source-stripe-api-financial-connections-sessions-create#January 2026 preview Financial Connections relinking]] — 2026-01-28.preview reference. Dated Financial Connections session relink inputs, returned data and account scope.

- [[source-stripe-api-financial-connections-sessions-create#March 2026 preview Financial Connections hosted relink]] — 2026-03-25.preview reference. Dated hosted Financial Connections relink inputs and returned fields.

- [[source-stripe-api-financial-connections-sessions-create#July 2026 Dahlia Financial Connections advanced session configuration]] — 2026-07-29.dahlia reference. Dated explicit Session configuration switches and associated readback routes.

### November 2025 Clover Financial Connections client secret

In `2025-11-17.clover`, the Financial Connections Session's `client_secret` becomes optional. The release says Stripe previously set it on all Sessions and limits omission to Sessions created with `ui_mode=hosted`. Stripe describes the change as backward compatible because the existing flows keep their secret. The REST change table shows `string → nullable(string)`, while the prose says “omitted.” There is no hosted response fixture to determine whether the key is absent or explicitly null, and the note gives no full hosted handoff contract. (November changelog lines 9–21.)

Ruby, Python, PHP and Node.js list a nullable binding, with Java, Go and .NET marked unaffected in the change tables. The direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. See [[source-stripe-api-financial-connections-sessions-create#Overview|Create a Financial Connections Session]] for the separately captured client-secret flow and [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for release navigation. (Lines 23–68.)

## Example and related routes

The non-live fixture shows a Customer holder, empty collected accounts and requests for balances and payment method creation. The fixture uses a `filters.countries` array. The separate [[source-stripe-api-financial-connections-sessions-create|Create Session reference]] illustrates `filters[country]` and a singular `filters.country` field in its Endive example. The two captures do not establish a universal nested filter shape (Session object raw lines 9–36, Create Session capture lines 19–26 and 46–50).

- [[source-stripe-api-financial-connections-sessions-create#September 2026 Endive Financial Connections country filter rename]] — September Endive documents the countries-to-country migration. Compare it with the two separately captured fixtures above.

- [[source-stripe-api-financial-connections-accounts-object]] — linked Account data and permission grants.
- [[stripe-ios-sdk#Financial Connections and Identity]] — native client context.
- [[stripe-ach-direct-debit#Verification]] and [[source-stripe-ach-accept-payment]] — separate ACH linking workflow.

## Raw Sources

- [[raw/stripe-api-financial-connections-sessions-object-2026-12-29|December 29, 2026 · The Session object]]

- [[raw/stripe-changelog-clover-2025-11-17-financial-connections-client-secret-2026-11-07|November 17, 2025 Clover Financial Connections client secret changelog]]
- [[raw/stripe-api-financial-connections-sessions-object-2026-11-07|Financial Connections Session object, captured 2026-11-07]]
