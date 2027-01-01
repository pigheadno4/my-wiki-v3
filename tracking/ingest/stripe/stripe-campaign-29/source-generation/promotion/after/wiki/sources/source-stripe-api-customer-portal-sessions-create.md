---
title: "Stripe — Create a Customer Portal Session"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/sessions/create"
raw_files:
  - "stripe-changelog-dahlia-2026-08-26-adds-a-customer-update-deep-link-for-billing-portal-sessions-2026-11-07.md"
  - "stripe-api-customer-portal-sessions-create-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, connect, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `POST /v1/billing_portal/sessions` to create a customer portal session. It lists an existing `customer` ID and an existing `customer_account` ID as separate optional parameters, without specifying their joint requiredness. Provide an existing `configuration` ID to select features for the session, or omit it to use the default configuration. `return_url` sets where the portal Return link takes the customer (raw lines 5–7, 16–24, 44–59, 112–120).

- [[source-stripe-api-customer-portal-configurations-create#October 2025 Clover Portal payment method configuration]] — 2025-10-29.clover reference. Dated Portal payment method configuration selection independent of Checkout setup.

- [[source-stripe-api-customer-portal-configurations-object#November 2025 Clover Portal payment method configuration]] — 2025-11-17.clover reference. Dated Portal configuration payment method field and separate session scope.

## Session visibility and branding

Optional `on_behalf_of` limits the portal to subscriptions and invoices whose `on_behalf_of` matches the named account. The portal displays that account's branding, which the reference says to update using the Accounts API. This is a session visibility and branding setting. See the separate iOS guide for its platform-side configuration workflow (raw lines 112–113).

## Versioned fixture and detail locators

- The fixture first creates a Customer and then uses `2026-10-28.endive` to send `customer` and a return URL. The test-mode response includes a configuration ID and the hosted session URL. It does not exercise `on_behalf_of` (raw lines 9–42).
- See raw lines 46–59 for after-expiration behavior and deep-link parameters. Raw lines 61–110 list locales and say a blank or `auto` value uses the customer's preferred locales or browser locale.

- [[source-stripe-api-customer-portal-sessions#September 2026 preview Customer Portal Session recovery]] — 2026-09-30.preview reference. Dated expired Customer Portal Session recovery and creation scope.

### August 2026 Dahlia customer update deep link

The August 26, 2026 Dahlia changelog adds `flow_data.type=customer_update` on Billing Portal Session Create. The resulting link opens the customer’s billing information page, where they can edit their details. The REST table also adds the `customer_update` property to `BillingPortal.Session.flow` and lists `customer_update` as a response `flow.type` value. Stripe says existing integrations need no changes. Direct REST uses `Stripe-Version: 2026-08-26.dahlia`. (Changelog raw lines 9–25 and 89–98.)

The capture leaves editable properties, configuration prerequisites, completion behavior and errors unspecified. This portal flow has its own scope apart from `payment_method_update` and from launching the portal through a Customer Session. See [[stripe-subscriptions#Customer Portal|Customer Portal self-service]]. (Changelog raw lines 9–25 and 179–184.)

## Related

- [[stripe-subscriptions#Customer Portal]] — customer self-service context
- [[source-stripe-api-customer-portal-sessions]] — short-lived session lifecycle
- [[source-stripe-api-customer-portal-configurations-object]] — configuration selection and return default
- [[source-stripe-inapp-digital-goods-customer-portal#Portal configuration]] — dated iOS app and Connect platform configuration

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-08-26-adds-a-customer-update-deep-link-for-billing-portal-sessions-2026-11-07|August 26, 2026 Dahlia customer update deep link changelog]]
- [[raw/stripe-api-customer-portal-sessions-create-2026-11-07|2026-11-07 Create a portal session API reference]]
