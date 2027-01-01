---
title: "Stripe — Radar Lists"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/lists"
raw_files:
  - "stripe-api-radar-value-list-items-create-2026-11-07.md"
  - "stripe-api-radar-value-list-items-list-2026-11-07.md"
  - "stripe-api-radar-value-lists-delete-2026-11-07.md"
  - "stripe-api-radar-value-lists-list-2026-11-07.md"
  - "stripe-api-radar-value-lists-update-2026-11-07.md"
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

- [[raw/stripe-api-radar-value-lists-2026-11-07]] — Value Lists API family map. See separate create, delete and item routes for details.

- [[raw/stripe-api-radar-value-lists-create-2026-11-07]] — Create a Value List. The API takes required `alias` and `name` plus the optional `item_type` schema.

- [[raw/stripe-api-radar-value-lists-object-2026-11-07]] — Value List object and its embedded list locator. See separate list-item operations.

- [[raw/stripe-api-radar-value-lists-retrieve-2026-11-07]] — Retrieve one Radar Value List by list ID.

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-crypto-fingerprint-support-to-radar-value-list-items-2026-11-07]] — 2026-03-25.dahlia reference. Dated Radar crypto wallet fingerprint list item enum.

- [[raw/stripe-changelog-dahlia-2026-04-22-radar-value-lists-account-item-type-2026-11-07]] — 2026-04-22.dahlia reference. Dated Radar list item type for Stripe Account IDs.

### Delete a Radar value list API

The [2026-11-07 Delete Value List reference](https://docs.stripe.com/api/radar/value_lists/delete) documents `DELETE /v1/radar/value_lists/{id}`. The operation requires a list ID and a list that no rule references. Deleting the list also deletes every item in it. Success returns the deleted list’s ID and a deletion flag. Otherwise, the call raises an error (lines 5–7 and 34–41).

The `2026-10-28.endive` example creates a custom IP list and illustrates a response with `deleted: true` after Delete (lines 9–32). See [[source-stripe-radar-rules|Radar rules]] and the separate [Delete Value List Item API](https://docs.stripe.com/api/radar/value_list_items/delete).

### List Radar value lists API

The [2026-11-07 List Value Lists reference](https://docs.stripe.com/api/radar/value_lists/list) documents `GET /v1/radar/value_lists`, ordered newest first. `alias` looks up lists by the alias used in rules and is limited to 100 characters. `contains` selects lists containing the value and is limited to 800 characters. The reference leaves matching details unstated. `created` filters by date interval (lines 5–7 and 48–61).

The response `data` array contains `ValueList` objects. `starting_after` and `ending_before` are pagination cursors, and `limit` ranges from 1 to 100 and defaults to 10. The non-live `2026-10-28.endive` illustration shows a nested `list_items.url` pointing to a parent-scoped Value List Item query (lines 11–46 and 63–74). See [[#List Radar value list items API]] for that separate operation.

### Update a Radar value list API

The [2026-11-07 Update Value List reference](https://docs.stripe.com/api/radar/value_lists/update) documents `POST /v1/radar/value_lists/{id}` with a required list ID. It applies supplied fields, leaves omitted fields unchanged, and makes `item_type` immutable (lines 5–7 and 48–51).

The optional inputs are the rule-facing `alias`, the human-readable `name`, and `metadata`. Both strings have 100-character limits. To clear metadata, post an empty value for one key or an empty `metadata` value for all keys. The reference leaves the effect of changing an alias on existing rules unspecified (lines 53–64).

A valid ID returns an updated `ValueList`. The `2026-10-28.endive` illustration updates the name of a non-live IP address list and shows the original alias and item type (lines 9–46 and 66–68).

## Item management and expiry

The November Dashboard section describes viewing, adding and removing items, keeping the author and addition date, and filtering by value, author or date. The maximum is 50,000 items per list. A Dashboard string item can have a chosen expiry, after which rules stop evaluating it. Default fingerprint allowlist entries last at most 30 days. Longer or indefinite expiration applies to custom payment-method fingerprint lists used in custom rules.

- [[raw/stripe-api-radar-value-list-items-2026-11-07]] — Value List Items API operation map for a parent Radar list.

- [[raw/stripe-api-radar-value-list-items-object-2026-11-07]] — The individual Value List Item and its parent list field.

- [[raw/stripe-api-radar-value-list-items-delete-2026-11-07]] — Delete one item by ID and remove it from its parent Value List.

- [[raw/stripe-api-radar-value-list-items-retrieve-2026-11-07]] — Retrieve a Value List Item by item ID. Use the separate Value List route for a parent list ID.

- [[raw/stripe-api-radar-value-lists-object-2026-11-07]] — Value List object and its embedded list locator. See separate list-item operations.

### Create a Radar value list item API

The [2026-11-07 Create Value List Item reference](https://docs.stripe.com/api/radar/value_list_items/create) documents `POST /v1/radar/value_list_items` with required `value_list` (the parent list ID) and `value` (a string up to 800 characters). The value must match the parent list’s item type. Success returns the created `ValueListItem` (lines 40–52).

The `2026-10-28.endive` example creates an IP address list, then adds an IP value and returns a non-live item. The documented inputs do not include an expiration argument. The expiry options above apply to the separately captured Dashboard guide (lines 9–38 and 40–48).

See the [Value List Items API family](https://docs.stripe.com/api/radar/value_list_items) for item-level operations.

### List Radar value list items API

The [2026-11-07 List Value List Items reference](https://docs.stripe.com/api/radar/value_list_items/list) documents `GET /v1/radar/value_list_items` with a required parent `value_list` ID. It sorts items newest first and supports a creation interval and an optional `value` filter of up to 800 characters, described as an “is like” match. The capture does not specify wildcard or case rules (lines 5–7 and 55–75).

Use `starting_after` or `ending_before` to page through `data`. `limit` ranges from 1 to 100 and defaults to 10. The return prose describes `ValueListItem` data entries and an empty array when no items remain (lines 63–79).

> [!warning] Contradiction
> The non-live `2026-10-28.endive` response instead illustrates a parent `radar.value_list` object with a nested empty `list_items` collection. The example leaves the actual item response shape unverified (lines 18–53 and 77–79).

## Card fraud feedback

Refunding and reporting a card payment as fraudulent adds the card fingerprint and relevant associated card fingerprints on the Customer to the default card fingerprint blocklist. It also adds associated emails from `receipt_email`, Customer email, customer or payment descriptions, and the card’s `name` field to the default email blocklist. The documented Charge update with `fraud_details.user_report: fraudulent` also adds associated cards and emails. Ordinary refunds carry no such reported-fraud state by themselves. The November guide links to [Transaction Risk Prevention feedback](../../raw/stripe-radar-transaction-risk-prevention-2026-11-07.md#L163-L174).

- [[source-stripe-refunds#November 2026 Create Refund API]] — Refund Create API reason `fraudulent` and its documented card and email block-list effects.

## Related

- [[stripe-radar]] — Radar concepts, plans and rule behavior
- [[source-stripe-radar-how-it-works]] — plan and capability context
- [[source-stripe-radar-rules]] — rule actions and list references
- [[source-stripe-radar-risk-evaluation]] — historical risk evaluation feedback route from the May capture
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-api-radar-value-list-items-create-2026-11-07|November Create a value list item API, 2026-11-07]]
- [[raw/stripe-api-radar-value-list-items-list-2026-11-07|November List value list items API, 2026-11-07]]
- [[raw/stripe-api-radar-value-lists-delete-2026-11-07|November Delete a value list API, 2026-11-07]]
- [[raw/stripe-api-radar-value-lists-list-2026-11-07|November List value lists API, 2026-11-07]]
- [[raw/stripe-api-radar-value-lists-update-2026-11-07|November Update a value list API, 2026-11-07]]
- [[raw/stripe-radar-lists-2026-11-07|November 7, 2026 Radar lists]] — full capture with supporting-plan language and updated feedback route.
- [[raw/stripe-radar-lists-2026|May 10, 2026 Radar lists]] — full capture with the Radar for Fraud Teams terminology.
