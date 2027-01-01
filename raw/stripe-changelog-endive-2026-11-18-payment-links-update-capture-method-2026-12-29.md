<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/payment-links-update-capture-method -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Allows updating the capture method on payment links

## What’s new

Adds support for setting [payment_intent_data.capture_method](https://docs.stripe.com/api/payment-link/update.md?api-version=2026-11-18.endive#update_payment_link-payment_intent_data-capture_method) when you [update a payment link](https://docs.stripe.com/api/payment-link/update.md?api-version=2026-11-18.endive). Previously, you could only set it when you created the payment link.

## Impact

To change how we [capture funds](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method.md) for payments made through an existing payment link, update [payment_intent_data.capture_method](https://docs.stripe.com/api/payment-link/update.md?api-version=2026-11-18.endive#update_payment_link-payment_intent_data-capture_method) on that link. You no longer need to create a new payment link and replace the URL you shared with customers.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `capture_method` | Added | [PaymentLink#update.payment_intent_data](/api/payment-link/update?api-version=2026-11-18.endive#update_payment_link-payment_intent_data) |

| Field | Change | From → to |
| --- | --- | --- |
| `PaymentLink#create.payment_intent_data.capture_method` | Changed | `enum('automatic'\|'automatic_async'\|'manual') → emptyable(enum('automatic'\|'automatic_async'\|'manual'))` |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `capture_method` | Added | [PaymentLinkUpdateParams::PaymentIntentDatum](/api/payment-link/update?api-version=2026-11-18.endive#update_payment_link-payment_intent_data) |

| Field | Change | From → to |
| --- | --- | --- |
| `PaymentLinkCreateParams::PaymentIntentDatum.capture_method` | Changed | `enum('automatic'\|'automatic_async'\|'manual') → emptyable(enum('automatic'\|'automatic_async'\|'manual'))` |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `capture_method` | Added | [PaymentLinkModifyParamsPaymentIntentDatum](/api/payment-link/update?api-version=2026-11-18.endive#update_payment_link-payment_intent_data) |

| Field | Change | From → to |
| --- | --- | --- |
| `PaymentLinkCreateParamsPaymentIntentDatum.capture_method` | Changed | `enum('automatic'\|'automatic_async'\|'manual') → emptyable(enum('automatic'\|'automatic_async'\|'manual'))` |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `capture_method` | Added | [PaymentLink.update().$params.payment_intent_datum](/api/payment-link/update?api-version=2026-11-18.endive#update_payment_link-payment_intent_data) |

| Field | Change | From → to |
| --- | --- | --- |
| `PaymentLink.create().$params.payment_intent_datum.capture_method` | Changed | `enum('automatic'\|'automatic_async'\|'manual') → emptyable(enum('automatic'\|'automatic_async'\|'manual'))` |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `captureMethod` | Added | [PaymentLinkUpdateParams.payment_intent_data](/api/payment-link/update?api-version=2026-11-18.endive#update_payment_link-payment_intent_data) |

| Field | Change | From → to |
| --- | --- | --- |
| `PaymentLinkCreateParams.payment_intent_data.captureMethod` | Changed | `enum('automatic'\|'automatic_async'\|'manual') → emptyable(enum('automatic'\|'automatic_async'\|'manual'))` |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `capture_method` | Added | [PaymentLinkUpdateParams.payment_intent_data](/api/payment-link/update?api-version=2026-11-18.endive#update_payment_link-payment_intent_data) |

| Field | Change | From → to |
| --- | --- | --- |
| `PaymentLinkCreateParams.payment_intent_data.capture_method` | Changed | `enum('automatic'\|'automatic_async'\|'manual') → emptyable(enum('automatic'\|'automatic_async'\|'manual'))` |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `CaptureMethod` | Added | [PaymentLinkPaymentIntentDataParams](/api/payment-link/update?api-version=2026-11-18.endive#update_payment_link-payment_intent_data) |

| Field | Change | From → to |
| --- | --- | --- |
| `PaymentLinkPaymentIntentDataParams.CaptureMethod` | Changed | `enum('automatic'\|'automatic_async'\|'manual') → emptyable(enum('automatic'\|'automatic_async'\|'manual'))` |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `CaptureMethod` | Added | [PaymentLinkPaymentIntentDataOptions](/api/payment-link/update?api-version=2026-11-18.endive#update_payment_link-payment_intent_data) |

| Field | Change | From → to |
| --- | --- | --- |
| `PaymentLinkPaymentIntentDataOptions.CaptureMethod` | Changed | `enum('automatic'\|'automatic_async'\|'manual') → emptyable(enum('automatic'\|'automatic_async'\|'manual'))` |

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

- [Adds funding source details for Link payments on the Charge object](https://docs.stripe.com/changelog/endive/2026-11-18/adds-card-details-for-link-payments-to-the-charge-object.md)
- [Adds refund reference tracking for Bizum and UPI](https://docs.stripe.com/changelog/endive/2026-11-18/refund-destination-details-bizum-upi.md)
- [Adds support for car rental and lodging industry metadata](https://docs.stripe.com/changelog/endive/2026-11-18/car-rental-and-lodging-industry-metadata.md)
- [Adds a fingerprint property for PayPay payments](https://docs.stripe.com/changelog/endive/2026-11-18/fingerprint-property-paypay-payments.md)
