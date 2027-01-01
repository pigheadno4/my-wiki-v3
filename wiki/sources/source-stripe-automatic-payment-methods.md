---
title: "Stripe: Manage Default Payment Methods in the Dashboard"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/upgrades/manage-payment-methods"
raw_files:
  - "stripe-upgrades-manage-payment-methods-2026-11-07.md"
  - "stripe-changelog-2023-08-16-automatic-payment-methods-2026-11-07.md"
  - "stripe-automatic-payment-methods-2025.md"
tags: [stripe, payment-methods, dynamic-payment-methods, payment-intents, automatic-payment-methods]
---

## November 2026 · upgrades/manage-payment-methods

The November 7, 2026 upgrade guide described the August 16, 2023 change to Dashboard-managed payment methods for PaymentIntents and SetupIntents and explained how confirmation requirements varied by integration.

- The guide described the earlier card-only default and the newer default of eligible Dashboard-managed methods in terms of omitting `payment_method_types` at creation. The historical changelog separately qualified the earlier default by omission of both `payment_method_types` and `automatic_payment_methods`. For PaymentIntent creation, the guide said `automatic_payment_methods.enabled` defaulted to `true` (L9–L13, L31–L33).
- Stripe recommended migrating Card Element or individual payment method Elements to the Payment Element. Existing Stripe.js confirmation flows could continue unchanged. Stripe recommended providing `return_url` to support redirect-based methods (L27–L29, L42–L46).
- Server-side confirmation required `return_url` unless a documented alternative applied. The API section allowed existing PaymentIntent confirmations with `off_session=true` to continue unchanged. It gave no such exception for SetupIntents (L135–L149, L178–L194).
- For either Intent, setting `automatic_payment_methods.allow_redirects` to `never` at creation removed the confirmation URL requirement while retaining Dashboard management and excluding methods that required redirects (L149–L160, L194–L205).
- Both confirmation sections described creating either Intent with `allowed_payment_method_types` as another way to remove the URL requirement. This option prevented Dashboard management. Both examples showed a card-only PaymentIntent (L162–L172, L207–L217).
- The guide described an API upgrade without integration code changes for Checkout and Payment Links. It documented Checkout support for Apple Pay and Google Pay without integration changes, without specifying wallet defaults or filtering rules (L17–L21, L174–L176).

> [!warning] Contradiction
> The May 1, 2026 guide named `payment_method_types` for the explicit-list confirmation alternative. The November guide named `allowed_payment_method_types` in both confirmation sections while retaining `payment_method_types` in its creation-default explanation (L9–L13, L162–L172, L207–L217). The captures do not establish when or whether the API field changed.

- [[stripe]]

## Summary

As of August 16, 2023, omitting `payment_method_types` on a PaymentIntent/SetupIntent defaults to Dashboard-managed payment methods (not just `card`). `automatic_payment_methods.enabled` defaults to `true`.

## Key Details

**Prior behavior**: omitting `payment_method_types` → only `card`.

**New behavior**: Stripe applies all eligible Dashboard-managed payment methods automatically.

**Apple Pay**: enabled by default. **Google Pay**: disabled by default; also filtered if automatic tax enabled without shipping address.

**Server-side/API confirmation options**:
1. Provide `return_url` (required for redirect-based methods)
2. Set `automatic_payment_methods: { allow_redirects: 'never' }` — no redirect methods, no `return_url` required
3. Specify explicit `payment_method_types` — no Dashboard management, no `return_url` required

**Elements**: migrate Card Element/individual payment method Elements to the Payment Element (25+ payment methods in one integration).

**Checkout/Payment Links**: upgrade API version without code changes.

**`off_session: true`**: no changes needed.

The options above summarize the upgrade guide captured May 1, 2026. Its server and API sections require a `return_url` unless a stated alternative applies, and its `off_session=true` branch is for PaymentIntent confirmation. The separate Stripe.js client section recommends supplying a URL. See the dated changelog below for the object-specific rules and the two-parameter omission condition for the earlier card-only default (Upgrade guide raw lines 47–51, 142–179 and 199–238).

### August 16, 2023 automatic payment methods changelog

The `2023-08-16` API release enabled Dashboard-managed `automatic_payment_methods` by default for PaymentIntents and SetupIntents. The changelog qualifies the previous card-only default as the case where both `payment_method_types` and `automatic_payment_methods` were omitted. Its linked Intent references use `2024-06-20` (Changelog raw lines 9 and 16–29).

- In the automatic flow, the changelog requires `return_url` when confirming a PaymentIntent unless `off_session=true`. It separately requires `return_url` for SetupIntent confirmation and gives no SetupIntent off-session exception.
- Setting `automatic_payment_methods[allow_redirects]=never` bypasses that URL requirement and excludes payment methods that require redirects, including ones enabled in the Dashboard.
- For a PaymentIntent that should fail when an attempt moves into `requires_action`, use explicit `payment_method_types` with `error_on_requires_action`. The changelog excludes that flag from the automatic-methods confirmation flow (Changelog raw lines 11–14).

See [[stripe-dynamic-payment-methods]] for migration routes and [[source-stripe-api-payment-intents-confirm|PaymentIntent Confirm]] and [[source-stripe-api-setup-intents-confirm|SetupIntent Confirm]] for the separate endpoint references.

## Raw Sources

- [[raw/stripe-upgrades-manage-payment-methods-2026-11-07|upgrades/manage-payment-methods · 2026-11-07]]

- [[raw/stripe-changelog-2023-08-16-automatic-payment-methods-2026-11-07|Automatic payment methods and Intent confirmation, API 2023-08-16]]
- [[stripe-automatic-payment-methods-2025]] — verbatim webpage content (upgrade paths with Node.js/JS/React code examples)
