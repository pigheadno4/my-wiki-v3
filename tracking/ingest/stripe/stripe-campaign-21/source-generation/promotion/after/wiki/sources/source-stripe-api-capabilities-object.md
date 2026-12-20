---
title: "Stripe API: Account Capability Object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/capabilities/object"
raw_files:
  - "stripe-api-capabilities-object-2026-11-07.md"
tags: [stripe, connect, accounts, capabilities, requirements]
---

## Overview

The November 7, 2026 [[stripe]] API reference describes an individual `capability` and the Account for which it enables functionality. The object carries current and upcoming capability requirements describing what information must be collected and when. The `requested` flag and nullable `requested_at` record whether and when the capability was requested (raw lines 40–61). See the [[source-stripe-api-accounts-object|Accounts v1 Account object]] for its separate account-level capability status map.

- [[raw/stripe-changelog-2019-08-14-configuring-person-account-opener-no-longer-sets-executive-2026-11-07]] — August 2019 capability note behind a Person-themed URL. The heading names `card_payments` as the `platform_payments` replacement. The body names `transfers` and says `card_payments` no longer implies it.

## Status and example

The Capability object's statuses are `active`, `inactive`, `pending` and `unrequested`. Stripe defines `pending` as inactive with requirements pending verification (raw lines 63–76). The sample shows a `card_payments` capability with `requested: true` and `status: inactive` (raw lines 9–38). See the [[source-stripe-api-capabilities|Capabilities overview]] for the account-scoped routes and event.

## Raw Sources

- [[raw/stripe-api-capabilities-object-2026-11-07|Capability object reference, 2026-11-07]]
