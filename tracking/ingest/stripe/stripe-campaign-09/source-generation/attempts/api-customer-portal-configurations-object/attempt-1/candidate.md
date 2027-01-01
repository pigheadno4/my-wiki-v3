---
title: "Stripe — Customer Portal Configuration object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/configurations/object"
raw_files:
  - "stripe-api-customer-portal-configurations-object-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, configuration, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference describes `billing_portal.configuration`, including business information, feature settings, and the hosted login page. The nullable, expandable `application` identifies the Connect Application that created the configuration (raw lines 68–92, 100–110).

## Session selection and return behavior

- `active` indicates whether the configuration can be used to create portal sessions. `is_default` identifies the configuration that can be managed in the Dashboard and that sessions use unless a different configuration is specified at session creation (raw lines 76–77, 94–95).
- `default_return_url` is where the portal's return link redirects the customer. The Session Create operation can override that URL independently of configuration selection (raw lines 88–89).
- The fixture shows an active, non-default test-mode configuration with customer email and tax-ID updates and invoice history enabled. It also shows a disabled hosted login page. The example illustrates one feature set and does not establish product defaults (raw lines 9–66).

## Related

- [[stripe-subscriptions#Customer Portal]] — subscription portal context
- [[source-stripe-api-customer-portal-configurations-create]] and [[source-stripe-api-customer-portal-configurations-update]] — separate write contracts
- [[source-stripe-api-customer-portal-sessions-create]] — session-specific configuration and return settings
- [[source-stripe-inapp-digital-goods-customer-portal]] — iOS app integration with its dated mode and Connect scopes

## Raw Sources

- [[raw/stripe-api-customer-portal-configurations-object-2026-11-07|2026-11-07 Customer Portal Configuration object API reference]]
