<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-10-29/mb-way-payment-link-checkout-sessions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds MB WAY payment method to Payment Links and Checkout Sessions

## What’s new

You can now accept payments with the Portuguese local payment method [MB WAY](https://docs.stripe.com/payments/mb-way.md) when using [Payment Links](https://docs.stripe.com/payment-links.md) or [Checkout Sessions](https://docs.stripe.com/payments/checkout.md).

## Impact

MB WAY is a popular digital wallet in Portugal. When you [create a Payment Link](https://docs.stripe.com/payment-links/create.md) or [Checkout Session](https://docs.stripe.com/checkout/quickstart.md#create), MB WAY now automatically appears as a payment option for customers in Portugal for EUR payments.

## Changes

#### REST API

| Values | Change | Enums |
| --- | --- | --- |
| `mb_way` | Added | [Checkout.Session#create](/api/checkout/sessions/create?api-version=2025-10-29.clover#create_checkout_session-excluded_payment_method_types) |
| `mb_way` | Added | [Checkout.Session#create](/api/checkout/sessions/create?api-version=2025-10-29.clover#create_checkout_session-payment_method_types) |
| `mb_way` | Added | [PaymentLink#create](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-payment_method_types), [PaymentLink#update](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-payment_method_types), [PaymentLink](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-payment_method_types) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Values | Change | Enums |
| --- | --- | --- |
| `mb_way` | Added | [checkout.Session.CreateParams](/api/checkout/sessions/create?api-version=2025-10-29.clover#create_checkout_session-excluded_payment_method_types) |
| `mb_way` | Added | [checkout.Session.CreateParams](/api/checkout/sessions/create?api-version=2025-10-29.clover#create_checkout_session-payment_method_types) |
| `mb_way` | Added | [PaymentLink.CreateParams](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-payment_method_types), [PaymentLink.ModifyParams](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-payment_method_types), [PaymentLink](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-payment_method_types) |

#### PHP

| Value | Change | Enum |
| --- | --- | --- |
| `mb_way` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover#payment_link_object-payment_method_types) |

#### Java

| Values | Change | Enums |
| --- | --- | --- |
| `mb_way` | Added | [checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2025-10-29.clover#create_checkout_session-excludedPaymentMethodTypes) |
| `mb_way` | Added | [checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2025-10-29.clover#create_checkout_session-paymentMethodTypes) |
| `mb_way` | Added | [PaymentLinkCreateParams](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-paymentMethodTypes), [PaymentLinkUpdateParams](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-paymentMethodTypes) |

#### Node.js

| Values | Change | Enums |
| --- | --- | --- |
| `mb_way` | Added | [Checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2025-10-29.clover#create_checkout_session-excluded_payment_method_types) |
| `mb_way` | Added | [Checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2025-10-29.clover#create_checkout_session-payment_method_types) |
| `mb_way` | Added | [PaymentLinkCreateParams](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-payment_method_types), [PaymentLinkUpdateParams](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-payment_method_types), [PaymentLink](/api/payment-link/create?api-version=2025-10-29.clover#create_payment_link-payment_method_types) |

#### Go

| Value | Change | Enum |
| --- | --- | --- |
| `mb_way` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover#payment_link_object-PaymentMethodTypes) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-10-29.clover`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v17.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v17.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v13.1.0](https://github.com/stripe/stripe-python/releases/tag/v13.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v18.1.0](https://github.com/stripe/stripe-php/releases/tag/v18.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v30.1.0](https://github.com/stripe/stripe-java/releases/tag/v30.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v19.2.0](https://github.com/stripe/stripe-node/releases/tag/v19.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v83.1.0](https://github.com/stripe/stripe-go/releases/tag/v83.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v49.1.0](https://github.com/stripe/stripe-dotnet/releases/tag/v49.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds MB WAY to payment method configurations](https://docs.stripe.com/changelog/clover/2025-10-29/mb-way-payment-method-configuration.md)
- [Adds TWINT payment method options to Checkout Sessions](https://docs.stripe.com/changelog/clover/2025-10-29/twint-checkout-sessions.md)
- [Adds support for specifying payment method configurations to the customer portal](https://docs.stripe.com/changelog/clover/2025-10-29/customer-portal-payment-method-configurations.md)
- [Adds the ability to exclude payment methods when using Setup Intents](https://docs.stripe.com/changelog/clover/2025-10-29/exclude-payment-methods-setup-intents.md)
- [Adds Klarna reference parameters for line items in Payment Intents](https://docs.stripe.com/changelog/clover/2025-10-29/klarna-line-item-reference.md)
- [Adds a subscription reference to Klarna line items in Payment Intents](https://docs.stripe.com/changelog/clover/2025-10-29/klarna-items-payment-intents.md)
- [Adds support for custom payment methods](https://docs.stripe.com/changelog/clover/2025-10-29/custom-payment-methods.md)
