<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/billing-cycle-anchor-timestamp-update -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds timestamp support to Subscription billing cycle anchor updates

## What’s new

Adds the ability to update a Subscription’s [billing_cycle_anchor](https://docs.stripe.com/api/subscriptions/update.md?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor) to a specific timestamp, rather than the moment the API call is made. This is useful for aligning a subscription’s [billing period](https://docs.stripe.com/billing/subscriptions/billing-cycle.md) with other systems, such as [Metronome](https://docs.stripe.com/billing/how-metronome-works-with-stripe.md) usage-based billing.

You can also set a subscription’s billing cycle anchor to a specific timestamp when you [create a preview Invoice](https://docs.stripe.com/invoicing/preview.md#preview-invoices-with-subscriptions) and when you [resume a paused Subscription](https://docs.stripe.com/billing/subscriptions/pause.md#resume-a-subscription).

## Impact

When you update a Subscription, you can now set [billing_cycle_anchor.type](https://docs.stripe.com/api/subscriptions/update.md?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor-type) to `timestamp` and set [billing_cycle_anchor.timestamp](https://docs.stripe.com/api/subscriptions/update.md?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor-timestamp) to the Unix timestamp representing the new billing cycle anchor time. The subscription must use flexible [billing_mode](https://docs.stripe.com/billing/subscriptions/billing-mode.md). Set the Subscription’s [proration_behavior](https://docs.stripe.com/api/subscriptions/update.md?api-version=2026-12-16.preview#update_subscription-proration_behavior) to control how Stripe prorates it.

You can preview how updating a subscription’s billing cycle anchor to a specific timestamp will affect its upcoming invoice by [creating a preview Invoice](https://docs.stripe.com/api/invoices/create_preview.md?api-version=2026-12-16.preview). Provide the Subscription ID in the [subscription](https://docs.stripe.com/api/invoices/create_preview.md?api-version=2026-12-16.preview#create_invoice-subscription) parameter and set [subscription_details.billing_cycle_anchor](https://docs.stripe.com/api/invoices/create_preview.md?api-version=2026-12-16.preview#create_invoice-subscription_details-billing_cycle_anchor) to preview updating the billing cycle anchor to a specific timestamp.

When you [resume](https://docs.stripe.com/api/subscriptions/resume.md?api-version=2026-12-16.preview) a paused Subscription, you can now set the [billing_cycle_anchor](https://docs.stripe.com/api/subscriptions/resume.md?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor) parameter to a specific timestamp.

See [Reset the billing period to a specific time](https://docs.stripe.com/billing/subscriptions/billing-cycle.md#reset-the-billing-period-to-a-specific-timestamp) for more details about how Stripe determines valid timestamps.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `timestamp` | Added | [Subscription#resume.billing_cycle_anchor](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor), [Subscription#update.billing_cycle_anchor](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor) |

| Value | Change | Enums |
| --- | --- | --- |
| `timestamp` | Added | [Subscription#update.billing_cycle_anchor.type](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor-type), [Subscription#resume.billing_cycle_anchor.type](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor-type) |

| Code | Change |  |
| --- | --- | --- |
| `billing_cycle_anchor_invalid_timestamp` | Added | `QuotePreviewInvoice.last_finalization_error` |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `timestamp` | Added | [SubscriptionResumeParams::BillingCycleAnchor](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor), [SubscriptionUpdateParams::BillingCycleAnchor](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `timestamp` | Added | [SubscriptionModifyParamsBillingCycleAnchor](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor), [SubscriptionResumeParamsBillingCycleAnchor](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor) |

| Value | Change | Enums |
| --- | --- | --- |
| `timestamp` | Added | [SubscriptionModifyParamsBillingCycleAnchor.type](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor-type), [SubscriptionResumeParamsBillingCycleAnchor.type](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor-type) |

| Code | Change |  |
| --- | --- | --- |
| `billing_cycle_anchor_invalid_timestamp` | Added | `QuotePreviewInvoice.LastFinalizationError` |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `timestamp` | Added | [Subscription.resume().$params.billing_cycle_anchor](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor), [Subscription.update().$params.billing_cycle_anchor](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor) |

| Code | Change |  |
| --- | --- | --- |
| `billing_cycle_anchor_invalid_timestamp` | Added | `QuotePreviewInvoice.last_finalization_error` |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `timestamp` | Added | [SubscriptionResumeParams.billing_cycle_anchor](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor), [SubscriptionUpdateParams.billing_cycle_anchor](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor) |

| Value | Change | Enums |
| --- | --- | --- |
| `timestamp` | Added | [SubscriptionUpdateParams.billing_cycle_anchor.type](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor-type), [SubscriptionResumeParams.billing_cycle_anchor.type](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor-type) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `timestamp` | Added | [SubscriptionResumeParams.billing_cycle_anchor](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor), [SubscriptionUpdateParams.billing_cycle_anchor](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor) |

| Value | Change | Enums |
| --- | --- | --- |
| `timestamp` | Added | [SubscriptionUpdateParams.billing_cycle_anchor.type](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor-type), [SubscriptionResumeParams.billing_cycle_anchor.type](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor-type) |

| Code | Change |  |
| --- | --- | --- |
| `billing_cycle_anchor_invalid_timestamp` | Added | `QuotePreviewInvoice.last_finalization_error` |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Timestamp` | Added | [SubscriptionBillingCycleAnchorParams](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor), [SubscriptionResumeBillingCycleAnchorParams](/api/subscriptions/resume?api-version=2026-12-16.preview#resume_subscription-billing_cycle_anchor) |

| Code | Change |  |
| --- | --- | --- |
| `billing_cycle_anchor_invalid_timestamp` | Added | `QuotePreviewInvoiceLastFinalizationError` |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Timestamp` | Added | [SubscriptionBillingCycleAnchorOptions](/api/subscriptions/update?api-version=2026-12-16.preview#update_subscription-billing_cycle_anchor) |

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

- [Adds the Contracts API for negotiated billing agreements](https://docs.stripe.com/changelog/endive/2026-12-16/contracts-api.md)
- [Adds contract details to invoices, invoice items, and line items](https://docs.stripe.com/changelog/endive/2026-12-16/invoice-parent-contract-details.md)
- [Adds Vipps as a payment method type for invoices](https://docs.stripe.com/changelog/endive/2026-12-16/adds-vipps-as-a-payment-method-type-for-invoices.md)
