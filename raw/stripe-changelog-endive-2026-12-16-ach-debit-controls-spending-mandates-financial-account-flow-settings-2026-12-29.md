<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/ach-debit-controls-spending-mandates-financial-account-flow-settings -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds ACH debit controls through Spending Mandates and Financial Account flow settings

## What’s new

Adds controls for external ACH debits on Treasury Financial Accounts where [type](https://docs.stripe.com/api/v2/money-management/financial-accounts/object.md?api-version=2026-12-16.preview#v2_financial_account_object-type) is `storage` by adding the [flow_settings](https://docs.stripe.com/api/v2/money-management/financial-accounts/object.md?api-version=2026-12-16.preview#v2_financial_account_object-flow_settings) property. You can turn ACH debits on or off, require matching active spending mandates, and set a per-debit transaction limit by configuring [flow_settings.received_debits.ach](https://docs.stripe.com/api/v2/money-management/financial-accounts/update.md?api-version=2026-12-16.preview#v2_update_financial_accounts-flow_settings-received_debits-ach) when you update a Financial Account.

These controls don’t affect microdeposit ACH debits (amount is 1 USD or less).

Adds the [SpendingMandate](https://docs.stripe.com/api/v2/money-management/spending-mandates/object.md?api-version=2026-12-16.preview) resource, which authorizes a counterparty to debit a financial account. [Create](https://docs.stripe.com/api/v2/money-management/spending-mandates/create.md?api-version=2026-12-16.preview) an ACH spending mandate for an originator’s ACH Company ID and the financial address it debits. You can also set a transaction limit on the mandate that overrides the financial account’s limit. You can retrieve, update, list, and cancel spending mandates. We send the `v2.money_management.spending_mandate.created`, `v2.money_management.spending_mandate.updated`, and `v2.money_management.spending_mandate.canceled` events.

Adds the [bank_transfer.spending_mandate](https://docs.stripe.com/api/v2/money-management/received-debits/object.md?api-version=2026-12-16.preview#v2_received_debit_object-bank_transfer-spending_mandate) property to Received Debits and a [spending_mandate](https://docs.stripe.com/api/v2/money-management/received-debits/list.md?api-version=2026-12-16.preview#v2_list_received_debits-spending_mandate) filter when you list Received Debits.

When a control blocks an ACH debit, the debit fails with one of these [status_details.failed.reason](https://docs.stripe.com/api/v2/money-management/received-debits/object.md?api-version=2026-12-16.preview#v2_received_debit_object-status_details-failed-reason) values:

- `debits_disabled`: ACH debits are disabled on the financial account.
- `no_mandate`: The financial account requires a mandate, and no matching active mandate exists.
- `transaction_limit_exceeded`: The debit exceeds the transaction limit configured on the matching mandate or the financial account.

To simulate a received debit in a sandbox, use the [debit test helper](https://docs.stripe.com/api/v2/money-management/financial-addresses/debit.md?api-version=2026-12-16.preview). For setup details, see [Configure ACH debit settings](https://docs.stripe.com/treasury/connect/moving-money/received-debits.md#configure-ach-debit-settings).

## Impact

Use these controls to limit which vendors can debit a financial account through ACH and how much each debit can be. If you don’t configure them, ACH debits stay on and don’t require a mandate. However, these controls don’t affect microdeposit ACH debits (amount is 1 USD or less).

Before you set [flow_settings.received_debits.ach.mandate_behavior](https://docs.stripe.com/api/v2/money-management/financial-accounts/update.md?api-version=2026-12-16.preview#v2_update_financial_accounts-flow_settings-received_debits-ach-mandate_behavior) to `required`, create spending mandates for every vendor you expect to debit the account. Otherwise, we reject their debits with `no_mandate`, except microdeposit ACH debits, which don’t require a mandate.

For setup details, see [Configure ACH debit settings](https://docs.stripe.com/treasury/connect/moving-money/received-debits.md#configure-ach-debit-settings).

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object), [V2.MoneyManagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |

| Endpoints | Change | Resources |
| --- | --- | --- |
| `cancel`, `create`, `list`, `retrieve`, `update` | Added | [V2.MoneyManagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |
| `debit` | Added | [V2.MoneyManagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object) |

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `flow_settings` | Added | [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-12-16.preview#v2_financial_account_object), [V2.MoneyManagement.FinancialAccount#update](/api/v2/money-management/financial-accounts/update?api-version=2026-12-16.preview#v2_update_financial_accounts) |
| `spending_mandate` | Added | [V2.MoneyManagement.ReceivedDebit#list](/api/v2/money-management/received-debits/list?api-version=2026-12-16.preview#v2_list_received_debits), [V2.MoneyManagement.ReceivedDebit.bank_transfer](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-bank_transfer) |

| Values | Change | Enum |
| --- | --- | --- |
| `debits_disabled`, `no_mandate`, `transaction_limit_exceeded` | Added | [V2.MoneyManagement.ReceivedDebit.status_details.failed.reason](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-status_details-failed-reason) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementSpendingMandateCanceledEvent`, `V2MoneyManagementSpendingMandateCreatedEvent`, `V2MoneyManagementSpendingMandateUpdatedEvent` | Added | `V2.MoneyManagement.SpendingMandate` |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2::MoneyManagement::FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object), [V2::MoneyManagement::SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `cancel`, `create`, `list`, `retrieve`, `update` | Added | [V2::MoneyManagement::SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |
| `debit` | Added | [V2::MoneyManagement::FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `flow_settings` | Added | [V2::MoneyManagement::FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-12-16.preview#v2_financial_account_object), [V2::MoneyManagement::FinancialAccountUpdateParams](/api/v2/money-management/financial-accounts/update?api-version=2026-12-16.preview#v2_update_financial_accounts) |
| `spending_mandate` | Added | [V2::MoneyManagement::ReceivedDebit::BankTransfer](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-bank_transfer), [V2::MoneyManagement::ReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-12-16.preview#v2_list_received_debits) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementSpendingMandateCanceledEvent`, `V2MoneyManagementSpendingMandateCreatedEvent`, `V2MoneyManagementSpendingMandateUpdatedEvent` | Added | `V2::MoneyManagement::SpendingMandate` |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.money_management.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object), [v2.money_management.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `cancel`, `create`, `list`, `modify`, `retrieve` | Added | [v2.money_management.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |
| `debit` | Added | [v2.money_management.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `flow_settings` | Added | [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-12-16.preview#v2_financial_account_object), [v2.money_management.FinancialAccountModifyParams](/api/v2/money-management/financial-accounts/update?api-version=2026-12-16.preview#v2_update_financial_accounts) |
| `spending_mandate` | Added | [V2.MoneyManagement.ReceivedDebit.BankTransfer](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-bank_transfer), [v2.money_management.ReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-12-16.preview#v2_list_received_debits) |

| Values | Change | Enum |
| --- | --- | --- |
| `debits_disabled`, `no_mandate`, `transaction_limit_exceeded` | Added | [V2.MoneyManagement.ReceivedDebit.StatusDetail.Failed.reason](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-status_details-failed-reason) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementSpendingMandateCanceledEvent`, `V2MoneyManagementSpendingMandateCreatedEvent`, `V2MoneyManagementSpendingMandateUpdatedEvent` | Added | `v2.money_management.SpendingMandate` |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object), [V2.MoneyManagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `all`, `cancel`, `create`, `retrieve`, `update` | Added | [V2.MoneyManagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |
| `debit` | Added | [V2.MoneyManagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `flow_settings` | Added | [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-12-16.preview#v2_financial_account_object), [V2\MoneyManagement\FinancialAccount.update().$params](/api/v2/money-management/financial-accounts/update?api-version=2026-12-16.preview#v2_update_financial_accounts) |
| `spending_mandate` | Added | [V2.MoneyManagement.ReceivedDebit.bank_transfer](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-bank_transfer), [V2\MoneyManagement\ReceivedDebit.all().$params](/api/v2/money-management/received-debits/list?api-version=2026-12-16.preview#v2_list_received_debits) |

| Values | Change | Enum |
| --- | --- | --- |
| `debits_disabled`, `no_mandate`, `transaction_limit_exceeded` | Added | [V2.MoneyManagement.ReceivedDebit.status_details.failed.reason](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-status_details-failed-reason) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementSpendingMandateCanceledEvent`, `V2MoneyManagementSpendingMandateCreatedEvent`, `V2MoneyManagementSpendingMandateUpdatedEvent` | Added | `V2.MoneyManagement.SpendingMandate` |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.moneymanagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object), [v2.moneymanagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `cancel`, `create`, `list`, `retrieve`, `update` | Added | [v2.moneymanagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |
| `debit` | Added | [v2.moneymanagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `flowSettings` | Added | [v2.moneymanagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-12-16.preview#v2_financial_account_object), [v2.moneymanagement.FinancialAccountUpdateParams](/api/v2/money-management/financial-accounts/update?api-version=2026-12-16.preview#v2_update_financial_accounts) |
| `spendingMandate` | Added | [v2.moneymanagement.ReceivedDebit.bank_transfer](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-bank_transfer), [v2.moneymanagement.ReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-12-16.preview#v2_list_received_debits) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementSpendingMandateCanceledEvent`, `V2MoneyManagementSpendingMandateCreatedEvent`, `V2MoneyManagementSpendingMandateUpdatedEvent` | Added | `v2.moneymanagement.SpendingMandate` |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object), [V2.MoneyManagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `cancel`, `create`, `list`, `retrieve`, `update` | Added | [V2.MoneyManagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |
| `debit` | Added | [V2.MoneyManagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `flow_settings` | Added | [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-12-16.preview#v2_financial_account_object), [V2.MoneyManagement.FinancialAccountUpdateParams](/api/v2/money-management/financial-accounts/update?api-version=2026-12-16.preview#v2_update_financial_accounts) |
| `spending_mandate` | Added | [V2.MoneyManagement.ReceivedDebit.bank_transfer](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-bank_transfer), [V2.MoneyManagement.ReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-12-16.preview#v2_list_received_debits) |

| Values | Change | Enum |
| --- | --- | --- |
| `debits_disabled`, `no_mandate`, `transaction_limit_exceeded` | Added | [V2.MoneyManagement.ReceivedDebit.status_details.failed.reason](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-status_details-failed-reason) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementSpendingMandateCanceledEvent`, `V2MoneyManagementSpendingMandateCreatedEvent`, `V2MoneyManagementSpendingMandateUpdatedEvent` | Added | `V2.MoneyManagement.SpendingMandate` |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2MoneyManagementFinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object), [V2MoneyManagementSpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Cancel`, `Get`, `List`, `New`, `Update` | Added | [V2MoneyManagementSpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |
| `Debit` | Added | [V2MoneyManagementFinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `FlowSettings` | Added | [V2MoneyManagementFinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-12-16.preview#v2_financial_account_object), [V2MoneyManagementFinancialAccountParams](/api/v2/money-management/financial-accounts/update?api-version=2026-12-16.preview#v2_update_financial_accounts) |
| `SpendingMandate` | Added | [V2MoneyManagementReceivedDebitBankTransfer](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-bank_transfer), [V2MoneyManagementReceivedDebitListParams](/api/v2/money-management/received-debits/list?api-version=2026-12-16.preview#v2_list_received_debits) |

| Values | Change | Enum |
| --- | --- | --- |
| `debits_disabled`, `no_mandate`, `transaction_limit_exceeded` | Added | [V2MoneyManagementReceivedDebitStatusDetailsFailed.Reason](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-status_details-failed-reason) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementSpendingMandateCanceledEvent`, `V2MoneyManagementSpendingMandateCreatedEvent`, `V2MoneyManagementSpendingMandateUpdatedEvent` | Added | `V2MoneyManagementSpendingMandate` |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object), [V2.MoneyManagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Cancel`, `Create`, `Get`, `List`, `Update` | Added | [V2.MoneyManagement.SpendingMandate](/api/v2/money-management/spending-mandates/object?api-version=2026-12-16.preview#v2_spending_mandate_object) |
| `Debit` | Added | [V2.MoneyManagement.FinancialAddressDebitSimulation](/api/v2/money-management/financial-addresses/debit-simulation/object?api-version=2026-12-16.preview#v2_financial_address_debit_simulation_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `FlowSettings` | Added | [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-12-16.preview#v2_financial_account_object), [V2.MoneyManagement.FinancialAccountUpdateOptions](/api/v2/money-management/financial-accounts/update?api-version=2026-12-16.preview#v2_update_financial_accounts) |
| `SpendingMandate` | Added | [V2.MoneyManagement.ReceivedDebit.BankTransfer](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object-bank_transfer), [V2.MoneyManagement.ReceivedDebitListOptions](/api/v2/money-management/received-debits/list?api-version=2026-12-16.preview#v2_list_received_debits) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementSpendingMandateCanceledEvent`, `V2MoneyManagementSpendingMandateCreatedEvent`, `V2MoneyManagementSpendingMandateUpdatedEvent` | Added | `V2.MoneyManagement.SpendingMandate` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.1.0-beta.2](https://github.com/stripe/stripe-ruby/releases/tag/v22.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.3.0b2](https://github.com/stripe/stripe-python/releases/tag/v17.3.0b2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.1.0-beta.2](https://github.com/stripe/stripe-php/releases/tag/v24.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.1.0-beta.2](https://github.com/stripe/stripe-java/releases/tag/v35.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.5.0-beta.2](https://github.com/stripe/stripe-node/releases/tag/v23.5.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.4.0-beta.2](https://github.com/stripe/stripe-go/releases/tag/v87.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.4.0-beta.2](https://github.com/stripe/stripe-dotnet/releases/tag/v53.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Moves hosted regulatory receipt URL to Transactions](https://docs.stripe.com/changelog/endive/2026-12-16/moves-hosted-regulatory-receipt-url-to-transactions.md)
- [Adds SEPA instant network support for Global Payouts](https://docs.stripe.com/changelog/endive/2026-12-16/adds-sepa-instant-network-support-for-outbound-flows.md)
