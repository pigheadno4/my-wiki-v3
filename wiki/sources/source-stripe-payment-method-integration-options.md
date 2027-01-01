---
title: "Stripe: Payment Method Integration Options"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-methods/integration-options"
raw_files:
  - "stripe-payments-payment-methods-integration-options-2026-12-29.md"
  - "stripe-payments-payment-methods-integration-options-2026-11-07.md"
  - "stripe-payment-method-integration-options-2025.md"
tags: [stripe, payment-methods, integration, checkout, elements, payment-links, dynamic-payment-methods]
---

## December 29, 2026 · Payment method integration options

Stripe recommends Checkout for most integrations. The web comparison lists custom payment methods as supported in hosted and embedded Checkout and both custom Elements flows, but unsupported in Payment Links.

- Check business eligibility, country, currency and product support. Dashboard management requires permission and a dynamic integration. Some methods require activation, approval or an invitation, and some wallets require domain registration for Elements or embedded Checkout. Connect direct charges and `on_behalf_of` use the connected account’s settings.
- Use `excluded_payment_method_types` for transaction-specific exclusions with dynamic management. From `2026-09-30.endive`, Checkout Session, PaymentIntent and SetupIntent creation cannot accept `payment_method_types`. Use dynamic methods or `allowed_payment_method_types`. Earlier GA Checkout uses `payment_method_types`, and both Intent types accept the allowlist from `2026-07-29.dahlia`. For Checkout Sessions and PaymentIntents using the allowlist, the response’s `payment_method_types` lists the compatible subset. Allowlist order does not control display order.

On November 7, 2026, Stripe linked to feature and product comparisons and said custom payment method support varied by integration (lines 92, 96–99, 108). On December 29, 2026, Stripe recommended Checkout for most integrations and explicitly marked Payment Links unsupported and the other four web paths supported for custom payment methods (lines 92, 96–99, 108). Both captures retain the same selection and API version rules (lines 35–47, 81–88).

Evidence — [[raw/stripe-payments-payment-methods-integration-options-2026-12-29|Payment method integration options, December 29]] · December 29, 2026, Before you begin, lines 19–22. Add payment methods, lines 30–47 and 81–88. Choose your integration, lines 92–108 and 114–116.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide explains how Dashboard settings, code restrictions, transaction compatibility and presentation order work together. An authorized Dashboard role is needed to manage settings. Some methods need activation, approval or an invitation. Some wallets, such as Apple Pay, require domain registration for Elements or embedded Checkout. On Connect direct charges or charges using `on_behalf_of`, the connected account's payment method settings apply. See November lines 9–22 and [[source-stripe-payment-method-support]] and [[source-stripe-pmd-registration]].

## Enabling, filtering and sorting

- **Dynamic selection.** Dashboard settings can turn methods on or off without code changes in a dynamic integration. Stripe can turn on some methods by default and may enable additional methods after notification. Merchant code can further restrict the eligible set. Dashboard settings cannot add a type excluded by code.
- **Compatibility and order.** Stripe filters by transaction factors, including amount, currency, customer and payment flow. Checkout orders the remaining eligible methods dynamically, and the Payment Element defaults to dynamic ordering with a `paymentMethodOrder` override. The allowlist order does not determine display order. May described Checkout's lower-priority overflow menu. November describes dynamic ordering without repeating that placement.
- **Dynamic exclusions.** Use `excluded_payment_method_types` for specific transaction exclusions while keeping dynamic Dashboard management. The separate November dynamic guide lists PaymentIntents, SetupIntents, Checkout and Payment Element. For Apple Pay, Google Pay or Link on a specific PaymentIntent, use the integration-specific wallets hash. The dynamic guide says putting these three methods in the exclusion list returns an error.

See November lines 24–41 and 85–88, May lines 39–49 and 89, and [[source-stripe-dynamic-payment-methods]].

## Versioned request fields

The November Checkout Session and PaymentIntent create examples send `allowed_payment_method_types` with bancontact, card, eps, ideal, p24 and sepa_debit. The Checkout Session example uses a payment-mode Session, price and quantity line items and `success_url`. The PaymentIntent example sends `amount=1099` and `currency=eur`. Incompatible types are silently filtered. The computed `payment_method_types` response lists the compatible subset, with no payment execution implied. The May Node examples for the same two objects use `payment_method_types` in the request. The November cURL examples retain the distinct Session and Intent request shapes. See May lines 51–89 and November lines 43–88.

| Dated authority | Documented boundary |
| --- | --- |
| Earlier GA Checkout | The integration guide says earlier GA Checkout Session creation uses `payment_method_types`. |
| `2026-07-29.dahlia` PaymentIntents and SetupIntents | The Dahlia changelog adds `allowed_payment_method_types`, with silent compatibility filtering and the computed response subset. It is mutually exclusive with `payment_method_types`, `excluded_payment_method_types`, `automatic_payment_methods` and `payment_method_configuration`. |
| `2026-09-30.endive` Checkout Session creation | The Checkout changelog documents HTTP 400 if the create request includes `payment_method_types`. Use dynamic methods or the allowlist. The computed response property persists. |
| `2026-09-30.endive` Intent endpoints | The separate Intent changelog removes writable `payment_method_types` on PaymentIntent create, update and confirm, and SetupIntent create and update. Passing it on those endpoints returns HTTP 400 with `payment_method_types_no_longer_supported`. The Intent response property is read-only. The changelog's Impact section separately advises migration before `2026-08-26.preview`, leaving the first affected Intent version unresolved. |

See the captured [Dahlia Intent allowlist changelog](https://docs.stripe.com/changelog/dahlia/2026-07-29/allowed-payment-method-types-parameter), [Endive Checkout Session changelog](https://docs.stripe.com/changelog/endive/2026-09-30/remove-payment-method-types-checkout-sessions) and [Endive Intent changelog](https://docs.stripe.com/changelog/endive/2026-09-30/removes-the-payment-method-types-parameter-from-payment-intents-and-setup-intents).

- [[raw/stripe-changelog-dahlia-2026-07-29-allowed-payment-method-types-parameter-2026-11-07]] — 2026-07-29.dahlia reference. Dated allowed payment method types request parameters.

- [[raw/stripe-changelog-dahlia-2026-08-26-removes-payment-method-types-parameter-from-payment-intents-setup-intents-2026-11-07]] — 2026-08-26.preview reference. Dated August preview writable Intent payment method types removal.

- [[raw/stripe-changelog-endive-2026-09-30-remove-payment-method-types-checkout-sessions-2026-11-07]] — 2026-09-30.endive reference. Dated Checkout Session payment method types migration.

- [[raw/stripe-changelog-endive-2026-09-30-removes-the-payment-method-types-parameter-from-payment-intents-and-setup-intents-2026-11-07]] — 2026-09-30.endive reference. Dated PaymentIntent and SetupIntent payment method types migration.

- [[source-stripe-checkout-form-quickstart#November 2026 Checkout Form quickstart]] — The unversioned November Form guide suggests the older request field. The Endive request-field rule above gives the dated API behavior.

## Web integration options

| Path | API | Effort | Hosting and customization |
| --- | --- | --- | --- |
| Payment Links | Checkout Sessions | No code | Stripe-hosted with optional custom domain. Limited customization. |
| Full-page hosted Checkout | Checkout Sessions | Low code | Stripe-hosted with optional custom domain. Limited customization. |
| Full-page embedded Checkout | Checkout Sessions | Low code | Merchant site. Limited customization. |
| Custom flow with Elements | Checkout Sessions | More code | Merchant site. Appearance API. |
| Custom flow with Elements | PaymentIntents | Most code | Merchant site. Appearance API. |

Both captures describe the five paths and the limited styling options, including 20 preset fonts, three border-radius presets, logos, backgrounds and custom button color. Both route users to no-code Invoicing for a supported saved-method charge or emailed invoice. The May comparison says “40+” dynamically displayed methods, whereas November describes eligible methods. November adds a BNPL support row across the five paths subject to method-specific eligibility and scopes Dashboard management to dynamic integrations. It qualifies domain registration for some wallets in embedded Checkout or Elements. See May lines 10–37 and November lines 90–116.

The May table placed custom payment methods in the advanced web path only. The separate May product guide also listed Payment Element, mobile and Billing contexts. The November integration table says support varies by integration. The separate November product guide marks Checkout supported, Express Checkout Element private preview and Payment Links unsupported, without resolving every Checkout UI. See [[source-stripe-custom-payment-methods]].

## Related Pages

- [[stripe-payment-methods]] — Payment method and integration overview
- [[stripe-dynamic-payment-methods]] — Dynamic selection and exclusions
- [[source-stripe-payment-method-support]] — Method-specific product, currency and API support
- [[source-stripe-pmd-registration]] — Payment method domain registration
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-payments-payment-methods-integration-options-2026-12-29|December 29, 2026 · Payment method integration options]]

- [[raw/stripe-payments-payment-methods-integration-options-2026-11-07|November 7, 2026 payment method integration options]] — Full guide and versioned cURL examples
- [[raw/stripe-payment-method-integration-options-2025|May 1, 2026 payment method integration options]] — Earlier full comparison and Node SDK examples
