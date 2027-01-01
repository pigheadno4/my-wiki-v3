<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-12-18/regulated-status -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds regulated status field to card objects in several APIs

## What’s new

Provides the regulated status of a card, which indicates whether a card falls under a regulated account range. You can see this status in the `regulated_status` field of several API resources, [Charge](https://docs.stripe.com/api/charges.md?api-version=2024-12-18.acacia), [Payment Methods](https://docs.stripe.com/api/payment_methods.md?api-version=2024-12-18.acacia) and [Tokens](https://docs.stripe.com/api/tokens.md?api-version=2024-12-18.acacia).

## Impact

The regulated status indicates whether a card falls under a regulated account range.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `regulated_status` | Added | [Card](/api/issuing/cards/object?api-version=2024-12-18.acacia), [Charge.payment_method_details.card](/api/charges/object?api-version=2024-12-18.acacia#charge_object-payment_method_details-card), [ConfirmationToken.payment_method_preview.card](/api/confirmation_tokens/object?api-version=2024-12-18.acacia#confirmation_token_object-payment_method_preview-card), [PaymentMethod.card](/api/payment_methods/object?api-version=2024-12-18.acacia#payment_method_object-card) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `regulated_status` | Added | [stripe.Card](/api/issuing/cards/object?api-version=2024-12-18.acacia), [stripe.Charge.PaymentMethodDetails.Card](/api/charges/object?api-version=2024-12-18.acacia#charge_object-payment_method_details-card), [stripe.ConfirmationToken.PaymentMethodPreview.Card](/api/confirmation_tokens/object?api-version=2024-12-18.acacia#confirmation_token_object-payment_method_preview-card), [stripe.PaymentMethod.Card](/api/payment_methods/object?api-version=2024-12-18.acacia#payment_method_object-card) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `regulated_status` | Added | [Card](/api/issuing/cards/object?api-version=2024-12-18.acacia) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `regulated_status` | Added | [Card](/api/issuing/cards/object?api-version=2024-12-18.acacia), [Charge.payment_method_details.card](/api/charges/object?api-version=2024-12-18.acacia#charge_object-payment_method_details-card), [ConfirmationToken.payment_method_preview.card](/api/confirmation_tokens/object?api-version=2024-12-18.acacia#confirmation_token_object-payment_method_preview-card), [PaymentMethod.card](/api/payment_methods/object?api-version=2024-12-18.acacia#payment_method_object-card) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `regulated_status` | Added | [Card](/api/issuing/cards/object?api-version=2024-12-18.acacia), [Charge.payment_method_details.card](/api/charges/object?api-version=2024-12-18.acacia#charge_object-payment_method_details-card), [ConfirmationToken.payment_method_preview.card](/api/confirmation_tokens/object?api-version=2024-12-18.acacia#confirmation_token_object-payment_method_preview-card), [PaymentMethod.card](/api/payment_methods/object?api-version=2024-12-18.acacia#payment_method_object-card) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `RegulatedStatus` | Added | [Card](/api/issuing/cards/object?api-version=2024-12-18.acacia), [ChargePaymentMethodDetailsCard](/api/charges/object?api-version=2024-12-18.acacia#charge_object-payment_method_details-card), [ConfirmationTokenPaymentMethodPreviewCard](/api/confirmation_tokens/object?api-version=2024-12-18.acacia#confirmation_token_object-payment_method_preview-card), [PaymentMethodCard](/api/payment_methods/object?api-version=2024-12-18.acacia#payment_method_object-card) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `RegulatedStatus` | Added | [Card](/api/issuing/cards/object?api-version=2024-12-18.acacia), [ChargePaymentMethodDetailsCard](/api/charges/object?api-version=2024-12-18.acacia#charge_object-payment_method_details-card), [ConfirmationTokenPaymentMethodPreviewCard](/api/confirmation_tokens/object?api-version=2024-12-18.acacia#confirmation_token_object-payment_method_preview-card), [PaymentMethodCard](/api/payment_methods/object?api-version=2024-12-18.acacia#payment_method_object-card) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-12-18.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.3.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.4.0](https://github.com/stripe/stripe-python/releases/tag/v11.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.4.0](https://github.com/stripe/stripe-php/releases/tag/v16.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.2.0](https://github.com/stripe/stripe-java/releases/tag/v28.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.5.0](https://github.com/stripe/stripe-node/releases/tag/v17.5.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.2.0](https://github.com/stripe/stripe-go/releases/tag/v81.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
