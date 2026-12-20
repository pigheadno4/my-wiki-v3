<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-08-26/adds-connect-parameters-to-the-payment-link-update-method -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for updating Connect parameters of an existing Payment Link

## What’s new

Adds [application_fee_amount](https://docs.stripe.com/api/payment-link/update.md?api-version=2026-08-26.dahlia#update_payment_link-application_fee_amount), [application_fee_percent](https://docs.stripe.com/api/payment-link/update.md?api-version=2026-08-26.dahlia#update_payment_link-application_fee_percent), [on_behalf_of](https://docs.stripe.com/api/payment-link/update.md?api-version=2026-08-26.dahlia#update_payment_link-on_behalf_of), and [transfer_data](https://docs.stripe.com/api/payment-link/update.md?api-version=2026-08-26.dahlia#update_payment_link-transfer_data) as parameters on the [update a Payment Link](https://docs.stripe.com/api/payment-link/update.md?api-version=2026-08-26.dahlia) method. These parameters were previously available only on the [create a Payment Link](https://docs.stripe.com/api/payment-link/create.md?api-version=2026-08-26.dahlia) method. You can also pass an empty string to unset any of these parameters.

This updated money movement configuration applies to all Checkout Sessions created from the [Payment Link](https://docs.stripe.com/payment-links.md) after this change. Existing, active sessions aren’t affected.

## Impact

If you use [Connect](https://docs.stripe.com/connect.md) with Payment Links, you can modify application fees, destination charges, and on-behalf-of settings on an existing Payment Link without needing to create a separate one.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `application_fee_amount`, `application_fee_percent`, `on_behalf_of`, `transfer_data` | Added | [PaymentLink#update](/api/payment-link/update?api-version=2026-08-26.dahlia#update_payment_link) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `application_fee_amount`, `application_fee_percent`, `on_behalf_of`, `transfer_data` | Added | [PaymentLinkUpdateParams](/api/payment-link/update?api-version=2026-08-26.dahlia#update_payment_link) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `application_fee_amount`, `application_fee_percent`, `on_behalf_of`, `transfer_data` | Added | [PaymentLinkModifyParams](/api/payment-link/update?api-version=2026-08-26.dahlia#update_payment_link) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `application_fee_amount`, `application_fee_percent`, `on_behalf_of`, `transfer_data` | Added | [PaymentLink.update().$params](/api/payment-link/update?api-version=2026-08-26.dahlia#update_payment_link) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `applicationFeeAmount`, `applicationFeePercent`, `onBehalfOf`, `transferData` | Added | [PaymentLinkUpdateParams](/api/payment-link/update?api-version=2026-08-26.dahlia#update_payment_link) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `application_fee_amount`, `application_fee_percent`, `on_behalf_of`, `transfer_data` | Added | [PaymentLinkUpdateParams](/api/payment-link/update?api-version=2026-08-26.dahlia#update_payment_link) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `ApplicationFeeAmount`, `ApplicationFeePercent`, `OnBehalfOf`, `TransferData` | Added | [PaymentLinkParams](/api/payment-link/update?api-version=2026-08-26.dahlia#update_payment_link) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `ApplicationFeeAmount`, `ApplicationFeePercent`, `OnBehalfOf`, `TransferData` | Added | [PaymentLinkUpdateOptions](/api/payment-link/update?api-version=2026-08-26.dahlia#update_payment_link) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-08-26.dahlia`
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

- [Adds a funding source identifier to Link payments](https://docs.stripe.com/changelog/dahlia/2026-08-26/adds-funding-source-group-property-for-link-payments.md)
- [Adds new error codes for payment method failures](https://docs.stripe.com/changelog/dahlia/2026-08-26/adds-payment-method-error-codes.md)
- [Adds the ability to restrict card funding types in Checkout Sessions](https://docs.stripe.com/changelog/dahlia/2026-08-26/adds-card-funding-type-filtering-to-checkout-sessions.md)
- [Adds support for metadata in confirmation tokens](https://docs.stripe.com/changelog/dahlia/2026-08-26/adds-metadata-support-to-confirmation-tokens.md)
- [Adds a funding source identifier to Link wallet card payments](https://docs.stripe.com/changelog/dahlia/2026-08-26/adds-funding-source-group-property-to-link-wallet-payments-on-card-charges.md)
