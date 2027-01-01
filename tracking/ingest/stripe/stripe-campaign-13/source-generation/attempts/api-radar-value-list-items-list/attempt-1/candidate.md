---
title: "Stripe — Radar Lists"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/lists"
raw_files:
  - "stripe-api-radar-value-list-items-list-2026-11-07.md"
  - "stripe-radar-lists-2026-11-07.md"
  - "stripe-radar-lists-2026.md"
tags: [stripe, radar, lists, block-list, allow-list, fraud-teams, rules, fingerprint]
---

## Overview and plan scope

Radar rules reference lists of matching values to apply a configured allow, block or review action. The May 10, 2026 guide refers to Radar for Fraud Teams for custom lists in rules, adding items in the Dashboard and longer-lived custom payment-method fingerprint lists. The November 7, 2026 guide conditions custom list use on a supporting plan. The separately dated [November plan comparison](../../raw/stripe-radar-how-radar-works-2026-11-07.md#L26-L38) lists default allowlists and blocklists on Standard, Plus and Pro, and custom rules, backtesting and custom allowlists and blocklists on Plus and Pro. Lite lacks both default and custom lists in that table. These are documented plan labels. Check the merchant’s plan for availability.

## Default lists

Cards, ACH Direct Debit and SEPA Direct Debit have separate default list categories. Each includes the applicable card or bank-account fingerprint, charge description, client IP country and address, customer ID, email and email domain. Cards also include BIN and issuer country. The default email and domain resolve from the Charge first, then the Card for card payments or Bank Account for direct debits, then the Customer. Merchants can add or remove items. Stripe keeps the default lists themselves fixed.

## Custom list creation and types

Both guides enumerate ten custom list entries: string, case-sensitive string, card fingerprint, card BIN, customer ID, email, IP address, country, SEPA Direct Debit fingerprint and ACH Direct Debit fingerprint.

Create a custom list in the [Radar lists Dashboard](https://dashboard.stripe.com/test/radar/lists) or with the Value List API at `/v1/radar/value_lists`. In the Dashboard, name the list, choose the item type and save it. Stripe generates an alias that can be overridden. Add an explicit rule reference to use the list. Merchants can edit or remove their custom lists.

The separate [November Create a Value List API schema](../../raw/stripe-api-radar-value-lists-create-2026-11-07.md#L55-L69) lists 12 `item_type` values, including `account`, `crypto_fingerprint` and `us_bank_account_fingerprint` for the US bank account fingerprint. The [April 22 Dahlia changelog](../../raw/stripe-changelog-dahlia-2026-04-22-radar-value-lists-account-item-type-2026-11-07.md#L5-L15) scopes the `account` support to Connect platforms. These API entries describe the dated API contract. The ten-entry list above is the guide’s inventory.

## Item management and expiry

The November Dashboard section describes viewing, adding and removing items, keeping the author and addition date, and filtering by value, author or date. The maximum is 50,000 items per list. A Dashboard string item can have a chosen expiry, after which rules stop evaluating it. Default fingerprint allowlist entries last at most 30 days. Longer or indefinite expiration applies to custom payment-method fingerprint lists used in custom rules.

### List Radar value list items API

The [2026-11-07 List Value List Items reference](https://docs.stripe.com/api/radar/value_list_items/list) documents `GET /v1/radar/value_list_items` with a required parent `value_list` ID. It sorts items newest first and supports a creation interval and an optional `value` filter of up to 800 characters, described as an “is like” match. The capture does not specify wildcard or case rules (lines 5–7 and 55–75).

Use `starting_after` or `ending_before` to page through `data`. `limit` ranges from 1 to 100 and defaults to 10. The return prose describes `ValueListItem` data entries and an empty array when no items remain (lines 63–79).

> [!warning] Contradiction
> The non-live `2026-10-28.endive` response instead illustrates a parent `radar.value_list` object with a nested empty `list_items` collection. The example leaves the actual item response shape unverified (lines 18–53 and 77–79).

## Card fraud feedback

Refunding and reporting a card payment as fraudulent adds the card fingerprint and relevant associated card fingerprints on the Customer to the default card fingerprint blocklist. It also adds associated emails from `receipt_email`, Customer email, customer or payment descriptions, and the card’s `name` field to the default email blocklist. The documented Charge update with `fraud_details.user_report: fraudulent` also adds associated cards and emails. Ordinary refunds carry no such reported-fraud state by themselves. The November guide links to [Transaction Risk Prevention feedback](../../raw/stripe-radar-transaction-risk-prevention-2026-11-07.md#L163-L174).

## Related

- [[stripe-radar]] — Radar concepts, plans and rule behavior
- [[source-stripe-radar-how-it-works]] — plan and capability context
- [[source-stripe-radar-rules]] — rule actions and list references
- [[source-stripe-radar-risk-evaluation]] — historical risk evaluation feedback route from the May capture
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-api-radar-value-list-items-list-2026-11-07|November List value list items API, 2026-11-07]]
- [[raw/stripe-radar-lists-2026-11-07|November 7, 2026 Radar lists]] — full capture with supporting-plan language and updated feedback route.
- [[raw/stripe-radar-lists-2026|May 10, 2026 Radar lists]] — full capture with the Radar for Fraud Teams terminology.
