<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/adds-payment-record-support-for-refunds-in-public-preview -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds PaymentRecord support to Refunds

## What’s new

Adds a [payment_record](https://docs.stripe.com/api/refunds/object.md?api-version=2026-12-16.preview#refund_object-payment_record) property to the [Refund](https://docs.stripe.com/api/refunds/object.md?api-version=2026-12-16.preview) object. It contains the ID of the refunded payment’s [Payment Record](https://docs.stripe.com/payments/payment-records.md), or null if there isn’t one. You can expand it.

You can also pass a Payment Record ID in [payment_record](https://docs.stripe.com/api/refunds/create.md?api-version=2026-12-16.preview#create_refund-payment_record) to create a Refund, or filter on [payment_record](https://docs.stripe.com/api/refunds/list.md?api-version=2026-12-16.preview#list_refunds-payment_record) when listing Refunds.

You can’t create a refund for manually reported payments made outside of Stripe by passing the Payment Record ID. Record those refunds by [reporting a refund](https://docs.stripe.com/api/payment-record/report-refund/report.md?api-version=2026-12-16.preview) on the Payment Record.

These changes are available only to accounts with access to the [Off-Session Payments API](https://docs.stripe.com/payments/off-session-payments.md) or [Orchestration](https://docs.stripe.com/payments/orchestration.md). Using the preview API version alone doesn’t enable them.

## Impact

If you have access to the [Off-Session Payments API](https://docs.stripe.com/payments/off-session-payments.md) or [Orchestration](https://docs.stripe.com/payments/orchestration.md), you can refund and reconcile payments by Payment Record without storing a separate PaymentIntent or Charge ID. Without this access, requests that pass `payment_record` return a `parameter_unknown` error, and Refund objects don’t include the `payment_record` property.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `payment_record` | Added | [Refund](/api/refunds/object?api-version=2026-12-16.preview#refund_object), [Refund#create](/api/refunds/create?api-version=2026-12-16.preview#create_refund), [Refund#list](/api/refunds/list?api-version=2026-12-16.preview#list_refunds) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `payment_record` | Added | [Refund](/api/refunds/object?api-version=2026-12-16.preview#refund_object), [RefundCreateParams](/api/refunds/create?api-version=2026-12-16.preview#create_refund), [RefundListParams](/api/refunds/list?api-version=2026-12-16.preview#list_refunds) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `payment_record` | Added | [Refund](/api/refunds/object?api-version=2026-12-16.preview#refund_object), [RefundCreateParams](/api/refunds/create?api-version=2026-12-16.preview#create_refund), [RefundListParams](/api/refunds/list?api-version=2026-12-16.preview#list_refunds) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `payment_record` | Added | [Refund](/api/refunds/object?api-version=2026-12-16.preview#refund_object), [Refund.all().$params](/api/refunds/list?api-version=2026-12-16.preview#list_refunds), [Refund.create().$params](/api/refunds/create?api-version=2026-12-16.preview#create_refund) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `paymentRecord` | Added | [Refund](/api/refunds/object?api-version=2026-12-16.preview#refund_object), [RefundCreateParams](/api/refunds/create?api-version=2026-12-16.preview#create_refund), [RefundListParams](/api/refunds/list?api-version=2026-12-16.preview#list_refunds) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `payment_record` | Added | [Refund](/api/refunds/object?api-version=2026-12-16.preview#refund_object), [RefundCreateParams](/api/refunds/create?api-version=2026-12-16.preview#create_refund), [RefundListParams](/api/refunds/list?api-version=2026-12-16.preview#list_refunds) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `PaymentRecord` | Added | [Refund](/api/refunds/object?api-version=2026-12-16.preview#refund_object), [RefundListParams](/api/refunds/list?api-version=2026-12-16.preview#list_refunds), [RefundParams](/api/refunds/create?api-version=2026-12-16.preview#create_refund) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `PaymentRecord` | Added | [Refund](/api/refunds/object?api-version=2026-12-16.preview#refund_object), [RefundCreateOptions](/api/refunds/create?api-version=2026-12-16.preview#create_refund), [RefundListOptions](/api/refunds/list?api-version=2026-12-16.preview#list_refunds) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.1.0-beta.2](https://github.com/stripe/stripe-ruby/releases/tag/v22.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.3.0b2](https://github.com/stripe/stripe-python/releases/tag/v17.3.0b2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.1.0-beta.2](https://github.com/stripe/stripe-php/releases/tag/v24.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.1.0-beta.2](https://github.com/stripe/stripe-java/releases/tag/v35.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.5.0-beta.2](https://github.com/stripe/stripe-node/releases/tag/v23.5.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.4.0-beta.2](https://github.com/stripe/stripe-go/releases/tag/v87.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.4.0-beta.2](https://github.com/stripe/stripe-dotnet/releases/tag/v53.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds balance transaction references to payment records](https://docs.stripe.com/changelog/endive/2026-12-16/balance-transactions-on-payment-records.md)
- [Adds the Off Session Payments v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/adds-off-session-payments-resource-in-api-v2-public-preview.md)
- [Adds support for account funding transactions on PaymentIntents](https://docs.stripe.com/changelog/endive/2026-12-16/account-funding-transactions-on-payment-intents.md)
- [Adds external network token support for card payments](https://docs.stripe.com/changelog/endive/2026-12-16/opens-external-network-token-support-for-card-payments-to-public-preview.md)
- [Adds failure details to payment records and payment attempt records](https://docs.stripe.com/changelog/endive/2026-12-16/payment-record-failure-details.md)
