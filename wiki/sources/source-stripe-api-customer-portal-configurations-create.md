---
title: "Stripe — Create a Customer Portal Configuration"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/configurations/create"
raw_files:
  - "stripe-changelog-clover-2025-10-29-customer-portal-payment-method-configurations-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-customer-portal-billing-cycle-anchor-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-customer-portal-subscription-update-quantity-limits-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-customer-portal-trial-behavior-2026-11-07.md"
  - "stripe-changelog-acacia-2024-10-28-customer-portal-schedule-downgrades-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-billing-portal-updates-optional-2026-11-07.md"
  - "stripe-api-customer-portal-configurations-create-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, configuration, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `POST /v1/billing_portal/configurations` to create a configuration that defines a Portal Session's functionality. The request requires `features`. Optional fields include `business_profile`, `default_return_url`, `login_page`, `metadata`, and `name`. The endpoint returns a portal configuration object (raw lines 5–18, 82–106).

- [[raw/stripe-changelog-acacia-2024-10-28-customer-portal-config-business-profile-2026-11-07]] — 2024-10-28.acacia reference. Customer Portal Configuration Create business_profile optionality.

- [[source-stripe-subscriptions-pause#November 2026 Customer Portal subscription self-pause]] — Portal self-pause eligibility, scheduled transition and status interpretation.

### September 2024 Acacia Portal subscription update options

In `2024-09-30.acacia`, the changelog says an integration can omit `features.subscription_update.products` and `features.subscription_update.default_allowed_updates` when `subscription_update.enabled=false`. The REST change table identifies Configuration Create, and the text describes avoiding a missing-parameter error with subscription updates disabled. Its introductory link points to the [[source-stripe-api-customer-portal-configurations-update|Configuration Update]] setting for `enabled`. The note leaves requiredness when updates are enabled and Update endpoint parameter behavior outside this change description (Changelog raw lines 5–24 and 63–70).

The Python, Java and Node.js change tables describe Create binding optionality. Ruby, PHP, Go and .NET list no binding change. Package upgrade guidance is listed separately (Changelog raw lines 26–59 and 74–147).

### October 2024 Acacia scheduled Portal downgrades

The `2024-10-28.acacia` changelog describes configuring the Customer Portal to defer a subscription downgrade to the end of the billing cycle through the Dashboard or configuration API. Stripe illustrates the change with a customer moving from a higher-cost plan with allocated credits to a lower-cost plan. The release gives no credit calculation or default schedule (changelog raw lines 5–15, 65–72).

The REST table adds `features.subscription_update.schedule_at_period_end` to Configuration Create, [[source-stripe-api-customer-portal-configurations-update|Update]] and the [[source-stripe-api-customer-portal-configurations-object|Configuration object]]. SDK change tables describe their own bindings (changelog raw lines 19–61).

- [[source-stripe-api-customer-portal-configurations-object#December 2024 Acacia Portal schedule response requiredness]] — 2024-12-18.acacia reference. Required schedule_at_period_end configuration response field.

### July 2025 Basil Portal quantity adjustment

The July 30, 2025 Basil changelog adds programmatic control of the quantities customers can modify for each configured subscription-update product across Customer Portal configurations. Before this release, Stripe says quantity adjustment could be configured only through the Dashboard for the default configuration. The REST row adds `features.subscription_update.products[].adjustable_quantity` on Configuration Create, [[source-stripe-api-customer-portal-configurations-update|Update]] and the [[source-stripe-api-customer-portal-configurations-object|Configuration object]]. The direct header is `Stripe-Version: 2025-07-30.basil`. The note does not give defaults, numeric bounds or validation outcomes. (Changelog raw lines 9–21 and 65–72.)

Ruby, Python, Java and Node.js list Create, Update and object changes. Go and .NET list the object and Create-linked types. The PHP table lists no binding change, separately from the package upgrade instructions. (Changelog raw lines 23–61 and 98–105.)

### September 2025 Clover Portal trial update behavior

The September 30, 2025 Clover release adds `features.subscription_update.trial_update_behavior` to Customer Portal Configuration Create, [[source-stripe-api-customer-portal-configurations-update|Update]], and the [[source-stripe-api-customer-portal-configurations-object|Configuration object]]. Stripe says upgrades and downgrades through the Portal previously ended trials. The new setting lets the configuration keep the trial running or end it when such a change is made.

PHP is marked unaffected in the SDK change table. Go and .NET list a resource binding and a parameter binding linked to Create, while the REST table explicitly includes Update as well. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. The release gives no wire enum values, omission default, existing-configuration migration rule, or behavior for subscription changes made outside the Portal.

- [[source-stripe-customer-management-integrate-customer-portal#November 2026 Customer Portal integration]] — The dated integration guide describes trial ending on a price switch alongside the separate overview condition for continuing an eligible trial.

### December 2025 Clover Portal billing-cycle anchor

The December 15, 2025 Clover changelog documents a Portal Configuration setting for the billing cycle anchor that applies when the customer updates a subscription through the Portal. Stripe says these Portal updates previously retained the existing anchor. The prose defines a billing cycle anchor generally as a Unix timestamp in seconds or `now`, the current UTC timestamp. The note gives no complete accepted values for this Portal Configuration field, omission default, proration behavior, validation rules, or resulting invoice example. (December changelog lines 9–13.)

REST lists `features.subscription_update.billing_cycle_anchor` on Configuration Create, [[source-stripe-api-customer-portal-configurations-update#Overview|Update]], and the [[source-stripe-api-customer-portal-configurations-object#Overview|Configuration object]]. Ruby, Python, PHP, Java and Node.js show all three bindings. Go and .NET show the object and a Create-linked binding. The direct REST upgrade uses `Stripe-Version: 2025-12-15.clover`. See [[source-stripe-subscriptions-billing-cycle#Existing subscriptions: reset to now|subscription billing-cycle guidance]] for the independently documented direct Subscription operation and [[stripe-subscriptions#Customer Portal|Customer Portal]] for context. (Lines 17–74.)

### October 2025 Clover Portal payment method configuration

The October 29, 2025 Clover changelog describes displaying different sets of payment methods in the Customer Portal for different customers or payment scenarios. Set `features.payment_method_update.payment_method_configuration` on Portal Configuration Create or [[source-stripe-api-customer-portal-configurations-update#Overview|Configuration Update]]. The REST table lists those two Configuration requests. The direct REST upgrade pins `Stripe-Version: 2025-10-29.clover`. (Changelog raw lines 9–21 and 67–74.)

See [[source-stripe-api-customer-portal-sessions-create#Overview|Create a Portal Session]] for the separately documented selection of an existing Portal Configuration and its omission default. The October note gives no fallback for the nested payment method configuration, existing-session behavior, or method eligibility rules. See [[stripe-payment-method-configurations#Use Cases|Payment Method Configurations]] and the [[source-stripe-api-changelog#2025-10-29.clover change notes|October Clover release section]].

- [[source-stripe-api-customer-portal-configurations-object#November 2025 Clover Portal payment method configuration]] — 2025-11-17.clover reference. Separately dated Portal Configuration object readback.

## Return destination and login

`default_return_url` controls where the customer's portal Return link points. The [per-session return URL](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-return_url) can override it when creating a Portal Session. The optional `login_page` configures the hosted login page for this configuration. Raw lines 84–104 give the nested-feature and login links and the remaining optional fields.

## Versioned fixture

The `2026-10-28.endive` request enables customer updates for email and tax ID and enables invoice history. The response illustrates an active, non-default test configuration with a disabled hosted login page. Its other feature values are sample output (raw lines 11–18, 21–80).

## Related

- [[stripe-subscriptions#Customer Portal]] — customer self-service route
- [[source-stripe-api-customer-portal-configurations-object]] — configuration response schema
- [[source-stripe-api-customer-portal-configurations-update]] — update a configuration
- [[source-stripe-api-customer-portal-sessions-create]] — create a session and specify a return destination

## Raw Sources

- [[raw/stripe-changelog-clover-2025-10-29-customer-portal-payment-method-configurations-2026-11-07|October 29, 2025 Clover Portal payment method configuration changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-customer-portal-billing-cycle-anchor-2026-11-07|December 15, 2025 Clover Portal billing-cycle anchor changelog]]
- [[raw/stripe-changelog-basil-2025-07-30-customer-portal-subscription-update-quantity-limits-2026-11-07|July 30, 2025 Basil Customer Portal quantity adjustment changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-customer-portal-trial-behavior-2026-11-07|September 30, 2025 Clover Portal trial update behavior changelog]]
- [[raw/stripe-changelog-acacia-2024-10-28-customer-portal-schedule-downgrades-2026-11-07|Customer Portal scheduled downgrades, 2024-10-28.acacia]]
- [[raw/stripe-changelog-acacia-2024-09-30-billing-portal-updates-optional-2026-11-07|Acacia Portal subscription update fields, API 2024-09-30.acacia]]
- [[raw/stripe-api-customer-portal-configurations-create-2026-11-07|2026-11-07 Create a portal configuration API reference]]
