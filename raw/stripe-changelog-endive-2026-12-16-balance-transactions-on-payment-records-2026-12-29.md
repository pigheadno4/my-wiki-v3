<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/balance-transactions-on-payment-records -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds balance transaction references to payment records

## What’s new

Adds [processor_details.stripe.derived_balance_transactions](https://docs.stripe.com/api/payment-record/object.md?api-version=2026-12-16.preview#payment_record_object-processor_details-stripe-derived_balance_transactions) to `PaymentRecord` and `PaymentAttemptRecord` objects in public preview. This property contains an array of `BalanceTransaction` IDs with no guaranteed order.

A `PaymentRecord` contains references for its latest attempt. Earlier `PaymentAttemptRecord` objects retain references for their own attempts. For bank debits, references can appear at submission. For asynchronous captures, they can appear after the initial success response. Historical payments might have an empty array if Stripe hasn’t populated the references.

## Impact

You can now use the [Payment Records API](https://docs.stripe.com/payments/payment-records.md) to find balance transactions for reconciliation without first retrieving the associated `Charge`. Use each ID to [retrieve a balance transaction](https://docs.stripe.com/api/balance_transactions/retrieve.md?api-version=2026-12-16.preview) and access its fees and funds availability.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `stripe` | Added | [PaymentAttemptRecord.processor_details](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object-processor_details), [PaymentRecord.processor_details](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object-processor_details) |

| Fields | Change | From → to |
| --- | --- | --- |
| `PaymentAttemptRecord.processor_details.type`, `PaymentRecord.processor_details.type` | Changed | `literal('custom') → enum('custom'\|'stripe')` |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripe` | Added | [PaymentAttemptRecord::ProcessorDetail](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object-processor_details), [PaymentRecord::ProcessorDetail](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object-processor_details) |

| Fields | Change | From → to |
| --- | --- | --- |
| `PaymentAttemptRecord::ProcessorDetail.type`, `PaymentRecord::ProcessorDetail.type` | Changed | `literal('custom') → enum('custom'\|'stripe')` |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripe` | Added | [PaymentAttemptRecord.ProcessorDetail](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object-processor_details), [PaymentRecord.ProcessorDetail](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object-processor_details) |

| Fields | Change | From → to |
| --- | --- | --- |
| `PaymentAttemptRecord.ProcessorDetail.type`, `PaymentRecord.ProcessorDetail.type` | Changed | `literal('custom') → enum('custom'\|'stripe')` |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripe` | Added | [PaymentAttemptRecord.processor_details](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object-processor_details), [PaymentRecord.processor_details](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object-processor_details) |

| Fields | Change | From → to |
| --- | --- | --- |
| `PaymentAttemptRecord.processor_details.type`, `PaymentRecord.processor_details.type` | Changed | `literal('custom') → enum('custom'\|'stripe')` |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripe` | Added | [PaymentAttemptRecord.processor_details](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object-processor_details), [PaymentRecord.processor_details](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object-processor_details) |

| Fields | Change | From → to |
| --- | --- | --- |
| `PaymentAttemptRecord.processor_details.type`, `PaymentRecord.processor_details.type` | Changed | `literal('custom') → enum('custom'\|'stripe')` |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripe` | Added | [PaymentAttemptRecord.processor_details](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object-processor_details), [PaymentRecord.processor_details](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object-processor_details) |

| Fields | Change | From → to |
| --- | --- | --- |
| `PaymentAttemptRecord.processor_details.type`, `PaymentRecord.processor_details.type` | Changed | `literal('custom') → enum('custom'\|'stripe')` |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Stripe` | Added | [PaymentAttemptRecordProcessorDetails](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object-processor_details), [PaymentRecordProcessorDetails](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object-processor_details) |

| Fields | Change | From → to |
| --- | --- | --- |
| `PaymentAttemptRecordProcessorDetails.Type`, `PaymentRecordProcessorDetails.Type` | Changed | `literal('custom') → enum('custom'\|'stripe')` |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Stripe` | Added | [PaymentAttemptRecord.ProcessorDetails](/api/payment-attempt-record/object?api-version=2026-12-16.preview#payment_attempt_record_object-processor_details), [PaymentRecord.ProcessorDetails](/api/payment-record/object?api-version=2026-12-16.preview#payment_record_object-processor_details) |

| Fields | Change | From → to |
| --- | --- | --- |
| `PaymentAttemptRecord.ProcessorDetails.Type`, `PaymentRecord.ProcessorDetails.Type` | Changed | `literal('custom') → enum('custom'\|'stripe')` |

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

- [Adds the Off Session Payments v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/adds-off-session-payments-resource-in-api-v2-public-preview.md)
- [Adds support for account funding transactions on PaymentIntents](https://docs.stripe.com/changelog/endive/2026-12-16/account-funding-transactions-on-payment-intents.md)
- [Adds PaymentRecord support to Refunds](https://docs.stripe.com/changelog/endive/2026-12-16/adds-payment-record-support-for-refunds-in-public-preview.md)
- [Adds external network token support for card payments](https://docs.stripe.com/changelog/endive/2026-12-16/opens-external-network-token-support-for-card-payments-to-public-preview.md)
- [Adds failure details to payment records and payment attempt records](https://docs.stripe.com/changelog/endive/2026-12-16/payment-record-failure-details.md)
