---
title: "Stripe API: Create a Checkout Session"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/checkout/sessions/create"
raw_files:
  - "stripe-changelog-acacia-2024-11-20-submit-type-recurring-cpl-2026-11-07.md"
  - "stripe-changelog-2022-08-01-removes-shipping-rate-create-checkout-session-2026-11-07.md"
  - "stripe-changelog-2022-08-01-removes-subscription-data-create-checkout-session-2026-11-07.md"
  - "stripe-api-checkout-sessions-create-2026-11-07.md"
tags: [stripe, checkout, checkout-sessions, payment-methods, api]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents creating and returning a Checkout Session through `POST /v1/checkout/sessions`. A server-side cURL example uses a secret key and `Stripe-Version: 2026-10-28.endive`. The illustrated hosted test Session is open and unpaid (Create raw lines 5–26, 73–105 and 536–538). See [[stripe-checkout|Stripe Checkout]] for payment verification and fulfillment.

## Session mode and payment methods

- The required `mode` is `payment` for one-time payments, `setup` for saving payment details, or `subscription` for a subscription. `line_items` is required for payment and subscription. The endpoint says to choose subscription if any item is recurring. Subscription mode permits both recurring and one-time Prices, with one-time items appearing on the initial invoice only (Create raw lines 327–332 and 388–398).

- [[raw/stripe-changelog-2022-08-01-replaces-line-item-create-checkout-session-2026-11-07]] — August 2022 archived replacement of inline Checkout line-item parameters.

- In setup mode, the endpoint requires `currency` when `allowed_payment_method_types` is unset (Create raw lines 209–210). The [[source-stripe-checkout-save-and-reuse|April setup guide]] describes currency for its default dynamic-method setup flow (April raw lines 45–60).
- `allowed_payment_method_types` filters the dynamically eligible payment methods. Checkout offers only methods in both sets. Stripe directs callers to use `excluded_payment_method_types` only when the Session's methods are Dashboard-managed. The example shows `payment_method_types` in the response (Create raw lines 81–84, 120–123 and 256–257).

> [!warning] Price example and mode rule
> The example setup creates a monthly recurring Price, while the request passes `mode=payment` and a Price ID placeholder. The mode rule calls for `subscription` when a recurring item is included. The example does not establish whether that placeholder used the recurring Price or whether those snippets ran together successfully (Create raw lines 9–26, 327–332 and 388–398).

- [[source-stripe-subscriptions-backdate#November 2026 Checkout backdating preview]] — Separate Checkout subscription backdating guide for the `2026-09-30.preview` API version.

- [[raw/stripe-changelog-2019-02-11-renames-allowed-source-types-payment-method-types-2026-11-07]] — 2019-02-11 archived Stripe API reference. Historical PaymentIntent name change beside the independently scoped Checkout payment methods.

## UI and URLs

`ui_mode` defaults to `hosted_page`. The reference also lists `embedded_page` for the full embedded form, `elements` for Checkout Elements, and `form` for the Checkout Form. For `embedded_page` and `elements`, both `success_url` and `cancel_url` are disallowed and `return_url` is required when redirect-based payment methods are enabled. The reference labels `success_url` conditionally required. Only `embedded_page` uses the documented `redirect_on_completion`, which defaults to `always`. Setting it to `never` disables redirect-based methods (Create raw lines 198–199, 464–477 and 512–531).

The separate [[source-stripe-checkout-sessions#Captured UI and Mode Examples|Checkout Sessions overview]] prints `ui_mode=custom` in its April and November metadata examples. The Create parameter list uses the four values above (April overview raw lines 40–53, November overview raw lines 41–48 and Create raw lines 518–531).

## Detail locators

- Expiry defaults to 24 hours and can be set 30 minutes to 24 hours after creation. See Create raw lines 316–317.
- Customer prefill, creation modes, guest handling and Customer versus Account inputs appear on Create raw lines 218–251. Item limits and UI-restricted fields appear on lines 111–115, 195–216, 327–332, 407–419, 454–455 and 485–495. Zero-due subscription collection appears on lines 430–441.

- [[raw/stripe-changelog-2022-08-01-default-customer-creation-checkout-session-2026-11-07]] — August 2022 archived payment-mode Checkout Session Create default change from `always` to `if_required`.

- The `submit_type` lead says blank or `auto` uses `pay`, while the `auto` entry says subscription mode uses `subscribe`. The subscription default wording is unresolved in this capture (Create raw lines 491–495).

- [[source-stripe-api-checkout-sessions-object#August 2022 Checkout PaymentIntent creation timing]] — 2022-08-01 reference. August 2022 payment-mode Checkout PaymentIntent creation timing.

- [[raw/stripe-changelog-2022-08-01-removes-setupintent-checkout-session-2026-11-07]] — 2022-08-01 reference. Historical Checkout Session SetupIntent timing.

- [[raw/stripe-changelog-2022-08-01-updates-shipping-property-checkout-session-2026-11-07]] — 2022-08-01 reference. Checkout Session shipping property migration.

- [[raw/stripe-changelog-2023-08-16-no-cost-orders-checkout-session-2026-11-07]] — 2023-08-16 reference. No-cost Checkout orders and version scope.

- [[source-stripe-checkout-collect-taxes#September 2024 Acacia required Tax IDs]] — 2024-09-30.acacia reference. Acacia Checkout and ordinary Payment Link tax ID requirement.

### November 2024 Acacia recurring Checkout submit type

The `2024-11-20.acacia` changelog extends submit-button customization to Checkout Sessions and ordinary Payment Links with recurring items. The prose says to use `submit_type` when creating a Session in `subscription` mode and gives `donate` as a recurring-payment example. The REST enum addition is `subscribe` on Checkout Session Create and the Session object, and on [[source-stripe-api-payment-link-create|Payment Link Create]] and the [[source-stripe-api-payment-link-object|Payment Link object]] (changelog raw lines 5–27, 87–94).

The REST table separately adds the `submit_type` input on [[source-stripe-payment-links#Update an existing Payment Link|Payment Link Update]]. The enum row does not enumerate Update values. The dated addition gives no default and leaves the later Create wording above unresolved (changelog raw lines 19–27).

### August 2022 Checkout shipping rates parameter migration

The `2022-08-01` changelog removed `shipping_rates` from the Create Checkout Session request and directed integrations to use `shipping_options`. The note links to a later `2024-06-20` Create reference. Use [[source-stripe-checkout-shipping#Key Takeaways|Charge for Shipping]] for the separate configuration guide (Changelog raw lines 5–13 and 17–24).

### August 2022 Checkout coupon parameter migration

The `2022-08-01` changelog removed `subscription_data[coupon]` from the Create Checkout Session request and directed integrations to use `discounts`. The change applies to the nested coupon input. The endpoint link points to a `2024-06-20` reference (Changelog raw lines 5–13 and 17–24). See [[source-stripe-checkout-add-discounts#Session setup|Add Discounts, Session setup]] for the separate Checkout Elements guide.

## Related

- [[source-stripe-managed-payments-setup]] and [[source-stripe-managed-payments-update-checkout]] for Managed Payments setup and migration.
- [[source-stripe-checkout-link]] for the narrower Link integration.

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-11-20-submit-type-recurring-cpl-2026-11-07|Recurring Checkout and Payment Link submit type, 2024-11-20.acacia]]
- [[raw/stripe-changelog-2022-08-01-removes-shipping-rate-create-checkout-session-2026-11-07|Create Checkout Session shipping parameter migration, API 2022-08-01]]
- [[raw/stripe-changelog-2022-08-01-removes-subscription-data-create-checkout-session-2026-11-07|Create Checkout Session coupon parameter migration, API 2022-08-01]]
- [[raw/stripe-api-checkout-sessions-create-2026-11-07|Create a Checkout Session API, 2026-11-07]]
- [[raw/stripe-payments-checkout-sessions-2026-11-07|Checkout Sessions overview example, 2026-11-07]]
- [[raw/stripe-checkout-sessions-api-2025|Checkout Sessions overview example, 2026-04-19]]
- [[raw/stripe-checkout-save-and-reuse-2025|Set up future payments guide, 2026-04-20]]
