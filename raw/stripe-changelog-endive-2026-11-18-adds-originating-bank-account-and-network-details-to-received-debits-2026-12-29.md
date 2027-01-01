<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/adds-originating-bank-account-and-network-details-to-received-debits -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds originating bank account and network details to the Received Debits object

## What’s new

Adds two new properties to the bank transfer hash on the [Received Debit](https://docs.stripe.com/api/v2/money-management/received-debits/object.md?api-version=2026-11-18.preview) object in API v2.

The [network](https://docs.stripe.com/api/v2/money-management/received-debits/object.md?api-version=2026-11-18.preview) property identifies the transfer rail used for the debit (for example, `ach`).

The [originating bank account](https://docs.stripe.com/api/v2/money-management/received-debits/object.md?api-version=2026-11-18.preview) property provides a credential-based representation of the bank account that originated the debit. It includes:

- **Type**: An open enum indicating the credential format
- **Corresponding details hash**: Contains the account holder name, bank name, and routing number

In this [public preview](https://docs.stripe.com/release-phases.md) release, only the `aba` type is available, representing US ACH debits.

This change aligns the `Received Debit` object with the credential-based model already used by the [Received Credit](https://docs.stripe.com/api/v2/money-management/received-credits/object.md?api-version=2026-11-18.preview) object, replacing country-specific properties with a unified structure.

## Impact

If your integration reads bank account details from received debits, use the `originating_bank_account` and `network` properties instead of the deprecated `us_bank_account` and `payment_method_type` properties. The deprecated properties will be removed in a future preview release. Update your integration to read from the new properties and remove any references to `us_bank_account` and `payment_method_type`.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `network`, `originating_bank_account` | Added | [V2.MoneyManagement.ReceivedDebit.bank_transfer](/api/v2/money-management/received-debits/object?api-version=2026-11-18.preview#v2_received_debit_object-bank_transfer) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `network`, `originating_bank_account` | Added | [V2::MoneyManagement::ReceivedDebit::BankTransfer](/api/v2/money-management/received-debits/object?api-version=2026-11-18.preview#v2_received_debit_object-bank_transfer) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `network`, `originating_bank_account` | Added | [V2.MoneyManagement.ReceivedDebit.BankTransfer](/api/v2/money-management/received-debits/object?api-version=2026-11-18.preview#v2_received_debit_object-bank_transfer) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `network`, `originating_bank_account` | Added | [V2.MoneyManagement.ReceivedDebit.bank_transfer](/api/v2/money-management/received-debits/object?api-version=2026-11-18.preview#v2_received_debit_object-bank_transfer) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `network`, `originatingBankAccount` | Added | [v2.moneymanagement.ReceivedDebit.bank_transfer](/api/v2/money-management/received-debits/object?api-version=2026-11-18.preview#v2_received_debit_object-bank_transfer) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `network`, `originating_bank_account` | Added | [V2.MoneyManagement.ReceivedDebit.bank_transfer](/api/v2/money-management/received-debits/object?api-version=2026-11-18.preview#v2_received_debit_object-bank_transfer) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Network`, `OriginatingBankAccount` | Added | [V2MoneyManagementReceivedDebitBankTransfer](/api/v2/money-management/received-debits/object?api-version=2026-11-18.preview#v2_received_debit_object-bank_transfer) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Network`, `OriginatingBankAccount` | Added | [V2.MoneyManagement.ReceivedDebit.BankTransfer](/api/v2/money-management/received-debits/object?api-version=2026-11-18.preview#v2_received_debit_object-bank_transfer) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-11-18.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v21.2.0-beta.1](https://github.com/stripe/stripe-ruby/releases/tag/v21.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0b1](https://github.com/stripe/stripe-python/releases/tag/v17.2.0b1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v23.2.0-beta.1](https://github.com/stripe/stripe-php/releases/tag/v23.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v34.3.0-beta.1](https://github.com/stripe/stripe-java/releases/tag/v34.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0-beta.1](https://github.com/stripe/stripe-node/releases/tag/v23.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0-beta.1](https://github.com/stripe/stripe-go/releases/tag/v87.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0-beta.1](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds date filters for listing received debits in Money Management](https://docs.stripe.com/changelog/endive/2026-11-18/adds-created-filter-for-listing-received-debits-in-money-management.md)
