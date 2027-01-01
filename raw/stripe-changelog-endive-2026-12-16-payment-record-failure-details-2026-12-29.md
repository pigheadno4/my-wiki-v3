<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/payment-record-failure-details -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds failure details to payment records and payment attempt records

## What’s new

Adds [failure_details](https://docs.stripe.com/api/payment-attempt-record/object.md?api-version=2026-12-16.preview#payment_attempt_record_object-failure_details) to the `PaymentAttemptRecord` object so you can see why a payment attempt failed. The `PaymentRecord` object also includes [failure_details](https://docs.stripe.com/api/payment-record/object.md?api-version=2026-12-16.preview#payment_record_object-failure_details), which reflects its latest payment attempt. If an attempt didn’t fail, `failure_details` is null or omitted.

`failure_details` contains the following properties:

- `code`: The Stripe error code, such as `card_declined`.
- `message`: A message that describes the failure.
- `type`: The failure type, such as `authorization_failed` or `capture_failed`, when available.
- `decline_code`: The Stripe decline code, such as `insufficient_funds`, when available. It’s usually present for card declines, but not always.

## Impact

Use `failure_details` to find out why individual payment attempts failed, including attempts made through the [Off-Session Payments API](https://docs.stripe.com/payments/off-session-payments.md). `failure_details.code` is the primary failure reason, and `failure_details.decline_code` provides more detail when available. Each `PaymentAttemptRecord` keeps its own `failure_details`, so an earlier failed attempt still reports its failure after a later attempt succeeds.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `failure_details` | Added | [PaymentAttemptRecord](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object), [PaymentRecord](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failure_details` | Added | [PaymentAttemptRecord](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object), [PaymentRecord](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failure_details` | Added | [PaymentAttemptRecord](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object), [PaymentRecord](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failure_details` | Added | [PaymentAttemptRecord](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object), [PaymentRecord](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failureDetails` | Added | [PaymentAttemptRecord](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object), [PaymentRecord](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failure_details` | Added | [PaymentAttemptRecord](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object), [PaymentRecord](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `FailureDetails` | Added | [PaymentAttemptRecord](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object), [PaymentRecord](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `FailureDetails` | Added | [PaymentAttemptRecord](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object), [PaymentRecord](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object) |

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
- [Adds PaymentRecord support to Refunds](https://docs.stripe.com/changelog/endive/2026-12-16/adds-payment-record-support-for-refunds-in-public-preview.md)
- [Adds external network token support for card payments](https://docs.stripe.com/changelog/endive/2026-12-16/opens-external-network-token-support-for-card-payments-to-public-preview.md)
