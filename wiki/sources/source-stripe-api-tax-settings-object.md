---
title: "Stripe — Tax Settings object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/settings/object"
raw_files:
  - "stripe-changelog-clover-2025-09-30-tax-calculation-provider-2026-11-07.md"
  - "stripe-api-tax-settings-object-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-settings]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines `tax.settings`. It exposes defaults for [[stripe-tax|Stripe Tax]] calculations and a nullable `head_office` for the business location (raw lines 34–46).

`status=active` means the settings include the information required for calculations. `pending` means a required setting such as the head office address is missing, so calculations fail and intervention is required. Check `status_details` for the cause. The object uses `pending` for missing information and leaves integration readiness to collect tax outside `status` (raw lines 48–58).

The test-mode fixture is `active` with a partial California address, `defaults.tax_behavior=null` and a tax code. The example does not establish address requirements for other configurations or successful collection (raw lines 9–32). The linked [status details schema](https://docs.stripe.com/api/tax/settings/object.md?query=status_details) locates nested diagnostics.

### September 2025 Clover default Tax calculation provider

The September 30, 2025 Clover release adds `provider` to the `tax_settings.defaults` object to identify the Stripe account’s default tax calculation provider. The Impact section describes specifying Stripe or a third-party provider in tax settings. The REST and SDK change tables only list the Tax Settings object’s defaults. The release gives no provider enum, Update input, switching procedure, account or Connect access rule, or calculation outcome.

The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. See the [[source-stripe-api-tax-settings|Tax Settings API family]] for the separate operation map and the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for release navigation.

## Related Pages

- [[source-stripe-api-tax-settings]] — Settings API family and update event.
- [[source-stripe-api-tax-settings-update]] — Update operation and returned status check.
- [[source-stripe-api-tax-registrations]] — Separate regional registration records.
- [[source-stripe-checkout-collect-taxes#Setup]] — Checkout tax configuration.

- [[raw/stripe-api-tax-settings-retrieve-2026-11-07]] — Retrieve the account’s Stripe Tax Settings through the dated read endpoint.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax settings]] — Embedded tax settings and registration dependencies and Account Session permissions.

## Raw Sources

- [[raw/stripe-changelog-clover-2025-09-30-tax-calculation-provider-2026-11-07|September 30, 2025 Clover default Tax calculation provider changelog]]
- [[raw/stripe-api-tax-settings-object-2026-11-07|Tax Settings object API, captured 2026-11-07]]
