<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-09-30/includable-insurance-eligibility-field-for-v2-financial-accounts -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds deposit insurance eligibility details to Financial Accounts

## What’s new

Adds a new includable [deposit_insurance_eligibility](https://docs.stripe.com/api/v2/money-management/financial-accounts/object.md?api-version=2026-09-30.preview#v2_financial_account_object-storage-deposit_insurance_eligibility) property to the [storage](https://docs.stripe.com/api/v2/money-management/financial-accounts/object.md?api-version=2026-09-30.preview#v2_financial_account_object-storage) hash on the [v2 Financial Account](https://docs.stripe.com/api/v2/money-management/financial-accounts/object.md?api-version=2026-09-30.preview) object. This property is an array that describes deposit insurance eligibility for funds held in the account: the bank where funds are stored, the currencies eligible for deposit insurance, and the type of insurance (such as FDIC or FDIC pass-through).

The property isn’t returned by default. To include it, pass `storage.deposit_insurance_eligibility` as a value in the [include](https://docs.stripe.com/api/v2/money-management/financial-accounts/retrieve.md?api-version=2026-09-30.preview#v2_retrieve_financial_accounts-include) parameter when you [retrieve](https://docs.stripe.com/api/v2/money-management/financial-accounts/retrieve.md?api-version=2026-09-30.preview#v2_retrieve_financial_accounts-include) or [list](https://docs.stripe.com/api/v2/money-management/financial-accounts/list.md?api-version=2026-09-30.preview#v2_list_financial_accounts-include) v2 Financial Accounts.

## Impact

You can now determine the deposit insurance eligibility of a [v2 Financial Account](https://docs.stripe.com/api/v2/money-management/financial-accounts/object.md?api-version=2026-09-30.preview) by passing `storage.deposit_insurance_eligibility` as a value in the [include](https://docs.stripe.com/api/v2/money-management/financial-accounts/retrieve.md?api-version=2026-09-30.preview#v2_retrieve_financial_accounts-include) parameter. This identifies the bank holding the funds, the deposit insurance scheme, and which currencies are eligible for coverage. Existing integrations require no changes.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Added | [V2.MoneyManagement.FinancialAccount#create.storage](/api/v2/money-management/financial-accounts/create?api-version=2026-09-30.preview#v2_create_financial_accounts-storage), [V2.MoneyManagement.FinancialAccount.storage](/api/v2/money-management/financial-accounts/object?api-version=2026-09-30.preview#v2_financial_account_object-storage) |
| `include` | Added | [V2.MoneyManagement.FinancialAccount#list](/api/v2/money-management/financial-accounts/list?api-version=2026-09-30.preview#v2_list_financial_accounts), [V2.MoneyManagement.FinancialAccount#retrieve](/api/v2/money-management/financial-accounts/retrieve?api-version=2026-09-30.preview#v2_retrieve_financial_accounts) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Added | [V2::MoneyManagement::FinancialAccount::Storage](/api/v2/money-management/financial-accounts/object?api-version=2026-09-30.preview#v2_financial_account_object-storage), [V2::MoneyManagement::FinancialAccountCreateParams::Storage](/api/v2/money-management/financial-accounts/create?api-version=2026-09-30.preview#v2_create_financial_accounts-storage) |
| `include` | Added | [V2::MoneyManagement::FinancialAccountListParams](/api/v2/money-management/financial-accounts/list?api-version=2026-09-30.preview#v2_list_financial_accounts), [V2::MoneyManagement::FinancialAccountRetrieveParams](/api/v2/money-management/financial-accounts/retrieve?api-version=2026-09-30.preview#v2_retrieve_financial_accounts) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Added | [V2.MoneyManagement.FinancialAccount.Storage](/api/v2/money-management/financial-accounts/object?api-version=2026-09-30.preview#v2_financial_account_object-storage), [v2.money_management.FinancialAccountCreateParamsStorage](/api/v2/money-management/financial-accounts/create?api-version=2026-09-30.preview#v2_create_financial_accounts-storage) |
| `include` | Added | [v2.money_management.FinancialAccountListParams](/api/v2/money-management/financial-accounts/list?api-version=2026-09-30.preview#v2_list_financial_accounts), [v2.money_management.FinancialAccountRetrieveParams](/api/v2/money-management/financial-accounts/retrieve?api-version=2026-09-30.preview#v2_retrieve_financial_accounts) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Added | [V2.MoneyManagement.FinancialAccount.storage](/api/v2/money-management/financial-accounts/object?api-version=2026-09-30.preview#v2_financial_account_object-storage), [V2\MoneyManagement\FinancialAccount.create().$params.storage](/api/v2/money-management/financial-accounts/create?api-version=2026-09-30.preview#v2_create_financial_accounts-storage) |
| `include` | Added | [V2\MoneyManagement\FinancialAccount.all().$params](/api/v2/money-management/financial-accounts/list?api-version=2026-09-30.preview#v2_list_financial_accounts), [V2\MoneyManagement\FinancialAccount.retrieve().$params](/api/v2/money-management/financial-accounts/retrieve?api-version=2026-09-30.preview#v2_retrieve_financial_accounts) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `depositInsuranceEligibility` | Added | [v2.moneymanagement.FinancialAccount.storage](/api/v2/money-management/financial-accounts/object?api-version=2026-09-30.preview#v2_financial_account_object-storage), [v2.moneymanagement.FinancialAccountCreateParams.storage](/api/v2/money-management/financial-accounts/create?api-version=2026-09-30.preview#v2_create_financial_accounts-storage) |
| `include` | Added | [v2.moneymanagement.FinancialAccountListParams](/api/v2/money-management/financial-accounts/list?api-version=2026-09-30.preview#v2_list_financial_accounts), [v2.moneymanagement.FinancialAccountRetrieveParams](/api/v2/money-management/financial-accounts/retrieve?api-version=2026-09-30.preview#v2_retrieve_financial_accounts) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `deposit_insurance_eligibility` | Added | [V2.MoneyManagement.FinancialAccount.storage](/api/v2/money-management/financial-accounts/object?api-version=2026-09-30.preview#v2_financial_account_object-storage), [V2.MoneyManagement.FinancialAccountCreateParams.storage](/api/v2/money-management/financial-accounts/create?api-version=2026-09-30.preview#v2_create_financial_accounts-storage) |
| `include` | Added | [V2.MoneyManagement.FinancialAccountListParams](/api/v2/money-management/financial-accounts/list?api-version=2026-09-30.preview#v2_list_financial_accounts), [V2.MoneyManagement.FinancialAccountRetrieveParams](/api/v2/money-management/financial-accounts/retrieve?api-version=2026-09-30.preview#v2_retrieve_financial_accounts) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DepositInsuranceEligibility` | Added | [V2MoneyManagementFinancialAccountStorage](/api/v2/money-management/financial-accounts/object?api-version=2026-09-30.preview#v2_financial_account_object-storage), [V2MoneyManagementFinancialAccountStorageParams](/api/v2/money-management/financial-accounts/create?api-version=2026-09-30.preview#v2_create_financial_accounts-storage) |
| `Include` | Added | [V2MoneyManagementFinancialAccountListParams](/api/v2/money-management/financial-accounts/list?api-version=2026-09-30.preview#v2_list_financial_accounts), [V2MoneyManagementFinancialAccountParams](/api/v2/money-management/financial-accounts/retrieve?api-version=2026-09-30.preview#v2_retrieve_financial_accounts) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DepositInsuranceEligibility` | Added | [V2.MoneyManagement.FinancialAccount.Storage](/api/v2/money-management/financial-accounts/object?api-version=2026-09-30.preview#v2_financial_account_object-storage), [V2MoneyManagementFinancialAccountStorageOptions](/api/v2/money-management/financial-accounts/create?api-version=2026-09-30.preview#v2_create_financial_accounts-storage) |
| `Include` | Added | [V2.MoneyManagement.FinancialAccountGetOptions](/api/v2/money-management/financial-accounts/retrieve?api-version=2026-09-30.preview#v2_retrieve_financial_accounts), [V2.MoneyManagement.FinancialAccountListOptions](/api/v2/money-management/financial-accounts/list?api-version=2026-09-30.preview#v2_list_financial_accounts) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-09-30.preview`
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

- [Updates the shapes of v2 Financial Address and v2 Received Credit objects](https://docs.stripe.com/changelog/endive/2026-09-30/financial-address-and-received-credit-shape-updates.md)
- [Removes level property from inbound transfer history and changes date filtering syntax for list endpoints](https://docs.stripe.com/changelog/endive/2026-09-30/removes-level-property-from-inbound-transfer-history-and-changes-date-filtering-syntax-for-list-endpoints.md)
- [Moves Financial Address test helper endpoints to the money management namespace](https://docs.stripe.com/changelog/endive/2026-09-30/moves-financial-address-test-helper-endpoints-to-the-money-management-namespace.md)
- [Opens the adjusted flow type enum and changes the list filters for v2 Adjustments and v2 Transactions](https://docs.stripe.com/changelog/endive/2026-09-30/opens-adjusted-flow-type-enum-and-changes-date-filtering-syntax.md)
- [Updates Financial Address request and response structure](https://docs.stripe.com/changelog/endive/2026-09-30/updating-financial-address-request-and-response-structure.md)
- [Expands Reserve Plan listing access and adds filters](https://docs.stripe.com/changelog/endive/2026-09-30/expands-reserve-plan-listing-access.md)
- [Adds a Treasury Transaction property to the Money Management Transaction update events](https://docs.stripe.com/changelog/endive/2026-09-30/treasury-transaction-property-for-money-management-transaction-update-events.md)
- [Adds network fee details to estimated fees on Outbound Payment Quotes](https://docs.stripe.com/changelog/endive/2026-09-30/adds-network-fee-details-to-estimated-fees.md)
