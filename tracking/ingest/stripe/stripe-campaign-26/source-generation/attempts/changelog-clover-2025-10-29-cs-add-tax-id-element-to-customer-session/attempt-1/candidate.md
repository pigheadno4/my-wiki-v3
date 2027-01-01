---
title: "Stripe — Create a Customer Session"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_sessions/create"
raw_files:
  - "stripe-changelog-clover-2025-10-29-cs-add-tax-id-element-to-customer-session-2026-11-07.md"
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

## Related

- [[stripe-pricing-table#Pass Existing Customer]] — Pricing Table customer identity path
- [[source-stripe-api-customer-sessions-object]] — Customer Session fields and credential scope
- [[source-stripe-save-during-payment-elements]] — web Elements saved-payment flow
- [[source-stripe-inapp-finalize-payments-server#Saved cards and CustomerSession]] — dated mobile examples

## Raw Sources

- [[raw/stripe-changelog-clover-2025-10-29-cs-add-tax-id-element-to-customer-session-2026-11-07|October 29, 2025 preview Customer Session Tax ID Element changelog]]
- [[raw/stripe-api-customer-sessions-create-2026-11-07|2026-11-07 Create a Customer Session API reference]]
