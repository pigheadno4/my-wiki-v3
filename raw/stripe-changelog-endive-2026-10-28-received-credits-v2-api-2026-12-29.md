<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/received-credits-v2-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the Received Credits v2 API for tracking funds received in a financial account

## What’s new

Adds support for the [Received Credits v2](https://docs.stripe.com/api/v2/money-management/received-credits.md?api-version=2026-10-28.endive) API. Use received credits to track funds received in a [financial account](https://docs.stripe.com/api/v2/money-management/financial-accounts.md?api-version=2026-10-28.endive) through bank transfers or balance transfers.

The following API methods are available:

- [Retrieve a received credit](https://docs.stripe.com/api/v2/money-management/received-credits/retrieve.md?api-version=2026-10-28.endive): Retrieves the details of an existing received credit.
- [List received credits](https://docs.stripe.com/api/v2/money-management/received-credits/list.md?api-version=2026-10-28.endive): Returns a list of received credits.

The following event types are also available:

- [v2.money_management.received_credit.available](https://docs.stripe.com/api/v2/money-management/received-credits/event-types.md?api-version=2026-10-28.endive#v2_received_credits_event_types-v2.money_management.received_credit.available): Occurs when funds from a received credit become available.
- [v2.money_management.received_credit.failed](https://docs.stripe.com/api/v2/money-management/received-credits/event-types.md?api-version=2026-10-28.endive#v2_received_credits_event_types-v2.money_management.received_credit.failed): Occurs when a received credit fails.
- [v2.money_management.received_credit.returned](https://docs.stripe.com/api/v2/money-management/received-credits/event-types.md?api-version=2026-10-28.endive#v2_received_credits_event_types-v2.money_management.received_credit.returned): Occurs when a received credit is returned.
- [v2.money_management.received_credit.succeeded](https://docs.stripe.com/api/v2/money-management/received-credits/event-types.md?api-version=2026-10-28.endive#v2_received_credits_event_types-v2.money_management.received_credit.succeeded): Occurs when a received credit succeeds.

## Impact

You can use the Received Credits v2 API to track funds received in a financial account. For implementation details, see [Fund a financial account](https://docs.stripe.com/treasury/connect/moving-money/fund-a-financial-account.md#monitor-received-credits).

## Changes

#### REST API

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

| Endpoints | Change | Resource |
| --- | --- | --- |
| `list`, `retrieve` | Added | [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementReceivedCreditAvailableEvent`, `V2MoneyManagementReceivedCreditFailedEvent`, `V2MoneyManagementReceivedCreditReturnedEvent`, `V2MoneyManagementReceivedCreditSucceededEvent` | Added | `V2.MoneyManagement.ReceivedCredit` |

#### Ruby

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2::MoneyManagement::ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `list`, `retrieve` | Added | [V2::MoneyManagement::ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementReceivedCreditAvailableEvent`, `V2MoneyManagementReceivedCreditFailedEvent`, `V2MoneyManagementReceivedCreditReturnedEvent`, `V2MoneyManagementReceivedCreditSucceededEvent` | Added | `V2::MoneyManagement::ReceivedCredit` |

#### Python

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.money_management.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `list`, `retrieve` | Added | [v2.money_management.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementReceivedCreditAvailableEvent`, `V2MoneyManagementReceivedCreditFailedEvent`, `V2MoneyManagementReceivedCreditReturnedEvent`, `V2MoneyManagementReceivedCreditSucceededEvent` | Added | `v2.money_management.ReceivedCredit` |

#### PHP

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `all`, `retrieve` | Added | [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementReceivedCreditAvailableEvent`, `V2MoneyManagementReceivedCreditFailedEvent`, `V2MoneyManagementReceivedCreditReturnedEvent`, `V2MoneyManagementReceivedCreditSucceededEvent` | Added | `V2.MoneyManagement.ReceivedCredit` |

#### Java

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.moneymanagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `list`, `retrieve` | Added | [v2.moneymanagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementReceivedCreditAvailableEvent`, `V2MoneyManagementReceivedCreditFailedEvent`, `V2MoneyManagementReceivedCreditReturnedEvent`, `V2MoneyManagementReceivedCreditSucceededEvent` | Added | `v2.moneymanagement.ReceivedCredit` |

#### Node.js

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `list`, `retrieve` | Added | [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementReceivedCreditAvailableEvent`, `V2MoneyManagementReceivedCreditFailedEvent`, `V2MoneyManagementReceivedCreditReturnedEvent`, `V2MoneyManagementReceivedCreditSucceededEvent` | Added | `V2.MoneyManagement.ReceivedCredit` |

#### Go

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2MoneyManagementReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Get`, `List` | Added | [V2MoneyManagementReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementReceivedCreditAvailableEvent`, `V2MoneyManagementReceivedCreditFailedEvent`, `V2MoneyManagementReceivedCreditReturnedEvent`, `V2MoneyManagementReceivedCreditSucceededEvent` | Added | `V2MoneyManagementReceivedCredit` |

#### .NET

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Get`, `List` | Added | [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-10-28.endive#v2_received_credit_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementReceivedCreditAvailableEvent`, `V2MoneyManagementReceivedCreditFailedEvent`, `V2MoneyManagementReceivedCreditReturnedEvent`, `V2MoneyManagementReceivedCreditSucceededEvent` | Added | `V2.MoneyManagement.ReceivedCredit` |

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
- [Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2](https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-outbound-setup-intents.md)
- [Adds regulatory receipt URLs to transactions](https://docs.stripe.com/changelog/endive/2026-10-28/transaction-regulatory-receipts.md)
- [Adds support for Global Payouts capabilities in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2.md)
- [Adds money management APIs for Global Payouts](https://docs.stripe.com/changelog/endive/2026-10-28/v2-financial-accounts-transactions-adjustments.md)
