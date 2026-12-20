---
title: "Stripe API: Checkout Session Object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/checkout/sessions/object"
raw_files:
  - "stripe-changelog-basil-2025-03-31-checkout-session-remove-shipping-details-2026-11-07.md"
  - "stripe-changelog-2022-08-01-deferred-paymentintent-checkout-session-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-description-optional-checkout-session-line-item-2026-11-07.md"
  - "stripe-api-checkout-sessions-object-2026-11-07.md"
tags: [stripe, checkout, checkout-sessions, payment-status, api]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents the `checkout.session` response object. Its `mode` identifies one-time payment, payment-detail setup, or subscription. The nullable related IDs are `payment_intent` for `payment`, `setup_intent` for `setup`, and `subscription` for `subscription` (Object raw lines 261–271, 288–289, 356–357 and 398–399). See the [[source-stripe-checkout-sessions|Checkout Sessions overview]] for integration selection and [[source-stripe-api-checkout-sessions-create|Create API]] for request fields.

- [[raw/stripe-changelog-2022-08-01-removes-setupintent-checkout-session-2026-11-07]] — August 2022 historical timing of SetupIntent in Checkout setup mode.

### August 2022 Checkout PaymentIntent creation timing

For API version `2022-08-01`, the changelog records that Checkout creates the PaymentIntent for a `payment`-mode Session when the Session is confirmed. Before that change, Stripe created it during initial Session creation. The dated note covers PaymentIntent creation timing. See the [[source-stripe-api-checkout-sessions-create|Create Checkout Session API]] for request fields and the separate Session status and payment status discussion below for interpreting payment progress (Changelog raw lines 5–13 and 17–24).

## Session status and payment status

Session `status` can be `open`, `complete`, or `expired`. Payment processing can still be in progress for a complete Session. The separate `payment_status` field describes funds as available (`paid`) or not yet available (`unpaid`). For a subscription with a free trial, `paid` indicates successful processing of its $0 trial invoice. The reference describes `no_payment_required` for setup without payment due or for a no-proration billing-cycle anchor with payment collected at the anchor date (Object raw lines 312–322 and 368–378). See [[stripe-checkout#Fulfillment Pattern|Stripe Checkout fulfillment]] and the [[source-stripe-checkout-fulfillment|Checkout fulfillment guide]].

## Intent control and cancellation

The object reference says callers cannot directly confirm or cancel the Session's PaymentIntent or SetupIntent and directs cancellation to [[source-stripe-api-checkout-sessions-expire|Session expiration]] (Object raw lines 288–289 and 356–357).

> [!warning] PaymentIntent Cancel reference
> The separate November PaymentIntent Cancel reference documents a narrow exception for direct cancellation of a Checkout Session-linked PaymentIntent in `requires_capture`. It directs other cases to Session expiration. The exception concerns PaymentIntent cancellation (Cancel raw lines 5–11). See [[source-stripe-api-payment-intents-cancel]] for the exact Checkout-linked Cancel endpoint qualification.

## UI response fields

The reference lists `hosted_page`, `embedded_page`, `elements` and `form`, with `hosted_page` the default. The active hosted Session's `url` is the destination for the customer redirect. `client_secret` and `return_url` are scoped to `embedded_page` and `elements`. Setting `redirect_on_completion=never` on an `embedded_page` Session disables redirect-based payment methods (Object raw lines 135–136, 338–351 and 410–426).

## Detail locators

- The hosted example is a test-mode, open and unpaid Session (Object raw lines 9–86).
- Omitted-by-default fields `line_items` and `optional_items` can be requested with `expand` (Object raw lines 201–202 and 276–277). Totals, automatic tax, customer/account identity, payment methods and recovery fields appear on lines 105–115, 162–181, 294–310 and 335–336.

- [[raw/stripe-changelog-2020-08-27-removes-display-items-checkout-session-2026-11-07]] — 2020-08-27 archived Stripe API reference. Checkout Session display_items migration.

- [[raw/stripe-changelog-2022-08-01-default-customer-creation-checkout-session-2026-11-07]] — August 2022 archived payment-mode Checkout Session Create default change from `always` to `if_required`.

- [[raw/stripe-changelog-2022-08-01-updates-shipping-property-checkout-session-2026-11-07]] — August 2022 archived Checkout Session shipping response property change.

- [[source-stripe-checkout-collect-taxes#September 2024 Acacia required Tax IDs]] — Acacia conditional tax ID collection scope for Checkout and ordinary Payment Links.

### September 2024 Acacia Checkout line item description

For API version `2024-09-30.acacia`, the changelog makes `LineItem.description` optional in the Checkout Session line item response. This is a response field within an item. The changelog does not describe when the field is absent or how item collections are included (Changelog raw lines 5–17 and 51–58).

The Node.js binding table also marks the field optional. The other six SDK change sections list no binding change, separately from package upgrade guidance (Changelog raw lines 19–47 and 62–135).

### March 2025 Basil Checkout shipping details migration

In `2025-03-31.basil`, the breaking change removes the top-level Checkout Session response field `shipping_details`. Read `collected_information.shipping_details` on the same Session instead. The migration example accesses it as `collected_information['shipping_details']`. The REST removal row names the Checkout Session object. It gives no independent change to the shipping-options update input or fulfillment timing. (Changelog raw lines 5–31 and 75–82.)

The new path tells callers where to look for shipping details when available. The changelog gives no presence guarantee. The Ruby SDK note reports no binding change, while Python, PHP, Java, Node.js, Go and .NET list removal of the old field. (Changelog raw lines 19–23 and 33–71.)

The earlier [[#February 2025 Acacia Checkout collected information|2025-02-24.acacia change]] introduced the nested field and announced a future removal of the legacy field. Basil supplies the actual dated removal. Keep the object path separate from the [[source-stripe-checkout-shipping#Post-Payment Fulfillment|post-payment shipping workflow]]. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (February Acacia changelog raw lines 9–23, March Basil changelog raw lines 9–31.)

## Raw Sources

- [[raw/stripe-changelog-basil-2025-03-31-checkout-session-remove-shipping-details-2026-11-07|March 2025 Basil Checkout shipping details migration changelog]]
- [[raw/stripe-changelog-2022-08-01-deferred-paymentintent-checkout-session-2026-11-07|Deferred PaymentIntent creation in Checkout Session payment mode, API 2022-08-01]]
- [[raw/stripe-changelog-acacia-2024-09-30-description-optional-checkout-session-line-item-2026-11-07|Optional Checkout Session line item description, API 2024-09-30.acacia]]
- [[raw/stripe-api-checkout-sessions-object-2026-11-07|Checkout Session object reference, 2026-11-07]]
- [[raw/stripe-api-payment-intents-cancel-2026-11-07|Cancel a PaymentIntent API, 2026-11-07]]
