---
title: "Stripe — Update a Customer Portal Configuration"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/configurations/update"
raw_files:
  - "stripe-api-customer-portal-configurations-update-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, configuration, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `POST /v1/billing_portal/configurations/:id` to update an existing portal configuration. It requires the configuration ID and returns the portal configuration object. `active`, `business_profile`, `default_return_url`, `features`, `login_page`, `metadata`, and `name` are optional Update inputs (raw lines 5–17, 80–110).

- [[source-stripe-api-customer-portal-configurations-object#December 2024 Acacia Portal schedule response requiredness]] — 2024-12-18.acacia reference. Required schedule_at_period_end configuration response field.

- [[source-stripe-api-customer-portal-configurations-create#July 2025 Basil Portal quantity adjustment]] — 2025-07-30.basil reference. Dated customer portal quantity adjustment limits and exact API coverage.

- [[source-stripe-api-customer-portal-configurations-create#September 2025 Clover Portal trial update behavior]] — 2025-09-30.clover reference. Dated trial behavior for Portal subscription updates.

- [[source-stripe-api-customer-portal-configurations-create#October 2025 Clover Portal payment method configuration]] — 2025-10-29.clover reference. Dated Portal payment method configuration selection independent of Checkout setup.

- [[source-stripe-api-customer-portal-configurations-object#November 2025 Clover Portal payment method configuration]] — 2025-11-17.clover reference. Dated Portal configuration payment method field and separate session scope.

- [[source-stripe-api-customer-portal-configurations-create#December 2025 Clover Portal billing-cycle anchor]] — 2025-12-15.clover reference. Dated Customer Portal subscription update billing-cycle anchor field.

## Session availability and return settings

- `active` controls whether the configuration can be used to create portal sessions. The capture does not document an effect on already-created sessions. The response contains `is_default`, which the Update parameter list does not expose (raw lines 19–78, 80–110).
- `default_return_url` is the configuration-level destination for the portal Return link. A per-session `return_url` can override it on Session Create (raw lines 91–92).
- Raw lines 88–106 link to nested business-profile, feature and login-page detail. The `2026-10-28.endive` fixture updates the privacy policy and terms URLs and returns the test-mode object. It does not demonstrate changing `active` (raw lines 11–78).

- [[source-stripe-api-customer-portal-configurations-create#October 2024 Acacia scheduled Portal downgrades]] — 2024-10-28.acacia reference. Portal Configuration downgrade scheduling at period end.

## Related

- [[stripe-subscriptions#Customer Portal]] — portal context
- [[source-stripe-api-customer-portal-configurations-create]] — required inputs on Create
- [[source-stripe-api-customer-portal-configurations-object]] — active and default configuration attributes
- [[source-stripe-api-customer-portal-sessions-create]] — session creation and the return URL override

## Raw Sources

- [[raw/stripe-api-customer-portal-configurations-update-2026-11-07|2026-11-07 Update a portal configuration API reference]]
