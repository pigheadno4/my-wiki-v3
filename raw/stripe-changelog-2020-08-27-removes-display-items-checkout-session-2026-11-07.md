<!-- Source URL: https://docs.stripe.com/changelog/2020-08-27/removes-display-items-checkout-session -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Removes the display_items property from Checkout Sessions

## What’s new

Checkout Sessions no longer include the `display_items` property. Use the includable `line_items` property instead.

## Impact

Lets you access the line item details for a Checkout Session using the `line_items` property, instead of the now-removed `display_items` property. This simplifies the Checkout Session response by consolidating the line item information into a single, consistent property.

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Removed | `Checkout.Session.Checkout`, `CompatibilityChangeRemoveCheckoutSessionDisplayItemsDisplayItem` |

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `display_items` | Removed | [Checkout.Session](/api/checkout/sessions/object?api-version=2024-06-20) |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Removed | `Checkout::Session::Checkout`, `CompatibilityChangeRemoveCheckoutSessionDisplayItemsDisplayItem` |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `display_items` | Removed | [Checkout::Session](/api/checkout/sessions/object?api-version=2024-06-20) |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Removed | `CompatibilityChangeRemoveCheckoutSessionDisplayItemsDisplayItem`, `checkout.session.Checkout` |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `display_items` | Removed | [Checkout.Session](/api/checkout/sessions/object?api-version=2024-06-20) |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Removed | `Checkout.Session.Checkout`, `CompatibilityChangeRemoveCheckoutSessionDisplayItemsDisplayItem` |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `display_items` | Removed | [Checkout.Session](/api/checkout/sessions/object?api-version=2024-06-20) |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Removed | `CompatibilityChangeRemoveCheckoutSessionDisplayItemsDisplayItem`, `checkout.session.Checkout` |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `displayItems` | Removed | [checkout.Session](/api/checkout/sessions/object?api-version=2024-06-20) |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Removed | `Checkout.Session.Checkout`, `CompatibilityChangeRemoveCheckoutSessionDisplayItemsDisplayItem` |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `display_items` | Removed | [Checkout.Session](/api/checkout/sessions/object?api-version=2024-06-20) |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Removed | `CheckoutSessionCheckout`, `CompatibilityChangeRemoveCheckoutSessionDisplayItemsDisplayItem` |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `DisplayItems` | Removed | [CheckoutSession](/api/checkout/sessions/object?api-version=2024-06-20) |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Removed | `Checkout.Session.Checkout`, `CompatibilityChangeRemoveCheckoutSessionDisplayItemsDisplayItem` |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `DisplayItems` | Removed | [Checkout.Session](/api/checkout/sessions/object?api-version=2024-06-20) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2020-08-27`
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
