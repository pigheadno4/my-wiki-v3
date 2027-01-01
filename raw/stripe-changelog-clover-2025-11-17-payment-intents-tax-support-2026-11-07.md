<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-11-17/payment-intents-tax-support -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for automatic tax transactions to Payment Intents

## What’s new

Adds the ability to automatically commit tax transactions when using [Payment Intents](https://docs.stripe.com/api/payment_intents.md?api-version=2025-11-17.clover) with [Stripe Tax](https://docs.stripe.com/tax.md). This integration includes three key capabilities:

- A new [hooks.inputs.tax.calculation](https://docs.stripe.com/api/payment_intents/object.md?api-version=2025-11-17.clover#payment_intent_object-hooks-inputs-tax-calculation) parameter on the Payment Intent object that enables automatic tax calculation during payment processing
- A new [TaxAssociation](https://docs.stripe.com/api/tax/associations.md?api-version=2025-11-17.clover) resource, paired with the ability to [find an individual Tax Association](https://docs.stripe.com/api/tax/associations/find.md?api-version=2025-11-17.clover).
- Automatic tax transaction commitment when Payment Intents are captured, removing the need for separate API calls to finalize tax reporting

Previously, you had to manually commit tax transactions by responding to multiple webhooks, which required additional integration steps and API calls.

## Impact

If your integration previously used events to manually handle tax transactions, you can now direct Stripe to automatically commit tax transactions during Payment Intent capture.

You can migrate to this updated behavior using our [integration guide](https://docs.stripe.com/tax/payment-intent.md).

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [Tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [PaymentIntent](/api/payment_intents/object?api-version=2025-11-17.clover), [PaymentIntent#capture](/api/payment_intents/capture?api-version=2025-11-17.clover), [PaymentIntent#confirm](/api/payment_intents/confirm?api-version=2025-11-17.clover), [PaymentIntent#create](/api/payment_intents/create?api-version=2025-11-17.clover), [PaymentIntent#increment_authorization](/api/payment_intents/increment_authorization?api-version=2025-11-17.clover#increment_payment_intent), [PaymentIntent#update](/api/payment_intents/update?api-version=2025-11-17.clover) |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Tax::Association](/api/tax/associations/object?api-version=2025-11-17.clover), [Tax::Association](/api/tax/associations/object?api-version=2025-11-17.clover), [PaymentIntent](/api/payment_intents/object?api-version=2025-11-17.clover), [PaymentIntentCaptureParams](/api/payment_intents/capture?api-version=2025-11-17.clover), [PaymentIntentConfirmParams](/api/payment_intents/confirm?api-version=2025-11-17.clover), [PaymentIntentCreateParams](/api/payment_intents/create?api-version=2025-11-17.clover), [PaymentIntentIncrementAuthorizationParams](/api/payment_intents/increment_authorization?api-version=2025-11-17.clover#increment_payment_intent), [PaymentIntentUpdateParams](/api/payment_intents/update?api-version=2025-11-17.clover) |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [PaymentIntent](/api/payment_intents/object?api-version=2025-11-17.clover), [PaymentIntentCaptureParams](/api/payment_intents/capture?api-version=2025-11-17.clover), [PaymentIntentConfirmParams](/api/payment_intents/confirm?api-version=2025-11-17.clover), [PaymentIntentCreateParams](/api/payment_intents/create?api-version=2025-11-17.clover), [PaymentIntentIncrementAuthorizationParams](/api/payment_intents/increment_authorization?api-version=2025-11-17.clover#increment_payment_intent), [PaymentIntentModifyParams](/api/payment_intents/update?api-version=2025-11-17.clover) |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [Tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [PaymentIntent](/api/payment_intents/object?api-version=2025-11-17.clover), [PaymentIntent.capture().$params](/api/payment_intents/capture?api-version=2025-11-17.clover), [PaymentIntent.confirm().$params](/api/payment_intents/confirm?api-version=2025-11-17.clover), [PaymentIntent.create().$params](/api/payment_intents/create?api-version=2025-11-17.clover), [PaymentIntent.increment_authorization().$params](/api/payment_intents/increment_authorization?api-version=2025-11-17.clover#increment_payment_intent), [PaymentIntent.update().$params](/api/payment_intents/update?api-version=2025-11-17.clover) |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [PaymentIntent](/api/payment_intents/object?api-version=2025-11-17.clover), [PaymentIntentCaptureParams](/api/payment_intents/capture?api-version=2025-11-17.clover), [PaymentIntentConfirmParams](/api/payment_intents/confirm?api-version=2025-11-17.clover), [PaymentIntentCreateParams](/api/payment_intents/create?api-version=2025-11-17.clover), [PaymentIntentIncrementAuthorizationParams](/api/payment_intents/increment_authorization?api-version=2025-11-17.clover#increment_payment_intent), [PaymentIntentUpdateParams](/api/payment_intents/update?api-version=2025-11-17.clover) |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [Tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [PaymentIntent](/api/payment_intents/object?api-version=2025-11-17.clover), [PaymentIntentCaptureParams](/api/payment_intents/capture?api-version=2025-11-17.clover), [PaymentIntentConfirmParams](/api/payment_intents/confirm?api-version=2025-11-17.clover), [PaymentIntentCreateParams](/api/payment_intents/create?api-version=2025-11-17.clover), [PaymentIntentIncrementAuthorizationParams](/api/payment_intents/increment_authorization?api-version=2025-11-17.clover#increment_payment_intent), [PaymentIntentUpdateParams](/api/payment_intents/update?api-version=2025-11-17.clover) |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [TaxAssociation](/api/tax/associations/object?api-version=2025-11-17.clover), [TaxAssociation](/api/tax/associations/object?api-version=2025-11-17.clover), [PaymentIntent](/api/payment_intents/object?api-version=2025-11-17.clover), [PaymentIntentCaptureParams](/api/payment_intents/capture?api-version=2025-11-17.clover), [PaymentIntentConfirmParams](/api/payment_intents/confirm?api-version=2025-11-17.clover), [PaymentIntentIncrementAuthorizationParams](/api/payment_intents/increment_authorization?api-version=2025-11-17.clover#increment_payment_intent), [PaymentIntentParams](/api/payment_intents/create?api-version=2025-11-17.clover) |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [Tax.Association](/api/tax/associations/object?api-version=2025-11-17.clover), [PaymentIntent](/api/payment_intents/object?api-version=2025-11-17.clover), [PaymentIntentCaptureOptions](/api/payment_intents/capture?api-version=2025-11-17.clover), [PaymentIntentConfirmOptions](/api/payment_intents/confirm?api-version=2025-11-17.clover), [PaymentIntentCreateOptions](/api/payment_intents/create?api-version=2025-11-17.clover), [PaymentIntentIncrementAuthorizationOptions](/api/payment_intents/increment_authorization?api-version=2025-11-17.clover#increment_payment_intent), [PaymentIntentUpdateOptions](/api/payment_intents/update?api-version=2025-11-17.clover) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-11-17.clover`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v17.2.0](https://github.com/stripe/stripe-ruby/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v13.2.0](https://github.com/stripe/stripe-python/releases/tag/v13.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v18.2.0](https://github.com/stripe/stripe-php/releases/tag/v18.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v30.2.0](https://github.com/stripe/stripe-java/releases/tag/v30.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v19.3.0](https://github.com/stripe/stripe-node/releases/tag/v19.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v83.2.0](https://github.com/stripe/stripe-go/releases/tag/v83.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v49.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v49.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
