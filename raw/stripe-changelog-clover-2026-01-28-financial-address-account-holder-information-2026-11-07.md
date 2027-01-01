<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-01-28/financial-address-account-holder-information -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds account holder information to Financial Address credentials for US bank accounts

## What’s new

Adds the [account_holder_name](https://docs.stripe.com/api/v2/money-management/financial-addresses/object.md?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account-account_holder_name) and [account_holder_address](https://docs.stripe.com/api/v2/money-management/financial-addresses/object.md?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account-account_holder_address) properties to the `us_bank_account` object in the [Financial Addresses API](https://docs.stripe.com/api/v2/money-management/financial-addresses/object.md?api-version=2026-01-28.preview). The `account_holder_name` property is a string value representing the name of the person or business that owns the bank account. The `account_holder_address` property is an address object containing the address information of the account holder.

## Impact

You can now provide more detailed information about US bank account holders when working with financial addresses. This additional information helps ensure accurate account identification and can support compliance requirements for financial transactions.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `account_holder_address`, `account_holder_name` | Added | [V2.MoneyManagement.FinancialAddress.credentials.us_bank_account](/api/v2/money-management/financial-addresses/object?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_holder_address`, `account_holder_name` | Added | [V2::MoneyManagement::FinancialAddress::Credential::UsBankAccount](/api/v2/money-management/financial-addresses/object?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_holder_address`, `account_holder_name` | Added | [V2.MoneyManagement.FinancialAddress.Credential.UsBankAccount](/api/v2/money-management/financial-addresses/object?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_holder_address`, `account_holder_name` | Added | [V2.MoneyManagement.FinancialAddress.credentials.us_bank_account](/api/v2/money-management/financial-addresses/object?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `accountHolderAddress`, `accountHolderName` | Added | [v2.moneymanagement.FinancialAddress.credentials.us_bank_account](/api/v2/money-management/financial-addresses/object?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_holder_address`, `account_holder_name` | Added | [V2.MoneyManagement.FinancialAddress.credentials.us_bank_account](/api/v2/money-management/financial-addresses/object?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AccountHolderAddress`, `AccountHolderName` | Added | [V2MoneyManagementFinancialAddressCredentialsUsBankAccount](/api/v2/money-management/financial-addresses/object?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AccountHolderAddress`, `AccountHolderName` | Added | [V2.MoneyManagement.FinancialAddress.Credentials.UsBankAccount](/api/v2/money-management/financial-addresses/object?api-version=2026-01-28.preview#v2_financial_address_object-credentials-us_bank_account) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-01-28.preview`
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

- [Adds the ability to relink deactivated Financial Connections Accounts](https://docs.stripe.com/changelog/clover/2026-01-28/financial-connections-relink.md)
