<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-11-17/ideal-transaction-id -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the transaction ID to iDEAL payment method details

## What’s new

Adds the [payment_method_details.ideal.transaction_id](https://docs.stripe.com/api/charges/object.md?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal-transaction_id) property to [Charges](https://docs.stripe.com/api/charges/object.md?api-version=2025-11-17.clover), [Payment Attempt Records](https://docs.stripe.com/api/payment-attempt-record/object.md?api-version=2025-11-17.clover), and [Payment Records](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-11-17.clover). This field specifies the transaction ID of a successful [iDEAL](https://docs.stripe.com/payments/ideal.md) payment.

## Impact

You can now access the transaction ID of a successful iDEAL payment in the `payment_method_details.ideal.transaction_id` property of the corresponding `Charge`, `Payment Attempt Record`, or `Payment Record`.

In some cases, iDEAL fraud prevention scheme rules require the card issuer to request the transaction ID.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `transaction_id` | Added | [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal), [PaymentAttemptRecord.payment_method_details.ideal](/api/payment-attempt-record/object?api-version=2025-11-17.clover#payment_attempt_record_object-payment_method_details-ideal), [PaymentRecord.payment_method_details.ideal](/api/payment-record/object?api-version=2025-11-17.clover#payment_record_object-payment_method_details-ideal) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transaction_id` | Added | [Charge::PaymentMethodDetail::Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal), [PaymentAttemptRecord::PaymentMethodDetail::Ideal](/api/payment-attempt-record/object?api-version=2025-11-17.clover#payment_attempt_record_object-payment_method_details-ideal), [PaymentRecord::PaymentMethodDetail::Ideal](/api/payment-record/object?api-version=2025-11-17.clover#payment_record_object-payment_method_details-ideal) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transaction_id` | Added | [Charge.PaymentMethodDetail.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal), [PaymentAttemptRecord.PaymentMethodDetail.Ideal](/api/payment-attempt-record/object?api-version=2025-11-17.clover#payment_attempt_record_object-payment_method_details-ideal), [PaymentRecord.PaymentMethodDetail.Ideal](/api/payment-record/object?api-version=2025-11-17.clover#payment_record_object-payment_method_details-ideal) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transaction_id` | Added | [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal), [PaymentAttemptRecord.payment_method_details.ideal](/api/payment-attempt-record/object?api-version=2025-11-17.clover#payment_attempt_record_object-payment_method_details-ideal), [PaymentRecord.payment_method_details.ideal](/api/payment-record/object?api-version=2025-11-17.clover#payment_record_object-payment_method_details-ideal) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transactionId` | Added | [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal), [PaymentAttemptRecord.payment_method_details.ideal](/api/payment-attempt-record/object?api-version=2025-11-17.clover#payment_attempt_record_object-payment_method_details-ideal), [PaymentRecord.payment_method_details.ideal](/api/payment-record/object?api-version=2025-11-17.clover#payment_record_object-payment_method_details-ideal) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transaction_id` | Added | [Charge.payment_method_details.ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal), [PaymentAttemptRecord.payment_method_details.ideal](/api/payment-attempt-record/object?api-version=2025-11-17.clover#payment_attempt_record_object-payment_method_details-ideal), [PaymentRecord.payment_method_details.ideal](/api/payment-record/object?api-version=2025-11-17.clover#payment_record_object-payment_method_details-ideal) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TransactionID` | Added | [ChargePaymentMethodDetailsIdeal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal), [PaymentAttemptRecordPaymentMethodDetailsIdeal](/api/payment-attempt-record/object?api-version=2025-11-17.clover#payment_attempt_record_object-payment_method_details-ideal), [PaymentRecordPaymentMethodDetailsIdeal](/api/payment-record/object?api-version=2025-11-17.clover#payment_record_object-payment_method_details-ideal) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TransactionId` | Added | [Charge.PaymentMethodDetails.Ideal](/api/charges/object?api-version=2025-11-17.clover#charge_object-payment_method_details-ideal), [PaymentAttemptRecord.PaymentMethodDetails.Ideal](/api/payment-attempt-record/object?api-version=2025-11-17.clover#payment_attempt_record_object-payment_method_details-ideal), [PaymentRecord.PaymentMethodDetails.Ideal](/api/payment-record/object?api-version=2025-11-17.clover#payment_record_object-payment_method_details-ideal) |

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
- [Adds MB WAY and TWINT to destination details for refunds](https://docs.stripe.com/changelog/clover/2025-11-17/mb-way-twint-destination-details-for-refunds.md)
- [Adds Finom as a supported iDEAL issuer](https://docs.stripe.com/changelog/clover/2025-11-17/ideal-payments-finom.md)
