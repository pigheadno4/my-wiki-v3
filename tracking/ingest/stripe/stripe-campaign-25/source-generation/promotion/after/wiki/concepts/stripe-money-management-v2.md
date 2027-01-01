---
title: "Stripe Money Management API v2"
type: concept
category: technology
tags: [stripe, money-management, treasury, api-v2]
---

## Overview

This page covers the Money Management v2 references for Financial Addresses, Inbound Transfers, Outbound Payments and Received Credits. The [[stripe-treasury-money-movement|Treasury v1]] families and [[stripe-treasury-transactions|Treasury v1 transaction records]] have separate contracts. The [[source-stripe-api-v2-core-events-event-types#Trigger and family locators|public thin-event catalog]] identifies the v2 money-management triggers.

- [[source-stripe-api-changelog#April 2025 Global Payouts preview launch|April 2025 Global Payouts preview launch]] — April 2025 preview launch in the US and UK, resource directions and historical API scope.
- [[source-stripe-api-changelog#June 2025 Money Management v2 preview migration|June 2025 Money Management v2 preview migration]] — See the June 2025 Money Management v2 preview migration for the Financial Account opening state, Received Credit balance-transfer fields and outbound Create error mappings.

- [[source-stripe-api-treasury-financial-accounts#August 2025 preview Money Management FinancialAccount display name|August 2025 preview Money Management FinancialAccount display name]] — August 2025 preview changelog for naming a FinancialAccount in the Create request and object.

## Financial address credit simulation

For external-bank funding, the Financial Addresses overview gives a default of one active or pending address per currency per Financial Account. The list of operations includes a distinct Credit test helper. See [[source-stripe-api-v2-money-management-financial-addresses#External-bank funding address limit]].

The v2 Sandbox-only Financial Address helper returns a Simulation object. A ReceivedCredit is the eventual result, which can carry a supplied statement descriptor. The sample has an `accepted` status and a conflicting `livemode` flag. See [[source-stripe-api-v2-money-management-financial-addresses-credit#Simulate a Sandbox credit]].

- [[raw/stripe-api-v2-money-management-financial-addresses-credit-simulation-object-2026-11-07]] — Financial Addresses Credit simulation object reference.

## Inbound Transfers

A v2 InboundTransfer moves funds from a user-owned PaymentMethod to a Financial Account owned by that same user. See [[source-stripe-api-v2-money-management-inbound-transfers#Same-user transfer direction]].

v2 Inbound Transfer creation requires a verified bank credential and an active InboundTransferMandate when the scheme requires one, such as UK Bacs. Limits vary by account and rail, and the endpoint documents a managed-account creation error. See [[source-stripe-api-v2-money-management-inbound-transfers-create#Eligibility and errors]].

The v2 Inbound Transfer List exposes a creation-time filter and a page token, with nullable next and previous page URLs in the response schema. See [[source-stripe-api-v2-money-management-inbound-transfers-list#Response example and qualifications]] for the opaque example values and mode discrepancy.

For the v2 Inbound Transfer object, the most recent `transfer_history` entry's type indicates current status. See [[source-stripe-api-v2-money-management-inbound-transfers-object#Determine current status from history]].

- [[raw/stripe-api-v2-money-management-inbound-transfers-retrieve-2026-11-07]] — Inbound Transfers Retrieve reference.

## Outbound Payments

Only processing v2 Outbound Payments can be canceled. The API distinguishes already canceled from ineligible for cancellation. See [[source-stripe-api-v2-money-management-outbound-payments-cancel#Cancel a processing Outbound Payment]].

v2 Create requires RecipientVerification where recipient-name verification is mandated. Separate destination-default errors cover a missing payout method with no default and missing currency plus missing payout method when the recipient has multiple currency default pairs. See [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults]].

v2 Outbound Payments List supports a recipient filter and an array of statuses. See [[source-stripe-api-v2-money-management-outbound-payments-list#Filters and page navigation]]. Its status descriptions distinguish a pending hold from funds that have left and a later returned payment recorded by a second posted Transaction. See [[source-stripe-api-v2-money-management-outbound-payments-list#Transaction effects by status]].

The v2 Outbound Payment `posted` state means that funds left the source and the underlying Transaction posted. `returned` means the payment failed to arrive and a second posted Transaction returned funds on the same flow. See [[source-stripe-api-v2-money-management-outbound-payments-object#Payment state and Transaction effects]].

- [[raw/stripe-api-v2-money-management-outbound-payments-2026-11-07]] — Outbound Payments API family and operation map.

- [[raw/stripe-api-v2-money-management-outbound-payments-retrieve-2026-11-07]] — Outbound Payments Retrieve reference.

- [[source-stripe-api-changelog#July 2025 Money Management v2 financial address requirement preview|July 2025 Money Management v2 financial address requirement preview]] — See the July 2025 Money Management v2 financial address requirement preview for the missing-active-address HTTP 400 and the documented creation remedy.

- [[raw/stripe-changelog-clover-2025-09-30-outbound-setup-intents-2026-11-07]] — 2025-09-30.preview reference. Dated preview Outbound SetupIntents for payment credential setup.

## Received Credits

The v2 Received Credits List documents creation-time filtering and page-token navigation with nullable page URLs. Its only listed error is generic HTTP 404 `not_found`. See [[source-stripe-api-v2-money-management-received-credits-list#Creation-time filtering and page navigation]].

A v2 Received Credit can succeed and update the balance before funds are available. A failed credit leaves the existing balance unchanged, while a return deducts the original credit amount and sends it back to the originator bank. See [[source-stripe-api-v2-money-management-received-credits-object#Balance and availability by status]].

- [[raw/stripe-api-v2-money-management-received-credits-2026-11-07]] — Received Credits API family and operation map.

- [[raw/stripe-api-v2-money-management-received-credits-retrieve-2026-11-07]] — Received Credits Retrieve reference.

## Events and states

- [[raw/stripe-api-v2-money-management-inbound-transfers-event-types-2026-11-07]] — Inbound Transfers event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-money-management-outbound-payments-event-types-2026-11-07]] — Outbound Payments event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-money-management-received-credits-event-types-2026-11-07]] — Received Credits event identifiers and trigger descriptions.

- [[source-stripe-api-v2-core-events-event-types#Trigger and family locators]] — Public thin-event catalogue and the scoped v2 Money Management state and availability triggers.

- [[source-stripe-api-v2-core-events-event-types#July 2025 preview Global Payouts payout method update event|July 2025 preview Global Payouts payout method update event]] — July 2025 preview Global Payouts changelog for the Payout Method update event and bank account type readback.
