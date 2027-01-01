---
title: "Stripe — Enable tax by default for subscription schedules"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/subscription-schedules/automatic-tax-default"
raw_files:
  - "stripe-tax-subscription-schedules-automatic-tax-default-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 private-preview guide described how Stripe could infer automatic tax independently for subscription schedule phases that lacked an explicit phase or schedule setting. Schedules shared the account default for new subscriptions, and individual phases could have different tax outcomes.

## Key takeaways and detail locators

- Until Stripe granted preview access, the guide directed users to set `default_settings[automatic_tax][enabled]` or `phases[][automatic_tax][enabled]` explicitly when creating or updating a schedule. A phase setting took precedence over schedule defaults, which in turn took precedence over account inference. Explicit settings remained subject to normal validation (L17, L27, L31–33).
- Changing `subscriptions[automatic_tax_default_value]` also affected new subscriptions. It did not retroactively update existing schedules or propagate from a platform to connected accounts. Existing schedules required explicit changes (L13–15).
- With `enabled_when_possible`, inference required usable Stripe Tax settings including an origin address, a resolvable customer tax location and compatible phase parameters. A failed check left that phase disabled. Phase updates triggered fresh checks for eligible phases and could restore inferred tax after a conflict was resolved (L16, L21–27).
- A subscription created or updated by a phase inherited its tax configuration, including whether tax was inferred. Its invoices inherited the subscription configuration independently of the separate `invoices` default (L29).
- The private-preview `enablement_details` field was for debugging only and required explicit expansion on schedule retrieval. The guide showed both schedule-default and phase expansion paths. Phase sources distinguished explicit settings, independent Managed Payments enablement and account configuration (L39–56).
- When `source` was `tax_integration_configuration` and automatic tax was disabled, `integration_configuration_disabled_reason.conflicting_field` could identify the incompatible field. Both the reason and field were `null` if Stripe recorded no conflicting parameter (L58–60).
- The evolving, nonexhaustive conflict table covered unresolvable customer addresses, manual phase or item tax rates and missing product tax codes when no account default existed (L62–69). The tax behavior table distinguished recurring prices, recurring inline `price_data` and one-time invoice item prices, with an account default as an alternative to individual fixes (L71–79).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-subscription-schedules-automatic-tax-default-2026-11-07|tax/subscription-schedules/automatic-tax-default · 2026-11-07]]
