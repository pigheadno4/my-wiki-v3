---
title: "Stripe — Customer Portal Configuration object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/configurations/object"
raw_files:
  - "stripe-changelog-acacia-2024-12-18-portal-config-schedule-at-period-end-required-2026-11-07.md"
  - "stripe-api-customer-portal-configurations-object-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, configuration, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference describes `billing_portal.configuration`, including business information, feature settings, and the hosted login page. The nullable, expandable `application` identifies the Connect Application that created the configuration (raw lines 68–92, 100–110).

- [[source-stripe-api-customer-portal-configurations-create#October 2024 Acacia scheduled Portal downgrades]] — 2024-10-28.acacia reference. Portal Configuration downgrade scheduling at period end.

- [[source-stripe-api-customer-portal-configurations-create#July 2025 Basil Portal quantity adjustment]] — 2025-07-30.basil reference. Dated customer portal quantity adjustment limits and exact API coverage.

- [[raw/stripe-changelog-basil-2025-08-27-customer-portal-config-name-2026-11-07]] — 2025-08-27.basil reference. Dated internal-only Customer Portal configuration name.

- [[source-stripe-api-customer-portal-configurations-create#September 2025 Clover Portal trial update behavior]] — 2025-09-30.clover reference. Dated trial behavior for Portal subscription updates.

## Session selection and return behavior

- `active` indicates whether the configuration can be used to create portal sessions. `is_default` identifies the configuration that can be managed in the Dashboard and that sessions use unless a different configuration is specified at session creation (raw lines 76–77, 94–95).
- `default_return_url` is where the portal's return link redirects the customer. The Session Create operation can override that URL independently of configuration selection (raw lines 88–89).
- The fixture shows an active, non-default test-mode configuration with customer email and tax-ID updates and invoice history enabled. It also shows a disabled hosted login page. The example illustrates one feature set and does not establish product defaults (raw lines 9–66).

### December 2024 Acacia Portal schedule response requiredness

The `2024-12-18.acacia` changelog makes `features.subscription_update.schedule_at_period_end` required in Billing Portal Configuration responses and says consumers no longer need to handle null for it in that version. The headline calls it a period-end date. The table identifies the named response property without documenting a date or timestamp representation (changelog raw lines 5–17, 53–60).

The prose links to the [[source-stripe-api-customer-portal-configurations-update|Update]] request field. The December REST row changes the Configuration response. See the [[source-stripe-api-customer-portal-configurations-create#October 2024 Acacia scheduled Portal downgrades|October scheduled downgrade release]] for the earlier request and resource addition (changelog raw lines 9–17).

## Related

- [[stripe-subscriptions#Customer Portal]] — subscription portal context
- [[source-stripe-api-customer-portal-configurations-create]] and [[source-stripe-api-customer-portal-configurations-update]] — separate write contracts
- [[source-stripe-api-customer-portal-sessions-create]] — session-specific configuration and return settings
- [[source-stripe-inapp-digital-goods-customer-portal]] — iOS app integration with its dated mode and Connect scopes

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-12-18-portal-config-schedule-at-period-end-required-2026-11-07|Portal Configuration schedule response, 2024-12-18.acacia]]
- [[raw/stripe-api-customer-portal-configurations-object-2026-11-07|2026-11-07 Customer Portal Configuration object API reference]]
