<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/issuing-cards-shipping-timestamps -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds shipping timestamps to Issuing Cards

## What’s new

Adds the [shipped_at](https://docs.stripe.com/api/issuing/cards/object.md?api-version=2026-10-28.endive#issuing_card_object-shipping-shipped_at) and [delivered_at](https://docs.stripe.com/api/issuing/cards/object.md?api-version=2026-10-28.endive#issuing_card_object-shipping-delivered_at) properties to the [shipping](https://docs.stripe.com/api/issuing/cards/object.md?api-version=2026-10-28.endive#issuing_card_object-shipping) hash on the [Issuing Card](https://docs.stripe.com/api/issuing/cards/object.md?api-version=2026-10-28.endive) object. These nullable Unix timestamps indicate when a physical card was reported as shipped or delivered. Each property returns null until Stripe records the corresponding time.

The properties also appear on the nested `card` object in [Issuing Authorizations](https://docs.stripe.com/api/issuing/authorizations.md?api-version=2026-10-28.endive), Treasury Transactions, and Treasury Transaction Entries.

In a sandbox, Stripe sets `shipped_at` when you transition a card to `shipped` and sets `delivered_at` when you transition it to `delivered`.

## Impact

If your integration processes [Issuing](https://docs.stripe.com/issuing.md) card shipping data, use `shipped_at` and `delivered_at` from the card’s `shipping` object to track when the card was shipped and delivered instead of relying only on its status.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `delivered_at`, `shipped_at` | Added | [Issuing.Card.shipping](/api/issuing/cards/object?api-version=2026-10-28.endive#issuing_card_object-shipping) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `delivered_at`, `shipped_at` | Added | [Issuing::Card::Shipping](/api/issuing/cards/object?api-version=2026-10-28.endive#issuing_card_object-shipping) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `delivered_at`, `shipped_at` | Added | [Issuing.Card.Shipping](/api/issuing/cards/object?api-version=2026-10-28.endive#issuing_card_object-shipping) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `delivered_at`, `shipped_at` | Added | [Issuing.Card.shipping](/api/issuing/cards/object?api-version=2026-10-28.endive#issuing_card_object-shipping) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `deliveredAt`, `shippedAt` | Added | [issuing.Card.shipping](/api/issuing/cards/object?api-version=2026-10-28.endive#issuing_card_object-shipping) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `delivered_at`, `shipped_at` | Added | [Issuing.Card.shipping](/api/issuing/cards/object?api-version=2026-10-28.endive#issuing_card_object-shipping) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DeliveredAt`, `ShippedAt` | Added | [IssuingCardShipping](/api/issuing/cards/object?api-version=2026-10-28.endive#issuing_card_object-shipping) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DeliveredAt`, `ShippedAt` | Added | [Issuing.Card.Shipping](/api/issuing/cards/object?api-version=2026-10-28.endive#issuing_card_object-shipping) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-10-28.endive`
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
