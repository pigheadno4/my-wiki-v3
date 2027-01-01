<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/v2-financial-accounts-transactions-adjustments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds money management APIs for Global Payouts

## What’s new

Adds the following resources to Money Management in API v2:

- [Financial Accounts](https://docs.stripe.com/api/v2/money-management/financial-accounts.md?api-version=2026-10-28.endive): List, retrieve, and update financial accounts, and view their available, inbound pending, and outbound pending balances.
- [Transactions](https://docs.stripe.com/api/v2/money-management/transactions.md?api-version=2026-10-28.endive): List and retrieve transactions for your financial accounts, and update transaction `description` and `metadata`.
- [Transaction Entries](https://docs.stripe.com/api/v2/money-management/transaction-entries.md?api-version=2026-10-28.endive): List and retrieve granular transaction entries for your financial accounts.
- [Adjustments](https://docs.stripe.com/api/v2/money-management/adjustments.md?api-version=2026-10-28.endive): List and retrieve adjustments that Stripe makes to your financial accounts.

## Impact

Update your integration to handle the following API changes:

- The `fee_transaction` [transaction flow type](https://docs.stripe.com/api/v2/money-management/transactions/object.md?api-version=2026-10-28.endive#v2_transaction_object-flow-type) is renamed to `fee_batch`.
- List requests for Transactions, Transaction Entries, and Adjustments now use a nested `created` object instead of flat parameters.

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object), [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2.MoneyManagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |

| Endpoints | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2.MoneyManagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |
| `list`, `retrieve`, `update` | Added | [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2MoneyManagementAdjustmentCreatedEvent` | Added | `V2.MoneyManagement.Adjustment` |
| `V2MoneyManagementFinancialAccountCreatedEvent`, `V2MoneyManagementFinancialAccountUpdatedEvent` | Added | `V2.MoneyManagement.FinancialAccount` |
| `V2MoneyManagementTransactionCreatedEvent`, `V2MoneyManagementTransactionUpdatedEvent` | Added | `V2.MoneyManagement.Transaction` |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2::MoneyManagement::Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2::MoneyManagement::FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object), [V2::MoneyManagement::Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2::MoneyManagement::TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [V2::MoneyManagement::Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2::MoneyManagement::TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |
| `list`, `retrieve`, `update` | Added | [V2::MoneyManagement::Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2::MoneyManagement::FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2MoneyManagementAdjustmentCreatedEvent` | Added | `V2::MoneyManagement::Adjustment` |
| `V2MoneyManagementFinancialAccountCreatedEvent`, `V2MoneyManagementFinancialAccountUpdatedEvent` | Added | `V2::MoneyManagement::FinancialAccount` |
| `V2MoneyManagementTransactionCreatedEvent`, `V2MoneyManagementTransactionUpdatedEvent` | Added | `V2::MoneyManagement::Transaction` |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.money_management.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [v2.money_management.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object), [v2.money_management.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [v2.money_management.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [v2.money_management.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [v2.money_management.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |
| `list`, `modify`, `retrieve` | Added | [v2.money_management.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [v2.money_management.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object) |
| `cancel`, `create`, `list`, `retrieve` | Added | [v2.money_management.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.endive#v2_outbound_payment_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2MoneyManagementAdjustmentCreatedEvent` | Added | `v2.money_management.Adjustment` |
| `V2MoneyManagementFinancialAccountCreatedEvent`, `V2MoneyManagementFinancialAccountUpdatedEvent` | Added | `v2.money_management.FinancialAccount` |
| `V2MoneyManagementTransactionCreatedEvent`, `V2MoneyManagementTransactionUpdatedEvent` | Added | `v2.money_management.Transaction` |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object), [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2.MoneyManagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `all`, `retrieve` | Added | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2.MoneyManagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |
| `all`, `retrieve`, `update` | Added | [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2MoneyManagementAdjustmentCreatedEvent` | Added | `V2.MoneyManagement.Adjustment` |
| `V2MoneyManagementFinancialAccountCreatedEvent`, `V2MoneyManagementFinancialAccountUpdatedEvent` | Added | `V2.MoneyManagement.FinancialAccount` |
| `V2MoneyManagementTransactionCreatedEvent`, `V2MoneyManagementTransactionUpdatedEvent` | Added | `V2.MoneyManagement.Transaction` |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.moneymanagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [v2.moneymanagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object), [v2.moneymanagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [v2.moneymanagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [v2.moneymanagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [v2.moneymanagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |
| `list`, `retrieve`, `update` | Added | [v2.moneymanagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [v2.moneymanagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2MoneyManagementAdjustmentCreatedEvent` | Added | `v2.moneymanagement.Adjustment` |
| `V2MoneyManagementFinancialAccountCreatedEvent`, `V2MoneyManagementFinancialAccountUpdatedEvent` | Added | `v2.moneymanagement.FinancialAccount` |
| `V2MoneyManagementTransactionCreatedEvent`, `V2MoneyManagementTransactionUpdatedEvent` | Added | `v2.moneymanagement.Transaction` |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object), [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2.MoneyManagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2.MoneyManagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |
| `list`, `retrieve`, `update` | Added | [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2MoneyManagementAdjustmentCreatedEvent` | Added | `V2.MoneyManagement.Adjustment` |
| `V2MoneyManagementFinancialAccountCreatedEvent`, `V2MoneyManagementFinancialAccountUpdatedEvent` | Added | `V2.MoneyManagement.FinancialAccount` |
| `V2MoneyManagementTransactionCreatedEvent`, `V2MoneyManagementTransactionUpdatedEvent` | Added | `V2.MoneyManagement.Transaction` |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2MoneyManagementAdjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2MoneyManagementFinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object), [V2MoneyManagementTransaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2MoneyManagementTransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Get`, `List` | Added | [V2MoneyManagementAdjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2MoneyManagementTransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |
| `Get`, `List`, `Update` | Added | [V2MoneyManagementTransaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2MoneyManagementFinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2MoneyManagementAdjustmentCreatedEvent` | Added | `V2MoneyManagementAdjustment` |
| `V2MoneyManagementFinancialAccountCreatedEvent`, `V2MoneyManagementFinancialAccountUpdatedEvent` | Added | `V2MoneyManagementFinancialAccount` |
| `V2MoneyManagementTransactionCreatedEvent`, `V2MoneyManagementTransactionUpdatedEvent` | Added | `V2MoneyManagementTransaction` |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object), [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2.MoneyManagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Get`, `List` | Added | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-10-28.endive#v2_adjustment_object), [V2.MoneyManagement.TransactionEntry](/api/v2/money-management/transaction-entries/object?api-version=2026-10-28.endive#v2_transaction_entry_object) |
| `Get`, `List`, `Update` | Added | [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object), [V2.MoneyManagement.FinancialAccount](/api/v2/money-management/financial-accounts/object?api-version=2026-10-28.endive#v2_financial_account_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2MoneyManagementAdjustmentCreatedEvent` | Added | `V2.MoneyManagement.Adjustment` |
| `V2MoneyManagementFinancialAccountCreatedEvent`, `V2MoneyManagementFinancialAccountUpdatedEvent` | Added | `V2.MoneyManagement.FinancialAccount` |
| `V2MoneyManagementTransactionCreatedEvent`, `V2MoneyManagementTransactionUpdatedEvent` | Added | `V2.MoneyManagement.Transaction` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-10-28.endive`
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

- [Adds support for the Inbound Transfers v2 API](https://docs.stripe.com/changelog/endive/2026-10-28/inbound-transfers-v2-api.md)
- [Adds the Outbound Payments, Payout Intents, and Recipient Verifications APIs for programmatic outbound flows](https://docs.stripe.com/changelog/endive/2026-10-28/outbound-flows-api-support.md)
- [Adds the Financial Addresses v2 API for receiving funds in your financial accounts](https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-v2-api.md)
- [Adds a sandbox test helper to simulate credits to Financial Addresses](https://docs.stripe.com/changelog/endive/2026-10-28/sandbox-test-helper-simulate-credits-to-financial-addresses.md)
- [Adds the Received Credits v2 API for tracking funds received in a financial account](https://docs.stripe.com/changelog/endive/2026-10-28/received-credits-v2-api.md)
- [Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2](https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-outbound-setup-intents.md)
- [Adds regulatory receipt URLs to transactions](https://docs.stripe.com/changelog/endive/2026-10-28/transaction-regulatory-receipts.md)
- [Adds support for Global Payouts capabilities in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2.md)
