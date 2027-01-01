<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-09-30/opens-adjusted-flow-type-enum-and-changes-date-filtering-syntax -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Opens the adjusted flow type enum and changes the list filters for v2 Adjustments and v2 Transactions

## What’s new

Updates the shape of [v2 Adjustments](https://docs.stripe.com/api/v2/money-management/adjustments/object.md?api-version=2026-09-30.preview). Also updates the shape of List and Retrieve requests for:

- [v2 Adjustments](https://docs.stripe.com/api/v2/money-management/adjustments/object.md?api-version=2026-09-30.preview)
- [v2 Transactions](https://docs.stripe.com/api/v2/money-management/transactions/object.md?api-version=2026-09-30.preview)
- [v2 Transaction Entries](https://docs.stripe.com/api/v2/money-management/transaction-entries/object.md?api-version=2026-09-30.preview)

Updates [adjusted_flow.type](https://docs.stripe.com/api/v2/money-management/adjustments/object.md?api-version=2026-09-30.preview#v2_adjustment_object-adjusted_flow-type) on the [v2 Adjustments](https://docs.stripe.com/api/v2/money-management/adjustments/object.md?api-version=2026-09-30.preview) object to be an [open enum](https://docs.stripe.com/api/enums.md?api-version=2026-09-30.preview).

Updates the created list filters from the `created_*` format to a new `created[*]` format for List and Retrieve requests for [v2 Adjustments](https://docs.stripe.com/api/v2/money-management/adjustments/object.md?api-version=2026-09-30.preview), [v2 Transactions](https://docs.stripe.com/api/v2/money-management/transactions/object.md?api-version=2026-09-30.preview), and [v2 Transaction Entries](https://docs.stripe.com/api/v2/money-management/transaction-entries/object.md?api-version=2026-09-30.preview). Also removes the equality filter. Filters now must be one of `lt`, `lte`, `gt`, or `gte`.

## Why is this a breaking change?

An [open enum](https://docs.stripe.com/api/enums.md?api-version=2026-09-30.preview) is structurally different from a closed enum and requires changing your enum parsing logic to acommodate any arbitrary string value.

You need to update your code to migrate filters from the old `created_*` format to the new `created[*]` format.

Additionally, filters are now validated on the server side and might return error codes such as `invalid_filters` when improperly specified. This change affects both v2 Transactions and v2 Adjustments.

## Impact

Opening `adjusted_flow.type` to be an open enum allows Stripe to more easily provide a wide array of new Adjustments types, which you can use to more flexibly label transactions.

The new created list filtering syntax more closely matches existing v1 API syntax.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [V2.MoneyManagement.Adjustment#list](/api/v2/money-management/adjustments/list?api-version=2026-09-30.preview#v2_list_adjustments), [V2.MoneyManagement.Transaction#list](/api/v2/money-management/transactions/list?api-version=2026-09-30.preview#v2_list_transactions), [V2.MoneyManagement.TransactionEntry#list](/api/v2/money-management/transaction-entries/list?api-version=2026-09-30.preview#v2_list_transaction_entries) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2.MoneyManagement.Adjustment#list.created`, `V2.MoneyManagement.Transaction#list.created`, `V2.MoneyManagement.TransactionEntry#list.created` | Changed | `DateTime → an object` |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [V2::MoneyManagement::AdjustmentListParams](/api/v2/money-management/adjustments/list?api-version=2026-09-30.preview#v2_list_adjustments), [V2::MoneyManagement::TransactionEntryListParams](/api/v2/money-management/transaction-entries/list?api-version=2026-09-30.preview#v2_list_transaction_entries), [V2::MoneyManagement::TransactionListParams](/api/v2/money-management/transactions/list?api-version=2026-09-30.preview#v2_list_transactions) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2::MoneyManagement::AdjustmentListParams.created`, `V2::MoneyManagement::TransactionEntryListParams.created`, `V2::MoneyManagement::TransactionListParams.created` | Changed | `DateTime → an object` |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [v2.money_management.AdjustmentListParams](/api/v2/money-management/adjustments/list?api-version=2026-09-30.preview#v2_list_adjustments), [v2.money_management.TransactionEntryListParams](/api/v2/money-management/transaction-entries/list?api-version=2026-09-30.preview#v2_list_transaction_entries), [v2.money_management.TransactionListParams](/api/v2/money-management/transactions/list?api-version=2026-09-30.preview#v2_list_transactions) |

| Fields | Change | From → to |
| --- | --- | --- |
| `v2.money_management.AdjustmentListParams.created`, `v2.money_management.TransactionEntryListParams.created`, `v2.money_management.TransactionListParams.created` | Changed | `DateTime → an object` |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [V2\MoneyManagement\Adjustment.all().$params](/api/v2/money-management/adjustments/list?api-version=2026-09-30.preview#v2_list_adjustments), [V2\MoneyManagement\Transaction.all().$params](/api/v2/money-management/transactions/list?api-version=2026-09-30.preview#v2_list_transactions), [V2\MoneyManagement\TransactionEntry.all().$params](/api/v2/money-management/transaction-entries/list?api-version=2026-09-30.preview#v2_list_transaction_entries) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2\MoneyManagement\Adjustment.all().$params.created`, `V2\MoneyManagement\Transaction.all().$params.created`, `V2\MoneyManagement\TransactionEntry.all().$params.created` | Changed | `DateTime → an object` |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `createdGt`, `createdGte`, `createdLt`, `createdLte` | Removed | [v2.moneymanagement.AdjustmentListParams](/api/v2/money-management/adjustments/list?api-version=2026-09-30.preview#v2_list_adjustments), [v2.moneymanagement.TransactionEntryListParams](/api/v2/money-management/transaction-entries/list?api-version=2026-09-30.preview#v2_list_transaction_entries), [v2.moneymanagement.TransactionListParams](/api/v2/money-management/transactions/list?api-version=2026-09-30.preview#v2_list_transactions) |

| Fields | Change | From → to |
| --- | --- | --- |
| `v2.moneymanagement.AdjustmentListParams.created`, `v2.moneymanagement.TransactionEntryListParams.created`, `v2.moneymanagement.TransactionListParams.created` | Changed | `DateTime → an object` |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [V2.MoneyManagement.AdjustmentListParams](/api/v2/money-management/adjustments/list?api-version=2026-09-30.preview#v2_list_adjustments), [V2.MoneyManagement.TransactionEntryListParams](/api/v2/money-management/transaction-entries/list?api-version=2026-09-30.preview#v2_list_transaction_entries), [V2.MoneyManagement.TransactionListParams](/api/v2/money-management/transactions/list?api-version=2026-09-30.preview#v2_list_transactions) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2.MoneyManagement.AdjustmentListParams.created`, `V2.MoneyManagement.TransactionEntryListParams.created`, `V2.MoneyManagement.TransactionListParams.created` | Changed | `DateTime → an object` |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `CreatedGTE`, `CreatedGt`, `CreatedLT`, `CreatedLte` | Removed | [V2MoneyManagementAdjustmentListParams](/api/v2/money-management/adjustments/list?api-version=2026-09-30.preview#v2_list_adjustments), [V2MoneyManagementTransactionEntryListParams](/api/v2/money-management/transaction-entries/list?api-version=2026-09-30.preview#v2_list_transaction_entries), [V2MoneyManagementTransactionListParams](/api/v2/money-management/transactions/list?api-version=2026-09-30.preview#v2_list_transactions) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2MoneyManagementAdjustmentListParams.Created`, `V2MoneyManagementTransactionEntryListParams.Created`, `V2MoneyManagementTransactionListParams.Created` | Changed | `DateTime → an object` |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `CreatedGt`, `CreatedGte`, `CreatedLt`, `CreatedLte` | Removed | [V2.MoneyManagement.AdjustmentListOptions](/api/v2/money-management/adjustments/list?api-version=2026-09-30.preview#v2_list_adjustments), [V2.MoneyManagement.TransactionEntryListOptions](/api/v2/money-management/transaction-entries/list?api-version=2026-09-30.preview#v2_list_transaction_entries), [V2.MoneyManagement.TransactionListOptions](/api/v2/money-management/transactions/list?api-version=2026-09-30.preview#v2_list_transactions) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2.MoneyManagement.AdjustmentListOptions.Created`, `V2.MoneyManagement.TransactionEntryListOptions.Created`, `V2.MoneyManagement.TransactionListOptions.Created` | Changed | `DateTime → an object` |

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
- [Updates Financial Address request and response structure](https://docs.stripe.com/changelog/endive/2026-09-30/updating-financial-address-request-and-response-structure.md)
- [Expands Reserve Plan listing access and adds filters](https://docs.stripe.com/changelog/endive/2026-09-30/expands-reserve-plan-listing-access.md)
- [Adds a Treasury Transaction property to the Money Management Transaction update events](https://docs.stripe.com/changelog/endive/2026-09-30/treasury-transaction-property-for-money-management-transaction-update-events.md)
- [Adds deposit insurance eligibility details to Financial Accounts](https://docs.stripe.com/changelog/endive/2026-09-30/includable-insurance-eligibility-field-for-v2-financial-accounts.md)
- [Adds network fee details to estimated fees on Outbound Payment Quotes](https://docs.stripe.com/changelog/endive/2026-09-30/adds-network-fee-details-to-estimated-fees.md)
