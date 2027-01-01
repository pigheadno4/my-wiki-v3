<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/link-card-funding-source-group -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the Link card funding source group to the Charge, PaymentAttemptRecord, and PaymentRecord objects

## What’s new

Adds the `funding_source_group` property to the `payment_method_details.card.wallet.link` hash on the [Charge](https://docs.stripe.com/api/charges/object.md?api-version=2026-12-16.endive#charge_object-payment_method_details-card-wallet-link-funding_source_group), [PaymentAttemptRecord](https://docs.stripe.com/api/payment-attempt-record/object.md?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-card-wallet-link-funding_source_group), and [PaymentRecord](https://docs.stripe.com/api/payment-record/object.md?api-version=2026-12-16.endive#payment_record_object-payment_method_details-card-wallet-link-funding_source_group) objects. It contains the [funding source group](https://docs.stripe.com/payments/link/link-payment-methods.md#payment-methods) for Link card payments, and is null if no group is available.

Previously, we documented this property on the `Charge` object, but it was only available as a preview feature.

## Impact

You can now use this property to [identify the Link funding source group](https://docs.stripe.com/payments/link/link-payment-methods.md#identify-the-link-brand-name-funding-source-group) and review [payment method eligibility](https://docs.stripe.com/payments/link/link-payment-methods.md#eligibility). If you used it in preview, you don’t need to change your integration. Existing permissions still apply.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `funding_source_group` | Added | [PaymentAttemptRecord.payment_method_details.card.wallet.link](/api/payment-attempt-record/object?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-card-wallet-link), [PaymentRecord.payment_method_details.card.wallet.link](/api/payment-record/object?api-version=2026-12-16.endive#payment_record_object-payment_method_details-card-wallet-link) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `funding_source_group` | Added | [PaymentAttemptRecord::PaymentMethodDetail::Card::Wallet::Link](/api/payment-attempt-record/object?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-card-wallet-link), [PaymentRecord::PaymentMethodDetail::Card::Wallet::Link](/api/payment-record/object?api-version=2026-12-16.endive#payment_record_object-payment_method_details-card-wallet-link) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `funding_source_group` | Added | [PaymentAttemptRecord.PaymentMethodDetail.Card.Wallet.Link](/api/payment-attempt-record/object?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-card-wallet-link), [PaymentRecord.PaymentMethodDetail.Card.Wallet.Link](/api/payment-record/object?api-version=2026-12-16.endive#payment_record_object-payment_method_details-card-wallet-link) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `funding_source_group` | Added | [PaymentAttemptRecord.payment_method_details.card.wallet.link](/api/payment-attempt-record/object?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-card-wallet-link), [PaymentRecord.payment_method_details.card.wallet.link](/api/payment-record/object?api-version=2026-12-16.endive#payment_record_object-payment_method_details-card-wallet-link) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `fundingSourceGroup` | Added | [PaymentAttemptRecord.payment_method_details.card.wallet.link](/api/payment-attempt-record/object?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-card-wallet-link), [PaymentRecord.payment_method_details.card.wallet.link](/api/payment-record/object?api-version=2026-12-16.endive#payment_record_object-payment_method_details-card-wallet-link) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `funding_source_group` | Added | [PaymentAttemptRecord.payment_method_details.card.wallet.link](/api/payment-attempt-record/object?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-card-wallet-link), [PaymentRecord.payment_method_details.card.wallet.link](/api/payment-record/object?api-version=2026-12-16.endive#payment_record_object-payment_method_details-card-wallet-link) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `FundingSourceGroup` | Added | [PaymentAttemptRecordPaymentMethodDetailsCardWalletLink](/api/payment-attempt-record/object?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-card-wallet-link), [PaymentRecordPaymentMethodDetailsCardWalletLink](/api/payment-record/object?api-version=2026-12-16.endive#payment_record_object-payment_method_details-card-wallet-link) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `FundingSourceGroup` | Added | [PaymentAttemptRecord.PaymentMethodDetails.Card.Wallet.Link](/api/payment-attempt-record/object?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-card-wallet-link), [PaymentRecord.PaymentMethodDetails.Card.Wallet.Link](/api/payment-record/object?api-version=2026-12-16.endive#payment_record_object-payment_method_details-card-wallet-link) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v22.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0](https://github.com/stripe/stripe-python/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.0.0](https://github.com/stripe/stripe-php/releases/tag/v24.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.0.0](https://github.com/stripe/stripe-java/releases/tag/v35.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0](https://github.com/stripe/stripe-node/releases/tag/v23.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0](https://github.com/stripe/stripe-go/releases/tag/v87.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds Arabic and Hebrew locales to hosted Checkout](https://docs.stripe.com/changelog/endive/2026-12-16/arabic-and-hebrew.md)
- [Makes us_bank_account.token parameter generally available](https://docs.stripe.com/changelog/endive/2026-12-16/bank-account-token-to-payment-method.md)
- [Adds appeal method to the Dispute object](https://docs.stripe.com/changelog/endive/2026-12-16/adds-appeal-method-to-the-dispute-object.md)
- [Adds the Klarna dispute ID to the Dispute object](https://docs.stripe.com/changelog/endive/2026-12-16/klarna-dispute-id.md)
- [Adds documented bank transfer types](https://docs.stripe.com/changelog/endive/2026-12-16/additional-ga-bank-transfer-types.md)
- [Adds Wero payment capability to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/wero-v2-accounts.md)
- [Adds support for Wero, a pan-European payment method](https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-wero-a-pan-european-payment-method.md)
