<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-10-28/issuing-transactions-updated-receipt-event -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds event type for updated receipt data in Issuing transactions

## What’s new

Adds [issuing_transaction.purchase_details_receipt_updated](https://docs.stripe.com/api/events/types.md?api-version=2024-10-28.acacia#event_types-issuing_transaction.purchase_details_receipt_updated) to the list of [event types](https://docs.stripe.com/api/events/types.md?api-version=2024-10-28.acacia) you can listen to with a [webhook endpoint](https://docs.stripe.com/webhooks.md).

Listen for the `issuing_transaction.purchase_details_receipt_updated` event to get notifications when the [receipt](https://docs.stripe.com/api/issuing/transactions/object.md?api-version=2024-10-28.acacia#issuing_transaction_object-purchase_details-receipt) data of an Issuing [Transaction](https://docs.stripe.com/api/issuing/transactions.md?api-version=2024-10-28.acacia) is updated.

## Impact

You no longer have to poll the [Transaction](https://docs.stripe.com/api/issuing/transactions.md?api-version=2024-10-28.acacia) endpoint to get all the data you need about Issuing Transactions.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `issuing_transaction.purchase_details_receipt_updated` | Added | [Event.type](/api/events/object?api-version=2024-10-28.acacia#event_object-type), [WebhookEndpoint#create.enabled_events[]](/api/webhook_endpoints/create?api-version=2024-10-28.acacia#create_webhook_endpoint-enabled_events), [WebhookEndpoint#update.enabled_events[]](/api/webhook_endpoints/update?api-version=2024-10-28.acacia#update_webhook_endpoint-enabled_events) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `issuing_transaction.purchase_details_receipt_updated` | Added | [stripe.Event.type](/api/events/object?api-version=2024-10-28.acacia#event_object-type), [stripe.WebhookEndpoint.CreateParams.enabled_events](/api/webhook_endpoints/create?api-version=2024-10-28.acacia#create_webhook_endpoint-enabled_events), [stripe.WebhookEndpoint.ModifyParams.enabled_events](/api/webhook_endpoints/update?api-version=2024-10-28.acacia#update_webhook_endpoint-enabled_events) |

#### PHP

| Value | Change | Enum |
| --- | --- | --- |
| `issuing_transaction.purchase_details_receipt_updated` | Added | [Event.type](/api/events/object?api-version=2024-10-28.acacia#event_object-type) |

#### Java

| Value | Change | Enums |
| --- | --- | --- |
| `issuing_transaction.purchase_details_receipt_updated` | Added | [WebhookEndpointCreateParams.enabled_events[]](/api/webhook_endpoints/create?api-version=2024-10-28.acacia#create_webhook_endpoint-enabled_events), [WebhookEndpointUpdateParams.enabled_events[]](/api/webhook_endpoints/update?api-version=2024-10-28.acacia#update_webhook_endpoint-enabled_events) |

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `issuing_transaction.purchase_details_receipt_updated` | Added | [Event.type](/api/events/object?api-version=2024-10-28.acacia#event_object-type), [WebhookEndpointCreateParams.enabled_events[]](/api/webhook_endpoints/create?api-version=2024-10-28.acacia#create_webhook_endpoint-enabled_events), [WebhookEndpointUpdateParams.enabled_events[]](/api/webhook_endpoints/update?api-version=2024-10-28.acacia#update_webhook_endpoint-enabled_events) |

#### Go

| Value | Change | Enum |
| --- | --- | --- |
| `issuing_transaction.purchase_details_receipt_updated` | Added | [EventType](/api/events/object?api-version=2024-10-28.acacia#event_object-type) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-10-28.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.2.0](https://github.com/stripe/stripe-python/releases/tag/v11.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.2.0](https://github.com/stripe/stripe-php/releases/tag/v16.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.0.0](https://github.com/stripe/stripe-java/releases/tag/v28.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.3.0](https://github.com/stripe/stripe-node/releases/tag/v17.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.0.0](https://github.com/stripe/stripe-go/releases/tag/v81.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.0.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds Event Destinations v2 API endpoint](https://docs.stripe.com/changelog/acacia/2024-10-28/event-destinations-api.md)
