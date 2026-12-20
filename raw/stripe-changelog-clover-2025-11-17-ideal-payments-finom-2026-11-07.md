<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-11-17/ideal-payments-finom -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Finom as a supported iDEAL issuer

## What’s new

Adds [Finom](https://www.finom.co/) to the list of supported issuers for [iDEAL payments](https://docs.stripe.com/payments/ideal.md). Your customers can now select Finom from the list of available banks when making iDEAL payments through your integration.

## Impact

If you accept iDEAL payments, customers who bank with Finom can now use their Finom account to complete payments. No changes are required to your existing iDEAL integration. Finom automatically appears as an available option in the bank selection interface for customers in the Netherlands.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `finom` | Added | [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [ConfirmationToken.testHelpers#create.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [ConfirmationToken.payment_method_preview.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_preview-ideal-bank), [PaymentAttemptRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [PaymentIntent#create.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [PaymentIntent#update.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [PaymentIntent#confirm.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [PaymentMethod#create.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bank), [PaymentMethod.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bank), [PaymentRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [SetupAttempt.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [SetupIntent#create.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [SetupIntent#update.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [SetupIntent#confirm.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [ConfirmationToken.payment_method_preview.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_preview-ideal-bic), [PaymentAttemptRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [PaymentMethod.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bic), [PaymentRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [SetupAttempt.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `finom` | Added | [Charge.PaymentMethodDetail.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [ConfirmationTokenCreateParamsPaymentMethodDatumIdeal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [ConfirmationToken.PaymentMethodPreview.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_preview-ideal-bank), [PaymentAttemptRecord.PaymentMethodDetail.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [PaymentIntentCreateParamsPaymentMethodDatumIdeal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [PaymentIntentModifyParamsPaymentMethodDatumIdeal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [PaymentIntentConfirmParamsPaymentMethodDatumIdeal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [PaymentMethodCreateParamsIdeal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bank), [PaymentMethod.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bank), [PaymentRecord.PaymentMethodDetail.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [SetupAttempt.PaymentMethodDetail.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [SetupIntentCreateParamsPaymentMethodDatumIdeal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [SetupIntentModifyParamsPaymentMethodDatumIdeal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [SetupIntentConfirmParamsPaymentMethodDatumIdeal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [Charge.PaymentMethodDetail.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [ConfirmationToken.PaymentMethodPreview.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_preview-ideal-bic), [PaymentAttemptRecord.PaymentMethodDetail.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [PaymentMethod.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bic), [PaymentRecord.PaymentMethodDetail.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [SetupAttempt.PaymentMethodDetail.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic) |

#### PHP

| Value | Change | Enums |
| --- | --- | --- |
| `finom` | Added | [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [ConfirmationToken.payment_method_preview.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_preview-ideal-bank), [PaymentAttemptRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [PaymentMethod.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bank), [PaymentRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [SetupAttempt.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [ConfirmationToken.payment_method_preview.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_preview-ideal-bic), [PaymentAttemptRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [PaymentMethod.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bic), [PaymentRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [SetupAttempt.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic) |

#### Java

| Value | Change | Enums |
| --- | --- | --- |
| `finom` | Added | [ConfirmationTokenCreateParams.payment_method_data.ideal](/api/confirmation_tokens/test_create?api-version=2025-11-17.clover#create_confirmation_token-payment_method_data-ideal-bank), [PaymentIntentCreateParams.payment_method_data.ideal](/api/confirmation_tokens/test_create?api-version=2025-11-17.clover#create_confirmation_token-payment_method_data-ideal-bank), [PaymentIntentUpdateParams.payment_method_data.ideal](/api/confirmation_tokens/test_create?api-version=2025-11-17.clover#create_confirmation_token-payment_method_data-ideal-bank), [PaymentIntentConfirmParams.payment_method_data.ideal](/api/confirmation_tokens/test_create?api-version=2025-11-17.clover#create_confirmation_token-payment_method_data-ideal-bank), [PaymentMethodCreateParams.ideal](/api/confirmation_tokens/test_create?api-version=2025-11-17.clover#create_confirmation_token-ideal-bank), [SetupIntentCreateParams.payment_method_data.ideal](/api/confirmation_tokens/test_create?api-version=2025-11-17.clover#create_confirmation_token-payment_method_data-ideal-bank), [SetupIntentUpdateParams.payment_method_data.ideal](/api/confirmation_tokens/test_create?api-version=2025-11-17.clover#create_confirmation_token-payment_method_data-ideal-bank), [SetupIntentConfirmParams.payment_method_data.ideal](/api/confirmation_tokens/test_create?api-version=2025-11-17.clover#create_confirmation_token-payment_method_data-ideal-bank) |

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `finom` | Added | [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [ConfirmationTokenCreateParams.testHelpers.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [ConfirmationToken.payment_method_preview.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_preview-ideal-bank), [PaymentAttemptRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [PaymentIntentCreateParams.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [PaymentIntentUpdateParams.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [PaymentIntentConfirmParams.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [PaymentMethodCreateParams.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bank), [PaymentMethod.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bank), [PaymentRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [SetupAttempt.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bank), [SetupIntentCreateParams.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [SetupIntentUpdateParams.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [SetupIntentConfirmParams.payment_method_data.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_data-ideal-bank), [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [ConfirmationToken.payment_method_preview.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_preview-ideal-bic), [PaymentAttemptRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [PaymentMethod.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-ideal-bic), [PaymentRecord.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic), [SetupAttempt.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-bic) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `finom` | Added | [ConfirmationTokenPaymentMethodPreviewIdeal](/api/confirmation_tokens/object?api-version=2025-11-17.clover#confirmation_token_object-payment_method_preview-ideal-Bank), [PaymentAttemptRecordPaymentMethodDetailsIdeal](/api/confirmation_tokens/object?api-version=2025-11-17.clover#confirmation_token_object-payment_method_details-ideal-Bank), [PaymentRecordPaymentMethodDetailsIdeal](/api/confirmation_tokens/object?api-version=2025-11-17.clover#confirmation_token_object-payment_method_details-ideal-Bank), [ConfirmationTokenPaymentMethodPreviewIdeal](/api/confirmation_tokens/object?api-version=2025-11-17.clover#confirmation_token_object-payment_method_preview-ideal-BIC), [PaymentAttemptRecordPaymentMethodDetailsIdeal](/api/confirmation_tokens/object?api-version=2025-11-17.clover#confirmation_token_object-payment_method_details-ideal-BIC), [PaymentRecordPaymentMethodDetailsIdeal](/api/confirmation_tokens/object?api-version=2025-11-17.clover#confirmation_token_object-payment_method_details-ideal-BIC) |

#### .NET

This change doesn’t affect the .NET SDK.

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

## Related changes

- [Adds the ability to specify the capture method for card present payments with Payment Intents](https://docs.stripe.com/changelog/clover/2025-11-17/card-present-capture-method.md)
- [Adds the transaction ID to iDEAL payment method details](https://docs.stripe.com/changelog/clover/2025-11-17/ideal-transaction-id.md)
- [Adds MB WAY and TWINT to destination details for refunds](https://docs.stripe.com/changelog/clover/2025-11-17/mb-way-twint-destination-details-for-refunds.md)
