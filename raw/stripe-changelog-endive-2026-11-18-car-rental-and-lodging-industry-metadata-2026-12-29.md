<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/car-rental-and-lodging-industry-metadata -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for car rental and lodging industry metadata

## What’s new

Adds support for car rental and lodging industry metadata in the Payment Intents API. You can provide [car_rental_data](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-11-18.endive#create_payment_intent-payment_details-car_rental_data) or [lodging_data](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-11-18.endive#create_payment_intent-payment_details-lodging_data) in [payment_details](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-11-18.endive#create_payment_intent-payment_details) when you [create](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-11-18.endive), [update](https://docs.stripe.com/api/payment_intents/update.md?api-version=2026-11-18.endive), [confirm](https://docs.stripe.com/api/payment_intents/confirm.md?api-version=2026-11-18.endive), or [capture](https://docs.stripe.com/api/payment_intents/capture.md?api-version=2026-11-18.endive) a `PaymentIntent`. Supported payment methods include cards and Klarna.

## Impact

You can now provide car rental and lodging industry metadata in the Payment Intents API. See the [industry metadata guide](https://docs.stripe.com/industry-metadata.md#send-industry-specific-data) for integration instructions.

If your preview integration uses the deprecated `taxes` parameter, you must migrate to [car_rental_data.total.tax.tax_items](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-11-18.endive#create_payment_intent-payment_details-car_rental_data-total-tax-tax_items) or [lodging_data.total.tax.tax_items](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-11-18.endive#create_payment_intent-payment_details-lodging_data-total-tax-tax_items) before you upgrade. API version `2026-11-18.endive` or later doesn’t accept `taxes`.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `car_rental_data`, `lodging_data` | Added | [PaymentIntent#capture.payment_details](/api/payment_intents/capture?api-version=2026-11-18.endive#capture_payment_intent-payment_details), [PaymentIntent#confirm.payment_details](/api/payment_intents/confirm?api-version=2026-11-18.endive#confirm_payment_intent-payment_details), [PaymentIntent#create.payment_details](/api/payment_intents/create?api-version=2026-11-18.endive#create_payment_intent-payment_details), [PaymentIntent#update.payment_details](/api/payment_intents/update?api-version=2026-11-18.endive#update_payment_intent-payment_details), [PaymentIntent.payment_details](/api/payment_intents/object?api-version=2026-11-18.endive#payment_intent_object-payment_details) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `car_rental_data`, `lodging_data` | Added | [PaymentIntent::PaymentDetail](/api/payment_intents/object?api-version=2026-11-18.endive#payment_intent_object-payment_details), [PaymentIntentCaptureParams::PaymentDetail](/api/payment_intents/capture?api-version=2026-11-18.endive#capture_payment_intent-payment_details), [PaymentIntentConfirmParams::PaymentDetail](/api/payment_intents/confirm?api-version=2026-11-18.endive#confirm_payment_intent-payment_details), [PaymentIntentCreateParams::PaymentDetail](/api/payment_intents/create?api-version=2026-11-18.endive#create_payment_intent-payment_details), [PaymentIntentUpdateParams::PaymentDetail](/api/payment_intents/update?api-version=2026-11-18.endive#update_payment_intent-payment_details) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `car_rental_data`, `lodging_data` | Added | [PaymentIntent.PaymentDetail](/api/payment_intents/object?api-version=2026-11-18.endive#payment_intent_object-payment_details), [PaymentIntentCaptureParamsPaymentDetail](/api/payment_intents/capture?api-version=2026-11-18.endive#capture_payment_intent-payment_details), [PaymentIntentConfirmParamsPaymentDetail](/api/payment_intents/confirm?api-version=2026-11-18.endive#confirm_payment_intent-payment_details), [PaymentIntentCreateParamsPaymentDetail](/api/payment_intents/create?api-version=2026-11-18.endive#create_payment_intent-payment_details), [PaymentIntentModifyParamsPaymentDetail](/api/payment_intents/update?api-version=2026-11-18.endive#update_payment_intent-payment_details) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `car_rental_data`, `lodging_data` | Added | [PaymentIntent.capture().$params.payment_detail](/api/payment_intents/capture?api-version=2026-11-18.endive#capture_payment_intent-payment_details), [PaymentIntent.confirm().$params.payment_detail](/api/payment_intents/confirm?api-version=2026-11-18.endive#confirm_payment_intent-payment_details), [PaymentIntent.create().$params.payment_detail](/api/payment_intents/create?api-version=2026-11-18.endive#create_payment_intent-payment_details), [PaymentIntent.payment_details](/api/payment_intents/object?api-version=2026-11-18.endive#payment_intent_object-payment_details), [PaymentIntent.update().$params.payment_detail](/api/payment_intents/update?api-version=2026-11-18.endive#update_payment_intent-payment_details) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `carRentalData`, `lodgingData` | Added | [PaymentIntent.payment_details](/api/payment_intents/object?api-version=2026-11-18.endive#payment_intent_object-payment_details), [PaymentIntentCaptureParams.payment_details](/api/payment_intents/capture?api-version=2026-11-18.endive#capture_payment_intent-payment_details), [PaymentIntentConfirmParams.payment_details](/api/payment_intents/confirm?api-version=2026-11-18.endive#confirm_payment_intent-payment_details), [PaymentIntentCreateParams.payment_details](/api/payment_intents/create?api-version=2026-11-18.endive#create_payment_intent-payment_details), [PaymentIntentUpdateParams.payment_details](/api/payment_intents/update?api-version=2026-11-18.endive#update_payment_intent-payment_details) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `car_rental_data`, `lodging_data` | Added | [PaymentIntent.payment_details](/api/payment_intents/object?api-version=2026-11-18.endive#payment_intent_object-payment_details), [PaymentIntentCaptureParams.payment_details](/api/payment_intents/capture?api-version=2026-11-18.endive#capture_payment_intent-payment_details), [PaymentIntentConfirmParams.payment_details](/api/payment_intents/confirm?api-version=2026-11-18.endive#confirm_payment_intent-payment_details), [PaymentIntentCreateParams.payment_details](/api/payment_intents/create?api-version=2026-11-18.endive#create_payment_intent-payment_details), [PaymentIntentUpdateParams.payment_details](/api/payment_intents/update?api-version=2026-11-18.endive#update_payment_intent-payment_details) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `CarRentalData`, `LodgingData` | Added | [PaymentIntentCapturePaymentDetailsParams](/api/payment_intents/capture?api-version=2026-11-18.endive#capture_payment_intent-payment_details), [PaymentIntentConfirmPaymentDetailsParams](/api/payment_intents/confirm?api-version=2026-11-18.endive#confirm_payment_intent-payment_details), [PaymentIntentPaymentDetails](/api/payment_intents/object?api-version=2026-11-18.endive#payment_intent_object-payment_details), [PaymentIntentPaymentDetailsParams](/api/payment_intents/create?api-version=2026-11-18.endive#create_payment_intent-payment_details) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `CarRentalData`, `LodgingData` | Added | [PaymentIntent.PaymentDetails](/api/payment_intents/object?api-version=2026-11-18.endive#payment_intent_object-payment_details), [PaymentIntentPaymentDetailsOptions](/api/payment_intents/create?api-version=2026-11-18.endive#create_payment_intent-payment_details) |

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
- [Adds a fingerprint property for PayPay payments](https://docs.stripe.com/changelog/endive/2026-11-18/fingerprint-property-paypay-payments.md)
