<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-07-29/issuing-cards-shipping-address-business-name -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the business name field to the shipping address for Issuing cards

## What’s new

Adds the optional [business_name](https://docs.stripe.com/api/issuing/cards/create.md?api-version=2026-07-29.dahlia#create_issuing_card-shipping-business_name) parameter to the [shipping](https://docs.stripe.com/api/issuing/cards/create.md?api-version=2026-07-29.dahlia#create_issuing_card-shipping) hash when you [create](https://docs.stripe.com/api/issuing/cards/create.md?api-version=2026-07-29.dahlia) or [update](https://docs.stripe.com/api/issuing/cards/update.md?api-version=2026-07-29.dahlia) an Issuing Card object. When you provide this value and it’s supported by the shipping configuration, the business name appears on the shipping label along with the cardholder’s address.

The [business_name](https://docs.stripe.com/api/issuing/cards/object.md?api-version=2026-07-29.dahlia#issuing_card_object-shipping-business_name) value (up to 50 characters) is returned in the [Card](https://docs.stripe.com/api/issuing/cards/object.md?api-version=2026-07-29.dahlia) object. It’s also returned in related [Authorization](https://docs.stripe.com/api/issuing/authorizations/object.md?api-version=2026-07-29.dahlia), [Transaction](https://docs.stripe.com/api/treasury/transactions/object.md?api-version=2026-07-29.dahlia), and [TransactionEntry](https://docs.stripe.com/api/treasury/transaction_entries/object.md?api-version=2026-07-29.dahlia) objects.

## Impact

You can now include a business name on the shipping label for an Issuing card. When you’re shipping to a commercial address, set `shipping.business_name` when you [create](https://docs.stripe.com/api/issuing/cards/create.md?api-version=2026-07-29.dahlia) or [update](https://docs.stripe.com/api/issuing/cards/update.md?api-version=2026-07-29.dahlia) a card to include a business name on the shipping label.

Including a business name helps ensure successful delivery when shipping cards to recipients at office buildings or other commercial addresses where a business name is required for delivery.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `business_name` | Added | [Issuing.Card#create.shipping](/api/issuing/cards/create?api-version=2026-07-29.dahlia#create_issuing_card-shipping), [Issuing.Card#update.shipping](/api/issuing/cards/update?api-version=2026-07-29.dahlia#update_issuing_card-shipping), [Issuing.Card.shipping](/api/issuing/cards/object?api-version=2026-07-29.dahlia#issuing_card_object-shipping) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `business_name` | Added | [Issuing::Card::Shipping](/api/issuing/cards/object?api-version=2026-07-29.dahlia#issuing_card_object-shipping), [Issuing::CardCreateParams::Shipping](/api/issuing/cards/create?api-version=2026-07-29.dahlia#create_issuing_card-shipping), [Issuing::CardUpdateParams::Shipping](/api/issuing/cards/update?api-version=2026-07-29.dahlia#update_issuing_card-shipping) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `business_name` | Added | [Issuing.Card.Shipping](/api/issuing/cards/object?api-version=2026-07-29.dahlia#issuing_card_object-shipping), [issuing.CardCreateParamsShipping](/api/issuing/cards/create?api-version=2026-07-29.dahlia#create_issuing_card-shipping), [issuing.CardModifyParamsShipping](/api/issuing/cards/update?api-version=2026-07-29.dahlia#update_issuing_card-shipping) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `business_name` | Added | [Issuing.Card.shipping](/api/issuing/cards/object?api-version=2026-07-29.dahlia#issuing_card_object-shipping), [Issuing\Card.create().$params.shipping](/api/issuing/cards/create?api-version=2026-07-29.dahlia#create_issuing_card-shipping), [Issuing\Card.update().$params.shipping](/api/issuing/cards/update?api-version=2026-07-29.dahlia#update_issuing_card-shipping) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `businessName` | Added | [issuing.Card.shipping](/api/issuing/cards/object?api-version=2026-07-29.dahlia#issuing_card_object-shipping), [issuing.CardCreateParams.shipping](/api/issuing/cards/create?api-version=2026-07-29.dahlia#create_issuing_card-shipping), [issuing.CardUpdateParams.shipping](/api/issuing/cards/update?api-version=2026-07-29.dahlia#update_issuing_card-shipping) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `business_name` | Added | [Issuing.Card.shipping](/api/issuing/cards/object?api-version=2026-07-29.dahlia#issuing_card_object-shipping), [Issuing.CardCreateParams.shipping](/api/issuing/cards/create?api-version=2026-07-29.dahlia#create_issuing_card-shipping), [Issuing.CardUpdateParams.shipping](/api/issuing/cards/update?api-version=2026-07-29.dahlia#update_issuing_card-shipping) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `BusinessName` | Added | [IssuingCardShipping](/api/issuing/cards/object?api-version=2026-07-29.dahlia#issuing_card_object-shipping), [IssuingCardShippingParams](/api/issuing/cards/create?api-version=2026-07-29.dahlia#create_issuing_card-shipping) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `BusinessName` | Added | [Issuing.Card.Shipping](/api/issuing/cards/object?api-version=2026-07-29.dahlia#issuing_card_object-shipping), [IssuingCardShippingOptions](/api/issuing/cards/create?api-version=2026-07-29.dahlia#create_issuing_card-shipping) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-07-29.dahlia`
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

- [Adds Correos as an Issuing card shipping carrier in the EU](https://docs.stripe.com/changelog/dahlia/2026-07-29/adds-correos-as-an-issuing-card-shipping-carrier-in-the-eu.md)
