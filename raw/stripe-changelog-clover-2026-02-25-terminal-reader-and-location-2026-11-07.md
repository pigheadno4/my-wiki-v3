<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-02-25/terminal-reader-and-location -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Terminal reader and location to payment method details

## What’s new

Adds support for retrieving the Terminal [reader](https://docs.stripe.com/api/charges/object.md?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present-reader) and [location](https://docs.stripe.com/api/charges/object.md?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present-location) associated with [card present](https://docs.stripe.com/api/charges/object.md?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present) and [Interac present](https://docs.stripe.com/api/charges/object.md?api-version=2026-02-25.clover#charge_object-payment_method_details-interac_present) charges.

## Impact

You can now access the Terminal reader and location related to a card present or Interac present transaction.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `location`, `reader` | Added | [Charge.payment_method_details.card_present](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present), [Charge.payment_method_details.interac_present](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-interac_present), [ConfirmationToken.payment_method_preview.card.generated_from.payment_method_details.card_present](/api/confirmation_tokens/object?api-version=2026-02-25.clover#confirmation_token_object-payment_method_preview-card-generated_from-payment_method_details-card_present), [PaymentAttemptRecord.payment_method_details.card_present](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-card_present), [PaymentAttemptRecord.payment_method_details.interac_present](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-interac_present), [PaymentMethod.card.generated_from.payment_method_details.card_present](/api/payment_methods/object?api-version=2026-02-25.clover#payment_method_object-card-generated_from-payment_method_details-card_present), [PaymentRecord.payment_method_details.card_present](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-card_present), [PaymentRecord.payment_method_details.interac_present](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-interac_present) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `location`, `reader` | Added | [Charge::PaymentMethodDetail::CardPresent](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present), [Charge::PaymentMethodDetail::InteracPresent](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-interac_present), [ConfirmationToken::PaymentMethodPreview::Card::GeneratedFrom::PaymentMethodDetail::CardPresent](/api/confirmation_tokens/object?api-version=2026-02-25.clover#confirmation_token_object-payment_method_preview-card-generated_from-payment_method_details-card_present), [PaymentAttemptRecord::PaymentMethodDetail::CardPresent](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-card_present), [PaymentAttemptRecord::PaymentMethodDetail::InteracPresent](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-interac_present), [PaymentMethod::Card::GeneratedFrom::PaymentMethodDetail::CardPresent](/api/payment_methods/object?api-version=2026-02-25.clover#payment_method_object-card-generated_from-payment_method_details-card_present), [PaymentRecord::PaymentMethodDetail::CardPresent](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-card_present), [PaymentRecord::PaymentMethodDetail::InteracPresent](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-interac_present) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `location`, `reader` | Added | [Charge.PaymentMethodDetail.CardPresent](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present), [Charge.PaymentMethodDetail.InteracPresent](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-interac_present), [ConfirmationToken.PaymentMethodPreview.Card.GeneratedFrom.PaymentMethodDetail.CardPresent](/api/confirmation_tokens/object?api-version=2026-02-25.clover#confirmation_token_object-payment_method_preview-card-generated_from-payment_method_details-card_present), [PaymentAttemptRecord.PaymentMethodDetail.CardPresent](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-card_present), [PaymentAttemptRecord.PaymentMethodDetail.InteracPresent](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-interac_present), [PaymentMethod.Card.GeneratedFrom.PaymentMethodDetail.CardPresent](/api/payment_methods/object?api-version=2026-02-25.clover#payment_method_object-card-generated_from-payment_method_details-card_present), [PaymentRecord.PaymentMethodDetail.CardPresent](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-card_present), [PaymentRecord.PaymentMethodDetail.InteracPresent](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-interac_present) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `location`, `reader` | Added | [Charge.payment_method_details.card_present](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present), [Charge.payment_method_details.interac_present](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-interac_present), [ConfirmationToken.payment_method_preview.card.generated_from.payment_method_details.card_present](/api/confirmation_tokens/object?api-version=2026-02-25.clover#confirmation_token_object-payment_method_preview-card-generated_from-payment_method_details-card_present), [PaymentAttemptRecord.payment_method_details.card_present](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-card_present), [PaymentAttemptRecord.payment_method_details.interac_present](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-interac_present), [PaymentMethod.card.generated_from.payment_method_details.card_present](/api/payment_methods/object?api-version=2026-02-25.clover#payment_method_object-card-generated_from-payment_method_details-card_present), [PaymentRecord.payment_method_details.card_present](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-card_present), [PaymentRecord.payment_method_details.interac_present](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-interac_present) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `location`, `reader` | Added | [Charge.payment_method_details.card_present](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present), [Charge.payment_method_details.interac_present](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-interac_present), [ConfirmationToken.payment_method_preview.card.generated_from.payment_method_details.card_present](/api/confirmation_tokens/object?api-version=2026-02-25.clover#confirmation_token_object-payment_method_preview-card-generated_from-payment_method_details-card_present), [PaymentAttemptRecord.payment_method_details.card_present](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-card_present), [PaymentAttemptRecord.payment_method_details.interac_present](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-interac_present), [PaymentMethod.card.generated_from.payment_method_details.card_present](/api/payment_methods/object?api-version=2026-02-25.clover#payment_method_object-card-generated_from-payment_method_details-card_present), [PaymentRecord.payment_method_details.card_present](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-card_present), [PaymentRecord.payment_method_details.interac_present](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-interac_present) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `location`, `reader` | Added | [Charge.payment_method_details.card_present](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present), [Charge.payment_method_details.interac_present](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-interac_present), [ConfirmationToken.payment_method_preview.card.generated_from.payment_method_details.card_present](/api/confirmation_tokens/object?api-version=2026-02-25.clover#confirmation_token_object-payment_method_preview-card-generated_from-payment_method_details-card_present), [PaymentAttemptRecord.payment_method_details.card_present](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-card_present), [PaymentAttemptRecord.payment_method_details.interac_present](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-interac_present), [PaymentMethod.card.generated_from.payment_method_details.card_present](/api/payment_methods/object?api-version=2026-02-25.clover#payment_method_object-card-generated_from-payment_method_details-card_present), [PaymentRecord.payment_method_details.card_present](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-card_present), [PaymentRecord.payment_method_details.interac_present](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-interac_present) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Location`, `Reader` | Added | [ChargePaymentMethodDetailsCardPresent](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present), [ChargePaymentMethodDetailsInteracPresent](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-interac_present), [ConfirmationTokenPaymentMethodPreviewCardGeneratedFromPaymentMethodDetailsCardPresent](/api/confirmation_tokens/object?api-version=2026-02-25.clover#confirmation_token_object-payment_method_preview-card-generated_from-payment_method_details-card_present), [PaymentAttemptRecordPaymentMethodDetailsCardPresent](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-card_present), [PaymentAttemptRecordPaymentMethodDetailsInteracPresent](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-interac_present), [PaymentMethodCardGeneratedFromPaymentMethodDetailsCardPresent](/api/payment_methods/object?api-version=2026-02-25.clover#payment_method_object-card-generated_from-payment_method_details-card_present), [PaymentRecordPaymentMethodDetailsCardPresent](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-card_present), [PaymentRecordPaymentMethodDetailsInteracPresent](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-interac_present) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Location`, `Reader` | Added | [Charge.PaymentMethodDetails.CardPresent](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-card_present), [Charge.PaymentMethodDetails.InteracPresent](/api/charges/object?api-version=2026-02-25.clover#charge_object-payment_method_details-interac_present), [ConfirmationToken.PaymentMethodPreview.Card.GeneratedFrom.PaymentMethodDetails.CardPresent](/api/confirmation_tokens/object?api-version=2026-02-25.clover#confirmation_token_object-payment_method_preview-card-generated_from-payment_method_details-card_present), [PaymentAttemptRecord.PaymentMethodDetails.CardPresent](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-card_present), [PaymentAttemptRecord.PaymentMethodDetails.InteracPresent](/api/payment-attempt-record/object?api-version=2026-02-25.clover#payment_attempt_record_object-payment_method_details-interac_present), [PaymentMethod.Card.GeneratedFrom.PaymentMethodDetails.CardPresent](/api/payment_methods/object?api-version=2026-02-25.clover#payment_method_object-card-generated_from-payment_method_details-card_present), [PaymentRecord.PaymentMethodDetails.CardPresent](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-card_present), [PaymentRecord.PaymentMethodDetails.InteracPresent](/api/payment-record/object?api-version=2026-02-25.clover#payment_record_object-payment_method_details-interac_present) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-02-25.clover`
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

- [Adds the ability to manage cellular connectivity settings for Terminal readers](https://docs.stripe.com/changelog/clover/2026-02-25/terminal-cellular-configuration.md)
- [Adds support for uploading Terminal Wi-Fi certificates and private keys](https://docs.stripe.com/changelog/clover/2026-02-25/terminal-wifi-certificates-and-private-keys.md)
- [Adds support for the Stripe Reader S710](https://docs.stripe.com/changelog/clover/2026-02-25/stripe-reader-s710.md)
