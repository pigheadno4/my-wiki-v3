<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/fingerprint-property-paypay-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds a fingerprint property for PayPay payments

## What’s new

Adds a [fingerprint](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay-fingerprint) property to the [payment_method_details.paypay](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay) for [Charge](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive), [Payment Attempt Record](https://docs.stripe.com/api/payment-attempt-record/object.md?api-version=2026-11-18.endive), and [Payment Record](https://docs.stripe.com/api/payment-record/object.md?api-version=2026-11-18.endive) objects. This property uniquely identifies a PayPay account and returns a string value when available, or null otherwise. The property is read-only and doesn’t require any changes to existing request parameters.

## Impact

You can use the `fingerprint` value to determine whether two PayPay payments originate from the same PayPay account. This is consistent with how fingerprints work for other [payment methods](https://docs.stripe.com/payments/payment-methods.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `fingerprint` | Added | [Charge.payment_method_details.paypay](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay), [PaymentAttemptRecord.payment_method_details.paypay](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-paypay), [PaymentRecord.payment_method_details.paypay](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-paypay) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `fingerprint` | Added | [Charge::PaymentMethodDetail::Paypay](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay), [PaymentAttemptRecord::PaymentMethodDetail::Paypay](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-paypay), [PaymentRecord::PaymentMethodDetail::Paypay](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-paypay) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `fingerprint` | Added | [Charge.PaymentMethodDetail.Paypay](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay), [PaymentAttemptRecord.PaymentMethodDetail.Paypay](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-paypay), [PaymentRecord.PaymentMethodDetail.Paypay](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-paypay) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `fingerprint` | Added | [Charge.payment_method_details.paypay](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay), [PaymentAttemptRecord.payment_method_details.paypay](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-paypay), [PaymentRecord.payment_method_details.paypay](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-paypay) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `fingerprint` | Added | [Charge.payment_method_details.paypay](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay), [PaymentAttemptRecord.payment_method_details.paypay](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-paypay), [PaymentRecord.payment_method_details.paypay](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-paypay) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `fingerprint` | Added | [Charge.payment_method_details.paypay](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay), [PaymentAttemptRecord.payment_method_details.paypay](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-paypay), [PaymentRecord.payment_method_details.paypay](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-paypay) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Fingerprint` | Added | [ChargePaymentMethodDetailsPaypay](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay), [PaymentAttemptRecordPaymentMethodDetailsPaypay](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-paypay), [PaymentRecordPaymentMethodDetailsPaypay](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-paypay) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Fingerprint` | Added | [Charge.PaymentMethodDetails.Paypay](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-paypay), [PaymentAttemptRecord.PaymentMethodDetails.Paypay](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-paypay), [PaymentRecord.PaymentMethodDetails.Paypay](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-paypay) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-11-18.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v21.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v21.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.1.0](https://github.com/stripe/stripe-python/releases/tag/v17.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v23.1.0](https://github.com/stripe/stripe-php/releases/tag/v23.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v34.2.0](https://github.com/stripe/stripe-java/releases/tag/v34.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.2.0](https://github.com/stripe/stripe-node/releases/tag/v23.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.2.0](https://github.com/stripe/stripe-go/releases/tag/v87.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Allows updating the capture method on payment links](https://docs.stripe.com/changelog/endive/2026-11-18/payment-links-update-capture-method.md)
- [Adds funding source details for Link payments on the Charge object](https://docs.stripe.com/changelog/endive/2026-11-18/adds-card-details-for-link-payments-to-the-charge-object.md)
- [Adds refund reference tracking for Bizum and UPI](https://docs.stripe.com/changelog/endive/2026-11-18/refund-destination-details-bizum-upi.md)
- [Adds support for car rental and lodging industry metadata](https://docs.stripe.com/changelog/endive/2026-11-18/car-rental-and-lodging-industry-metadata.md)
