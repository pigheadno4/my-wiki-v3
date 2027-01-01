<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-v2-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the Financial Addresses v2 API for receiving funds in your financial accounts

## What’s new

Adds support for the [Financial Addresses v2](https://docs.stripe.com/api/v2/money-management/financial-addresses.md?api-version=2026-10-28.endive) API. Use financial addresses to receive funds in your financial accounts. Each financial address contains a [bank_account](https://docs.stripe.com/api/v2/money-management/financial-addresses/object.md?api-version=2026-10-28.endive#v2_financial_address_object-bank_account) with credential details grouped by type: `aba`, `iban`, or `sort_code`.

The following API methods are available:

- [Create a financial address](https://docs.stripe.com/api/v2/money-management/financial-addresses/create.md?api-version=2026-10-28.endive): Creates a financial address to receive funds in a financial account.
- [Retrieve a financial address](https://docs.stripe.com/api/v2/money-management/financial-addresses/retrieve.md?api-version=2026-10-28.endive): Retrieves the details of an existing financial address.
- [List financial addresses](https://docs.stripe.com/api/v2/money-management/financial-addresses/list.md?api-version=2026-10-28.endive): Returns a list of financial addresses.

The following event types are also available:

- [v2.money_management.financial_address.activated](https://docs.stripe.com/api/v2/money-management/financial-addresses/event-types.md?api-version=2026-10-28.endive): Occurs when a financial address is activated.
- [v2.money_management.financial_address.failed](https://docs.stripe.com/api/v2/money-management/financial-addresses/event-types.md?api-version=2026-10-28.endive): Occurs when a financial address fails.

## Impact

You can use the Financial Addresses v2 API to receive funds in your financial accounts. For implementation details, see [Fund a financial account](https://docs.stripe.com/treasury/connect/moving-money/fund-a-financial-account.md).

## Changes

#### REST API

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

| Endpoints | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [V2.MoneyManagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementFinancialAddressActivatedEvent`, `V2MoneyManagementFinancialAddressFailedEvent` | Added | `V2.MoneyManagement.FinancialAddress` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `financial_account_not_open` |

#### Ruby

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2::MoneyManagement::FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [V2::MoneyManagement::FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementFinancialAddressActivatedEvent`, `V2MoneyManagementFinancialAddressFailedEvent` | Added | `V2::MoneyManagement::FinancialAddress` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FinancialAccountNotOpenError` |

#### Python

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.money_management.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [v2.money_management.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementFinancialAddressActivatedEvent`, `V2MoneyManagementFinancialAddressFailedEvent` | Added | `v2.money_management.FinancialAddress` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FinancialAccountNotOpenError` |

#### PHP

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `all`, `create`, `retrieve` | Added | [V2.MoneyManagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementFinancialAddressActivatedEvent`, `V2MoneyManagementFinancialAddressFailedEvent` | Added | `V2.MoneyManagement.FinancialAddress` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FinancialAccountNotOpenException` |

#### Java

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.moneymanagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [v2.moneymanagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementFinancialAddressActivatedEvent`, `V2MoneyManagementFinancialAddressFailedEvent` | Added | `v2.moneymanagement.FinancialAddress` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FinancialAccountNotOpenException` |

#### Node.js

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [V2.MoneyManagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementFinancialAddressActivatedEvent`, `V2MoneyManagementFinancialAddressFailedEvent` | Added | `V2.MoneyManagement.FinancialAddress` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FinancialAccountNotOpenError` |

#### Go

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2MoneyManagementFinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Get`, `List`, `New` | Added | [V2MoneyManagementFinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementFinancialAddressActivatedEvent`, `V2MoneyManagementFinancialAddressFailedEvent` | Added | `V2MoneyManagementFinancialAddress` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FinancialAccountNotOpenError` |

#### .NET

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Create`, `Get`, `List` | Added | [V2.MoneyManagement.FinancialAddress](/api/v2/money-management/financial-addresses/object?api-version=2026-10-28.endive#v2_financial_address_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementFinancialAddressActivatedEvent`, `V2MoneyManagementFinancialAddressFailedEvent` | Added | `V2.MoneyManagement.FinancialAddress` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FinancialAccountNotOpenException` |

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
- [Adds a sandbox test helper to simulate credits to Financial Addresses](https://docs.stripe.com/changelog/endive/2026-10-28/sandbox-test-helper-simulate-credits-to-financial-addresses.md)
- [Adds the Received Credits v2 API for tracking funds received in a financial account](https://docs.stripe.com/changelog/endive/2026-10-28/received-credits-v2-api.md)
- [Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2](https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-outbound-setup-intents.md)
- [Adds regulatory receipt URLs to transactions](https://docs.stripe.com/changelog/endive/2026-10-28/transaction-regulatory-receipts.md)
- [Adds support for Global Payouts capabilities in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2.md)
- [Adds money management APIs for Global Payouts](https://docs.stripe.com/changelog/endive/2026-10-28/v2-financial-accounts-transactions-adjustments.md)
