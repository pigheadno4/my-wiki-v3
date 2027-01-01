<!-- Source URL: https://docs.stripe.com/changelog/acacia/2025-01-27/paypal-country -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds PayPal country property to the PaymentMethods and Charge objects

## What’s new

Adds the `country` property for PayPal to the [Payment Methods](https://docs.stripe.com/api/payment_methods.md?api-version=2025-01-27.acacia) and [Charge](https://docs.stripe.com/api/charges.md?api-version=2025-01-27.acacia) resources:

- For Payment Methods, in the [paypal](https://docs.stripe.com/api/payment_methods/object.md?api-version=2025-01-27.acacia#payment_method_object-paypal-country) hash.
- For Charges, in the [payment_method_details.paypal](https://docs.stripe.com/api/charges/object.md?api-version=2025-01-27.acacia#charge_object-payment_method_details-paypal) hash.

## Impact

The `country` property represents the buyer’s country, which PayPal provides (if supported) at the time of authorization or settlement. You can’t set or mutate it. With this change, you can now retrieve the `country` value from either:

- A customer’s [PayPal PaymentMethod](https://docs.stripe.com/api/payment_methods/object.md?api-version=2025-01-27.acacia#payment_method_object-paypal-country)
- A [transaction paid using PayPal](https://docs.stripe.com/api/charges/object.md?api-version=2025-01-27.acacia#charge_object-payment_method_details-paypal)

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `country` | Added | [Charge.payment_method_details.paypal](/api/charges/object?api-version=2025-01-27.acacia#charge_object-payment_method_details-paypal), [ConfirmationToken.payment_method_preview.paypal](/api/confirmation_tokens/object?api-version=2025-01-27.acacia#confirmation_token_object-payment_method_preview-paypal), [PaymentMethod.paypal](/api/payment_methods/object?api-version=2025-01-27.acacia#payment_method_object-paypal) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `country` | Added | [stripe.Charge.PaymentMethodDetails.Paypal](/api/charges/object?api-version=2025-01-27.acacia#charge_object-payment_method_details-paypal), [stripe.ConfirmationToken.PaymentMethodPreview.Paypal](/api/confirmation_tokens/object?api-version=2025-01-27.acacia#confirmation_token_object-payment_method_preview-paypal), [stripe.PaymentMethod.Paypal](/api/payment_methods/object?api-version=2025-01-27.acacia#payment_method_object-paypal) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `country` | Added | [Charge.payment_method_details.paypal](/api/charges/object?api-version=2025-01-27.acacia#charge_object-payment_method_details-paypal), [ConfirmationToken.payment_method_preview.paypal](/api/confirmation_tokens/object?api-version=2025-01-27.acacia#confirmation_token_object-payment_method_preview-paypal), [PaymentMethod.paypal](/api/payment_methods/object?api-version=2025-01-27.acacia#payment_method_object-paypal) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `country` | Added | [Charge.payment_method_details.paypal](/api/charges/object?api-version=2025-01-27.acacia#charge_object-payment_method_details-paypal), [ConfirmationToken.payment_method_preview.paypal](/api/confirmation_tokens/object?api-version=2025-01-27.acacia#confirmation_token_object-payment_method_preview-paypal), [PaymentMethod.paypal](/api/payment_methods/object?api-version=2025-01-27.acacia#payment_method_object-paypal) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Country` | Added | [ChargePaymentMethodDetailsPaypal](/api/charges/object?api-version=2025-01-27.acacia#charge_object-payment_method_details-paypal), [ConfirmationTokenPaymentMethodPreviewPaypal](/api/confirmation_tokens/object?api-version=2025-01-27.acacia#confirmation_token_object-payment_method_preview-paypal), [PaymentMethodPaypal](/api/payment_methods/object?api-version=2025-01-27.acacia#payment_method_object-paypal) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Country` | Added | [ChargePaymentMethodDetailsPaypal](/api/charges/object?api-version=2025-01-27.acacia#charge_object-payment_method_details-paypal), [ConfirmationTokenPaymentMethodPreviewPaypal](/api/confirmation_tokens/object?api-version=2025-01-27.acacia#confirmation_token_object-payment_method_preview-paypal), [PaymentMethodPaypal](/api/payment_methods/object?api-version=2025-01-27.acacia#payment_method_object-paypal) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-01-27.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.4.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.5.0](https://github.com/stripe/stripe-python/releases/tag/v11.5.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.5.0](https://github.com/stripe/stripe-php/releases/tag/v16.5.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.3.0](https://github.com/stripe/stripe-java/releases/tag/v28.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.6.0](https://github.com/stripe/stripe-node/releases/tag/v17.6.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.3.0](https://github.com/stripe/stripe-go/releases/tag/v81.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds support for the Pay by Bank local payment method](https://docs.stripe.com/changelog/acacia/2025-01-27/pay-by-bank-lpm.md)
