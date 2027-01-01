<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-03-25/adds-tempo-network-enum-for-crypto-payments -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Tempo network support for crypto payments

## What’s new

Adds support for [the Tempo blockchain](https://tempo.xyz) by adding `tempo` as a new network option to the [network](https://docs.stripe.com/api/charges/object.md?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network) property of the Charge object’s `payment_method_details.crypto` hash. This expands the available blockchain networks your customers can use when processing cryptocurrency payments through Stripe.

## Impact

The read-only [network](https://docs.stripe.com/api/charges/object.md?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network) property of the Charge object’s `payment_method_details.crypto` hash can now be `tempo` after a crypto payment completes. This value indicates that the customer chose to pay using the Tempo blockchain network.

If your integration handles crypto payments, update your code to account for the new `tempo` network value when reading payment method details.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `tempo` | Added | [Charge.payment_method_details.crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.payment_method_details.crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network), [PaymentRecord.payment_method_details.crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `tempo` | Added | [Charge.PaymentMethodDetail.Crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.PaymentMethodDetail.Crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network), [PaymentRecord.PaymentMethodDetail.Crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network) |

#### PHP

| Value | Change | Enums |
| --- | --- | --- |
| `tempo` | Added | [Charge.payment_method_details.crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.payment_method_details.crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network), [PaymentRecord.payment_method_details.crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network) |

#### Java

This change doesn’t affect the Java SDK.

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `tempo` | Added | [Charge.payment_method_details.crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.payment_method_details.crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network), [PaymentRecord.payment_method_details.crypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-network) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `tempo` | Added | [ChargePaymentMethodDetailsCrypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-Network), [PaymentAttemptRecordPaymentMethodDetailsCrypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-Network), [PaymentRecordPaymentMethodDetailsCrypto](/api/charges/object?api-version=2026-03-25.dahlia#charge_object-payment_method_details-crypto-Network) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-03-25.dahlia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
