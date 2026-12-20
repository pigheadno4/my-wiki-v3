---
title: "Stripe Reserves"
type: concept
category: technology
tags: [stripe, connect, reserves, balance, radar]
---

## Overview

[[source-stripe-api-reserves|Stripe’s Reserves API overview]] describes holding part of an account’s funds to cover future refunds and disputes. Stripe can place reserves on any account.

## Reserve Hold

- [[source-stripe-api-reserve-hold-create|Create a Reserve Hold]] requires an amount, currency, and release schedule. `source_type` selects `bank_account`, `card`, or `fpx` and defaults to `card`.
- The [[source-stripe-api-reserve-hold-object|Reserve Hold object]] distinguishes an automatic `charge` Hold created on pay-in by an active Reserve Plan from a `standalone` Hold created by API without an associated Charge.
- The [[source-stripe-api-reserve-hold-object#Balance and release fields|Hold reference]] says `is_releasable` can be false while release is in progress. `release_details` lists releases and amounts for that Hold.

- [[raw/stripe-changelog-dahlia-2026-06-24-reserve-hold-reserve-release-details-2026-11-07]] — 2026-06-24.dahlia reference. Dated Reserve Hold release details.

- [[source-stripe-connect-connected-account-reserves#Holds, releases and balance transactions]] — November 2026 Connect guide for the per-hold cap, automatic and manual release triggers, and paired ledger entries.

- [[source-stripe-connect-connected-account-reserves#November 2026 connected-account reserves]] — Dated Connect connected-account reserve hold and plan guide.

## Reserve Plan

- The [[source-stripe-api-reserve-plan|Reserve Plans API family]] says a Reserve Plan automatically places holds until expiry on a portion of incoming Charges, including Charges resulting from platform-account Transfers.
- [[source-stripe-api-reserve-plan-create|Create a Reserve Plan]] requires the percentage and plan type. Omit `currency` to create a plan for all currencies.
- [[source-stripe-api-reserve-plan-disable|Disable a Reserve Plan]] is irreversible and releases associated Holds asynchronously. Its example shows `disabling` before the documented terminal `disabled` state.
- The [[source-stripe-api-reserve-plan-object|Reserve Plan object]] affects Charges only while `active`. The object defines `disabled` and `expired` as no longer reserving funds, with associated funds released.

- [[source-stripe-api-reserve-plan-object#September 2026 Endive settlement reserves|September 2026 Endive settlement reserves]] — September 2026 Endive resource-specific destinations, manual release plan, and reconciliation boundary

- [[source-stripe-connect-connected-account-reserves#Plan changes and disable timing]] — November 2026 Connect guide for fixed versus rolling plan updates and the separate Disable API timing qualification.

- [[source-stripe-connect-connected-account-reserves#November 2026 connected-account reserves]] — Dated Connect connected-account reserve hold and plan guide.

- [[source-stripe-connect-risk-management-settlement-reserves#November 2026 Connect settlement reserves]] — Connect settlement reserve plans, holds, releases and interface context.

## Reserve Release

- [[source-stripe-api-reserve-release-create|Create a Reserve Release]] manually releases funds from a specified Hold. Omitting `amount` releases the Hold’s full releasable amount.
- The [[source-stripe-api-reserve-release-object|Reserve Release object]] records the release destination and reason. Its `reserve_plan` field can be populated for a Plan disable or a scheduled Hold expiry.

- [[source-stripe-api-reserve-release-object#September 2026 Endive Reserve Release reason|September 2026 Endive Reserve Release reason]] — September 2026 Endive open reason enum and scheduled Hold expiry value change

## Related routes

- The [[source-stripe-api-reserves#Dashboard and API scope|2026-11-07 Reserves API overview]] describes connected-account reserve management as preview. With a preview API version an account can list or retrieve its own reserves. Connected-account requests use the account’s ID in `Stripe-Account`.

- [[source-stripe-api-balance-transactions-object#January 2026 Clover Balance Transaction reserve activity|January 2026 Clover Balance Transaction reserve activity]] — January 2026 Clover Balance Transaction hold and release filters, and `risk_reserved` balance identification for reconciliation.

- [[source-stripe-api-events-types#February 2026 Clover reserve hold release and plan events|February 2026 Clover reserve hold release and plan events]] — February 2026 Clover introduces seven hold, release and plan event types with scoped triggers.

## Sources

- [[source-stripe-api-reserve-plan]] — 2026-11-07 Reserve Plans operations and lifecycle event routes.
- [[source-stripe-api-reserves]] — 2026-11-07 purpose and account scope.
