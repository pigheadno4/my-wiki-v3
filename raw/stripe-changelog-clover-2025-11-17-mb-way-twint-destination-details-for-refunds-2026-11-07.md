<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-11-17/mb-way-twint-destination-details-for-refunds -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds MB WAY and TWINT to destination details for refunds

## What’s new

You can now refund payments made using the [MB WAY](https://docs.stripe.com/payments/mb-way.md) and [TWINT](https://docs.stripe.com/payments/twint.md) payment methods. [Refunds](https://docs.stripe.com/api/refunds.md?api-version=2025-11-17.clover) now include additional details for these payment methods in [destination_details.mb_way](https://docs.stripe.com/api/refunds/object.md?api-version=2025-11-17.clover#refund_object-destination_details-mb_way) and [destination_details.twint](https://docs.stripe.com/api/refunds/object.md?api-version=2025-11-17.clover#refund_object-destination_details-twint).

When the refund is processed through MB WAY, the destination details include the [reference](https://docs.stripe.com/api/refunds/object.md?api-version=2025-11-17.clover#refund_object-destination_details-mb_way-reference) and [reference_status](https://docs.stripe.com/api/refunds/object.md?api-version=2025-11-17.clover#refund_object-destination_details-mb_way-reference_status) properties specific to MB WAY refunds.

## Impact

You can share the [MB WAY reference](https://docs.stripe.com/api/refunds/object.md?api-version=2025-11-17.clover#refund_object-destination_details-mb_way-reference) (if available) with your customer to help them trace the refund at their bank.

As of now, no specific reference is passed by TWINT.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `mb_way`, `twint` | Added | [Refund.destination_details](/api/refunds/object?api-version=2025-11-17.clover#refund_object-destination_details) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `mb_way`, `twint` | Added | [Refund::DestinationDetail](/api/refunds/object?api-version=2025-11-17.clover#refund_object-destination_details) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `mb_way`, `twint` | Added | [Refund.DestinationDetail](/api/refunds/object?api-version=2025-11-17.clover#refund_object-destination_details) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `mb_way`, `twint` | Added | [Refund.destination_details](/api/refunds/object?api-version=2025-11-17.clover#refund_object-destination_details) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `mbWay`, `twint` | Added | [Refund.destination_details](/api/refunds/object?api-version=2025-11-17.clover#refund_object-destination_details) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `mb_way`, `twint` | Added | [Refund.destination_details](/api/refunds/object?api-version=2025-11-17.clover#refund_object-destination_details) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `MbWay`, `TWINT` | Added | [RefundDestinationDetails](/api/refunds/object?api-version=2025-11-17.clover#refund_object-destination_details) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `MbWay`, `Twint` | Added | [Refund.DestinationDetails](/api/refunds/object?api-version=2025-11-17.clover#refund_object-destination_details) |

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
- [Adds Finom as a supported iDEAL issuer](https://docs.stripe.com/changelog/clover/2025-11-17/ideal-payments-finom.md)
