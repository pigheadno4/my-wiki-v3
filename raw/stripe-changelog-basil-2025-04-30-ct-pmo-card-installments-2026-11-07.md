<!-- Source URL: https://docs.stripe.com/changelog/basil/2025-04-30/ct-pmo-card-installments -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for card installments on Confirmation Token

## What’s new

[Confirmation Token](https://docs.stripe.com/api/confirmation_tokens.md?api-version=2025-04-30.basil) objects created by the Payment Element contain [payment_method_options.card.installments](https://docs.stripe.com/api/confirmation_tokens/object.md?api-version=2025-04-30.basil#confirmation_token_object-payment_method_options-card-installments) if the cardholder selected an [installment plan](https://docs.stripe.com/payments/mx-installments.md).

In addition, when you [create a test Confirmation Token](https://docs.stripe.com/api/confirmation_tokens/test_create.md?api-version=2025-04-30.basil) you can also supply an installment plan in [payment_method_options.card.installments.plan](https://docs.stripe.com/api/confirmation_tokens/test_create.md?api-version=2025-04-30.basil#test_create-payment_method_options-card-installments-plan).

## Impact

This change coincides with the release of card installments support on the Payment Element and adds visibility into cardholder choices.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `payment_method_options` | Added | [ConfirmationToken.testHelpers#create](/api/confirmation_tokens/test_create?api-version=2025-04-30.basil) |
| `installments` | Added | [ConfirmationToken.payment_method_options.card](/api/confirmation_tokens/object?api-version=2025-04-30.basil#confirmation_token_object-payment_method_options-card) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `payment_method_options` | Added | [ConfirmationToken::CreateParams](/api/confirmation_tokens/test_create?api-version=2025-04-30.basil) |
| `installments` | Added | [ConfirmationToken::PaymentMethodOption::Card](/api/confirmation_tokens/object?api-version=2025-04-30.basil#confirmation_token_object-payment_method_options-card) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `payment_method_options` | Added | [ConfirmationToken.CreateParams](/api/confirmation_tokens/test_create?api-version=2025-04-30.basil) |
| `installments` | Added | [ConfirmationToken.PaymentMethodOption.Card](/api/confirmation_tokens/object?api-version=2025-04-30.basil#confirmation_token_object-payment_method_options-card) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `paymentMethodOptions` | Added | [ConfirmationTokenCreateParams](/api/confirmation_tokens/test_create?api-version=2025-04-30.basil) |
| `installments` | Added | [ConfirmationToken.payment_method_options.card](/api/confirmation_tokens/object?api-version=2025-04-30.basil#confirmation_token_object-payment_method_options-card) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `payment_method_options` | Added | [ConfirmationTokenCreateParams.testHelpers](/api/confirmation_tokens/test_create?api-version=2025-04-30.basil) |
| `installments` | Added | [ConfirmationToken.payment_method_options.card](/api/confirmation_tokens/object?api-version=2025-04-30.basil#confirmation_token_object-payment_method_options-card) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `PaymentMethodOptions` | Added | [ConfirmationTokenParams](/api/confirmation_tokens/test_create?api-version=2025-04-30.basil) |
| `Installments` | Added | [ConfirmationTokenPaymentMethodOptionsCard](/api/confirmation_tokens/object?api-version=2025-04-30.basil#confirmation_token_object-payment_method_options-card) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `PaymentMethodOptions` | Added | [TestHelpersConfirmationTokenCreateOptions](/api/confirmation_tokens/test_create?api-version=2025-04-30.basil) |
| `Installments` | Added | [ConfirmationTokenPaymentMethodOptionsCard](/api/confirmation_tokens/object?api-version=2025-04-30.basil#confirmation_token_object-payment_method_options-card) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-04-30.basil`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v15.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v15.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v12.1.0](https://github.com/stripe/stripe-python/releases/tag/v12.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v17.2.0](https://github.com/stripe/stripe-php/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v29.1.0](https://github.com/stripe/stripe-java/releases/tag/v29.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v18.1.0](https://github.com/stripe/stripe-node/releases/tag/v18.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v82.1.0](https://github.com/stripe/stripe-go/releases/tag/v82.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v48.1.0](https://github.com/stripe/stripe-dotnet/releases/tag/v48.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
