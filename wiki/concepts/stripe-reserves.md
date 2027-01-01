---
title: "Stripe Reserves"
type: concept
category: technology
tags: [stripe, connect, reserves, balance, radar]
---

## Overview

> [!warning] Contradiction
> The [[source-stripe-connect-connected-account-reserves#December 29, 2026 · Set reserves on your connected accounts|December 29 Connect guide]] describes immediate release of associated holds after permanent disablement. The [[source-stripe-api-reserve-plan-disable|Disable a Reserve Plan reference]] describes asynchronous release and shows `disabling` in a non-live example. Completion timing remains unresolved.

[[source-stripe-api-reserves|Stripe’s Reserves API overview]] describes holding part of an account’s funds to cover future refunds and disputes. Stripe can place reserves on any account.

## Reserve Hold

- [[source-stripe-api-reserve-hold#December 29, 2026 · Reserve Holds|Reserve Holds]] — Stripe Reserve Holds API reference covering direct creation by Stripe or the account’s platform, automatic creation by a `ReservePlan`, endpoints and events.

- [[source-stripe-api-reserve-hold-create|Create a Reserve Hold]] requires an amount, currency, and release schedule. `source_type` selects `bank_account`, `card`, or `fpx` and defaults to `card`.
- The [[source-stripe-api-reserve-hold-object#December 29, 2026 · The ReserveHold object|December 29 ReserveHold object]] distinguishes a `charge` hold created automatically on pay-in by an active plan from a `standalone` hold with no associated Charge. The November definition also specified API creation. You cannot [[source-stripe-api-reserve-hold-update#December 29, 2026 · Update a ReserveHold|update a hold]] created by Stripe.
- The [[source-stripe-api-reserve-hold-object#Balance and release fields|Hold reference]] says `is_releasable` can be false while release is in progress. `release_details` lists releases and amounts for that Hold.

- [[raw/stripe-changelog-dahlia-2026-06-24-reserve-hold-reserve-release-details-2026-11-07]] — 2026-06-24.dahlia reference. Dated Reserve Hold release details.

- [[source-stripe-connect-connected-account-reserves#Holds, releases and balance transactions]] — November 2026 Connect guide for the per-hold cap, automatic and manual release triggers, and paired ledger entries.

- [[source-stripe-connect-connected-account-reserves#November 2026 connected-account reserves]] — Dated Connect connected-account reserve hold and plan guide.

## Reserve Plan

- The [[source-stripe-api-reserve-plan|Reserve Plans API family]] says a Reserve Plan automatically places holds until expiry on a portion of incoming Charges, including Charges resulting from platform-account Transfers. An `active` plan can pause collection when the destination balance in the plan currency reaches or exceeds `collection_threshold`. Collection resumes below that amount. A brief overshoot is possible while the change propagates. See [[source-stripe-api-reserve-plan-object#December 29, 2026 · The ReservePlan object|December 29 threshold behavior]].
- [[source-stripe-api-reserve-plan-create|Create a Reserve Plan]] requires the percentage and plan type. Omit `currency` to create a plan for all currencies.
- You cannot [[source-stripe-api-reserve-plan-update#December 29, 2026 · Update a ReservePlan|update]] or [[source-stripe-api-reserve-plan-disable#December 29, 2026 · Disable a ReservePlan|disable]] a ReservePlan created by Stripe. Where permitted, disablement is irreversible. The API describes asynchronous release and shows `disabling` before the terminal `disabled` state. Reconcile releases before treating the funds as returned.
- The [[source-stripe-api-reserve-plan-object|Reserve Plan object]] affects Charges only while `active`. That reference defines `disabled` and `expired` as no longer reserving funds, with associated funds released. For [[source-stripe-connect-risk-management-settlement-reserves#December 29, 2026 · Settlement reserves|settlement reserves]], disabling a plan stops new holds. Confirm the funds returned by reconciling `plan_disabled` releases at the plan level. Disablement alone does not confirm full release.

- [[source-stripe-api-reserve-plan-object#September 2026 Endive settlement reserves|September 2026 Endive settlement reserves]] — September 2026 Endive resource-specific destinations, manual release plan, and reconciliation boundary

- [[source-stripe-connect-connected-account-reserves#Plan changes and disable timing]] — November 2026 Connect guide for fixed versus rolling plan updates and the separate Disable API timing qualification.

- [[source-stripe-connect-connected-account-reserves#November 2026 connected-account reserves]] — Dated Connect connected-account reserve hold and plan guide.

- [[source-stripe-connect-risk-management-settlement-reserves#November 2026 Connect settlement reserves]] — Connect settlement reserve plans, holds, releases and interface context.

## Reserve Release

- [[source-stripe-api-reserve-release-create|Create a Reserve Release]] manually releases funds from a specified Hold. Omitting `amount` releases the Hold’s full releasable amount. The [[source-stripe-api-reserve-release-create#December 29, 2026 · Create a ReserveRelease|December 29 release reference]] excludes holds created by Stripe.
- The [[source-stripe-api-reserve-release-object|Reserve Release object]] records the release destination and reason. Its `reserve_plan` field can be populated for a Plan disable or a scheduled Hold expiry.

- [[source-stripe-api-reserve-release-object#September 2026 Endive Reserve Release reason|September 2026 Endive Reserve Release reason]] — September 2026 Endive open reason enum and scheduled Hold expiry value change

## Related routes

- The [[source-stripe-api-reserves#Dashboard and API scope|2026-11-07 Reserves API overview]] describes connected-account reserve management as preview. With a preview API version an account can list or retrieve its own reserves. Connected-account requests use the account’s ID in `Stripe-Account`.

- [[source-stripe-api-balance-transactions-object#January 2026 Clover Balance Transaction reserve activity|January 2026 Clover Balance Transaction reserve activity]] — January 2026 Clover Balance Transaction hold and release filters, and `risk_reserved` balance identification for reconciliation.

- [[source-stripe-api-events-types#February 2026 Clover reserve hold release and plan events|February 2026 Clover reserve hold release and plan events]] — February 2026 Clover introduces seven hold, release and plan event types with scoped triggers.

## Sources

- [[source-stripe-api-reserve-plan]] — 2026-11-07 Reserve Plans operations and lifecycle event routes.
- [[source-stripe-api-reserves]] — 2026-11-07 purpose and account scope.

## December 2026 documentation

- [[source-stripe-api-reserve-plan-list#December 29, 2026 · List ReservePlans|List ReservePlans]] — Stripe List ReservePlans REST reference for your account or one connected account, including how to interpret `active` during collection pauses.
- [[source-stripe-api-reserve-release-retrieve#December 29, 2026 · Retrieve a ReserveRelease|Retrieve a ReserveRelease]] — Stripe REST API reference for retrieving a `ReserveRelease` by ID on your own account or one of your connected accounts.

- [[source-stripe-api-reserve-plan-object#December 29, 2026 · The ReservePlan object|The ReservePlan object]] — ReservePlan object reference covering collection thresholds, active status during pauses and sandbox `livemode` values
- [[source-stripe-api-reserve-hold-object#December 29, 2026 · The ReserveHold object|The ReserveHold object]] — Stripe ReserveHold object reference covering Hold origin, live and sandbox status, and release fields
- [[source-stripe-api-reserve-hold-list#December 29, 2026 · List ReserveHolds|List ReserveHolds]] — List ReserveHolds API reference for your own account or one connected account, with filters and cursor pagination.
- [[source-stripe-api-reserve-plan-create#December 29, 2026 · Create a ReservePlan|Create a ReservePlan]] — Create a ReservePlan API reference for connected accounts, including percentage, release type and currency scope.
- [[source-stripe-api-reserve-hold-create#December 29, 2026 · Create a ReserveHold|Create a ReserveHold]] — Stripe REST reference for creating a `ReserveHold` on a connected account.
- [[source-stripe-api-reserve-plan-update#December 29, 2026 · Update a ReservePlan|Update a ReservePlan]] — Update a ReservePlan API reference covering configuration, percentage and metadata updates and the exclusion of Stripe-created plans.
- [[source-stripe-api-reserve-release-create#December 29, 2026 · Create a ReserveRelease|Create a ReserveRelease]] — Create a ReserveRelease API reference for manual releases from Holds other than those created by Stripe.
- [[source-stripe-api-reserve-hold-update#December 29, 2026 · Update a ReserveHold|Update a ReserveHold]] — Update a ReserveHold API reference covering release schedules, metadata and the exclusion of Stripe-created holds.
- [[source-stripe-api-reserve-plan-disable#December 29, 2026 · Disable a ReservePlan|Disable a ReservePlan]] — Disable a ReservePlan API reference covering irreversible disablement, the exclusion of Stripe-created plans and asynchronous hold release.

- [[source-stripe-connect-connected-account-reserves#December 29, 2026 · Set reserves on your connected accounts|Set reserves on your connected accounts]] — December 2026 Stripe Connect guide to connected-account reserves, Dashboard tiers, private-preview API and fixed versus rolling plans.
- [[source-stripe-connect-risk-management-settlement-reserves#December 29, 2026 · Settlement reserves|Settlement reserves]] — Stripe Connect settlement reserves guide covering restricted-key permissions, active plan lookup and release reconciliation.
