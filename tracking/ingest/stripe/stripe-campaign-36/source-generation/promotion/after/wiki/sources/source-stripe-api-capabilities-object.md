---
title: "Stripe API: Account Capability Object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/capabilities/object"
raw_files:
  - "stripe-changelog-dahlia-2026-03-25-capabilities-api-risk-requirements-2026-11-07.md"
  - "stripe-changelog-2024-06-20-adds-enum-disabled-reasons-capabilities-2026-11-07.md"
  - "stripe-api-capabilities-object-2026-11-07.md"
tags: [stripe, connect, accounts, capabilities, requirements]
---

## Overview

The November 7, 2026 [[stripe]] API reference describes an individual `capability` and the Account for which it enables functionality. The object carries current and upcoming capability requirements describing what information must be collected and when. The `requested` flag and nullable `requested_at` record whether and when the capability was requested (raw lines 40–61). See the [[source-stripe-api-accounts-object|Accounts v1 Account object]] for its separate account-level capability status map.

- [[raw/stripe-changelog-2019-08-14-configuring-person-account-opener-no-longer-sets-executive-2026-11-07]] — August 2019 capability note behind a Person-themed URL. The heading names `card_payments` as the `platform_payments` replacement. The body names `transfers` and says `card_payments` no longer implies it.

- [[source-stripe-api-accounts-object#July 2026 preview eventually due requirement errors]] — 2026-07-29.preview reference. Dated eventually due validation and verification errors in object and webhook payloads.

- [[source-stripe-api-accounts-object#September 2026 Endive eventually due requirement errors]] — 2026-09-30.endive reference. Dated Account, Person and Capability requirement errors.

- [[source-stripe-issuing-connect]] — November 2026 Stripe guide — Set up an Issuing and Connect integration.

### March 2026 Dahlia Capability risk requirements

The March 25, 2026 Dahlia changelog adds risk-related requirements to the individual Capability object's `requirements` hash for Accounts v1. Previously they appeared only in the Account object's `requirements` and `future_requirements`, whose v1 entries did not identify the capabilities affected by a requirement. Stripe calls the addition a breaking response change for integrations that assume the Capability hash excludes risk requirements. The Capabilities API now identifies which capabilities are or can be affected.

For Accounts v2, the same note says each entry in `requirements` and `future_requirements` has an `impact.restricts_capabilities` array listing affected capabilities. That supplies the v2 lookup without the Capabilities API. See the separately dated [[source-stripe-api-v2-core-accounts-object#April 2025 preview Accounts v2 payouts capability|Accounts v2 payouts capability example]]. The direct REST upgrade uses `Stripe-Version: 2026-03-25.dahlia`. The capture leaves the risk requirement schema, remediation, and propagation timing unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Status and example

The Capability object's statuses are `active`, `inactive`, `pending` and `unrequested`. Stripe defines `pending` as inactive with requirements pending verification (raw lines 63–76). The sample shows a `card_payments` capability with `requested: true` and `status: inactive` (raw lines 9–38). See the [[source-stripe-api-capabilities|Capabilities overview]] for the account-scoped routes and event.

- [[source-stripe-api-accounts-object#March 2025 Basil requirement error codes]] — 2025-03-31.basil reference. Accounts v1, Capability, Person and external bank account requirement error codes.

- [[source-stripe-api-accounts-object#September 2025 Clover business type verification error]] — 2025-09-30.clover reference. Dated business type verification error and REST and SDK coverage.

### June 2024 Capability disabled reason additions

The `2024-06-20` changelog adds `paused.inactivity` and `other` as Capability disabled reasons. Its navigation link uses the Accounts Object path with a Capability `requirements.disabled_reason` anchor (Changelog raw lines 5–13 and 17–24). The separate November Capability Object example shows the field under `requirements`, with a null value (Capability Object raw lines 26–36). The changelog gives no inactivity threshold, reactivation steps or Account-wide status effect.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-03-25-capabilities-api-risk-requirements-2026-11-07|March 2026 Dahlia Capability risk requirements changelog]]
- [[raw/stripe-changelog-2024-06-20-adds-enum-disabled-reasons-capabilities-2026-11-07|Capability disabled reasons, API 2024-06-20]]
- [[raw/stripe-api-capabilities-object-2026-11-07|Capability object reference, 2026-11-07]]
