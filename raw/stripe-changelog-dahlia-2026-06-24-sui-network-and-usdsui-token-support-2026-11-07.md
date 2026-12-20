<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-06-24/sui-network-and-usdsui-token-support -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for the Sui network and USDsui token for crypto payments

## What’s new

Adds `sui` as a new value for [payment_method_details.crypto.network](https://docs.stripe.com/api/charges/object.md?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-network) and `usdsui` as a new value for [payment_method_details.crypto.token_currency](https://docs.stripe.com/api/charges/object.md?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-token_currency) on [Charge](https://docs.stripe.com/api/charges/object.md?api-version=2026-06-24.dahlia), [PaymentAttemptRecord](https://docs.stripe.com/api/payment-attempt-record/object.md?api-version=2026-06-24.dahlia), and [PaymentRecord](https://docs.stripe.com/api/payment-record/object.md?api-version=2026-06-24.dahlia) objects.

## Impact

Your customers can now use the Sui network or the USDsui token to complete crypto payments.

## Changes

#### REST API

| Values | Change | Enums |
| --- | --- | --- |
| `sui` | Added | [Charge.payment_method_details.crypto.network](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.payment_method_details.crypto.network](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-network), [PaymentRecord.payment_method_details.crypto.network](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-network) |
| `usdsui` | Added | [Charge.payment_method_details.crypto.token_currency](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-token_currency), [PaymentAttemptRecord.payment_method_details.crypto.token_currency](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-token_currency), [PaymentRecord.payment_method_details.crypto.token_currency](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-token_currency) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Values | Change | Enums |
| --- | --- | --- |
| `sui` | Added | [Charge.PaymentMethodDetail.Crypto.network](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.PaymentMethodDetail.Crypto.network](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-network), [PaymentRecord.PaymentMethodDetail.Crypto.network](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-network) |
| `usdsui` | Added | [Charge.PaymentMethodDetail.Crypto.token_currency](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-token_currency), [PaymentAttemptRecord.PaymentMethodDetail.Crypto.token_currency](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-token_currency), [PaymentRecord.PaymentMethodDetail.Crypto.token_currency](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-token_currency) |

#### PHP

| Values | Change | Enums |
| --- | --- | --- |
| `sui` | Added | [Charge.payment_method_details.crypto.network](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.payment_method_details.crypto.network](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-network), [PaymentRecord.payment_method_details.crypto.network](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-network) |
| `usdsui` | Added | [Charge.payment_method_details.crypto.token_currency](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-token_currency), [PaymentAttemptRecord.payment_method_details.crypto.token_currency](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-token_currency), [PaymentRecord.payment_method_details.crypto.token_currency](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-token_currency) |

#### Java

This change doesn’t affect the Java SDK.

#### Node.js

| Values | Change | Enums |
| --- | --- | --- |
| `sui` | Added | [Charge.payment_method_details.crypto.network](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-network), [PaymentAttemptRecord.payment_method_details.crypto.network](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-network), [PaymentRecord.payment_method_details.crypto.network](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-network) |
| `usdsui` | Added | [Charge.payment_method_details.crypto.token_currency](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-token_currency), [PaymentAttemptRecord.payment_method_details.crypto.token_currency](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-token_currency), [PaymentRecord.payment_method_details.crypto.token_currency](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-token_currency) |

#### Go

| Values | Change | Enums |
| --- | --- | --- |
| `sui` | Added | [ChargePaymentMethodDetailsCrypto.Network](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-Network), [PaymentAttemptRecordPaymentMethodDetailsCrypto.Network](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-Network), [PaymentRecordPaymentMethodDetailsCrypto.Network](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-Network) |
| `usdsui` | Added | [ChargePaymentMethodDetailsCrypto.TokenCurrency](/api/charges/object?api-version=2026-06-24.dahlia#charge_object-payment_method_details-crypto-TokenCurrency), [PaymentAttemptRecordPaymentMethodDetailsCrypto.TokenCurrency](/api/payment-attempt-record/object?api-version=2026-06-24.dahlia#payment_attempt_record_object-payment_method_details-crypto-TokenCurrency), [PaymentRecordPaymentMethodDetailsCrypto.TokenCurrency](/api/payment-record/object?api-version=2026-06-24.dahlia#payment_record_object-payment_method_details-crypto-TokenCurrency) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-06-24.dahlia`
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

## Related changes

- [Adds buyer ID support for Bizum payments](https://docs.stripe.com/changelog/dahlia/2026-06-24/bizum-payments-buyer-id.md)
- [Enables manual capture for Sunbit payments](https://docs.stripe.com/changelog/dahlia/2026-06-24/enables-manual-capture-for-sunbit-payments.md)
- [Adds buyer ID support for BLIK payments](https://docs.stripe.com/changelog/dahlia/2026-06-24/blik-payments-buyer-id.md)
- [Adds a fingerprint to Pix payment method details](https://docs.stripe.com/changelog/dahlia/2026-06-24/pix-fingerprint-payment-method-details.md)
- [Adds transaction link ID to card payment method details for Mastercard and Maestro transactions](https://docs.stripe.com/changelog/dahlia/2026-06-24/card-payment-method-details-transaction-link-id.md)
- [Adds payment method options for Sunbit in Checkout Sessions](https://docs.stripe.com/changelog/dahlia/2026-06-24/sunbit-checkout-pmo.md)
- [Adds support for Mastercard compliance disputes](https://docs.stripe.com/changelog/dahlia/2026-06-24/mastercard-compliance-disputes.md)
- [Adds support for recurring payments with Satispay](https://docs.stripe.com/changelog/dahlia/2026-06-24/satispay-recurring-payments.md)
