---
title: "Stripe — Create a Customer Portal Configuration"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/configurations/create"
raw_files:
  - "stripe-api-customer-portal-configurations-create-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, configuration, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `POST /v1/billing_portal/configurations` to create a configuration that defines a Portal Session's functionality. The request requires `features`. Optional fields include `business_profile`, `default_return_url`, `login_page`, `metadata`, and `name`. The endpoint returns a portal configuration object (raw lines 5–18, 82–106).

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

- [[raw/stripe-api-customer-portal-configurations-create-2026-11-07|2026-11-07 Create a portal configuration API reference]]
