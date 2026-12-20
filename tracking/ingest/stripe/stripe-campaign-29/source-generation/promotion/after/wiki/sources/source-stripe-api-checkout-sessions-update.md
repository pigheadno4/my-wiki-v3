---
title: "Stripe API: Update a Checkout Session"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/checkout/sessions/update"
raw_files:
  - "stripe-changelog-endive-2026-09-30-update-payment-intent-data-on-checkout-sessions-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-adds-pending-invoice-item-interval-parameter-to-checkout-sessions-update-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-checkout-sessions-tax-and-invoice-settings-2026-11-07.md"
  - "stripe-api-checkout-sessions-update-2026-11-07.md"
tags: [stripe, checkout, checkout-sessions, payment-intents, api]
---

## Overview

The November 7, 2026 [[stripe]] reference documents `POST /v1/checkout/sessions/{id}` to update and return a Checkout Session. The Session ID is required. The secret-key cURL example uses API version `2026-10-28.endive` and illustrates a metadata change on an open, unpaid, hosted test Session (raw lines 5–18, 65–98, 103–106 and 137–139). See [[stripe-checkout]] for the broader Checkout workflow.

- [[raw/stripe-changelog-acacia-2024-09-30-checkout-update-method-2026-11-07]] — Acacia introduction of Checkout Session metadata updates.

## Line-item updates

Resend the entire `line_items` array. Keep an item by sending its ID and edit it by sending its ID with the changed fields. Add an item with `price` or `price_data` plus `quantity`. An omitted item ID removes the existing item. Place items in the desired order (raw lines 111–124).

- [[raw/stripe-changelog-clover-2025-12-15-update-line-items-2026-11-07]] — 2025-12-15.clover reference. Dated Checkout Session line-item updates and separate dynamic guide.

## PaymentIntent update restrictions

The endpoint's `payment_intent_data` subset applies only to active `elements` Sessions in `payment` mode. Updating it when the PaymentIntent requires customer action or confirmation **abandons the current attempt** and resets the Intent to `requires_payment_method`. These parameters cannot be updated once the Intent is processing, requires capture, succeeds, or is canceled (raw lines 129–132).

### September 2026 preview Checkout PaymentIntent data updates

The September 30, 2026 preview adds `payment_intent_data` to Checkout Session Update for active Sessions with `ui_mode=elements` and `mode=payment`. Between Session creation and payment confirmation, use it to update the PaymentIntent's `description`, `metadata`, `setup_future_usage`, `statement_descriptor`, or `statement_descriptor_suffix` without recreating the Session (preview raw lines 9–21).

Direct REST uses `Stripe-Version: 2026-09-30.preview` for the upgrade. The changelog gives no field validation, merge or clearing rule, state-transition matrix, or payment result. Use the separately dated November API restrictions above for the documented attempt reset and disallowed Intent states (preview raw lines 65–74).

## Other fields and workflows

`collected_information` can be set only on `embedded_page` or `elements` Sessions. See raw lines 108–109 and 126–135 for collected information, metadata clearing and shipping options. The linked query sections contain nested field details. See [[source-stripe-checkout-dynamic-line-items|Dynamic line items]] and [[source-stripe-checkout-dynamic-shipping|Dynamic shipping]] for the separately dated UI examples.

- [[source-stripe-api-checkout-sessions-object#February 2025 Acacia Checkout collected information]] — 2025-02-24.acacia reference. Checkout shipping details introduced under collected_information before the Basil removal.

- [[raw/stripe-changelog-basil-2025-03-31-checkout-session-shipping-options-update-param-2026-11-07]] — 2025-03-31.basil reference. Historical shipping_options input on Checkout Session Update.

- [[raw/stripe-changelog-basil-2025-03-31-cs-add-checkout-session-permissions-2026-11-07]] — 2025-03-31.basil reference. Checkout Session shipping-update permissions and server_only behavior.

### September 2025 preview Checkout Session tax and invoice updates

The September 30, 2025 preview adds `automatic_tax` and `invoice_creation` to Checkout Session Update and `invoice_settings` under its `subscription_data` input. The endpoint reference URLs use `api-version=2025-09-30.preview`. The direct API upgrade uses the `Stripe-Version: 2025-09-30.preview` request header and lists beta SDKs.

Stripe describes shifting tax liability between the platform and a connected account for custom Connect Checkout Sessions. It also describes changing the invoice issuer so the merchant liable for tax can issue the invoice, citing EU requirements as the use case. The release leaves allowed values, nested rules, allowed Session states, and eligibility unspecified, and gives no issuer result fixture. The November Endive metadata fixture above exercises a different update. See [[source-stripe-checkout-collect-taxes#Checkout Sessions Path (April 21, 2026)|Checkout Taxes]] for the separate tax integration guide.

### March 2026 preview Checkout pending invoice item interval update

The March 25, 2026 preview changelog adds `subscription_data.pending_invoice_item_interval` to Checkout Session Update for subscription-based Checkout. The supported interval units are `day`, `week`, `month`, and `year`. Pending items can be invoiced on a schedule distinct from the subscription cycle by setting the interval during Checkout Session Update, without a follow-up Subscription Update after the Session completes.

The REST upgrade uses `Stripe-Version: 2026-03-25.preview`. The capture leaves eligible Session states and UI modes, interval counts, defaults, and exact invoice timing unspecified. See [[stripe-subscriptions-invoices#Adding charges to invoices|adding charges to subscription invoices]] for the separate subscription workflow and [[stripe-index#Stripe API changelog navigation|API changelog navigation]] for release history.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-update-payment-intent-data-on-checkout-sessions-2026-11-07|September 30, 2026 preview Checkout PaymentIntent data updates changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-adds-pending-invoice-item-interval-parameter-to-checkout-sessions-update-2026-11-07|March 2026 preview Checkout pending invoice item interval update changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-checkout-sessions-tax-and-invoice-settings-2026-11-07|September 30, 2025 preview Checkout Session tax and invoice updates changelog]]
- [[raw/stripe-api-checkout-sessions-update-2026-11-07|Update a Checkout Session API, 2026-11-07]]
