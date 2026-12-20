---
title: "Stripe — Create a Customer Session"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_sessions/create"
raw_files:
  - "stripe-changelog-dahlia-2026-08-26-customer-session-improvements-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-cs-add-tax-id-element-to-customer-session-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-customer-sessions-mpe-customer-sheet-2026-11-07.md"
  - "stripe-api-customer-sessions-create-2026-11-07.md"
tags: [stripe, customer-sessions, checkout, pricing-table, payment-element, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] reference documents `POST /v1/customer_sessions`. It returns a Customer Session with a **single-use client secret** for limited front-end API access to certain customer resources (raw lines 5–7, 16–24, 57–59).

## Component and customer inputs

The API labels the `components` object optional and explicitly requires at least one enabled component. The separate optional `customer` and `customer_account` fields identify an existing Customer and Account, respectively. The capture does not specify how the two identity inputs interact (raw lines 46–55).

The `2026-10-28.endive` example first creates a Customer and then creates a session for that Customer with `components[pricing_table][enabled]=true`. The fixture returns a test-mode session with Pricing Table enabled, Buy Button disabled, and an `expires_at` value. Refer to the Pricing Table guide for its specific confirmation timing and the object reference for secret handling (raw lines 9–44).

- [[raw/stripe-changelog-acacia-2024-09-30-support-payment-element-customer-session-2026-11-07]] — Acacia archived Payment Element component for a Customer Session.

### October 2025 preview Customer Session Tax ID Element

The October 29, 2025 preview adds `components.tax_id_element`. Create a Customer Session with this component enabled to authorize client-side tax ID management. Stripe describes collecting and displaying tax IDs on the client and saving them for the customer. The REST table lists the component on the Customer Session Create request and the [[source-stripe-api-customer-sessions-object#Overview|Customer Session object]] response. The direct REST upgrade pins `Stripe-Version: 2025-10-29.preview`. (Changelog raw lines 9–21 and 67–74.)

This note does not provide a request fixture, component feature flags, or frontend initialization. For separately dated Checkout Sessions and Payment Intents examples, including the Payment Intents save and redisplay scope, see the [[source-stripe-tax-id-element#April 21 Guide: API Path Examples|Tax ID Element guide]]. The [[source-stripe-api-changelog#2025-10-29.preview change notes|October preview release section]] provides version navigation.

### October 2025 Clover mobile Customer Session components

The October 29, 2025 Clover changelog adds `mobile_payment_element` and `customer_sheet` to `components` on Customer Session Create and the [[source-stripe-api-customer-sessions-object#Overview|Customer Session object]]. It recommends moving from customer ephemeral keys to Customer Sessions for the latest saving features in Payment Sheet and Payment Method Settings Sheet. For the illustrated SetupIntent flow, replace the ephemeral-key request with `POST /v1/customer_sessions` for the customer. The request enables `components.mobile_payment_element` and sets its three separate features `payment_method_save`, `payment_method_redisplay`, and `payment_method_remove` to `enabled`. Stripe advises the same credential-request replacement for the PaymentIntent save-during-payment path. (Changelog raw lines 9–45.)

The old ephemeral-key fixture pins `2026-10-28.endive`. The new request fixture has no explicit version header, and the direct REST upgrade separately pins `Stripe-Version: 2025-10-29.clover`. The sample shows Mobile Payment Element flags. For the distinct mobile credentials and Settings Sheet flow, see [[source-stripe-inapp-finalize-payments-server#Saved cards and CustomerSession|Saved cards and CustomerSession]] and [[source-stripe-inapp-customer-sheet#Two Required Server Endpoints|Payment Method Settings Sheet server endpoints]]. The changelog provides no Settings Sheet payload or saved-method outcome. (Changelog raw lines 17–37 and 89–98.)

### August 2026 Dahlia Customer Session portal and entitlements components

The August 26, 2026 Dahlia changelog adds `components.customer_portal` and `components.active_entitlements` on Customer Session Create and in the returned [[source-stripe-api-customer-sessions-object#Overview|Customer Session object]]. Create the session on the server with the applicable component enabled and pass its `client_secret` to the client. The client can retrieve the customer’s active entitlements for feature access or open that customer’s Stripe-hosted portal in an app sheet or browser. The portal lets the customer manage subscriptions, payment methods and billing details, then return to the application. The new components leave Payment Element behavior unchanged. (Changelog raw lines 9–30.)

Direct REST uses `Stripe-Version: 2026-08-26.dahlia`. The changelog does not list `buy_button` among these additions. See the separately scoped [[source-stripe-billing-ios-sdk#Customer Session boundary|iOS Customer Session example]] for that guide’s component selection. The release gives no exact client method names, payload fixture or component-specific errors. (Changelog raw lines 9–30 and 83–90.)

## Related

- [[stripe-pricing-table#Pass Existing Customer]] — Pricing Table customer identity path
- [[source-stripe-api-customer-sessions-object]] — Customer Session fields and credential scope
- [[source-stripe-save-during-payment-elements]] — web Elements saved-payment flow
- [[source-stripe-inapp-finalize-payments-server#Saved cards and CustomerSession]] — dated mobile examples

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-08-26-customer-session-improvements-2026-11-07|August 26, 2026 Dahlia Customer Session portal and entitlements components changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-cs-add-tax-id-element-to-customer-session-2026-11-07|October 29, 2025 preview Customer Session Tax ID Element changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-customer-sessions-mpe-customer-sheet-2026-11-07|October 29, 2025 Clover mobile Customer Session components changelog]]
- [[raw/stripe-api-customer-sessions-create-2026-11-07|2026-11-07 Create a Customer Session API reference]]
