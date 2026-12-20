<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-09-30/exclude-payment-methods-checkout-sessions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the ability to exclude payment methods from Checkout Sessions and Payment Intents

## What’s new

Adds [excluded_payment_method_types](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2025-09-30.clover#create_checkout_session-excluded_payment_method_types) when [creating Checkout Sessions](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2025-09-30.clover), and [excluded_payment_method_types](https://docs.stripe.com/api/payment_intents/object.md?api-version=2025-09-30.clover#payment_intent_object-excluded_payment_method_types) when [updating](https://docs.stripe.com/api/payment_intents/update.md?api-version=2025-09-30.clover) or [confirming PaymentIntents](https://docs.stripe.com/api/payment_intents/confirm.md?api-version=2025-09-30.clover).

## Impact

Use the `excluded_payment_method_types` parameter to exclude individual [dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md) from a particular transaction. The Checkout Session’s [payment_method_types](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2025-09-30.clover#create_checkout_session-payment_method_types) property doesn’t include any of the excluded payment methods, and the UI doesn’t present them to users.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `excluded_payment_method_types` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout.Session#create](/api/checkout/sessions/create?api-version=2025-09-30.clover), [PaymentIntent#confirm](/api/payment_intents/confirm?api-version=2025-09-30.clover), [PaymentIntent#update](/api/payment_intents/update?api-version=2025-09-30.clover) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `excluded_payment_method_types` | Added | [Checkout::Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout::Session::CreateParams](/api/checkout/sessions/create?api-version=2025-09-30.clover), [PaymentIntent::ConfirmParams](/api/payment_intents/confirm?api-version=2025-09-30.clover), [PaymentIntent::UpdateParams](/api/payment_intents/update?api-version=2025-09-30.clover) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `excluded_payment_method_types` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [checkout.Session.CreateParams](/api/checkout/sessions/create?api-version=2025-09-30.clover), [PaymentIntent.ConfirmParams](/api/payment_intents/confirm?api-version=2025-09-30.clover), [PaymentIntent.ModifyParams](/api/payment_intents/update?api-version=2025-09-30.clover) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `excluded_payment_method_types` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout\Session.create().$params](/api/checkout/sessions/create?api-version=2025-09-30.clover), [PaymentIntent.confirm().$params](/api/payment_intents/confirm?api-version=2025-09-30.clover), [PaymentIntent.update().$params](/api/payment_intents/update?api-version=2025-09-30.clover) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `excludedPaymentMethodTypes` | Added | [checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2025-09-30.clover), [PaymentIntentConfirmParams](/api/payment_intents/confirm?api-version=2025-09-30.clover), [PaymentIntentUpdateParams](/api/payment_intents/update?api-version=2025-09-30.clover) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `excluded_payment_method_types` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2025-09-30.clover), [PaymentIntentConfirmParams](/api/payment_intents/confirm?api-version=2025-09-30.clover), [PaymentIntentUpdateParams](/api/payment_intents/update?api-version=2025-09-30.clover) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ExcludedPaymentMethodTypes` | Added | [CheckoutSession](/api/checkout/sessions/object?api-version=2025-09-30.clover), [CheckoutSessionParams](/api/checkout/sessions/create?api-version=2025-09-30.clover), [PaymentIntentConfirmParams](/api/payment_intents/confirm?api-version=2025-09-30.clover), [PaymentIntentParams](/api/payment_intents/update?api-version=2025-09-30.clover) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ExcludedPaymentMethodTypes` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout.SessionCreateOptions](/api/checkout/sessions/create?api-version=2025-09-30.clover), [PaymentIntentConfirmOptions](/api/payment_intents/confirm?api-version=2025-09-30.clover), [PaymentIntentUpdateOptions](/api/payment_intents/update?api-version=2025-09-30.clover) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-09-30.clover`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v16.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v16.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v13.0.1](https://github.com/stripe/stripe-python/releases/tag/v13.0.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v18.0.0](https://github.com/stripe/stripe-php/releases/tag/v18.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v30.0.0](https://github.com/stripe/stripe-java/releases/tag/v30.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v19.1.0](https://github.com/stripe/stripe-node/releases/tag/v19.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v83.0.0](https://github.com/stripe/stripe-go/releases/tag/v83.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v49.0.0](https://github.com/stripe/stripe-dotnet/releases/tag/v49.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Removes postal code for card payments in certain regions on Checkout and Payment Element](https://docs.stripe.com/changelog/clover/2025-09-30/postal_code_in_card_form_for_non_us_countries.md)
- [Removes currency conversion field from Checkout Sessions](https://docs.stripe.com/changelog/clover/2025-09-30/remove-checkout-session-currency-conversion-field.md)
- [Removes support for the redirectToCheckout method](https://docs.stripe.com/changelog/clover/2025-09-30/remove-redirect-to-checkout.md)
- [Updates initCheckout to be synchronous](https://docs.stripe.com/changelog/clover/2025-09-30/update-init-checkout-synchronous.md)
- [Adds support for collecting business and individual names in Checkout Sessions](https://docs.stripe.com/changelog/clover/2025-09-30/checkout-name-collection.md)
- [Adds support for setting the capture method for specific payment methods with the Checkout Sessions API](https://docs.stripe.com/changelog/clover/2025-09-30/checkout-capture-method-per-payment-method.md)
- [Adds support for configuring branding settings for Checkout Sessions](https://docs.stripe.com/changelog/clover/2025-09-30/checkout-sessions-branding-settings.md)
- [Enables specifying units of measurement for Products](https://docs.stripe.com/changelog/clover/2025-09-30/product-data-unit-label.md)
