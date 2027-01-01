<!-- Source URL: https://docs.stripe.com/changelog/basil/2025-05-28/korea-payment-method-configuration -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds South Korean payment methods to the Payment Method Configurations API

## What’s new

Adds support for managing [South Korean payment methods](https://docs.stripe.com/payments/countries/korea.md) through the [Payment Method Configurations API](https://docs.stripe.com/api/payment_method_configurations.md?api-version=2025-05-28.basil).

## Impact

You can now enable and disable South Korean payment methods programmatically using the Payment Method Configuration API.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `kakao_pay`, `kr_card`, `naver_pay`, `payco`, `samsung_pay` | Added | [PaymentMethodConfiguration#create](/api/payment_method_configurations/create?api-version=2025-05-28.basil), [PaymentMethodConfiguration#update](/api/payment_method_configurations/update?api-version=2025-05-28.basil), [PaymentMethodConfiguration](/api/payment_method_configurations/object?api-version=2025-05-28.basil) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `kakao_pay`, `kr_card`, `naver_pay`, `payco`, `samsung_pay` | Added | [PaymentMethodConfiguration::CreateParams](/api/payment_method_configurations/create?api-version=2025-05-28.basil), [PaymentMethodConfiguration::UpdateParams](/api/payment_method_configurations/update?api-version=2025-05-28.basil), [PaymentMethodConfiguration](/api/payment_method_configurations/object?api-version=2025-05-28.basil) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `kakao_pay`, `kr_card`, `naver_pay`, `payco`, `samsung_pay` | Added | [PaymentMethodConfiguration.CreateParams](/api/payment_method_configurations/create?api-version=2025-05-28.basil), [PaymentMethodConfiguration.UpdateParams](/api/payment_method_configurations/update?api-version=2025-05-28.basil), [PaymentMethodConfiguration](/api/payment_method_configurations/object?api-version=2025-05-28.basil) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `kakao_pay`, `kr_card`, `naver_pay`, `payco`, `samsung_pay` | Added | [PaymentMethodConfiguration](/api/payment_method_configurations/object?api-version=2025-05-28.basil) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `kakaoPay`, `krCard`, `naverPay`, `payco`, `samsungPay` | Added | [PaymentMethodConfigurationCreateParams](/api/payment_method_configurations/create?api-version=2025-05-28.basil), [PaymentMethodConfigurationUpdateParams](/api/payment_method_configurations/update?api-version=2025-05-28.basil), [PaymentMethodConfiguration](/api/payment_method_configurations/object?api-version=2025-05-28.basil) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `kakao_pay`, `kr_card`, `naver_pay`, `payco`, `samsung_pay` | Added | [PaymentMethodConfigurationCreateParams](/api/payment_method_configurations/create?api-version=2025-05-28.basil), [PaymentMethodConfigurationUpdateParams](/api/payment_method_configurations/update?api-version=2025-05-28.basil), [PaymentMethodConfiguration](/api/payment_method_configurations/object?api-version=2025-05-28.basil) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `KakaoPay`, `KrCard`, `NaverPay`, `Payco`, `SamsungPay` | Added | [PaymentMethodConfigurationParams](/api/payment_method_configurations/create?api-version=2025-05-28.basil), [PaymentMethodConfiguration](/api/payment_method_configurations/object?api-version=2025-05-28.basil) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `KakaoPay`, `KrCard`, `NaverPay`, `Payco`, `SamsungPay` | Added | [PaymentMethodConfigurationCreateOptions](/api/payment_method_configurations/create?api-version=2025-05-28.basil), [PaymentMethodConfigurationUpdateOptions](/api/payment_method_configurations/update?api-version=2025-05-28.basil), [PaymentMethodConfiguration](/api/payment_method_configurations/object?api-version=2025-05-28.basil) |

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

- [Adds account capability for the Pix payment method for US-based sellers](https://docs.stripe.com/changelog/basil/2025-05-28/adds-pix-capability-for-us-sellers.md)
- [Adds option to Checkout Sessions to let customers remove saved payment methods](https://docs.stripe.com/changelog/basil/2025-05-28/checkout-payment-method-remove.md)
- [Adds capture method option to Satispay payments](https://docs.stripe.com/changelog/basil/2025-05-28/satispay-capture-method-option.md)
- [Adds support for setting up future usage of Naver Pay in Checkout Sessions](https://docs.stripe.com/changelog/basil/2025-05-28/naver-pay-update.md)
- [Adds support for WeChat Pay for Setup Intents](https://docs.stripe.com/changelog/basil/2025-05-28/setup-intents-wechat-pay.md)
- [Adds network decline codes for PayPal refunds](https://docs.stripe.com/changelog/basil/2025-05-28/paypal_refund_network_decline_code.md)
