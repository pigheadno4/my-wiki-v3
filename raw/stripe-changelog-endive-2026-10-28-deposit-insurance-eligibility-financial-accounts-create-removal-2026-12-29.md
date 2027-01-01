<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/deposit-insurance-eligibility-financial-accounts-create-removal -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Removes deposit insurance eligibility from the create parameters for Financial Accounts

## What’s new

Removes the [deposit_insurance_eligibility](https://docs.stripe.com/api/v2/money-management/financial-accounts/create.md?api-version=2026-09-30.preview#v2_create_financial_accounts-storage-deposit_insurance_eligibility) parameter from the [create](https://docs.stripe.com/api/v2/money-management/financial-accounts/create.md?api-version=2026-10-28.preview) method for v2 Financial Accounts. Deposit insurance eligibility is a read-only property on the Financial Account response object. You can still include the property when you [retrieve a Financial Account](https://docs.stripe.com/api/v2/money-management/financial-accounts/object.md?api-version=2026-10-28.preview#v2_financial_account_object-storage-deposit_insurance_eligibility).

## Why is this a breaking change?

When creating a v2 Financial Account, you can no longer include the `deposit_insurance_eligibility` parameter in the request body. To avoid returning errors, update your integration to remove `deposit_insurance_eligibility` from your create request parameters.

## Impact

If your integration includes `deposit_insurance_eligibility` in requests to create a v2 Financial Account, remove it from the request body. Previously, this parameter was accepted but had no effect because the property is read-only.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Removed | [V2.MoneyManagement.FinancialAccount#create.storage](/api/v2/money-management/financial-accounts/create?api-version=2026-10-28.preview#v2_create_financial_accounts-storage) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Removed | [V2::MoneyManagement::FinancialAccountCreateParams::Storage](/api/v2/money-management/financial-accounts/create?api-version=2026-10-28.preview#v2_create_financial_accounts-storage) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Removed | [v2.money_management.FinancialAccountCreateParamsStorage](/api/v2/money-management/financial-accounts/create?api-version=2026-10-28.preview#v2_create_financial_accounts-storage) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Removed | [V2\MoneyManagement\FinancialAccount.create().$params.storage](/api/v2/money-management/financial-accounts/create?api-version=2026-10-28.preview#v2_create_financial_accounts-storage) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `depositInsuranceEligibility` | Removed | [v2.moneymanagement.FinancialAccountCreateParams.storage](/api/v2/money-management/financial-accounts/create?api-version=2026-10-28.preview#v2_create_financial_accounts-storage) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Removed | [V2.MoneyManagement.FinancialAccountCreateParams.storage](/api/v2/money-management/financial-accounts/create?api-version=2026-10-28.preview#v2_create_financial_accounts-storage) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `DepositInsuranceEligibility` | Removed | [V2MoneyManagementFinancialAccountStorageParams](/api/v2/money-management/financial-accounts/create?api-version=2026-10-28.preview#v2_create_financial_accounts-storage) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `DepositInsuranceEligibility` | Removed | [V2MoneyManagementFinancialAccountStorageOptions](/api/v2/money-management/financial-accounts/create?api-version=2026-10-28.preview#v2_create_financial_accounts-storage) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-10-28.preview`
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

- [Updates the Financial Addresses v2 API shape](https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-v2-api-shape-updates.md)
- [Adds support for EUR currency and SEPA networks to Financial Addresses](https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-eur-currency-sepa-networks-support.md)
- [Updates the Received Credits v2 API shape](https://docs.stripe.com/changelog/endive/2026-10-28/received-credits-v2-api-shape-updates.md)
- [Updates the settlement currency property on Financial Addresses](https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-settlement-currency.md)
- [Updates the Vaulted bank account credentials and Payout Methods v2 APIs](https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-apis.md)
- [Adds APIs and capabilities for outbound payments and transfers](https://docs.stripe.com/changelog/endive/2026-10-28/outbound-flows-api-updates.md)
- [Renames the wire network value to fedwire for Financial Address credit simulations](https://docs.stripe.com/changelog/endive/2026-10-28/wire-network-value-fedwire-rename-financial-address-credit-simulations.md)
