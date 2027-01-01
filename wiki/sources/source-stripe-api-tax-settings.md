---
title: "Stripe — Tax Settings API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/settings"
raw_files:
  - "stripe-api-tax-settings-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-settings, events]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API family describes Tax Settings as configuration used by [[stripe-tax|Stripe Tax]] calculations. It names `tax.settings.updated` as occurring whenever tax settings are updated. The family supplies the trigger and leaves payload and delivery details unspecified (raw lines 17–22).

- [[source-stripe-api-tax-settings-object#September 2025 Clover default Tax calculation provider]] — 2025-09-30.clover reference. Dated Tax Settings response field for the account-default calculation provider.

## Related Pages

- [[source-stripe-api-tax-settings-update]] — `POST /v1/tax/settings`, the separate update operation.
- [Retrieve settings](https://docs.stripe.com/api/tax/settings/retrieve.md) — `GET /v1/tax/settings` in the family map.
- [[source-stripe-api-tax-settings-object]] — Status and configuration fields.
- [Using the Settings API](https://docs.stripe.com/tax/settings-api.md) — Separate guide linked by the family.

## Raw Sources

- [[raw/stripe-api-tax-settings-2026-11-07|Tax Settings API family, captured 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-settings-api-2026-11-07|tax/settings-api · 2026-11-07]] — Stripe Tax Settings API guide for configuration and calculation readiness checks for Connect platform and Direct usage
  - Connect platform `?tax-integration=connect-platform` (uncollected)
  - Direct usage `?tax-integration=direct` (uncollected)
