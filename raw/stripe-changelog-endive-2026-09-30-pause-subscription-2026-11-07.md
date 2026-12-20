<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-09-30/pause-subscription -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the ability to pause and resume Subscriptions on demand

## What’s new

Adds the ability to [pause](https://docs.stripe.com/api/subscriptions/pause.md?api-version=2026-09-30.endive) a [Subscription](https://docs.stripe.com/api/subscriptions.md?api-version=2026-09-30.endive). Paused subscriptions have a `paused` status and include the [status_details](https://docs.stripe.com/api/subscriptions/object.md?api-version=2026-09-30.endive#subscription_object-status_details) property.

Also adds:

- The [payment_behavior](https://docs.stripe.com/api/subscriptions/resume.md?api-version=2026-09-30.endive#resume_subscription-payment_behavior) field when [resuming a subscription](https://docs.stripe.com/api/subscriptions/resume.md?api-version=2026-09-30.endive), which controls whether it should resume when payment is attempted, or only after payment succeeds.
- The [pause_schedules](https://docs.stripe.com/api/subscription_schedules/object.md?api-version=2026-09-30.endive#subscription_schedule_object-pause_schedules) field on [Subscription Schedules](https://docs.stripe.com/api/subscription_schedules/object.md?api-version=2026-09-30.endive), which configure when and how a subscription pauses and optionally resumes.

## Impact

To pause a subscription, enable [flexible billing mode](https://docs.stripe.com/billing/subscriptions/billing-mode.md). Pausing a subscription stops invoice generation. This differs from [pausing payment collection](https://docs.stripe.com/billing/subscriptions/pause-payment.md), which continues to generate invoices but pauses payment collection.

Update your integration to handle the `paused` status and [status_details](https://docs.stripe.com/api/subscriptions/object.md?api-version=2026-09-30.endive#subscription_object-status_details) property. Listen for [customer.subscription.paused](https://docs.stripe.com/api/events/types.md?api-version=2026-09-30.endive#event_types-customer.subscription.paused) and [customer.subscription.resumed](https://docs.stripe.com/api/events/types.md?api-version=2026-09-30.endive#event_types-customer.subscription.resumed) events to revoke and restore service access.

For restrictions, billing behavior, events, and implementation examples, see [Pause subscriptions](https://docs.stripe.com/billing/subscriptions/pause.md).

## Changes

#### REST API

| Endpoint | Change | Resource |
| --- | --- | --- |
| `pause` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `pause` | Added | [Invoice#create_preview.subscription_details](/api/invoices/create_preview?api-version=2026-09-30.endive#create_invoice-subscription_details) |
| `status_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |
| `payment_behavior` | Added | [Subscription#resume](/api/subscriptions/resume?api-version=2026-09-30.endive#resume_subscription) |
| `pause_schedules` | Added | [SubscriptionSchedule](/api/subscription_schedules/object?api-version=2026-09-30.endive#subscription_schedule_object), [SubscriptionSchedule#create](/api/subscription_schedules/create?api-version=2026-09-30.endive#create_subscription_schedule), [SubscriptionSchedule#update](/api/subscription_schedules/update?api-version=2026-09-30.endive#update_subscription_schedule) |

#### Ruby

| Method | Change | Resource |
| --- | --- | --- |
| `pause` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `pause` | Added | [InvoiceCreatePreviewParams::SubscriptionDetail](/api/invoices/create_preview?api-version=2026-09-30.endive#create_invoice-subscription_details) |
| `status_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |
| `payment_behavior` | Added | [SubscriptionResumeParams](/api/subscriptions/resume?api-version=2026-09-30.endive#resume_subscription) |
| `pause_schedules` | Added | [SubscriptionSchedule](/api/subscription_schedules/object?api-version=2026-09-30.endive#subscription_schedule_object), [SubscriptionScheduleCreateParams](/api/subscription_schedules/create?api-version=2026-09-30.endive#create_subscription_schedule), [SubscriptionScheduleUpdateParams](/api/subscription_schedules/update?api-version=2026-09-30.endive#update_subscription_schedule) |

#### Python

| Method | Change | Resource |
| --- | --- | --- |
| `pause` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `pause` | Added | [InvoiceCreatePreviewParamsSubscriptionDetail](/api/invoices/create_preview?api-version=2026-09-30.endive#create_invoice-subscription_details) |
| `status_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |
| `payment_behavior` | Added | [SubscriptionResumeParams](/api/subscriptions/resume?api-version=2026-09-30.endive#resume_subscription) |
| `pause_schedules` | Added | [SubscriptionSchedule](/api/subscription_schedules/object?api-version=2026-09-30.endive#subscription_schedule_object), [SubscriptionScheduleCreateParams](/api/subscription_schedules/create?api-version=2026-09-30.endive#create_subscription_schedule), [SubscriptionScheduleModifyParams](/api/subscription_schedules/update?api-version=2026-09-30.endive#update_subscription_schedule) |

#### PHP

| Method | Change | Resource |
| --- | --- | --- |
| `pause` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `pause` | Added | [Invoice.create_preview().$params.subscription_detail](/api/invoices/create_preview?api-version=2026-09-30.endive#create_invoice-subscription_details) |
| `status_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |
| `payment_behavior` | Added | [Subscription.resume().$params](/api/subscriptions/resume?api-version=2026-09-30.endive#resume_subscription) |
| `pause_schedules` | Added | [SubscriptionSchedule](/api/subscription_schedules/object?api-version=2026-09-30.endive#subscription_schedule_object), [SubscriptionSchedule.create().$params](/api/subscription_schedules/create?api-version=2026-09-30.endive#create_subscription_schedule), [SubscriptionSchedule.update().$params](/api/subscription_schedules/update?api-version=2026-09-30.endive#update_subscription_schedule) |

#### Java

| Method | Change | Resource |
| --- | --- | --- |
| `pause` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `pause` | Added | [InvoiceCreatePreviewParams.subscription_details](/api/invoices/create_preview?api-version=2026-09-30.endive#create_invoice-subscription_details) |
| `statusDetails` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |
| `paymentBehavior` | Added | [SubscriptionResumeParams](/api/subscriptions/resume?api-version=2026-09-30.endive#resume_subscription) |
| `pauseSchedules` | Added | [SubscriptionSchedule](/api/subscription_schedules/object?api-version=2026-09-30.endive#subscription_schedule_object), [SubscriptionScheduleCreateParams](/api/subscription_schedules/create?api-version=2026-09-30.endive#create_subscription_schedule), [SubscriptionScheduleUpdateParams](/api/subscription_schedules/update?api-version=2026-09-30.endive#update_subscription_schedule) |

#### Node.js

| Method | Change | Resource |
| --- | --- | --- |
| `pause` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `pause` | Added | [InvoiceCreatePreviewParams.subscription_details](/api/invoices/create_preview?api-version=2026-09-30.endive#create_invoice-subscription_details) |
| `status_details` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |
| `payment_behavior` | Added | [SubscriptionResumeParams](/api/subscriptions/resume?api-version=2026-09-30.endive#resume_subscription) |
| `pause_schedules` | Added | [SubscriptionSchedule](/api/subscription_schedules/object?api-version=2026-09-30.endive#subscription_schedule_object), [SubscriptionScheduleCreateParams](/api/subscription_schedules/create?api-version=2026-09-30.endive#create_subscription_schedule), [SubscriptionScheduleUpdateParams](/api/subscription_schedules/update?api-version=2026-09-30.endive#update_subscription_schedule) |

#### Go

| Method | Change | Resource |
| --- | --- | --- |
| `Pause` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Pause` | Added | [InvoiceCreatePreviewSubscriptionDetailsParams](/api/invoices/create_preview?api-version=2026-09-30.endive#create_invoice-subscription_details) |
| `StatusDetails` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |
| `PaymentBehavior` | Added | [SubscriptionResumeParams](/api/subscriptions/resume?api-version=2026-09-30.endive#resume_subscription) |
| `PauseSchedules` | Added | [SubscriptionSchedule](/api/subscription_schedules/object?api-version=2026-09-30.endive#subscription_schedule_object), [SubscriptionScheduleParams](/api/subscription_schedules/create?api-version=2026-09-30.endive#create_subscription_schedule) |

#### .NET

| Method | Change | Resource |
| --- | --- | --- |
| `Pause` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Pause` | Added | [InvoiceSubscriptionDetailsOptions](/api/invoices/create_preview?api-version=2026-09-30.endive#create_invoice-subscription_details) |
| `StatusDetails` | Added | [Subscription](/api/subscriptions/object?api-version=2026-09-30.endive#subscription_object) |
| `PaymentBehavior` | Added | [SubscriptionResumeOptions](/api/subscriptions/resume?api-version=2026-09-30.endive#resume_subscription) |
| `PauseSchedules` | Added | [SubscriptionSchedule](/api/subscription_schedules/object?api-version=2026-09-30.endive#subscription_schedule_object), [SubscriptionScheduleCreateOptions](/api/subscription_schedules/create?api-version=2026-09-30.endive#create_subscription_schedule), [SubscriptionScheduleUpdateOptions](/api/subscription_schedules/update?api-version=2026-09-30.endive#update_subscription_schedule) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-09-30.endive`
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

- [Unifies the billing cycle anchor format across Subscriptions and Invoices](https://docs.stripe.com/changelog/endive/2026-09-30/polymorphic-billing-cycle-anchor.md)
- [Adds invoicing rules to Invoice Items](https://docs.stripe.com/changelog/endive/2026-09-30/invoicing-rules-for-invoice-items.md)
- [Adds reference and company details parameters for Billie](https://docs.stripe.com/changelog/endive/2026-09-30/reference-and-company-details-billie.md)
- [Adds the ability to clear invoicing rules on Invoice Items](https://docs.stripe.com/changelog/endive/2026-09-30/clear-invoicing-rules-on-invoice-items.md)
- [Adds proration details for Invoice Items using classic billing mode](https://docs.stripe.com/changelog/endive/2026-09-30/invoice-items-proration-details.md)
- [Makes trial offers generally available](https://docs.stripe.com/changelog/endive/2026-09-30/trial-offer-ga.md)
- [Adds detailed status to explain why an invoice is uncollectible](https://docs.stripe.com/changelog/endive/2026-09-30/invoice-uncollectible-status-detail.md)
- [Adds support for scheduling Subscription cancellation as part of pending update](https://docs.stripe.com/changelog/endive/2026-09-30/scheduled-subscription-cancellation.md)
- [Adds the Feedback Options API](https://docs.stripe.com/changelog/endive/2026-09-30/feedback-options-api.md)
