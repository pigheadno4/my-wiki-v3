<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/pix-payment-details-qr-code-preview-removal -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Makes Pix bank transaction and QR code properties generally available

## What’s new

Makes the following Pix properties for bank transaction IDs and QR code details generally available. They’re always present for Pix payments.

- Charges:
  - [payment_method_details.pix.bank_transaction_id](https://docs.stripe.com/api/charges/object.md?api-version=2026-12-16.endive#charge_object-payment_method_details-pix-bank_transaction_id)
- Payment Attempt Records:
  - [payment_method_details.pix.bank_transaction_id](https://docs.stripe.com/api/payment-attempt-record/object.md?api-version=2026-12-16.endive#payment_attempt_record_object-payment_method_details-pix-bank_transaction_id)
- Payment Intents:
  - [next_action.pix_display_qr_code](https://docs.stripe.com/api/payment_intents/object.md?api-version=2026-12-16.endive#payment_intent_object-next_action-pix_display_qr_code), containing `data`, `expires_at`, `hosted_instructions_url`, `image_url_png`, and `image_url_svg`
- Payment Records:
  - [payment_method_details.pix.bank_transaction_id](https://docs.stripe.com/api/payment-record/object.md?api-version=2026-12-16.endive#payment_record_object-payment_method_details-pix-bank_transaction_id)

## Impact

If you already use these properties in preview, you don’t need to change your integration. In the Ruby, Python, PHP, and Node.js SDKs, the type definitions for these properties are no longer optional, so you don’t need to check whether one of them exists before you read it.

## Changes

#### REST API

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge.payment_method_details.pix.bank_transaction_id`, `PaymentAttemptRecord.payment_method_details.pix.bank_transaction_id`, `PaymentIntent.next_action.pix_display_qr_code.data`, `PaymentIntent.next_action.pix_display_qr_code.expires_at`, `PaymentIntent.next_action.pix_display_qr_code.hosted_instructions_url`, `PaymentIntent.next_action.pix_display_qr_code.image_url_png`, `PaymentIntent.next_action.pix_display_qr_code.image_url_svg`, `PaymentRecord.payment_method_details.pix.bank_transaction_id` | Changed | `optional → required` |

#### Ruby

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge::PaymentMethodDetail::Pix.bank_transaction_id`, `PaymentAttemptRecord::PaymentMethodDetail::Pix.bank_transaction_id`, `PaymentIntent::NextAction::PixDisplayQrCode.data`, `PaymentIntent::NextAction::PixDisplayQrCode.expires_at`, `PaymentIntent::NextAction::PixDisplayQrCode.hosted_instructions_url`, `PaymentIntent::NextAction::PixDisplayQrCode.image_url_png`, `PaymentIntent::NextAction::PixDisplayQrCode.image_url_svg`, `PaymentRecord::PaymentMethodDetail::Pix.bank_transaction_id` | Changed | `optional → required` |

#### Python

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge.PaymentMethodDetail.Pix.bank_transaction_id`, `PaymentAttemptRecord.PaymentMethodDetail.Pix.bank_transaction_id`, `PaymentIntent.NextAction.PixDisplayQrCode.data`, `PaymentIntent.NextAction.PixDisplayQrCode.expires_at`, `PaymentIntent.NextAction.PixDisplayQrCode.hosted_instructions_url`, `PaymentIntent.NextAction.PixDisplayQrCode.image_url_png`, `PaymentIntent.NextAction.PixDisplayQrCode.image_url_svg`, `PaymentRecord.PaymentMethodDetail.Pix.bank_transaction_id` | Changed | `optional → required` |

#### PHP

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge.payment_method_details.pix.bank_transaction_id`, `PaymentAttemptRecord.payment_method_details.pix.bank_transaction_id`, `PaymentIntent.next_action.pix_display_qr_code.data`, `PaymentIntent.next_action.pix_display_qr_code.expires_at`, `PaymentIntent.next_action.pix_display_qr_code.hosted_instructions_url`, `PaymentIntent.next_action.pix_display_qr_code.image_url_png`, `PaymentIntent.next_action.pix_display_qr_code.image_url_svg`, `PaymentRecord.payment_method_details.pix.bank_transaction_id` | Changed | `optional → required` |

#### Java

This change doesn’t affect the Java SDK.

#### Node.js

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge.payment_method_details.pix.bank_transaction_id`, `PaymentAttemptRecord.payment_method_details.pix.bank_transaction_id`, `PaymentIntent.next_action.pix_display_qr_code.data`, `PaymentIntent.next_action.pix_display_qr_code.expires_at`, `PaymentIntent.next_action.pix_display_qr_code.hosted_instructions_url`, `PaymentIntent.next_action.pix_display_qr_code.image_url_png`, `PaymentIntent.next_action.pix_display_qr_code.image_url_svg`, `PaymentRecord.payment_method_details.pix.bank_transaction_id` | Changed | `optional → required` |

#### Go

This change doesn’t affect the Go SDK.

#### .NET

This change doesn’t affect the .NET SDK.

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
