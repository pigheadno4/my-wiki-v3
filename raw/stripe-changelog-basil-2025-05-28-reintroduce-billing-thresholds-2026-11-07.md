<!-- Source URL: https://docs.stripe.com/changelog/basil/2025-05-28/reintroduce-billing-thresholds -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Reintroduces billing thresholds

## What’s new

The `billing_thresholds` parameter, which was deprecated in the [legacy usage-based billing deprecations](https://docs.stripe.com/changelog/basil/2025-03-31/deprecate-legacy-usage-based-billing.md) in `2025-03-31.basil`, is no longer deprecated.

## Impact

You can use the `billing_thresholds` parameter in the subscriptions and invoicing API again as of version `2025-03-31.basil`. The `aggregate_usage` parameter, legacy usage records endpoints, and legacy usage-based prices are still unavailable on newer API endpoints.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `billing_thresholds` | Added | [Invoice#create_preview.schedule_details.phases[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases), [Invoice#create_preview.schedule_details.phases[].items[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases-items), [Invoice#create_preview.subscription_details.items[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-subscription_details-items), [QuotePreviewSubscriptionSchedule.default_settings](/api/quotes/preview_subscription_schedules?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.phases[]](/api/quotes/preview_subscription_schedules?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.phases[].items[]](/api/quotes/preview_subscription_schedules?api-version=2025-05-28.basil), [Subscription](/api/subscriptions/object?api-version=2025-05-28.basil), [Subscription#create](/api/subscriptions/create?api-version=2025-05-28.basil), [Subscription#create.items[]](/api/subscriptions/create?api-version=2025-05-28.basil#create_subscription-items), [Subscription#update](/api/subscriptions/update?api-version=2025-05-28.basil), [Subscription#update.items[]](/api/subscriptions/update?api-version=2025-05-28.basil#update_subscription-items), [SubscriptionItem](/api/subscription_items/object?api-version=2025-05-28.basil), [SubscriptionItem#create](/api/subscriptions/create?api-version=2025-05-28.basil#create_subscription-items), [SubscriptionItem#update](/api/subscriptions/update?api-version=2025-05-28.basil#update_subscription-items), [SubscriptionSchedule#create.default_settings](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-default_settings), [SubscriptionSchedule#create.phases[]](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases), [SubscriptionSchedule#create.phases[].items[]](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases-items), [SubscriptionSchedule#update.default_settings](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-default_settings), [SubscriptionSchedule#update.phases[]](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases), [SubscriptionSchedule#update.phases[].items[]](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases-items), [SubscriptionSchedule.default_settings](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [SubscriptionSchedule.phases[]](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases), [SubscriptionSchedule.phases[].items[]](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases-items) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `billing_thresholds` | Added | [Invoice::CreatePreviewParams::ScheduleDetail::Phase](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases), [Invoice::CreatePreviewParams::ScheduleDetail::Phase::Item](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases-items), [Invoice::CreatePreviewParams::SubscriptionDetail::Item](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-subscription_details-items), [QuotePreviewSubscriptionSchedule::DefaultSetting](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule::Phase](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule::Phase::Item](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [Subscription](/api/subscriptions/object?api-version=2025-05-28.basil), [Subscription::CreateParams](/api/subscriptions/create?api-version=2025-05-28.basil), [Subscription::CreateParams::Item](/api/subscriptions/create?api-version=2025-05-28.basil#create_subscription-items), [Subscription::UpdateParams](/api/subscriptions/update?api-version=2025-05-28.basil), [Subscription::UpdateParams::Item](/api/subscriptions/update?api-version=2025-05-28.basil#update_subscription-items), [SubscriptionItem](/api/subscription_items/object?api-version=2025-05-28.basil), [SubscriptionItem::CreateParams](/api/subscription_items/create?api-version=2025-05-28.basil), [SubscriptionItem::UpdateParams](/api/subscription_items/update?api-version=2025-05-28.basil), [SubscriptionSchedule::CreateParams::DefaultSetting](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-default_settings), [SubscriptionSchedule::CreateParams::Phase](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases), [SubscriptionSchedule::CreateParams::Phase::Item](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases-items), [SubscriptionSchedule::DefaultSetting](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [SubscriptionSchedule::Phase](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases), [SubscriptionSchedule::Phase::Item](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases-items), [SubscriptionSchedule::UpdateParams::DefaultSetting](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-default_settings), [SubscriptionSchedule::UpdateParams::Phase](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases), [SubscriptionSchedule::UpdateParams::Phase::Item](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases-items) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `billing_thresholds` | Added | [Invoice.CreatePreviewParamsScheduleDetailPhase](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases), [Invoice.CreatePreviewParamsScheduleDetailPhaseItem](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases-items), [Invoice.CreatePreviewParamsSubscriptionDetailItem](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-subscription_details-items), [QuotePreviewSubscriptionSchedule.DefaultSetting](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.Phase](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.Phase.Item](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [Subscription](/api/subscriptions/object?api-version=2025-05-28.basil), [Subscription.CreateParams](/api/subscriptions/create?api-version=2025-05-28.basil#create_subscription-items), [Subscription.CreateParamsItem](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-subscription_details-items), [Subscription.ModifyParams](/api/subscriptions/update?api-version=2025-05-28.basil), [Subscription.ModifyParamsItem](/api/subscriptions/update?api-version=2025-05-28.basil#update_subscription-items), [SubscriptionItem](/api/subscription_items/object?api-version=2025-05-28.basil), [SubscriptionItem.CreateParams](/api/subscriptions/create?api-version=2025-05-28.basil#create_subscription-items), [SubscriptionItem.ModifyParams](/api/subscription_items/update?api-version=2025-05-28.basil), [SubscriptionSchedule.CreateParamsDefaultSetting](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-default_settings), [SubscriptionSchedule.CreateParamsPhase](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases), [SubscriptionSchedule.CreateParamsPhaseItem](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases-items), [SubscriptionSchedule.DefaultSetting](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [SubscriptionSchedule.ModifyParamsDefaultSetting](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-default_settings), [SubscriptionSchedule.ModifyParamsPhase](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases), [SubscriptionSchedule.ModifyParamsPhaseItem](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases-items), [SubscriptionSchedule.Phase](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases), [SubscriptionSchedule.Phase.Item](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases-items) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `billing_thresholds` | Added | [Subscription](/api/subscriptions/object?api-version=2025-05-28.basil), [SubscriptionItem](/api/subscription_items/object?api-version=2025-05-28.basil) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `billingThresholds` | Added | [InvoiceCreatePreviewParams.schedule_details.phases[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases), [InvoiceCreatePreviewParams.schedule_details.phases[].items[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases-items), [InvoiceCreatePreviewParams.subscription_details.items[]](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [QuotePreviewSubscriptionSchedule.default_settings](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.phases[]](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.phases[].items[]](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [Subscription](/api/subscriptions/object?api-version=2025-05-28.basil), [SubscriptionCreateParams](/api/subscriptions/create?api-version=2025-05-28.basil), [SubscriptionCreateParams.items[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-subscription_details-items), [SubscriptionItem](/api/subscription_items/object?api-version=2025-05-28.basil), [SubscriptionItemCreateParams](/api/subscriptions/create?api-version=2025-05-28.basil#create_subscription-items), [SubscriptionItemUpdateParams](/api/subscriptions/update?api-version=2025-05-28.basil#update_subscription-items), [SubscriptionSchedule.default_settings](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [SubscriptionSchedule.phases[]](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases), [SubscriptionSchedule.phases[].items[]](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases-items), [SubscriptionScheduleCreateParams.default_settings](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-default_settings), [SubscriptionScheduleCreateParams.phases[]](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases), [SubscriptionScheduleCreateParams.phases[].items[]](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases-items), [SubscriptionScheduleUpdateParams.default_settings](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-default_settings), [SubscriptionScheduleUpdateParams.phases[]](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases), [SubscriptionScheduleUpdateParams.phases[].items[]](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases-items), [SubscriptionUpdateParams](/api/subscriptions/update?api-version=2025-05-28.basil), [SubscriptionUpdateParams.items[]](/api/subscriptions/update?api-version=2025-05-28.basil#update_subscription-items) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `billing_thresholds` | Added | [InvoiceCreatePreviewParams.schedule_details.phases[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases), [InvoiceCreatePreviewParams.schedule_details.phases[].items[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases-items), [InvoiceCreatePreviewParams.subscription_details.items[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-subscription_details-items), [QuotePreviewSubscriptionSchedule.default_settings](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.phases[]](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.phases[].items[]](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [Subscription](/api/subscriptions/object?api-version=2025-05-28.basil), [SubscriptionCreateParams](/api/subscriptions/create?api-version=2025-05-28.basil), [SubscriptionCreateParams.items[]](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-subscription_details-items), [SubscriptionItem](/api/subscription_items/object?api-version=2025-05-28.basil), [SubscriptionItemCreateParams](/api/subscriptions/create?api-version=2025-05-28.basil#create_subscription-items), [SubscriptionItemUpdateParams](/api/subscriptions/update?api-version=2025-05-28.basil#update_subscription-items), [SubscriptionSchedule.default_settings](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [SubscriptionSchedule.phases[]](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases), [SubscriptionSchedule.phases[].items[]](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases-items), [SubscriptionScheduleCreateParams.default_settings](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-default_settings), [SubscriptionScheduleCreateParams.phases[]](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases), [SubscriptionScheduleCreateParams.phases[].items[]](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases-items), [SubscriptionScheduleUpdateParams.default_settings](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-default_settings), [SubscriptionScheduleUpdateParams.phases[]](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases), [SubscriptionScheduleUpdateParams.phases[].items[]](/api/subscription_schedules/update?api-version=2025-05-28.basil#update_subscription_schedule-phases-items), [SubscriptionUpdateParams](/api/subscriptions/update?api-version=2025-05-28.basil), [SubscriptionUpdateParams.items[]](/api/subscriptions/update?api-version=2025-05-28.basil#update_subscription-items) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `BillingThresholds` | Added | [InvoiceCreatePreviewScheduleDetailsPhaseItemParams](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases-items), [InvoiceCreatePreviewScheduleDetailsPhaseParams](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases), [InvoiceCreatePreviewSubscriptionDetailsItemParams](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-subscription_details-items), [QuotePreviewSubscriptionScheduleDefaultSettings](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedulePhase](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedulePhaseItem](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [Subscription](/api/subscriptions/object?api-version=2025-05-28.basil), [SubscriptionItem](/api/subscription_items/object?api-version=2025-05-28.basil), [SubscriptionItemParams](/api/subscription_items/object?api-version=2025-05-28.basil), [SubscriptionParams](/api/subscriptions?api-version=2025-05-28.basil), [SubscriptionScheduleDefaultSettings](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [SubscriptionScheduleDefaultSettingsParams](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [SubscriptionSchedulePhase](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases), [SubscriptionSchedulePhaseItem](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases-items), [SubscriptionSchedulePhaseItemParams](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases-items), [SubscriptionSchedulePhaseParams](/api/subscription_schedules/create?api-version=2025-05-28.basil#create_subscription_schedule-phases) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `BillingThresholds` | Added | [InvoiceScheduleDetailsPhaseItemOptions](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases-items), [InvoiceScheduleDetailsPhaseOptions](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-schedule_details-phases), [InvoiceSubscriptionDetailsItemOptions](/api/invoices/create_preview?api-version=2025-05-28.basil#create_create_preview-subscription_details-items), [QuotePreviewSubscriptionSchedule.DefaultSettings](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.Phase](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [QuotePreviewSubscriptionSchedule.Phase.Item](/api/quotes/preview_subscription_schedules/list?api-version=2025-05-28.basil), [Subscription](/api/subscriptions/object?api-version=2025-05-28.basil), [SubscriptionCreateOptions](/api/subscriptions/create?api-version=2025-05-28.basil), [SubscriptionItem](/api/subscription_items/object?api-version=2025-05-28.basil), [SubscriptionItemCreateOptions](/api/subscriptions/create?api-version=2025-05-28.basil#create_subscription-items), [SubscriptionItemOptions](/api/subscription_items/object?api-version=2025-05-28.basil), [SubscriptionItemUpdateOptions](/api/subscriptions/update?api-version=2025-05-28.basil#update_subscription-items), [SubscriptionSchedule.DefaultSettings](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [SubscriptionSchedule.Phase](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases), [SubscriptionSchedule.Phase.Item](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases-items), [SubscriptionScheduleDefaultSettingsOptions](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-default_settings), [SubscriptionSchedulePhaseItemOptions](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases-items), [SubscriptionSchedulePhaseOptions](/api/subscription_schedules/object?api-version=2025-05-28.basil#subscription_schedule_object-phases), [SubscriptionUpdateOptions](/api/subscriptions/update?api-version=2025-05-28.basil) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-05-28.basil`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v15.2.0](https://github.com/stripe/stripe-ruby/releases/tag/v15.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v12.2.0](https://github.com/stripe/stripe-python/releases/tag/v12.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v17.3.0](https://github.com/stripe/stripe-php/releases/tag/v17.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v29.2.0](https://github.com/stripe/stripe-java/releases/tag/v29.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v18.2.0](https://github.com/stripe/stripe-node/releases/tag/v18.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v82.2.0](https://github.com/stripe/stripe-go/releases/tag/v82.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v48.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v48.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
