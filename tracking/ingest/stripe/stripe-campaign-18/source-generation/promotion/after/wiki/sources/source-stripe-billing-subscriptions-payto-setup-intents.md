---
title: "Stripe — PayTo Subscriptions with Setup Intents"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/payto?api-integration=setupintents"
raw_files:
  - "stripe-billing-subscriptions-payto-variant-c8486b9656-2026-11-07.md"
tags: [stripe, billing, subscriptions, payto, setup-intents, australia]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide shows a PayTo SetupIntent followed by a Subscription using its saved method. The guide frames the second call as Subscription creation and payment confirmation together. Its example uses a **15 AUD** monthly recurring Price for a stock-photo service (raw lines 7–32).

## SetupIntent and customer mandate authorization

The example sends a Customer, `confirm=true`, `usage=off_session`, a return URL, `payment_method_data[type]=payto`, automatic payment methods and online mandate acceptance fields. Set the mandate amount since several banks reject mandates without one. The example sets `payment_method_options[payto][mandate_options][amount]=1500`. Send the returned SetupIntent client secret to Stripe.js for the customer redirect and mandate authorization. A confirmed request or redirection does not establish completed authorization, usable mandate status or payment (raw lines 34–55).

## Subscription payment and the off-session boundary

The Subscription example passes the Customer, recurring Price, the SetupIntent response’s PaymentMethod as `default_payment_method`, and `off_session=true`. The guide describes automatic charging of that preset method and Dashboard **Active** after a successful payment. The fixture specifies neither a Stripe API version nor a `collection_method` (raw lines 57–70).

> [!warning] Contradiction
> The separate November [[raw/stripe-payments-payto-2026-11-07|PayTo profile]] marks Off-session payments unsupported while listing Billing and Setup Intents as supported (profile raw lines 176–190). The November Billing guide uses off-session fields in its SetupIntent and Subscription examples (Billing raw lines 40–70). These dated scopes establish the specific documented request, leaving general PayTo off-session eligibility, API-version requirements and successful live execution unresolved. See [[source-stripe-payto#Product support and off-session qualification]].

## Sandbox PaymentIntent and mandate states

The PayID and account-plus-BSB fixtures begin the PaymentIntent at `requires_action`. Success proceeds through `processing` within 35 seconds and `succeeded` another 5 seconds later with an `active` mandate. Decline, expiry, insufficient funds and unsupported-agreement tests lead to `requires_payment_method` and an `inactive` mandate. The first three identify `payment_method_provider_decline` with `invalid_authorization`, `generic_decline` and `insufficient_funds` respectively. The unsupported-agreement case gives the provider error without a separate decline code. In the revoke case payment succeeds first, then the initially active mandate becomes inactive after one minute. These are sandbox cases, with mandate usability, first payment and later collection tracked separately (raw lines 72–96).

## Related Pages

- [[source-stripe-payto#Product support and off-session qualification]] — PayTo profile and product-scope limits.
- [[source-stripe-billing-subscriptions-payto-hosted-checkout#Checkout and mandate amount]] — separately documented hosted Subscription setup.
- [[stripe-real-time-payments#PayTo Details]] — payment and mandate context.
- [[stripe-subscriptions#Integration Paths]] — Subscription integration paths.

## Raw Sources

- [[raw/stripe-billing-subscriptions-payto-variant-c8486b9656-2026-11-07|Stripe guide captured November 7, 2026]]
