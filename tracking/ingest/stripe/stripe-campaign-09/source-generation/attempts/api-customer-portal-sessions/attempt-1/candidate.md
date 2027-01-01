---
title: "Stripe — Customer Portal Sessions API"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/sessions"
raw_files:
  - "stripe-api-customer-portal-sessions-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, sessions, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST overview distinguishes a customer portal configuration, which defines features, from a customer-specific portal session, whose URL opens the Stripe-hosted subscription and billing management UI. The family lists `POST /v1/billing_portal/sessions` for creating a session (raw lines 5–11, 18–22).

## Session lifecycle and event

Create sessions on demand when customers intend to manage billing. The reference describes session URLs as short-lived and says an unvisited URL expires. It gives no exact duration or post-visit timeout. `billing_portal.session.created` means a portal session was created. It does not show that the customer visited the URL or made a subscription change (raw lines 13–16, 22).

## Related

- [[stripe-subscriptions#Customer Portal]] — customer self-service and subscription status
- [[source-stripe-api-customer-portal-sessions-create]] — REST request and per-session settings
- [[source-stripe-api-customer-portal-configurations-object]] — portal configuration fields
- [[source-stripe-inapp-digital-goods-customer-portal]] — dated iOS app portal and return example
- [[source-stripe-checkout-subscriptions-quickstart]] — dated hosted subscription integration

## Raw Sources

- [[raw/stripe-api-customer-portal-sessions-2026-11-07|2026-11-07 Customer Portal Sessions API family reference]]
