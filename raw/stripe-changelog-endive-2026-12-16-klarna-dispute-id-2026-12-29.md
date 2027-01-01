<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/klarna-dispute-id -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the Klarna dispute ID to the Dispute object

## What’s new

Adds the [Klarna dispute ID](https://docs.stripe.com/api/disputes/object.md?api-version=2026-12-16.endive#dispute_object-payment_method_details-klarna-dispute_id) property to the [Dispute](https://docs.stripe.com/api/disputes/object.md?api-version=2026-12-16.endive) object. The `payment_method_details.klarna.dispute_id` property contains the ID of the dispute in [Klarna](https://docs.stripe.com/payments/klarna/disputes.md#klarna-dispute-id). It’s only populated when Klarna provides a dispute identifier.

## Impact

You can access the Klarna dispute ID directly from the [Dispute](https://docs.stripe.com/api/disputes/object.md?api-version=2026-12-16.endive) object when you [retrieve a dispute](https://docs.stripe.com/api/disputes/retrieve.md?api-version=2026-12-16.endive) or receive a `charge.dispute.*` event. The property also appears in the [Stripe Sigma](https://docs.stripe.com/data/sigma.md) `disputes` and `connected_account_disputes` tables as `payment_method_details_klarna_dispute_id`.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `dispute_id` | Added | [Dispute.payment_method_details.klarna](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-payment_method_details-klarna) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `dispute_id` | Added | [Dispute::PaymentMethodDetail::Klarna](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-payment_method_details-klarna) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `dispute_id` | Added | [Dispute.PaymentMethodDetail.Klarna](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-payment_method_details-klarna) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `dispute_id` | Added | [Dispute.payment_method_details.klarna](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-payment_method_details-klarna) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `disputeId` | Added | [Dispute.payment_method_details.klarna](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-payment_method_details-klarna) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `dispute_id` | Added | [Dispute.payment_method_details.klarna](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-payment_method_details-klarna) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `DisputeID` | Added | [DisputePaymentMethodDetailsKlarna](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-payment_method_details-klarna) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `DisputeId` | Added | [Dispute.PaymentMethodDetails.Klarna](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-payment_method_details-klarna) |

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
- [Adds documented bank transfer types](https://docs.stripe.com/changelog/endive/2026-12-16/additional-ga-bank-transfer-types.md)
- [Adds the Link card funding source group to the Charge, PaymentAttemptRecord, and PaymentRecord objects](https://docs.stripe.com/changelog/endive/2026-12-16/link-card-funding-source-group.md)
- [Adds Wero payment capability to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/wero-v2-accounts.md)
- [Adds support for Wero, a pan-European payment method](https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-wero-a-pan-european-payment-method.md)
