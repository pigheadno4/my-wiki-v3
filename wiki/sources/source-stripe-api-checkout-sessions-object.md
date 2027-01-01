---
title: "Stripe API: Checkout Session Object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/checkout/sessions/object"
raw_files:
  - "stripe-api-checkout-sessions-object-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-07-29-checkout-session-collected-information-tax-ids-rename-2026-11-07.md"
  - "stripe-changelog-acacia-2025-02-24-checkout-sessions-collected-info-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-checkout-legacy-subscription-upgrade-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-checkout-session-remove-shipping-details-2026-11-07.md"
  - "stripe-changelog-2022-08-01-deferred-paymentintent-checkout-session-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-description-optional-checkout-session-line-item-2026-11-07.md"
  - "stripe-api-checkout-sessions-object-2026-11-07.md"
tags: [stripe, checkout, checkout-sessions, payment-status, api]
---

## December 29, 2026 · The Checkout Session object

Callers can specify `submit_type` only for `payment` or `subscription` Checkout Sessions and must omit it when `ui_mode=elements` (Create a Checkout Session, December 29, 2026, lines 497–498). The object reference clarifies that blank or `auto` selects `pay` for one-time payments and `subscribe` for subscriptions.

- Read `payment_status` before deciding when to fulfill an order. A Session with `status=complete` can still have payment processing in progress.
- Accept `ar` and `he` when reading `locale`. Treat `livemode=false` as non-live, which includes sandbox objects.

On November 7, 2026, the `submit_type` description limited the field to `payment` and gave `pay` as the default, although the `auto` entry already described both modes. On December 29, 2026, the description explicitly covers both modes and agrees with `auto`. The `pay` label changes from ‘Buy’ to ‘Pay’ (November object lines 380–396, December object lines 382–398). The December 29, 2026 Create a Checkout Session reference separately prohibits setting `submit_type` when `ui_mode=elements` (lines 497–498). December adds `ar` and `he` to `locale` and explicitly includes sandboxes in `livemode=false` (November object lines 204–250, December object lines 204–252). The hosted example replaces top-level `shipping_details` with `collected_information`, both shown as null in their respective examples. Both captures already describe nullable `collected_information` (November object lines 23–25, 69–72, 138–139, December object lines 23–26, 69–72, 138–139).

Evidence — [[raw/stripe-api-checkout-sessions-object-2026-12-29|The Checkout Session object, December 29]] · The Checkout Session object, December 29, 2026, Attributes, lines 138–139, 204–252, 263–273, 314–324 and 370–398. Create a Checkout Session, December 29, 2026, lines 497–498.

Related December 29 guidance — [[source-stripe-api-checkout-sessions-create#December 29, 2026 · Create a Checkout Session|Create a Checkout Session]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe]] API reference documents the `checkout.session` response object. Its `mode` identifies one-time payment, payment-detail setup, or subscription. The nullable related IDs are `payment_intent` for `payment`, `setup_intent` for `setup`, and `subscription` for `subscription` (Object raw lines 261–271, 288–289, 356–357 and 398–399). See the [[source-stripe-checkout-sessions|Checkout Sessions overview]] for integration selection and [[source-stripe-api-checkout-sessions-create|Create API]] for request fields.

- [[raw/stripe-changelog-2022-08-01-removes-setupintent-checkout-session-2026-11-07]] — August 2022 historical timing of SetupIntent in Checkout setup mode.

### August 2022 Checkout PaymentIntent creation timing

For API version `2022-08-01`, the changelog records that Checkout creates the PaymentIntent for a `payment`-mode Session when the Session is confirmed. Before that change, Stripe created it during initial Session creation. The dated note covers PaymentIntent creation timing. See the [[source-stripe-api-checkout-sessions-create|Create Checkout Session API]] for request fields and the separate Session status and payment status discussion below for interpreting payment progress (Changelog raw lines 5–13 and 17–24).

## Session status and payment status

Session `status` can be `open`, `complete`, or `expired`. Payment processing can still be in progress for a complete Session. The separate `payment_status` field describes funds as available (`paid`) or not yet available (`unpaid`). For a subscription with a free trial, `paid` indicates successful processing of its $0 trial invoice. The reference describes `no_payment_required` for setup without payment due or for a no-proration billing-cycle anchor with payment collected at the anchor date (Object raw lines 312–322 and 368–378). See [[stripe-checkout#Fulfillment Pattern|Stripe Checkout fulfillment]] and the [[source-stripe-checkout-fulfillment|Checkout fulfillment guide]].

- [[source-stripe-checkout-quickstart#Embedded quickstart — separate 2026-11-07 capture]] — Full Embedded Checkout Session creation, client mounting and return flow.

### March 2025 Basil subscription Checkout completion

The `2025-03-31.basil` note covers subscription-mode Checkout Sessions. Stripe reports lower latency, including at confirmation, and says customers can now update details such as their billing address after an initial payment attempt. The Subscription is created after the user completes payment, and the invoice is created only once the Session reaches `status=complete`. A failed payment attempt no longer leaves an incomplete Subscription with a finalized invoice. (Changelog raw lines 5–23 and 76–83.)

The historical Ruby example warns that `payment_intent.succeeded` can run before the Subscription and invoice exist. It illustrates using `checkout_session.payment_intent` in the completion handler to look up the relationship through `/v1/invoice_payments`. The example’s comment describes that field for its illustrated path. It does not guarantee a PaymentIntent field on every subscription Session. See [[source-stripe-api-invoice-payment#Read routes|Invoice Payment read routes]] and the [[source-stripe-checkout-build-subscriptions#Minimum Webhook Events|Checkout subscription guide]]. (Changelog raw lines 50–64.)

> [!warning] Checkout completion event spelling
> The Basil narrative and Ruby sample write `checkout_session.completed` (changelog raw lines 15–17 and 57–64). The separate [November Checkout Sessions API family capture](../../raw/stripe-api-checkout-sessions-2026-11-07.md#L41) documents `checkout.session.completed` (family raw lines 33–45). Use the documented dotted event name when referring to the API event. The [[source-stripe-api-events-types#Trigger distinctions|event taxonomy]] provides the separate trigger context. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation.

## Intent control and cancellation

The object reference says callers cannot directly confirm or cancel the Session's PaymentIntent or SetupIntent and directs cancellation to [[source-stripe-api-checkout-sessions-expire|Session expiration]] (Object raw lines 288–289 and 356–357).

> [!warning] PaymentIntent Cancel reference
> The separate November PaymentIntent Cancel reference documents a narrow exception for direct cancellation of a Checkout Session-linked PaymentIntent in `requires_capture`. It directs other cases to Session expiration. The exception concerns PaymentIntent cancellation (Cancel raw lines 5–11). See [[source-stripe-api-payment-intents-cancel]] for the exact Checkout-linked Cancel endpoint qualification.

## UI response fields

The reference lists `hosted_page`, `embedded_page`, `elements` and `form`, with `hosted_page` the default. The active hosted Session's `url` is the destination for the customer redirect. `client_secret` and `return_url` are scoped to `embedded_page` and `elements`. Setting `redirect_on_completion=never` on an `embedded_page` Session disables redirect-based payment methods (Object raw lines 135–136, 338–351 and 410–426).

- [[source-stripe-api-checkout-sessions-create#March 2025 Basil Checkout custom UI mode]] — 2025-03-31.basil reference. Historical Checkout Session Create and object custom ui_mode value.

- [[raw/stripe-changelog-dahlia-2026-03-25-updates-available-checkout-session-ui-modes-2026-11-07]] — 2026-03-25.dahlia reference. Dated Checkout UI mode names and separate migration scope.

## Detail locators

- The hosted example is a test-mode, open and unpaid Session (Object raw lines 9–86).
- Omitted-by-default fields `line_items` and `optional_items` can be requested with `expand` (Object raw lines 201–202 and 276–277). Totals, automatic tax, customer/account identity, payment methods and recovery fields appear on lines 105–115, 162–181, 294–310 and 335–336.

- [[raw/stripe-changelog-2020-08-27-removes-display-items-checkout-session-2026-11-07]] — 2020-08-27 archived Stripe API reference. Checkout Session display_items migration.

- [[raw/stripe-changelog-2022-08-01-default-customer-creation-checkout-session-2026-11-07]] — August 2022 archived payment-mode Checkout Session Create default change from `always` to `if_required`.

- [[raw/stripe-changelog-2022-08-01-updates-shipping-property-checkout-session-2026-11-07]] — August 2022 archived Checkout Session shipping response property change.

- [[source-stripe-checkout-collect-taxes#September 2024 Acacia required Tax IDs]] — Acacia conditional tax ID collection scope for Checkout and ordinary Payment Links.

- [[raw/stripe-changelog-acacia-2025-01-27-checkout-sessions-discounts-field-2026-11-07]] — 2025-01-27.acacia reference. Versioned applied discounts array on the Checkout Session object.

- [[source-stripe-adaptive-pricing#March 2025 Basil Adaptive Pricing presentment details]] — 2025-03-31.basil reference. Adaptive Pricing reporting migration using presentment_details and Session currency.

- [[source-stripe-customer-balance#March 2025 Basil Checkout subscription balance transactions]] — 2025-03-31.basil reference. Checkout subscription CustomerBalanceTransaction entries and paired expiry reversals.

- [[source-stripe-api-checkout-sessions-create#July 2025 Basil Checkout app-to-web origin context]] — 2025-07-30.basil reference. Historical Checkout origin context for app-to-web requests and Session readback.

- [[source-stripe-api-checkout-sessions-create#September 2025 Clover Checkout capture method overrides]] — 2025-09-30.clover reference. Dated per-method Checkout capture field matrix and Checkout Session readback boundaries.

- [[raw/stripe-changelog-clover-2025-09-30-checkout-name-collection-2026-11-07]] — 2025-09-30.clover reference. Historical Checkout individual and business name collection.

- [[source-stripe-adaptive-pricing#September 2025 Clover Checkout currency conversion removal]] — 2025-09-30.clover reference. Dated Checkout conversion removal and Adaptive Pricing reporting fields.

- [[source-stripe-checkout-adjustable-quantities#January 2026 Clover LineItem adjustable quantity readback]] — 2026-01-28.clover reference. Dated adjustable quantity readback on Checkout, Payment Links and Quotes.

- [[source-stripe-api-checkout-sessions-create#March 2026 Dahlia Checkout integration identifier]] — 2026-03-25.dahlia reference. Dated Checkout Session integration identifier request and readback.

- [[source-stripe-api-checkout-sessions-create#April 2026 preview Checkout automatic surcharge]] — 2026-04-22.preview reference. Dated automatic surcharge on Checkout request and response surfaces.

- [[raw/stripe-changelog-dahlia-2026-06-24-checkout-session-response-wechat-pay-payment-method-options-2026-11-07]] — 2026-06-24.dahlia reference. Dated WeChat Pay options on Checkout Session readback.

- [[source-stripe-sunbit#June 2026 Dahlia Checkout Sunbit method options]] — 2026-06-24.dahlia reference. Dated Sunbit Checkout manual capture and no-future-use overrides.

### September 2024 Acacia Checkout line item description

For API version `2024-09-30.acacia`, the changelog makes `LineItem.description` optional in the Checkout Session line item response. This is a response field within an item. The changelog does not describe when the field is absent or how item collections are included (Changelog raw lines 5–17 and 51–58).

The Node.js binding table also marks the field optional. The other six SDK change sections list no binding change, separately from package upgrade guidance (Changelog raw lines 19–47 and 62–135).

### February 2025 Acacia Checkout collected information

In `2025-02-24.acacia`, Stripe adds `collected_information` to the Checkout Session object to group information collected in the Session. The REST row also adds `collected_information` to [[source-stripe-api-checkout-sessions-update|Checkout Session Update]]. The changelog explains that the nested `collected_information.shipping_details` supports [[source-stripe-checkout-custom-shipping-options|dynamically updating Checkout shipping options]]. (Changelog raw lines 5–13, 19–23 and 67–74.)

At this release, Stripe advises replacing references to the legacy top-level `shipping_details` with `collected_information.shipping_details` in preparation for a future removal. The February note documents the addition and migration path. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 13–15.)

- [[source-stripe-api-checkout-sessions-object#March 2025 Basil Checkout shipping details migration]] — Subsequent Basil removal of the legacy top-level response field.

### March 2025 Basil Checkout shipping details migration

In `2025-03-31.basil`, the breaking change removes the top-level Checkout Session response field `shipping_details`. Read `collected_information.shipping_details` on the same Session instead. The migration example accesses it as `collected_information['shipping_details']`. The REST removal row names the Checkout Session object. It gives no independent change to the shipping-options update input or fulfillment timing. (Changelog raw lines 5–31 and 75–82.)

The new path tells callers where to look for shipping details when available. The changelog gives no presence guarantee. The Ruby SDK note reports no binding change, while Python, PHP, Java, Node.js, Go and .NET list removal of the old field. (Changelog raw lines 19–23 and 33–71.)

The earlier [[#February 2025 Acacia Checkout collected information|2025-02-24.acacia change]] introduced the nested field and announced a future removal of the legacy field. Basil supplies the actual dated removal. Keep the object path separate from the [[source-stripe-checkout-shipping#Post-Payment Fulfillment|post-payment shipping workflow]]. See the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (February Acacia changelog raw lines 9–23, March Basil changelog raw lines 9–31.)

### July 2026 preview Checkout collected tax ID singular field

The July 29, 2026 preview changelog replaces `collected_information.tax_ids` on the returned Checkout Session with `collected_information.tax_id`. Read the single object directly and handle `null` when Checkout collected no tax ID. The former array is removed on versions with the change. The changelog describes a single-element `tax_ids` compatibility array on older versions and links the old property at `2026-06-24.preview`. It leaves the older no-ID representation and any mapping from historic multi-element arrays unspecified (changelog raw lines 9–19).

The REST table and SDK rows put the change on the Checkout Session object's `collected_information`, and direct REST upgrade uses `Stripe-Version: 2026-07-29.preview`. The capture gives no request change or change to the separate `customer_details.tax_ids` path. See [[source-stripe-checkout-collect-taxes#Tax ID Collection (April preview)|Checkout tax ID collection]] for that guide context and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]] (changelog raw lines 23–88).

## Raw Sources

- [[raw/stripe-api-checkout-sessions-object-2026-12-29|December 29, 2026 · The Checkout Session object]]

- [[raw/stripe-changelog-dahlia-2026-07-29-checkout-session-collected-information-tax-ids-rename-2026-11-07|July 2026 preview Checkout collected tax ID singular field changelog]]
- [[raw/stripe-changelog-acacia-2025-02-24-checkout-sessions-collected-info-2026-11-07|February 2025 Acacia Checkout collected information changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-checkout-legacy-subscription-upgrade-2026-11-07|March 2025 Basil subscription Checkout completion changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-checkout-session-remove-shipping-details-2026-11-07|March 2025 Basil Checkout shipping details migration changelog]]
- [[raw/stripe-changelog-2022-08-01-deferred-paymentintent-checkout-session-2026-11-07|Deferred PaymentIntent creation in Checkout Session payment mode, API 2022-08-01]]
- [[raw/stripe-changelog-acacia-2024-09-30-description-optional-checkout-session-line-item-2026-11-07|Optional Checkout Session line item description, API 2024-09-30.acacia]]
- [[raw/stripe-api-checkout-sessions-object-2026-11-07|Checkout Session object reference, 2026-11-07]]
- [[raw/stripe-api-payment-intents-cancel-2026-11-07|Cancel a PaymentIntent API, 2026-11-07]]
