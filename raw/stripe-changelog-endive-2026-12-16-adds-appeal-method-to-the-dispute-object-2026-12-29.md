<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/adds-appeal-method-to-the-dispute-object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds appeal method to the Dispute object

## What’s new

Adds the [appeal_method](https://docs.stripe.com/api/disputes/object.md?api-version=2026-12-16.endive#dispute_object-evidence_details-appeal_method) property to a `Dispute` object’s [evidence_details](https://docs.stripe.com/api/disputes/object.md?api-version=2026-12-16.endive#dispute_object-evidence_details) to identify the appeal submission method and whether the dispute has reached an appeal stage. It distinguishes appeals you submit manually, appeals submitted automatically through [Smart Disputes](https://docs.stripe.com/disputes/smart-disputes.md), and appeals that haven’t been submitted.

Possible values are `manual`, `smart_disputes`, `not_submitted`, and `not_applicable`.

## Impact

You can use `appeal_method` alongside the existing [submission method](https://docs.stripe.com/api/disputes/object.md?api-version=2026-12-16.endive#dispute_object-evidence_details-submission_method) property to distinguish how you submitted the original chargeback response and the subsequent appeal for a given [dispute](https://docs.stripe.com/disputes/how-disputes-work.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `appeal_method` | Added | [Dispute.evidence_details](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-evidence_details) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `appeal_method` | Added | [Dispute::EvidenceDetail](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-evidence_details) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `appeal_method` | Added | [Dispute.EvidenceDetail](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-evidence_details) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `appeal_method` | Added | [Dispute.evidence_details](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-evidence_details) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `appealMethod` | Added | [Dispute.evidence_details](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-evidence_details) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `appeal_method` | Added | [Dispute.evidence_details](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-evidence_details) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `AppealMethod` | Added | [DisputeEvidenceDetails](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-evidence_details) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `AppealMethod` | Added | [Dispute.EvidenceDetails](/api/disputes/object?api-version=2026-12-16.endive#dispute_object-evidence_details) |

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
- [Adds the Klarna dispute ID to the Dispute object](https://docs.stripe.com/changelog/endive/2026-12-16/klarna-dispute-id.md)
- [Adds documented bank transfer types](https://docs.stripe.com/changelog/endive/2026-12-16/additional-ga-bank-transfer-types.md)
- [Adds the Link card funding source group to the Charge, PaymentAttemptRecord, and PaymentRecord objects](https://docs.stripe.com/changelog/endive/2026-12-16/link-card-funding-source-group.md)
- [Adds Wero payment capability to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/wero-v2-accounts.md)
- [Adds support for Wero, a pan-European payment method](https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-wero-a-pan-european-payment-method.md)
