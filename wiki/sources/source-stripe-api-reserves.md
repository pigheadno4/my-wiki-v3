---
title: "Stripe — Reserves API overview"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reserves"
raw_files:
  - "stripe-api-reserves-2026-11-07.md"
tags: [stripe, api-v1, connect, reserves, balance]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. [[stripe-reserves|Reserves]] hold part of an account’s funds to cover future refunds and disputes. The reference says Stripe can place reserves on any account (line 7).

## Dashboard and API scope

A platform responsible for its connected accounts’ negative balances can set reserves for those accounts in the Dashboard with Radar account fraud prevention on Radar Plus or Pro. The reference separately describes API management of connected-account reserves as preview (line 7).

Using a preview API version, an account can retrieve and list reserves on its own balance, whether placed by Stripe or its platform. For connected-account reserve requests, set `Stripe-Account` to the connected account ID. The overview gives no exact preview version string (line 9).

- [[raw/stripe-changelog-clover-2025-12-15-reserves-retrieve-api-2026-11-07]] — 2025-12-15.preview reference. Dated preview Reserves Retrieve and separate product routes.

- [[source-stripe-api-balance-balance-object#March 2026 preview risk-reserved balances]] — 2026-03-25.preview reference. Dated Balance risk reserves response and separate Reserves API.

## Related Pages

- [[source-stripe-api-reserve-hold-object]], [[source-stripe-api-reserve-plan]], and [[source-stripe-api-reserve-release-object]] — Reserve Hold, Plan, and Release references.
- [[source-stripe-api-balance]] — Balance API context.
- [[source-stripe-api-authentication#Connected-account request context]] — Connect request context.
- [[source-stripe-radar-for-platforms]] — platform Dashboard controls.

- [[raw/stripe-api-reserve-hold-2026-11-07]] — Reserve Holds operations and event map.

- [[source-stripe-api-reserve-plan-object]] — Reserve Plan object and field reference.

## Raw Sources

- [[raw/stripe-api-reserves-2026-11-07|Reserves API overview, captured 2026-11-07]]
