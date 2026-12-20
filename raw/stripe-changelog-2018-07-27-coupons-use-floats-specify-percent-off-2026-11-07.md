<!-- Source URL: https://docs.stripe.com/changelog/2018-07-27/coupons-use-floats-specify-percent-off -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Coupons now use floats rather than integers to specify percent_off

## What’s new

We deprecated the `percent_off_precise` field, and replaced it with the `percent_off` field for coupons. This changes the percentage representation from an integer to a float, with a precision of two decimal places.

## Impact

Lets you more precisely discount percentages in coupons, which lets you create discounts with fractional percentages. For example, instead of only whole number percentages, you can set discounts like 10.50%.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `percent_off_precise` | Removed | [Coupon](/api/coupons/object?api-version=2024-06-20) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Coupon#create.percent_off`, `Coupon.percent_off` | Changed | `longInteger → number` |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `percent_off_precise` | Removed | [Coupon](/api/coupons/object?api-version=2024-06-20) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Coupon.percent_off`, `CouponCreateParams.percent_off` | Changed | `longInteger → number` |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `percent_off_precise` | Removed | [Coupon](/api/coupons/object?api-version=2024-06-20) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Coupon.percent_off`, `CouponCreateParams.percent_off` | Changed | `longInteger → number` |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `percent_off_precise` | Removed | [Coupon](/api/coupons/object?api-version=2024-06-20) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Coupon.create().$params.percent_off`, `Coupon.percent_off` | Changed | `longInteger → number` |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `percentOffPrecise` | Removed | [Coupon](/api/coupons/object?api-version=2024-06-20) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Coupon.percentOff`, `CouponCreateParams.percentOff` | Changed | `longInteger → number` |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `percent_off_precise` | Removed | [Coupon](/api/coupons/object?api-version=2024-06-20) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Coupon.percent_off`, `CouponCreateParams.percent_off` | Changed | `longInteger → number` |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `PercentOffPrecise` | Removed | [Coupon](/api/coupons/object?api-version=2024-06-20) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Coupon.PercentOff`, `CouponParams.PercentOff` | Changed | `longInteger → number` |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `PercentOffPrecise` | Removed | [Coupon](/api/coupons/object?api-version=2024-06-20) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Coupon.PercentOff`, `CouponCreateOptions.PercentOff` | Changed | `longInteger → number` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2018-07-27`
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
