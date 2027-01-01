<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/adds-tron-as-a-supported-network-for-stablecoin-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Tron as a supported network for stablecoin payments

## What’s new

Adds Tron as a new value for the [network](https://docs.stripe.com/api/payment_methods/object.md?api-version=2026-11-18.endive#payment_method_object-crypto) property on the crypto payment method. This expands the set of blockchain networks available for USDT [stablecoin payments](https://docs.stripe.com/payments/stablecoin-payments.md) to include Tron, alongside existing networks such as Ethereum, Solana, and others. The `tron` value appears in the [payment_method_details](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive#charge_object-payment_method_details) on the Charge object after a successful crypto payment over the Tron network.

## Impact

If your integration reads the `network` property on crypto payment method details, you can now encounter the new `tron` value. Update any code that checks for specific network values to handle `tron` appropriately.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `tron` | Added | [Charge.payment_method_details.crypto.network](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.payment_method_details.crypto.network](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-crypto-network), [PaymentRecord.payment_method_details.crypto.network](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-crypto-network) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `tron` | Added | [Charge.PaymentMethodDetail.Crypto.network](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.PaymentMethodDetail.Crypto.network](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-crypto-network), [PaymentRecord.PaymentMethodDetail.Crypto.network](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-crypto-network) |

#### PHP

| Value | Change | Enums |
| --- | --- | --- |
| `tron` | Added | [Charge.payment_method_details.crypto.network](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.payment_method_details.crypto.network](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-crypto-network), [PaymentRecord.payment_method_details.crypto.network](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-crypto-network) |

#### Java

This change doesn’t affect the Java SDK.

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `tron` | Added | [Charge.payment_method_details.crypto.network](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.payment_method_details.crypto.network](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-crypto-network), [PaymentRecord.payment_method_details.crypto.network](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-crypto-network) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `tron` | Added | [ChargePaymentMethodDetailsCrypto.Network](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-crypto-Network), [PaymentAttemptRecordPaymentMethodDetailsCrypto.Network](/api/payment-attempt-record/object?api-version=2026-11-18.endive#payment_attempt_record_object-payment_method_details-crypto-Network), [PaymentRecordPaymentMethodDetailsCrypto.Network](/api/payment-record/object?api-version=2026-11-18.endive#payment_record_object-payment_method_details-crypto-Network) |

#### .NET

This change doesn’t affect the .NET SDK.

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
