---
title: "Stripe — Create a Customer Portal Session"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/sessions/create"
raw_files:
  - "stripe-customer-management-portal-deep-links-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-08-26-adds-a-customer-update-deep-link-for-billing-portal-sessions-2026-11-07.md"
  - "stripe-api-customer-portal-sessions-create-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, connect, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `POST /v1/billing_portal/sessions` to create a customer portal session. It lists an existing `customer` ID and an existing `customer_account` ID as separate optional parameters, without specifying their joint requiredness. Provide an existing `configuration` ID to select features for the session, or omit it to use the default configuration. `return_url` sets where the portal Return link takes the customer (raw lines 5–7, 16–24, 44–59, 112–120).

- [[source-stripe-api-customer-portal-configurations-create#October 2025 Clover Portal payment method configuration]] — 2025-10-29.clover reference. Dated Portal payment method configuration selection independent of Checkout setup.

- [[source-stripe-api-customer-portal-configurations-object#November 2025 Clover Portal payment method configuration]] — 2025-11-17.clover reference. Dated Portal configuration payment method field and separate session scope.

- [[source-stripe-customer-management-integrate-customer-portal#November 2026 Customer Portal integration]] — Portal configuration, authenticated session creation and subscription webhook integration.

## Session visibility and branding

Optional `on_behalf_of` limits the portal to subscriptions and invoices whose `on_behalf_of` matches the named account. The portal displays that account's branding, which the reference says to update using the Accounts API. This is a session visibility and branding setting. See the separate iOS guide for its platform-side configuration workflow (raw lines 112–113).

- [[source-stripe-customer-management-integrate-customer-portal#November 2026 Customer Portal integration]] — Portal configuration, authenticated session creation and subscription webhook integration.

- [[source-stripe-customer-management#November 2026 Customer Portal overview]] — The November product guide explains platform-owned Connect Portal configuration alongside separate session visibility.

## Versioned fixture and detail locators

- The fixture first creates a Customer and then uses `2026-10-28.endive` to send `customer` and a return URL. The test-mode response includes a configuration ID and the hosted session URL. It does not exercise `on_behalf_of` (raw lines 9–42).
- See raw lines 46–59 for after-expiration behavior and deep-link parameters. Raw lines 61–110 list locales and say a blank or `auto` value uses the customer's preferred locales or browser locale.

- [[source-stripe-api-customer-portal-sessions#September 2026 preview Customer Portal Session recovery]] — 2026-09-30.preview reference. Dated expired Customer Portal Session recovery and creation scope.

### August 2026 Dahlia customer update deep link

The August 26, 2026 Dahlia changelog adds `flow_data.type=customer_update` on Billing Portal Session Create. The resulting link opens the customer’s billing information page, where they can edit their details. The REST table also adds the `customer_update` property to `BillingPortal.Session.flow` and lists `customer_update` as a response `flow.type` value. Stripe says existing integrations need no changes. Direct REST uses `Stripe-Version: 2026-08-26.dahlia`. (Changelog raw lines 9–25 and 89–98.)

The capture leaves editable properties, configuration prerequisites, completion behavior and errors unspecified. This portal flow has its own scope apart from `payment_method_update` and from launching the portal through a Customer Session. See [[stripe-subscriptions#Customer Portal|Customer Portal self-service]]. (Changelog raw lines 9–25 and 179–184.)

### November 2026 Customer Portal deep links

The separate November 7 [[stripe-subscriptions#Customer Portal|Customer Portal]] guide sets `flow_data[type]` when creating a session and uses its returned `url` to redirect into one action. Ordinary portal navigation is hidden in that flow. The guide's Accounts v2 examples send `customer_account` and the Customers v1 examples send `customer`, both to `POST /v1/billing_portal/sessions`. The guide separately says Accounts v2 preview users need a preview version. The earlier August Dahlia release above supplies the dated addition of `customer_update`. [Flow behavior and setup](../../raw/stripe-customer-management-portal-deep-links-2026-11-07.md#L11-L70) · [Accounts v2 examples](../../raw/stripe-customer-management-portal-deep-links-2026-11-07.md#L72-L152) · [Customers v1 examples](../../raw/stripe-customer-management-portal-deep-links-2026-11-07.md#L154-L236)

| Flow type | Action and scope in the November guide |
| --- | --- |
| `payment_method_update` | Add a payment method and set it as `customer.invoice_settings.default_payment_method` in the guide's description. |
| `subscription_cancel` | Pass the subscription ID. Portal configuration controls immediate versus end-of-period cancellation. |
| `subscription_pause` | Pass the subscription ID. The redesigned portal shows the configured pause durations. See [[source-stripe-subscriptions-pause#November 2026 Customer Portal subscription self-pause]]. |
| `subscription_update` | Pass the subscription ID. The customer selects from configured options to change plan or quantity. |
| `subscription_update_confirm` | Pass the subscription ID and one `items` entry with the existing item ID plus the new price or quantity. The guide excludes subscriptions with multiple items from this flow. The portal presents an already selected change and can show the upcoming invoice or proration and handle payment failures or 3DS. A coupon or promotion code is optional. |
| `customer_update` | Let the customer edit billing information such as address and tax ID. |

[Flow menu](../../raw/stripe-customer-management-portal-deep-links-2026-11-07.md#L19-L52) · [Subscription and item inputs](../../raw/stripe-customer-management-portal-deep-links-2026-11-07.md#L84-L142)

Successful completion can show a localized confirmation with an optional custom message, redirect to the Customer Portal homepage, or redirect to your chosen URL. Configure this under `flow_data[after_completion]`. The top-level `return_url` is available to exit at any time. `flow_data[after_completion][redirect][return_url]` applies after successful completion of the action. [Completion and return behavior](../../raw/stripe-customer-management-portal-deep-links-2026-11-07.md#L238-L272)

## Related

- [[stripe-subscriptions#Customer Portal]] — customer self-service context
- [[source-stripe-api-customer-portal-sessions]] — short-lived session lifecycle
- [[source-stripe-api-customer-portal-configurations-object]] — configuration selection and return default
- [[source-stripe-inapp-digital-goods-customer-portal#Portal configuration]] — dated iOS app and Connect platform configuration

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-08-26-adds-a-customer-update-deep-link-for-billing-portal-sessions-2026-11-07|August 26, 2026 Dahlia customer update deep link changelog]]
- [[raw/stripe-api-customer-portal-sessions-create-2026-11-07|2026-11-07 Create a portal session API reference]]
- [[raw/stripe-customer-management-portal-deep-links-2026-11-07|November 2026 Customer Portal deep links guide]]
