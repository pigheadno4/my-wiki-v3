<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/subscriptions-collection-details -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds subscription collection details

## What’s new

Adds [collection_details](https://docs.stripe.com/api/subscriptions/object.md?api-version=2026-12-16.endive#subscription_object-collection_details) to the `Subscription` object. When a subscription invoice fails to finalize, Stripe sets [collection_details.requires_attention](https://docs.stripe.com/api/subscriptions/object.md?api-version=2026-12-16.endive#subscription_object-collection_details-requires_attention) with a [reason](https://docs.stripe.com/api/subscriptions/object.md?api-version=2026-12-16.endive#subscription_object-collection_details-requires_attention-reason) of `failed_invoice_finalization`, the invoice ID, and a [failed_at](https://docs.stripe.com/api/subscriptions/object.md?api-version=2026-12-16.endive#subscription_object-collection_details-requires_attention-failed_invoice_finalization-failed_at) timestamp. If another invoice from the subscription fails to finalize, Stripe updates these details to reference the most recent failure.

Stripe clears `collection_details` to null after the referenced invoice, or an invoice created after it from the same subscription, finalizes successfully. This update happens asynchronously. The subscription’s [status](https://docs.stripe.com/api/subscriptions/object.md?api-version=2026-12-16.endive#subscription_object-status) doesn’t change, and the subscription continues to generate invoices.

## Impact

If your integration provisions access based on subscription `status`, also check `collection_details.requires_attention`. An `active` subscription with this property set has an invoice that can’t finalize, so it can’t collect payment for that invoice.

To find these subscriptions without inspecting each draft invoice’s [last_finalization_error](https://docs.stripe.com/api/invoices/object.md?api-version=2026-12-16.endive#invoice_object-last_finalization_error), [search subscriptions](https://docs.stripe.com/api/subscriptions/search.md?api-version=2026-12-16.endive) with the query `-collection_details.requires_attention.reason:null`. Then you can check the invoices and their finalization errors by [retrieving each subscription](https://docs.stripe.com/api/subscriptions/retrieve.md?api-version=2026-12-16.endive) individually and expanding [collection_details.requires_attention.failed_invoice_finalization.invoice](https://docs.stripe.com/api/subscriptions/object.md?api-version=2026-12-16.endive#subscription_object-collection_details-requires_attention-failed_invoice_finalization-invoice).

After you fix each underlying issue, [finalize the invoice](https://docs.stripe.com/api/invoices/finalize.md?api-version=2026-12-16.endive). For common causes and fixes, see [Manage subscriptions that require attention](https://docs.stripe.com/billing/subscriptions/manage-subscriptions-requiring-attention.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `collection_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-12-16.endive#subscription_object) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `collection_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-12-16.endive#subscription_object) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `collection_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-12-16.endive#subscription_object) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `collection_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-12-16.endive#subscription_object) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `collectionDetails` | Added | [Subscription](/api/subscriptions/object?api-version=2026-12-16.endive#subscription_object) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `collection_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-12-16.endive#subscription_object) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `CollectionDetails` | Added | [Subscription](/api/subscriptions/object?api-version=2026-12-16.endive#subscription_object) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `CollectionDetails` | Added | [Subscription](/api/subscriptions/object?api-version=2026-12-16.endive#subscription_object) |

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

- [Adds an error code for invalid billing cycle anchor timestamp](https://docs.stripe.com/changelog/endive/2026-12-16/subscriptions-billing-cycle-anchor-timestamp-error.md)
