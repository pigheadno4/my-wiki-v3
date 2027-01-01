<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-09-30/trial-offers-archiving-and-trial-end-behavior-settings -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds archiving and trial end behavior settings to Trial Offers

## What’s new

Adds the following capabilities and updates to [Trial Offers](https://docs.stripe.com/api/product-catalog/trial-offer.md?api-version=2026-09-30.preview):

- Archive a trial offer
- Support for missing payment method behavior at trial end
- Renames `name` to `nickname`
- Makes `end_behavior.transition` optional

You can now archive a trial offer by setting its [active](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-09-30.preview#product_catalog_trial_offer_object-active) parameter to `false` when you [create](https://docs.stripe.com/api/product-catalog/trial-offer/create.md?api-version=2026-09-30.preview) or [update](https://docs.stripe.com/api/product-catalog/trial-offer/update.md?api-version=2026-09-30.preview) it. Archived offers can’t be attached to new subscription items, but existing subscriptions continue using the trial offer until their trial ends.

At trial end, trial offers now support the [missing payment method](https://docs.stripe.com/api/subscriptions/create.md?api-version=2026-09-30.preview#create_subscription-trial_settings-end_behavior-missing_payment_method) setting when a free or paid trial offer ends. Previously, these options were available only for subscription-level free trials. You can create an invoice, pause the subscription, or cancel it if the customer doesn’t have a payment method. You can also use the [billing_cycle_anchor](https://docs.stripe.com/api/subscriptions/create.md?api-version=2026-09-30.preview#create_subscription-trial_settings-end_behavior-billing_cycle_anchor) setting to start a new billing period when a trial ends or to preserve the subscription’s existing billing cycle and create a prorated post-trial period.

The [name](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-08-26.preview#product_catalog_trial_offer_object-name) parameter has been renamed to [nickname](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-09-30.preview#product_catalog_trial_offer_object-nickname). A nickname is an internal label for organizing trial offers and isn’t shown to customers.

The [transition](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-09-30.preview#product_catalog_trial_offer_object-end_behavior-transition) property on the [end_behavior](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-09-30.preview#product_catalog_trial_offer_object-end_behavior) hash is now optional. Use [end_behavior.type](https://docs.stripe.com/api/product-catalog/trial-offer/create.md?api-version=2026-09-30.preview#create_product_catalog_trial_offer-end_behavior-type) to determine the trial offer’s end behavior.

## Why is this a breaking change?

The `name` parameter and response property are removed and replaced with `nickname`.

`end_behavior.transition` is no longer returned on all responses. Update your code to use `end_behavior.type` instead.

## Impact

You can now archive trial offers, giving you a way to retire outdated trial offers without interrupting customers who are already using them.

Trial offers now use the same [missing payment method](https://docs.stripe.com/api/subscriptions/create.md?api-version=2026-09-30.preview#create_subscription-trial_settings-end_behavior-missing_payment_method) behavior as [free trials](https://docs.stripe.com/billing/subscriptions/trials/free-trials.md). When a trial offer ends without a payment method, use `create_invoice` to continue with invoice collection, `pause` to stop billing until you resume the subscription, or `cancel` to end the subscription. These settings apply when a trial ends naturally or if you end a trial early by changing or removing the trialing item. By default, a trial offer resets the subscription’s billing cycle anchor when the trial ends. Set `billing_cycle_anchor=unchanged` when you want the subscription to retain its existing billing date and bill the period after the trial as a proration.

See [Configure trial offers on subscriptions](https://docs.stripe.com/billing/subscriptions/trials.md) for setup and migration guidance.

## Changes

#### REST API

| Endpoint | Change | Resource |
| --- | --- | --- |
| `update` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object) |

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `active` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog.TrialOffer#create](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer), [ProductCatalog.TrialOffer#update](/api/product-catalog/trial-offer/update?api-version=2026-09-30.preview#update_product_catalog_trial_offer), [ProductCatalog.TrialOffer#list](/api/product-catalog/trial-offer/list?api-version=2026-09-30.preview#list_product_catalog_trial_offers) |
| `nickname` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog.TrialOffer#create](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |
| `name` | Removed | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog.TrialOffer#create](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |

| Fields | Change | From → to |
| --- | --- | --- |
| `ProductCatalog.TrialOffer.end_behavior.transition` | Changed | `required → optional` |
| `Subscription.trial_settings.end_behavior.billing_cycle_anchor`, `SubscriptionItem.current_trial` | Changed | `optional → required` |

#### Ruby

| Method | Change | Resource |
| --- | --- | --- |
| `update` | Added | [ProductCatalog::TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `active` | Added | [ProductCatalog::TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog::TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer), [ProductCatalog::TrialOfferUpdateParams](/api/product-catalog/trial-offer/update?api-version=2026-09-30.preview#update_product_catalog_trial_offer), [ProductCatalog::TrialOfferListParams](/api/product-catalog/trial-offer/list?api-version=2026-09-30.preview#list_product_catalog_trial_offers) |
| `nickname` | Added | [ProductCatalog::TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog::TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |
| `name` | Removed | [ProductCatalog::TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog::TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |

| Fields | Change | From → to |
| --- | --- | --- |
| `ProductCatalog::TrialOffer::EndBehavior.transition` | Changed | `required → optional` |
| `Subscription::TrialSetting::EndBehavior.billing_cycle_anchor`, `SubscriptionItem.current_trial` | Changed | `optional → required` |

#### Python

| Method | Change | Resource |
| --- | --- | --- |
| `modify` | Added | [product_catalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `active` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [product_catalog.TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer), [product_catalog.TrialOfferUpdateParams](/api/product-catalog/trial-offer/update?api-version=2026-09-30.preview#update_product_catalog_trial_offer), [product_catalog.TrialOfferListParams](/api/product-catalog/trial-offer/list?api-version=2026-09-30.preview#list_product_catalog_trial_offers) |
| `nickname` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [product_catalog.TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |
| `name` | Removed | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [product_catalog.TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |

| Fields | Change | From → to |
| --- | --- | --- |
| `ProductCatalog.TrialOffer.EndBehavior.transition` | Changed | `required → optional` |
| `Subscription.TrialSetting.EndBehavior.billing_cycle_anchor`, `SubscriptionItem.current_trial` | Changed | `optional → required` |

#### PHP

| Method | Change | Resource |
| --- | --- | --- |
| `update` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `active` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog\TrialOffer.all().$params](/api/product-catalog/trial-offer/list?api-version=2026-09-30.preview#list_product_catalog_trial_offers), [ProductCatalog\TrialOffer.create().$params](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer), [ProductCatalog\TrialOffer.update().$params](/api/product-catalog/trial-offer/update?api-version=2026-09-30.preview#update_product_catalog_trial_offer) |
| `nickname` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog\TrialOffer.create().$params](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |
| `name` | Removed | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog\TrialOffer.create().$params](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |

| Fields | Change | From → to |
| --- | --- | --- |
| `ProductCatalog.TrialOffer.end_behavior.transition` | Changed | `required → optional` |
| `Subscription.trial_settings.end_behavior.billing_cycle_anchor`, `SubscriptionItem.current_trial` | Changed | `optional → required` |

#### Java

| Method | Change | Resource |
| --- | --- | --- |
| `update` | Added | [productcatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `active` | Added | [productcatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [productcatalog.TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer), [productcatalog.TrialOfferUpdateParams](/api/product-catalog/trial-offer/update?api-version=2026-09-30.preview#update_product_catalog_trial_offer), [productcatalog.TrialOfferListParams](/api/product-catalog/trial-offer/list?api-version=2026-09-30.preview#list_product_catalog_trial_offers) |
| `nickname` | Added | [productcatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [productcatalog.TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |
| `name` | Removed | [productcatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [productcatalog.TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |

#### Node.js

| Method | Change | Resource |
| --- | --- | --- |
| `update` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `active` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog.TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer), [ProductCatalog.TrialOfferUpdateParams](/api/product-catalog/trial-offer/update?api-version=2026-09-30.preview#update_product_catalog_trial_offer), [ProductCatalog.TrialOfferListParams](/api/product-catalog/trial-offer/list?api-version=2026-09-30.preview#list_product_catalog_trial_offers) |
| `nickname` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog.TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |
| `name` | Removed | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog.TrialOfferCreateParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |

| Fields | Change | From → to |
| --- | --- | --- |
| `ProductCatalog.TrialOffer.end_behavior.transition` | Changed | `required → optional` |
| `Subscription.trial_settings.end_behavior.billing_cycle_anchor`, `SubscriptionItem.current_trial` | Changed | `optional → required` |

#### Go

| Method | Change | Resource |
| --- | --- | --- |
| `Update` | Added | [ProductCatalogTrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Active` | Added | [ProductCatalogTrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalogTrialOfferListParams](/api/product-catalog/trial-offer/list?api-version=2026-09-30.preview#list_product_catalog_trial_offers), [ProductCatalogTrialOfferParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer), [ProductCatalogTrialOfferParams](/api/product-catalog/trial-offer/update?api-version=2026-09-30.preview#update_product_catalog_trial_offer) |
| `Nickname` | Added | [ProductCatalogTrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalogTrialOfferParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |
| `Name` | Removed | [ProductCatalogTrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalogTrialOfferParams](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |

#### .NET

| Method | Change | Resource |
| --- | --- | --- |
| `Update` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Active` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog.TrialOfferCreateOptions](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer), [ProductCatalog.TrialOfferUpdateOptions](/api/product-catalog/trial-offer/update?api-version=2026-09-30.preview#update_product_catalog_trial_offer), [ProductCatalog.TrialOfferListOptions](/api/product-catalog/trial-offer/list?api-version=2026-09-30.preview#list_product_catalog_trial_offers) |
| `Nickname` | Added | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog.TrialOfferCreateOptions](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |
| `Name` | Removed | [ProductCatalog.TrialOffer](/api/product-catalog/trial-offer/object?api-version=2026-09-30.preview#product_catalog_trial_offer_object), [ProductCatalog.TrialOfferCreateOptions](/api/product-catalog/trial-offer/create?api-version=2026-09-30.preview#create_product_catalog_trial_offer) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-09-30.preview`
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

- [Adds session recovery for expired customer portal sessions](https://docs.stripe.com/changelog/endive/2026-09-30/adds-session-recovery-for-expired-customer-portal-sessions.md)
- [Adds Billie company details and reference properties to Quote Preview Invoices](https://docs.stripe.com/changelog/endive/2026-09-30/adds-reference-and-company-details-payment-method-options-for-billie.md)
