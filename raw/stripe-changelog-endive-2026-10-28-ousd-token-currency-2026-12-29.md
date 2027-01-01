<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/ousd-token-currency -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Open USD (OUSD) as a supported token currency for crypto payments

## What’s new

Adds [Open USD (OUSD)](https://docs.stripe.com/stablecoins/ecosystem/ousd.md) as a value for the [crypto.token_currency](https://docs.stripe.com/api/charges/object.md?api-version=2026-10-28.endive#charge_object-payment_method_details-crypto-token_currency) enum on [Charges](https://docs.stripe.com/api/charges.md?api-version=2026-10-28.endive), [Payment Attempt Records](https://docs.stripe.com/api/payment-attempt-record.md?api-version=2026-10-28.endive), and [Payment Records](https://docs.stripe.com/api/payment-record.md?api-version=2026-10-28.endive).

## Impact

You can now see whether a Charge, Payment Attempt Record, or Payment Record used the `ousd` value for the [token_currency](https://docs.stripe.com/api/charges/object.md?api-version=2026-10-28.endive#charge_object-payment_method_details-crypto-token_currency).

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `ousd` | Added | [Charge.payment_method_details.crypto.token_currency](/api/charges/object?api-version=2026-10-28.endive#charge_object-payment_method_details-crypto-token_currency), [PaymentAttemptRecord.payment_method_details.crypto.token_currency](/api/payment-attempt-record/object?api-version=2026-10-28.endive#payment_attempt_record_object-payment_method_details-crypto-token_currency), [PaymentRecord.payment_method_details.crypto.token_currency](/api/payment-record/object?api-version=2026-10-28.endive#payment_record_object-payment_method_details-crypto-token_currency) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `ousd` | Added | [Charge.PaymentMethodDetail.Crypto.token_currency](/api/charges/object?api-version=2026-10-28.endive#charge_object-payment_method_details-crypto-token_currency), [PaymentAttemptRecord.PaymentMethodDetail.Crypto.token_currency](/api/payment-attempt-record/object?api-version=2026-10-28.endive#payment_attempt_record_object-payment_method_details-crypto-token_currency), [PaymentRecord.PaymentMethodDetail.Crypto.token_currency](/api/payment-record/object?api-version=2026-10-28.endive#payment_record_object-payment_method_details-crypto-token_currency) |

#### PHP

| Value | Change | Enums |
| --- | --- | --- |
| `ousd` | Added | [Charge.payment_method_details.crypto.token_currency](/api/charges/object?api-version=2026-10-28.endive#charge_object-payment_method_details-crypto-token_currency), [PaymentAttemptRecord.payment_method_details.crypto.token_currency](/api/payment-attempt-record/object?api-version=2026-10-28.endive#payment_attempt_record_object-payment_method_details-crypto-token_currency), [PaymentRecord.payment_method_details.crypto.token_currency](/api/payment-record/object?api-version=2026-10-28.endive#payment_record_object-payment_method_details-crypto-token_currency) |

#### Java

This change doesn’t affect the Java SDK.

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `ousd` | Added | [Charge.payment_method_details.crypto.token_currency](/api/charges/object?api-version=2026-10-28.endive#charge_object-payment_method_details-crypto-token_currency), [PaymentAttemptRecord.payment_method_details.crypto.token_currency](/api/payment-attempt-record/object?api-version=2026-10-28.endive#payment_attempt_record_object-payment_method_details-crypto-token_currency), [PaymentRecord.payment_method_details.crypto.token_currency](/api/payment-record/object?api-version=2026-10-28.endive#payment_record_object-payment_method_details-crypto-token_currency) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `ousd` | Added | [ChargePaymentMethodDetailsCrypto.TokenCurrency](/api/charges/object?api-version=2026-10-28.endive#charge_object-payment_method_details-crypto-TokenCurrency), [PaymentAttemptRecordPaymentMethodDetailsCrypto.TokenCurrency](/api/payment-attempt-record/object?api-version=2026-10-28.endive#payment_attempt_record_object-payment_method_details-crypto-TokenCurrency), [PaymentRecordPaymentMethodDetailsCrypto.TokenCurrency](/api/payment-record/object?api-version=2026-10-28.endive#payment_record_object-payment_method_details-crypto-TokenCurrency) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-10-28.endive`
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

- [Adds payment intent data configuration when updating Checkout Sessions](https://docs.stripe.com/changelog/endive/2026-10-28/adds-payment-intent-data-configuration-when-updating-checkout-sessions.md)
- [Adds support for requesting Scalapay Payment Links](https://docs.stripe.com/changelog/endive/2026-10-28/scalapay-payment-method-support-payment-links.md)
- [Adds the evidence submission method property to Disputes](https://docs.stripe.com/changelog/endive/2026-10-28/evidence-submission-method-property-disputes.md)
- [Adds the ability to specify the intended submission method for Disputes](https://docs.stripe.com/changelog/endive/2026-10-28/adds-intended-submission-method-for-disputes.md)
- [Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions](https://docs.stripe.com/changelog/endive/2026-10-28/invoice-settings-parameters-checkout-sessions-payment-links-subscriptions.md)
- [Adds support for submitting evidence to appeal dispute decisions](https://docs.stripe.com/changelog/endive/2026-10-28/evidence-submission-appeal-dispute-decisions.md)
- [Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay](https://docs.stripe.com/changelog/endive/2026-10-28/refund-reference-klarna-paypal-afterpay.md)
- [Adds support for specifying card-on-file usage when saving or charging cards](https://docs.stripe.com/changelog/endive/2026-10-28/card-on-file-usage-indicators-support.md)
- [Adds RTP and FedNow as US bank transfer network types for cash balance transactions](https://docs.stripe.com/changelog/endive/2026-10-28/rtp-fednow-support-us-bank-transfer-network-types.md)
- [Adds webhook events and error messages for the Standalone 3DS API](https://docs.stripe.com/changelog/endive/2026-10-28/standalone-3ds-error-messages-and-webhook-events.md)
- [Adds validation for Smart Disputes availability when submitting a dispute](https://docs.stripe.com/changelog/endive/2026-10-28/smart-disputes-availability-validation.md)
