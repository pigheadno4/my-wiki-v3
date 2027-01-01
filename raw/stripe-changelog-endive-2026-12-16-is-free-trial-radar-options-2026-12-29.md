<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/is-free-trial-radar-options -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds a Radar free trial indicator to Payment Intents and Setup Intents

## What’s new

Adds the `radar_options.is_free_trial` parameter, which tells Radar whether a transaction starts a free trial. You can set it when you [create](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-12-16.endive#create_payment_intent-radar_options-is_free_trial) or [confirm](https://docs.stripe.com/api/payment_intents/confirm.md?api-version=2026-12-16.endive#confirm_payment_intent-radar_options-is_free_trial) a `PaymentIntent`, and when you [create](https://docs.stripe.com/api/setup_intents/create.md?api-version=2026-12-16.endive#create_setup_intent-radar_options-is_free_trial) or [confirm](https://docs.stripe.com/api/setup_intents/confirm.md?api-version=2026-12-16.endive#confirm_setup_intent-radar_options-is_free_trial) a `SetupIntent`.

If you set `is_free_trial` to true or false, Radar uses that value instead of inferring free trial status from your subscription trial settings or metadata. If you omit it, Radar keeps any value you set earlier. If you’ve never set it, Radar continues to infer free trial status. If you set the value on creation, then change it on confirmation, Radar uses the most recently set value.

## Impact

If you use [free trial abuse prevention](https://docs.stripe.com/radar/free-trial-abuse.md), set `radar_options.is_free_trial` to true on transactions that start a free trial. Radar can then evaluate those transactions and block the ones that are unlikely to result in a payment after the trial ends.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `is_free_trial` | Added | [PaymentIntent#confirm.radar_options](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-radar_options), [PaymentIntent#create.radar_options](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-radar_options) |
| `radar_options` | Added | [SetupIntent#confirm](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent), [SetupIntent#create](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `is_free_trial` | Added | [PaymentIntentConfirmParams::RadarOption](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-radar_options), [PaymentIntentCreateParams::RadarOption](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-radar_options) |
| `radar_options` | Added | [SetupIntentConfirmParams](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent), [SetupIntentCreateParams](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `is_free_trial` | Added | [PaymentIntentConfirmParamsRadarOption](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-radar_options), [PaymentIntentCreateParamsRadarOption](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-radar_options) |
| `radar_options` | Added | [SetupIntentConfirmParams](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent), [SetupIntentCreateParams](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `is_free_trial` | Added | [PaymentIntent.confirm().$params.radar_option](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-radar_options), [PaymentIntent.create().$params.radar_option](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-radar_options) |
| `radar_options` | Added | [SetupIntent.confirm().$params](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent), [SetupIntent.create().$params](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `isFreeTrial` | Added | [PaymentIntentConfirmParams.radar_options](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-radar_options), [PaymentIntentCreateParams.radar_options](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-radar_options) |
| `radarOptions` | Added | [SetupIntentConfirmParams](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent), [SetupIntentCreateParams](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `is_free_trial` | Added | [PaymentIntentConfirmParams.radar_options](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-radar_options), [PaymentIntentCreateParams.radar_options](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-radar_options) |
| `radar_options` | Added | [SetupIntentConfirmParams](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent), [SetupIntentCreateParams](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `IsFreeTrial` | Added | [PaymentIntentConfirmRadarOptionsParams](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-radar_options), [PaymentIntentRadarOptionsParams](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-radar_options) |
| `RadarOptions` | Added | [SetupIntentConfirmParams](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent), [SetupIntentParams](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `IsFreeTrial` | Added | [PaymentIntentRadarOptionsOptions](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-radar_options) |
| `RadarOptions` | Added | [SetupIntentConfirmOptions](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent), [SetupIntentCreateOptions](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v22.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0](https://github.com/stripe/stripe-python/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.0.0](https://github.com/stripe/stripe-php/releases/tag/v24.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.0.0](https://github.com/stripe/stripe-java/releases/tag/v35.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0](https://github.com/stripe/stripe-node/releases/tag/v23.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0](https://github.com/stripe/stripe-go/releases/tag/v87.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
