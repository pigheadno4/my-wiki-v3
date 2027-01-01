<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/inbound-transfers-v2-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for the Inbound Transfers v2 API

## What’s new

Adds support for the [Inbound Transfers v2](https://docs.stripe.com/api/v2/money-management/inbound-transfers.md?api-version=2026-10-28.endive) API. Use inbound transfers to pull funds from an external bank account into a financial account through ACH Direct Debit.

The following API methods are available:

- [Create an inbound transfer](https://docs.stripe.com/api/v2/money-management/inbound-transfers/create.md?api-version=2026-10-28.endive): Creates an inbound transfer to pull funds through ACH Direct Debit.
- [Retrieve an inbound transfer](https://docs.stripe.com/api/v2/money-management/inbound-transfers/retrieve.md?api-version=2026-10-28.endive): Retrieves the details of an existing inbound transfer.
- [List inbound transfers](https://docs.stripe.com/api/v2/money-management/inbound-transfers/list.md?api-version=2026-10-28.endive): Returns a list of inbound transfers.

The following event types are also available:

- [v2.money_management.inbound_transfer.available](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?api-version=2026-10-28.endive#v2_inbound_transfers_event_types-v2.money_management.inbound_transfer.available): Occurs when funds become available.
- [v2.money_management.inbound_transfer.bank_debit_queued](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?api-version=2026-10-28.endive#v2_inbound_transfers_event_types-v2.money_management.inbound_transfer.bank_debit_queued): Occurs when a bank debit enters the queue.
- [v2.money_management.inbound_transfer.bank_debit_processing](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?api-version=2026-10-28.endive#v2_inbound_transfers_event_types-v2.money_management.inbound_transfer.bank_debit_processing): Occurs when a bank debit begins processing.
- [v2.money_management.inbound_transfer.bank_debit_succeeded](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?api-version=2026-10-28.endive#v2_inbound_transfers_event_types-v2.money_management.inbound_transfer.bank_debit_succeeded): Occurs when a bank debit succeeds.
- [v2.money_management.inbound_transfer.bank_debit_failed](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?api-version=2026-10-28.endive#v2_inbound_transfers_event_types-v2.money_management.inbound_transfer.bank_debit_failed): Occurs when a bank debit fails.
- [v2.money_management.inbound_transfer.bank_debit_returned](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?api-version=2026-10-28.endive#v2_inbound_transfers_event_types-v2.money_management.inbound_transfer.bank_debit_returned): Occurs when a bank debit returns.

## Impact

You can now add funds to a financial account from an external bank account and track transfers through the Inbound Transfers v2 API. For implementation details, see [Add funds to your Treasury balance](https://docs.stripe.com/treasury/add-funds.md?dashboard-or-api=api#pull-funds-external-bank-account).

## Changes

#### REST API

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

| Endpoints | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementInboundTransferAvailableEvent`, `V2MoneyManagementInboundTransferBankDebitFailedEvent`, `V2MoneyManagementInboundTransferBankDebitProcessingEvent`, `V2MoneyManagementInboundTransferBankDebitQueuedEvent`, `V2MoneyManagementInboundTransferBankDebitReturnedEvent`, `V2MoneyManagementInboundTransferBankDebitSucceededEvent` | Added | `V2.MoneyManagement.InboundTransfer` |

#### Ruby

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2::MoneyManagement::InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [V2::MoneyManagement::InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementInboundTransferAvailableEvent`, `V2MoneyManagementInboundTransferBankDebitFailedEvent`, `V2MoneyManagementInboundTransferBankDebitProcessingEvent`, `V2MoneyManagementInboundTransferBankDebitQueuedEvent`, `V2MoneyManagementInboundTransferBankDebitReturnedEvent`, `V2MoneyManagementInboundTransferBankDebitSucceededEvent` | Added | `V2::MoneyManagement::InboundTransfer` |

#### Python

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.money_management.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [v2.money_management.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementInboundTransferAvailableEvent`, `V2MoneyManagementInboundTransferBankDebitFailedEvent`, `V2MoneyManagementInboundTransferBankDebitProcessingEvent`, `V2MoneyManagementInboundTransferBankDebitQueuedEvent`, `V2MoneyManagementInboundTransferBankDebitReturnedEvent`, `V2MoneyManagementInboundTransferBankDebitSucceededEvent` | Added | `v2.money_management.InboundTransfer` |

#### PHP

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `all`, `create`, `retrieve` | Added | [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementInboundTransferAvailableEvent`, `V2MoneyManagementInboundTransferBankDebitFailedEvent`, `V2MoneyManagementInboundTransferBankDebitProcessingEvent`, `V2MoneyManagementInboundTransferBankDebitQueuedEvent`, `V2MoneyManagementInboundTransferBankDebitReturnedEvent`, `V2MoneyManagementInboundTransferBankDebitSucceededEvent` | Added | `V2.MoneyManagement.InboundTransfer` |

#### Java

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.moneymanagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [v2.moneymanagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementInboundTransferAvailableEvent`, `V2MoneyManagementInboundTransferBankDebitFailedEvent`, `V2MoneyManagementInboundTransferBankDebitProcessingEvent`, `V2MoneyManagementInboundTransferBankDebitQueuedEvent`, `V2MoneyManagementInboundTransferBankDebitReturnedEvent`, `V2MoneyManagementInboundTransferBankDebitSucceededEvent` | Added | `v2.moneymanagement.InboundTransfer` |

#### Node.js

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementInboundTransferAvailableEvent`, `V2MoneyManagementInboundTransferBankDebitFailedEvent`, `V2MoneyManagementInboundTransferBankDebitProcessingEvent`, `V2MoneyManagementInboundTransferBankDebitQueuedEvent`, `V2MoneyManagementInboundTransferBankDebitReturnedEvent`, `V2MoneyManagementInboundTransferBankDebitSucceededEvent` | Added | `V2.MoneyManagement.InboundTransfer` |

#### Go

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2MoneyManagementInboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Get`, `List`, `New` | Added | [V2MoneyManagementInboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementInboundTransferAvailableEvent`, `V2MoneyManagementInboundTransferBankDebitFailedEvent`, `V2MoneyManagementInboundTransferBankDebitProcessingEvent`, `V2MoneyManagementInboundTransferBankDebitQueuedEvent`, `V2MoneyManagementInboundTransferBankDebitReturnedEvent`, `V2MoneyManagementInboundTransferBankDebitSucceededEvent` | Added | `V2MoneyManagementInboundTransfer` |

#### .NET

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Create`, `Get`, `List` | Added | [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-10-28.endive#v2_inbound_transfer_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementInboundTransferAvailableEvent`, `V2MoneyManagementInboundTransferBankDebitFailedEvent`, `V2MoneyManagementInboundTransferBankDebitProcessingEvent`, `V2MoneyManagementInboundTransferBankDebitQueuedEvent`, `V2MoneyManagementInboundTransferBankDebitReturnedEvent`, `V2MoneyManagementInboundTransferBankDebitSucceededEvent` | Added | `V2.MoneyManagement.InboundTransfer` |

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

- [Adds the Outbound Payments, Payout Intents, and Recipient Verifications APIs for programmatic outbound flows](https://docs.stripe.com/changelog/endive/2026-10-28/outbound-flows-api-support.md)
- [Adds the Financial Addresses v2 API for receiving funds in your financial accounts](https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-v2-api.md)
- [Adds a sandbox test helper to simulate credits to Financial Addresses](https://docs.stripe.com/changelog/endive/2026-10-28/sandbox-test-helper-simulate-credits-to-financial-addresses.md)
- [Adds the Received Credits v2 API for tracking funds received in a financial account](https://docs.stripe.com/changelog/endive/2026-10-28/received-credits-v2-api.md)
- [Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2](https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-outbound-setup-intents.md)
- [Adds regulatory receipt URLs to transactions](https://docs.stripe.com/changelog/endive/2026-10-28/transaction-regulatory-receipts.md)
- [Adds support for Global Payouts capabilities in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2.md)
- [Adds money management APIs for Global Payouts](https://docs.stripe.com/changelog/endive/2026-10-28/v2-financial-accounts-transactions-adjustments.md)
