---
title: "Connected-account payout destinations"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/payouts-bank-accounts"
raw_files:
  - "stripe-connect-payouts-bank-accounts-2026-12-29.md"
  - "stripe-financial-connections-connect-payouts-2026-11-07.md"
  - "stripe-connect-payouts-bank-accounts-2026-11-07.md"
tags: [stripe, connect, payouts, financial-connections, bank-accounts]
---

## December 29, 2026 · Manage payout accounts for connected accounts

A Stripe Connect platform can view every connected account’s payout destinations, but can create, update or delete them only for accounts without a Stripe-hosted Dashboard. Stripe recommends the External Bank Accounts and External Account Cards APIs for Accounts v1 and v2, with no required update for existing v1 integrations managing `external_account`.

- Use the dedicated create endpoints to add destinations. Updating `external_account` replaces data by default and the illustrated attachment deletes the previous same-currency default. Before deleting a default in the account’s default currency or where another destination shares its currency, first designate another default for that currency.
- The separate live-only Express update code requires platform liability for negative balances and excludes full Dashboard accounts. Verify the requester’s identity, document the request and check owner information before generating the seven-day code. Confirm owner information and accept sole legal and financial liability for errors from incorrect changes before sending it.

On November 7, 2026, viewing required absence of full Dashboard access or enabled platform controls. Direct changes required neither full nor Express Dashboard access and platform liability for negative balances (lines 2033–2035). On December 29, 2026, the guide allows viewing across all connected accounts and states only the absence of a Stripe-hosted Dashboard for direct changes (lines 2040–2042). It adds Accounts v2 customer and default-currency instructions and a preview creation example while retaining default replacement and safeguards for deleting default destinations (November lines 147–161, 2099–2119 and December lines 143–167, 2095–2116).

Evidence — [[raw/stripe-connect-payouts-bank-accounts-2026-12-29|Manage payout accounts for connected accounts, December 29]] · December 29, 2026, lines 9, 28–71, 131–172, 261–302, 343–352, 799–868, 2036–2116 and 2118–2151.

Related — [[stripe]] · [[stripe-payouts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 connected-account payout destinations

The November 7, 2026 [[stripe|Stripe]] Connect guide covers collecting, attaching and managing connected-account external bank accounts or debit cards for payouts. It recommends Stripe-hosted or embedded onboarding and separately recommends US Financial Connections for bank accounts. The introductory Link-reuse statement is scoped to Accounts v1. See [collection options](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L9-L57).

### Stripe-hosted and embedded collection

When the platform collects requirements, the guide allows opting out using `external_account_collection=false` in the embedded Account Session or the hosted external-account settings. Platforms liable for losses can adjust debit-card collection, require a first bank account to support auto debit and allow up to ten external accounts per currency. US Financial Connections collects bank accounts only. If instant verification fails in this flow, it falls back to manual entry, and the specified bank account attaches after onboarding. The manual form uses the country’s fields. On the server, list linked Financial Connections accounts with both `account_holder[account]` and `Stripe-Account` set to the connected Account ID. Keep the account header on later retrieval and refresh calls and use only configured data permissions. See [settings and linked-account data](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L26-L127).

### Custom US bank collection and attachment

For platform-collected verification this guide requires live Financial Connections approval and enabling US bank account in Dashboard. Create a server-side SetupIntent with a Customer ID, `automatic_payment_methods[enabled]=true`, `flow_directions[]=outbound`, and optional Financial Connections permissions. Client variants use the SetupIntent secret and account holder’s full name. Handle cancellation, errors and missing details separately from `requires_confirmation`. Create a Bank Account Token on the server from the SetupIntent’s PaymentMethod only after confirmation succeeds, then attach the token as the external payout account. To disable manual fallback, set `payment_method_options[us_bank_account][verification_method]=instant`. The [server retrieval example](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L302-L333) expands `payment_method` and shows `payment_method.us_bank_account.financial_connections_account`, which can be null. The [Web client fixture](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L222-L226) checks `setupIntent.payment_method.financial_connections_account` directly, with no `us_bank_account` segment. The capture leaves the difference unresolved. The outbound-only setup cannot process payments. For dual use, the guide removes `flow_directions` and obtains a mandate. Manual entry in that pattern triggers microdeposit verification.

See [server setup and Web](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L129-L346), [iOS](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L348-L584), [Android](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L586-L790), and [React Native](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L792-L1007). For manual bank detail validation, use the [country-specific format table and cross-border qualifiers](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L1009-L2029).

### November 2026 Financial Connections for Connect payouts

The separate November 7 Financial Connections payout guide distinguishes accounts by platform liability for negative balances. Where the platform is liable, including its Custom and Express examples, the guide describes collecting tokenized account and routing numbers for payouts and enabling Financial Connections in hosted Connect Onboarding or the platform's own flow. Where the platform is not liable, including its Standard example, the guide says account onboarding always uses Financial Connections and the platform cannot access additional bank account data for those accounts (Financial Connections payout guide raw lines 9–19 and 28–32).

In the platform-liable onboarding path, US Stripe platforms can optionally request the account's permission to retrieve additional balances, transactions and ownership data. The guide describes Link bank-detail reuse as a possible way to reduce the number of onboarding steps (Financial Connections payout guide raw lines 19–26). See [[source-stripe-financial-connections#November 2026 Stripe Financial Connections overview|Financial Connections product and geographic scope]] and [[source-stripe-api-financial-connections-accounts-object|Financial Connections Account object]] for the separate routes.

- [[raw/stripe-js-financial-connections-collect-bank-account-token-2026-11-07]] — November 2026 raw reference — Use Financial Connections to collect a bank account Token for payouts.

### Management, currency and destination eligibility

The guide permits platform viewing for accounts without full Stripe Dashboard access or with platform controls enabled. Its direct create, update and delete workflow requires accounts without either full or Express Dashboard access and platform liability for negative balances. The separate November External Bank Account Create and Delete API references name `controller.requirement_collection=application` for those operations. Their exact operation scopes and the management guide’s Dashboard/loss description should stay attributable to their own sources.

Updating the connected Account’s `external_account` replaces existing data by default. In the illustrated attach flow the new destination becomes the default for its currency and deletes any previous same-currency default. Use the dedicated External Bank Account or Card Create endpoint to add another destination. Use `default_for_currency` to route among destinations of the same currency. Before deleting a default tied to the Account’s default currency or with another same-currency destination, make another same-currency destination the default. See [Account update attachment](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L273-L298) and [management and safeguards](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L2031-L2119).

> [!warning] Contradiction
> The payout-destinations capture lists non-prepaid local debit cards in Canada, Singapore and the US, with a 9,999 per-payout cap in the corresponding currency, Canada and Singapore instant-only, and other countries unsupported in its table. It rules out a negative payout against a debit card. The separate [[source-stripe-connect-instant-payouts#Account and destination eligibility|Connect Instant Payouts guide]] lists eligible debit cards for additional countries, including Great Britain and Australia. The two tables serve different documented flows and leave overlap for a specific destination unresolved. See [payout destination card restrictions](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L2072-L2095) and [Instant Payouts external-account eligibility](../../raw/stripe-connect-instant-payouts-2026-11-07.md#L48-L68).

### Express external-account update code

This live-only flow requires platform loss liability and excludes full Stripe Dashboard accounts. In Express, the update code takes the place of the usual prompt for existing account details or identity verification. It expires after seven days and can be replaced if it expires before use. Support Associate, Support Specialist, Developer, Administrator and Super Administrator can generate it. Verify the requester’s identity, document the request and check owner information before accepting sole legal and financial liability for errors from an incorrect change and sending the code to the connected account owner. See [update code eligibility, roles and steps](../../raw/stripe-connect-payouts-bank-accounts-2026-11-07.md#L2121-L2154). The guide shows no verified account, successful attachment, code use or payout result.

## Related Pages

- [[source-stripe-payouts#Bank accounts and currencies|Bank accounts and currencies]]
- [[source-stripe-api-external-account-bank-accounts-create#Currency default|External Bank Account Create and currency default]]
- [[source-stripe-api-external-account-bank-accounts-delete#Default-destination safeguards|External Bank Account Delete and default safeguards]]
- [[source-stripe-connect-instant-payouts#Account and destination eligibility|Connect Instant Payouts account and destination eligibility]]

## Raw Sources

- [[raw/stripe-connect-payouts-bank-accounts-2026-12-29|December 29, 2026 · Manage payout accounts for connected accounts]]

- [[raw/stripe-financial-connections-connect-payouts-2026-11-07|November 2026 capture]]

- [[raw/stripe-connect-payouts-bank-accounts-2026-11-07|Manage payout accounts for connected accounts (2026-11-07)]]
