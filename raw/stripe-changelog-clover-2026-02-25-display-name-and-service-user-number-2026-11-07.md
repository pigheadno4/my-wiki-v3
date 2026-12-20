<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-02-25/display-name-and-service-user-number -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds display name and service user number to Bacs Direct Debit mandates

## What’s new

Adds the [display_name](https://docs.stripe.com/api/mandates/object.md?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit-display_name) and [service_user_number](https://docs.stripe.com/api/mandates/object.md?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit-service_user_number) properties to the [Mandate](https://docs.stripe.com/api/mandates/object.md?api-version=2026-02-25.clover) object for [Bacs Direct Debit](https://docs.stripe.com/payments/bacs-debit.md) transactions. The `display_name` is the display name for the account on the mandate. The `service_user_number` is the service user number for the account on the mandate.

These properties provide information for Bacs Direct Debit transactions, helping platforms to manage custom branding across multiple connected accounts.

## Impact

You can now access the display name and service user number for Bacs Direct Debit mandates. This information helps you provide better customer support by matching payments to the names customers see on their bank statements, and enables more detailed reconciliation and reporting for your Bacs Direct Debit transactions.

If you’re building customer-facing interfaces or reporting tools that display mandate information, you can now include these additional identification details to improve clarity and transparency.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `display_name`, `service_user_number` | Added | [Mandate.payment_method_details.bacs_debit](/api/mandates/object?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `display_name`, `service_user_number` | Added | [Mandate::PaymentMethodDetail::BacsDebit](/api/mandates/object?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `display_name`, `service_user_number` | Added | [Mandate.PaymentMethodDetail.BacsDebit](/api/mandates/object?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `display_name`, `service_user_number` | Added | [Mandate.payment_method_details.bacs_debit](/api/mandates/object?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `displayName`, `serviceUserNumber` | Added | [Mandate.payment_method_details.bacs_debit](/api/mandates/object?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `display_name`, `service_user_number` | Added | [Mandate.payment_method_details.bacs_debit](/api/mandates/object?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DisplayName`, `ServiceUserNumber` | Added | [MandatePaymentMethodDetailsBacsDebit](/api/mandates/object?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DisplayName`, `ServiceUserNumber` | Added | [Mandate.PaymentMethodDetails.BacsDebit](/api/mandates/object?api-version=2026-02-25.clover#mandate_object-payment_method_details-bacs_debit) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-02-25.clover`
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

- [Adds events for reserve holds, releases, and plans](https://docs.stripe.com/changelog/clover/2026-02-25/reserve-holds-releases-plans-events.md)
- [Adds transaction purpose to PaymentIntents for US bank account payments](https://docs.stripe.com/changelog/clover/2026-02-25/us-bank-account-payments-transaction-purpose.md)
- [Makes Boleto tax ID nullable in payment method details for Payment Records](https://docs.stripe.com/changelog/clover/2026-02-25/makes-tax-id-field-nullable-in-boleto-payment-method-details.md)
