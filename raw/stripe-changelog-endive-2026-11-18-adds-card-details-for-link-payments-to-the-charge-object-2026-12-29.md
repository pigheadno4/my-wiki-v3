<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/adds-card-details-for-link-payments-to-the-charge-object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds funding source details for Link payments on the Charge object

## What’s new

Adds the optional [funding_sources](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive#charge_object-payment_method_details-link-funding_sources) array under [payment_method_details](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive#charge_object-payment_method_details) on [Charge](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive) objects for [Link](https://docs.stripe.com/payments/link.md) payments. The array contains details about the underlying funding sources used in a Link transaction.

For payments with Link payment method details, the property appears at [payment_method_details.link.funding_sources](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive#charge_object-payment_method_details-link-funding_sources). For payments with card payment method details and a Link wallet, it appears at [payment_method_details.card.wallet.link.funding_sources](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive#charge_object-payment_method_details-card-wallet-link-funding_sources).

Each element in the `funding_sources` array includes a [type](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive#charge_object-payment_method_details-link-funding_sources-type) property and a corresponding object with details about the funding source.

The API returns funding source details only for Link payments funded by cards. For these payments, the `link.funding_sources[].card` hash contains card details such as brand, last four digits, expiration, funding type, network, and 3D Secure results. The structure of the `card` hash matches the structure of [payment_method_details.card](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive#charge_object-payment_method_details-card) on the [Charge](https://docs.stripe.com/api/charges/object.md?api-version=2026-11-18.endive) object. We omit `funding_sources` for Link transactions funded by sources other than cards.

This feature is available to eligible businesses with access enabled.

## Impact

You don’t need to change existing integrations. If your business has access enabled, you can [retrieve a Charge](https://docs.stripe.com/api/charges/retrieve.md?api-version=2026-11-18.endive) and read its `funding_sources` array to inspect the card used to fund a Link payment. Choose the response path that matches your [Link integration](https://docs.stripe.com/payments/link/link-payment-integrations.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `funding_sources` | Added | [Charge.payment_method_details.card.wallet.link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-card-wallet-link), [Charge.payment_method_details.link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-link) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `funding_sources` | Added | [Charge::PaymentMethodDetail::Card::Wallet::Link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-card-wallet-link), [Charge::PaymentMethodDetail::Link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-link) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `funding_sources` | Added | [Charge.PaymentMethodDetail.Card.Wallet.Link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-card-wallet-link), [Charge.PaymentMethodDetail.Link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-link) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `funding_sources` | Added | [Charge.payment_method_details.card.wallet.link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-card-wallet-link), [Charge.payment_method_details.link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-link) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `fundingSources` | Added | [Charge.payment_method_details.card.wallet.link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-card-wallet-link), [Charge.payment_method_details.link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-link) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `funding_sources` | Added | [Charge.payment_method_details.card.wallet.link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-card-wallet-link), [Charge.payment_method_details.link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-link) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `FundingSources` | Added | [ChargePaymentMethodDetailsCardWalletLink](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-card-wallet-link), [ChargePaymentMethodDetailsLink](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-link) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `FundingSources` | Added | [Charge.PaymentMethodDetails.Card.Wallet.Link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-card-wallet-link), [Charge.PaymentMethodDetails.Link](/api/charges/object?api-version=2026-11-18.endive#charge_object-payment_method_details-link) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-11-18.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v21.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v21.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.1.0](https://github.com/stripe/stripe-python/releases/tag/v17.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v23.1.0](https://github.com/stripe/stripe-php/releases/tag/v23.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v34.2.0](https://github.com/stripe/stripe-java/releases/tag/v34.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.2.0](https://github.com/stripe/stripe-node/releases/tag/v23.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.2.0](https://github.com/stripe/stripe-go/releases/tag/v87.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Allows updating the capture method on payment links](https://docs.stripe.com/changelog/endive/2026-11-18/payment-links-update-capture-method.md)
- [Adds refund reference tracking for Bizum and UPI](https://docs.stripe.com/changelog/endive/2026-11-18/refund-destination-details-bizum-upi.md)
- [Adds support for car rental and lodging industry metadata](https://docs.stripe.com/changelog/endive/2026-11-18/car-rental-and-lodging-industry-metadata.md)
- [Adds a fingerprint property for PayPay payments](https://docs.stripe.com/changelog/endive/2026-11-18/fingerprint-property-paypay-payments.md)
