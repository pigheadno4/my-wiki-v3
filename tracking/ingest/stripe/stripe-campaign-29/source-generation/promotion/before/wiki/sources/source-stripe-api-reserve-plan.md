---
title: "Stripe — Reserve Plans API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserve/plan"
raw_files:
  - "stripe-api-reserve-plan-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, reserve-plans]
---

## Overview

This [[stripe|Stripe]] family reference was captured on 2026-11-07. Reserve Plans automatically hold a portion of each incoming Charge on a merchant’s funds, including Charges resulting from a transfer from a platform account, until the plan expires. The family describes placement of holds. See the Plan and Hold object references for distinct release settings (line 43).

## Operations and events

The family maps Create and List under `/v1/reserve/plans`, Retrieve and Update under `/v1/reserve/plans/{id}`, and Disable under `/v1/reserve/plans/{id}/disable`. It lists `reserve.plan.created`, `reserve.plan.updated`, `reserve.plan.disabled`, and `reserve.plan.expired` for the corresponding events (lines 7–41).

- [[source-stripe-api-events-types#February 2026 Clover reserve hold release and plan events]] — 2026-02-25.clover reference. Dated snapshot events for reserve hold, release and plan resources.

## Related Pages

- [[stripe-reserves]] and [[source-stripe-api-reserves]] — Stripe Reserves and its API overview.
- [[source-stripe-api-reserve-plan-object]] — Plan fields and release types.
- [[source-stripe-api-reserve-plan-create]], [[source-stripe-api-reserve-plan-update]], and [[source-stripe-api-reserve-plan-disable]] — Plan write operations.
- [[raw/stripe-api-reserve-plan-list-2026-11-07|List Reserve Plans]] and [[raw/stripe-api-reserve-plan-retrieve-2026-11-07|Retrieve a Reserve Plan]] — exact read operations. List `destination` accepts `risk_reserved` or `settlement_reserved`, and List `status` accepts `active`, `disabled`, or `expired` (List raw lines 66–73 and 84–94). The separate object includes destination `other`.
- [[source-stripe-api-reserve-hold-object]] and [[source-stripe-api-reserve-release-object]] — related objects.
- [[source-stripe-radar-for-platforms]] — platform Dashboard reserve actions.

## Raw Sources

- [[raw/stripe-api-reserve-plan-2026-11-07|Reserve Plans API family, captured 2026-11-07]]
