<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-11-20/link-card-brand -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Allows Link card-only integrations to accept non-card payments under Link card brand

## What’s new

Adds support for `link` as an available card brand and network to expand support for non-card payment methods to all Link integrations.

## Impact

Prior to this API version, if you accepted only `card` in your integration and had Link turned on, you’d always get real cards. Now, you can get non-card payment methods under the Link card brand with [different properties](https://docs.stripe.com/payments/link/link-payment-integrations.md?link-integrations=link-card-integrations).

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `link` | Added | [PaymentIntent#confirm.payment_method_options.card.network](/api/payment_intents/confirm?api-version=2024-11-20.acacia#confirm_payment_intent-payment_method_options-card-network), [PaymentIntent#create.payment_method_options.card.network](/api/payment_intents/create?api-version=2024-11-20.acacia#create_payment_intent-payment_method_options-card-network), [PaymentIntent#update.payment_method_options.card.network](/api/payment_intents/update?api-version=2024-11-20.acacia#update_payment_intent-payment_method_options-card-network), [PaymentIntent.payment_method_options.card.network](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-payment_method_options-card-network), [SetupIntent#confirm.payment_method_options.card.network](/api/setup_intents/confirm?api-version=2024-11-20.acacia#confirm_setup_intent-payment_method_options-card-network), [SetupIntent#create.payment_method_options.card.network](/api/setup_intents/create?api-version=2024-11-20.acacia#create_setup_intent-payment_method_options-card-network), [SetupIntent#update.payment_method_options.card.network](/api/setup_intents/update?api-version=2024-11-20.acacia#update_setup_intent-payment_method_options-card-network), [SetupIntent.payment_method_options.card.network](/api/setup_intents/object?api-version=2024-11-20.acacia#setup_intent_object-payment_method_options-card-network), [Subscription#create.payment_settings.payment_method_options.card.network](/api/subscriptions/object?api-version=2024-11-20.acacia#subscription_object-payment_settings-payment_method_options-card-network), [Subscription#update.payment_settings.payment_method_options.card.network](/api/subscriptions/update?api-version=2024-11-20.acacia#update_subscription-payment_settings-payment_method_options-card-network), [Subscription.payment_settings.payment_method_options.card.network](/api/subscriptions/object?api-version=2024-11-20.acacia#subscription_object-payment_settings-payment_method_options-card-network) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `link` | Added | [stripe.PaymentIntent.PaymentMethodOptions.Card.network](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-payment_method_options-card-network), [stripe.PaymentIntent.ConfirmParamsPaymentMethodOptionsCard.network](/api/payment_intents/confirm?api-version=2024-11-20.acacia#confirm_payment_intent-payment_method_options-card-network), [stripe.PaymentIntent.CreateParamsPaymentMethodOptionsCard.network](/api/payment_intents/create?api-version=2024-11-20.acacia#create_payment_intent-payment_method_options-card-network), [stripe.PaymentIntent.ModifyParamsPaymentMethodOptionsCard.network](/api/payment_intents/update?api-version=2024-11-20.acacia#update_payment_intent-payment_method_options-card-network), [stripe.SetupIntent.PaymentMethodOptions.Card.network](/api/setup_intents/object?api-version=2024-11-20.acacia#setup_intent_object-payment_method_options-card-network), [stripe.SetupIntent.ConfirmParamsPaymentMethodOptionsCard.network](/api/setup_intents/confirm?api-version=2024-11-20.acacia#confirm_setup_intent-payment_method_options-card-network), [stripe.SetupIntent.CreateParamsPaymentMethodOptionsCard.network](/api/setup_intents/create?api-version=2024-11-20.acacia#create_setup_intent-payment_method_options-card-network), [stripe.SetupIntent.ModifyParamsPaymentMethodOptionsCard.network](/api/setup_intents/update?api-version=2024-11-20.acacia#update_setup_intent-payment_method_options-card-network), [stripe.Subscription.PaymentSettings.PaymentMethodOptions.Card.network](/api/subscriptions/object?api-version=2024-11-20.acacia#subscription_object-payment_settings-payment_method_options-card-network), [stripe.Subscription.CreateParamsPaymentSettingsPaymentMethodOptionsCard.network](/api/subscriptions/create?api-version=2024-11-20.acacia#create_subscription-payment_settings-payment_method_options-card-network), [stripe.Subscription.ModifyParamsPaymentSettingsPaymentMethodOptionsCard.network](/api/subscriptions/update?api-version=2024-11-20.acacia#update_subscription-payment_settings-payment_method_options-card-network) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Value | Change | Enums |
| --- | --- | --- |
| `link` | Added | [PaymentIntentConfirmParams.payment_method_options.card.network](/api/payment_intents/confirm?api-version=2024-11-20.acacia#confirm_payment_intent-payment_method_options-card-network), [PaymentIntentCreateParams.payment_method_options.card.network](/api/payment_intents/create?api-version=2024-11-20.acacia#create_payment_intent-payment_method_options-card-network), [PaymentIntentUpdateParams.payment_method_options.card.network](/api/payment_intents/update?api-version=2024-11-20.acacia#update_payment_intent-payment_method_options-card-network), [SetupIntentConfirmParams.payment_method_options.card.network](/api/setup_intents/confirm?api-version=2024-11-20.acacia#confirm_setup_intent-payment_method_options-card-network), [SetupIntentCreateParams.payment_method_options.card.network](/api/setup_intents/create?api-version=2024-11-20.acacia#create_setup_intent-payment_method_options-card-network), [SetupIntentUpdateParams.payment_method_options.card.network](/api/setup_intents/update?api-version=2024-11-20.acacia#update_setup_intent-payment_method_options-card-network), [SubscriptionCreateParams.payment_settings.payment_method_options.card.network](/api/subscriptions/object?api-version=2024-11-20.acacia#subscription_object-payment_settings-payment_method_options-card-network), [SubscriptionUpdateParams.payment_settings.payment_method_options.card.network](/api/subscriptions/update?api-version=2024-11-20.acacia#update_subscription-payment_settings-payment_method_options-card-network) |

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `link` | Added | [PaymentIntent.payment_method_options.card.network](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-payment_method_options-card-network), [PaymentIntentConfirmParams.payment_method_options.card.network](/api/payment_intents/confirm?api-version=2024-11-20.acacia#confirm_payment_intent-payment_method_options-card-network), [PaymentIntentCreateParams.payment_method_options.card.network](/api/payment_intents/create?api-version=2024-11-20.acacia#create_payment_intent-payment_method_options-card-network), [PaymentIntentUpdateParams.payment_method_options.card.network](/api/payment_intents/update?api-version=2024-11-20.acacia#update_payment_intent-payment_method_options-card-network), [SetupIntent.payment_method_options.card.network](/api/setup_intents/object?api-version=2024-11-20.acacia#setup_intent_object-payment_method_options-card-network), [SetupIntentConfirmParams.payment_method_options.card.network](/api/setup_intents/confirm?api-version=2024-11-20.acacia#confirm_setup_intent-payment_method_options-card-network), [SetupIntentCreateParams.payment_method_options.card.network](/api/setup_intents/create?api-version=2024-11-20.acacia#create_setup_intent-payment_method_options-card-network), [SetupIntentUpdateParams.payment_method_options.card.network](/api/setup_intents/update?api-version=2024-11-20.acacia#update_setup_intent-payment_method_options-card-network), [Subscription.payment_settings.payment_method_options.card.network](/api/subscriptions/object?api-version=2024-11-20.acacia#subscription_object-payment_settings-payment_method_options-card-network), [SubscriptionCreateParams.payment_settings.payment_method_options.card.network](/api/subscriptions/object?api-version=2024-11-20.acacia#subscription_object-payment_settings-payment_method_options-card-network), [SubscriptionUpdateParams.payment_settings.payment_method_options.card.network](/api/subscriptions/update?api-version=2024-11-20.acacia#update_subscription-payment_settings-payment_method_options-card-network) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `link` | Added | [PaymentIntentPaymentMethodOptionsCardNetwork](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-payment_method_options-card-network), [SetupIntentPaymentMethodOptionsCardNetwork](/api/setup_intents/object?api-version=2024-11-20.acacia#setup_intent_object-payment_method_options-card-network), [SubscriptionPaymentSettingsPaymentMethodOptionsCardNetwork](/api/subscriptions/object?api-version=2024-11-20.acacia#subscription_object-payment_settings-payment_method_options-card-network) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-11-20.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.2.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.3.0](https://github.com/stripe/stripe-python/releases/tag/v11.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.3.0](https://github.com/stripe/stripe-php/releases/tag/v16.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.1.0](https://github.com/stripe/stripe-java/releases/tag/v28.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.4.0](https://github.com/stripe/stripe-node/releases/tag/v17.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.1.0](https://github.com/stripe/stripe-go/releases/tag/v81.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.1.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds support for enabling Adaptive Pricing per Checkout Session](https://docs.stripe.com/changelog/acacia/2024-11-20/adaptive-pricing-param.md)
- [Customize the submit button recurring Payment Links and Checkout Sessions](https://docs.stripe.com/changelog/acacia/2024-11-20/submit-type-recurring-cpl.md)
- [Adds support for advanced card features on Checkout Sessions](https://docs.stripe.com/changelog/acacia/2024-11-20/advanced-card-features.md)
- [Adds additional beneficiary information for bank transfer payments](https://docs.stripe.com/changelog/acacia/2024-11-20/new-bank-transfer-beneficiary-information.md)
