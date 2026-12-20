<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-10-29/payment-links-name-collection -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for collecting business and individual names on Payment Links

## What’s new

Adds the [name_collection](https://docs.stripe.com/api/checkout/sessions/object.md?api-version=2025-10-29.clover#payment_link_object-name_collection) parameter to [Payment Links](https://docs.stripe.com/api/payment-link.md?api-version=2025-10-29.clover). With this parameter, you can collect [business names](https://docs.stripe.com/api/checkout/sessions/object.md?api-version=2025-10-29.clover#payment_link_object-name_collection-business) and [full individual names](https://docs.stripe.com/api/checkout/sessions/object.md?api-version=2025-10-29.clover#payment_link_object-name_collection-individual) as optional or required fields during checkout.

## Impact

You can now collect business and individual names from customers when using a [Payment Link](https://docs.stripe.com/api/payment-link.md?api-version=2025-10-29.clover). You can specify whether you want to collect a customer’s full name, business name, or both. You can also mark the name fields as optional or required.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `name_collection` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover), [PaymentLink#create](/api/payment-link/create?api-version=2025-10-29.clover), [PaymentLink#update](/api/payment-link/update?api-version=2025-10-29.clover) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `name_collection` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover), [PaymentLink::CreateParams](/api/payment-link/create?api-version=2025-10-29.clover), [PaymentLink::UpdateParams](/api/payment-link/update?api-version=2025-10-29.clover) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `name_collection` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover), [PaymentLink.CreateParams](/api/payment-link/create?api-version=2025-10-29.clover), [PaymentLink.ModifyParams](/api/payment-link/update?api-version=2025-10-29.clover) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `name_collection` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover), [PaymentLink.create().$params](/api/payment-link/create?api-version=2025-10-29.clover), [PaymentLink.update().$params](/api/payment-link/update?api-version=2025-10-29.clover) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `nameCollection` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover), [PaymentLinkCreateParams](/api/payment-link/create?api-version=2025-10-29.clover), [PaymentLinkUpdateParams](/api/payment-link/update?api-version=2025-10-29.clover) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `name_collection` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover), [PaymentLinkCreateParams](/api/payment-link/create?api-version=2025-10-29.clover), [PaymentLinkUpdateParams](/api/payment-link/update?api-version=2025-10-29.clover) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `NameCollection` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover), [PaymentLinkParams](/api/payment-link/create?api-version=2025-10-29.clover) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `NameCollection` | Added | [PaymentLink](/api/payment-link/object?api-version=2025-10-29.clover), [PaymentLinkCreateOptions](/api/payment-link/create?api-version=2025-10-29.clover), [PaymentLinkUpdateOptions](/api/payment-link/update?api-version=2025-10-29.clover) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-10-29.clover`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v17.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v17.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v13.1.0](https://github.com/stripe/stripe-python/releases/tag/v13.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v18.1.0](https://github.com/stripe/stripe-php/releases/tag/v18.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v30.1.0](https://github.com/stripe/stripe-java/releases/tag/v30.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v19.2.0](https://github.com/stripe/stripe-node/releases/tag/v19.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v83.1.0](https://github.com/stripe/stripe-go/releases/tag/v83.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v49.1.0](https://github.com/stripe/stripe-dotnet/releases/tag/v49.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
