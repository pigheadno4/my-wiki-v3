<!-- Source URL: https://docs.stripe.com/changelog/basil/2025-05-28/naver-pay-update -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for setting up future usage of Naver Pay in Checkout Sessions

## What’s new

Adds the ability to pass [setup_future_usage](https://docs.stripe.com/api/payment_intents/create.md?api-version=preview#create_payment_intent-setup_future_usage) as a payment method option for Naver Pay payments when creating Checkout Sessions.

## Impact

You can now save payment details for Naver Pay for use in future payments.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `setup_future_usage` | Added | [Checkout.Session.payment_method_options.naver_pay](/api/checkout/sessions/object?api-version=2025-05-28.basil#checkout_session_object-payment_method_options-naver_pay-setup_future_usage) |

| Fields | Change | From → to |
| --- | --- | --- |
| `ConfirmationToken.payment_method_preview.naver_pay.buyer_id`, `PaymentMethod.naver_pay.buyer_id` | Changed | [optional → required](/api/payment_methods/object?api-version=2025-05-28.basil#payment_method_object-naver_pay-buyer_id) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `setup_future_usage` | Added | [CheckoutSession::PaymentMethodOption::NaverPay](/api/checkout/sessions/object?api-version=2025-05-28.basil#checkout_session_object-payment_method_options-naver_pay-setup_future_usage) |

| Fields | Change | From → to |
| --- | --- | --- |
| `ConfirmationToken::PaymentMethodPreview::NaverPay.buyer_id`, `PaymentMethod::NaverPay.buyer_id` | Changed | [optional → required](/api/payment_methods/object?api-version=2025-05-28.basil#payment_method_object-naver_pay-buyer_id) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `setup_future_usage` | Added | [CheckoutSession.PaymentMethodOption.NaverPay](/api/checkout/sessions/object?api-version=2025-05-28.basil#checkout_session_object-payment_method_options-naver_pay-setup_future_usage) |

| Fields | Change | From → to |
| --- | --- | --- |
| `ConfirmationToken.PaymentMethodPreview.NaverPay.buyer_id`, `PaymentMethod.NaverPay.buyer_id` | Changed | [optional → required](/api/payment_methods/object?api-version=2025-05-28.basil#payment_method_object-naver_pay-buyer_id) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `setupFutureUsage` | Added | [Checkout.Session.payment_method_options.naver_pay](/api/checkout/sessions/object?api-version=2025-05-28.basil#checkout_session_object-payment_method_options-naver_pay-setup_future_usage) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `setup_future_usage` | Added | [Checkout.Session.payment_method_options.naver_pay](/api/checkout/sessions/object?api-version=2025-05-28.basil#checkout_session_object-payment_method_options-naver_pay-setup_future_usage) |

| Fields | Change | From → to |
| --- | --- | --- |
| `ConfirmationToken.payment_method_preview.naver_pay.buyer_id`, `PaymentMethod.naver_pay.buyer_id` | Changed | [optional → required](/api/payment_methods/object?api-version=2025-05-28.basil#payment_method_object-naver_pay-buyer_id) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `SetupFutureUsage` | Added | [CheckoutSessionPaymentMethodOptionsNaverPay](/api/checkout/sessions/object?api-version=2025-05-28.basil#checkout_session_object-payment_method_options-naver_pay-setup_future_usage) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `SetupFutureUsage` | Added | [CheckoutSessionPaymentMethodOptionsNaverPay](/api/checkout/sessions/object?api-version=2025-05-28.basil#checkout_session_object-payment_method_options-naver_pay-setup_future_usage) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-05-28.basil`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v15.2.0](https://github.com/stripe/stripe-ruby/releases/tag/v15.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v12.2.0](https://github.com/stripe/stripe-python/releases/tag/v12.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v17.3.0](https://github.com/stripe/stripe-php/releases/tag/v17.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v29.2.0](https://github.com/stripe/stripe-java/releases/tag/v29.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v18.2.0](https://github.com/stripe/stripe-node/releases/tag/v18.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v82.2.0](https://github.com/stripe/stripe-go/releases/tag/v82.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v48.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v48.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds South Korean payment methods to the Payment Method Configurations API](https://docs.stripe.com/changelog/basil/2025-05-28/korea-payment-method-configuration.md)
- [Adds account capability for the Pix payment method for US-based sellers](https://docs.stripe.com/changelog/basil/2025-05-28/adds-pix-capability-for-us-sellers.md)
- [Adds option to Checkout Sessions to let customers remove saved payment methods](https://docs.stripe.com/changelog/basil/2025-05-28/checkout-payment-method-remove.md)
- [Adds capture method option to Satispay payments](https://docs.stripe.com/changelog/basil/2025-05-28/satispay-capture-method-option.md)
- [Adds support for WeChat Pay for Setup Intents](https://docs.stripe.com/changelog/basil/2025-05-28/setup-intents-wechat-pay.md)
- [Adds network decline codes for PayPal refunds](https://docs.stripe.com/changelog/basil/2025-05-28/paypal_refund_network_decline_code.md)
