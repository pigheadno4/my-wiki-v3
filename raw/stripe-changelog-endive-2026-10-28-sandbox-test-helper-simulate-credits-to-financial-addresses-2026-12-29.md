<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/sandbox-test-helper-simulate-credits-to-financial-addresses -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds a sandbox test helper to simulate credits to Financial Addresses

## What’s new

Adds the [credit test helper endpoint](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit.md?api-version=2026-10-28.endive) for [Financial Addresses](https://docs.stripe.com/api/v2/money-management/financial-addresses.md?api-version=2026-10-28.endive) in API v2. In a sandbox, send a `POST` request to `/v2/money_management/test_helpers/financial_addresses/{id}/credit` to simulate an inbound credit to a Financial Address.

The endpoint accepts the following parameters:

- [amount](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit.md?api-version=2026-10-28.endive#v2_credit_financial_addresses-amount): An object containing `currency` and `value`.
- [network](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit.md?api-version=2026-10-28.endive#v2_credit_financial_addresses-network): The payment network, such as `ach`, `chaps`, `fps`, `rtp`, `sepa`, or `wire`.
- [statement_descriptor](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit.md?api-version=2026-10-28.endive#v2_credit_financial_addresses-statement_descriptor): An optional statement descriptor for the simulated credit.

The endpoint returns a [Financial Address Credit Simulation](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit-simulation/object.md?api-version=2026-10-28.endive) object. Its [status](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit-simulation/object.md?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object-status) property indicates the simulation result.

This endpoint is now available to all users in sandboxes.

## Impact

In a sandbox, you can simulate inbound credits to Financial Addresses. Use this test helper to verify that your integration handles incoming funds across supported payment networks before using it in live mode.

## Changes

#### REST API

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

| Endpoint | Change | Resource |
| --- | --- | --- |
| `credit` | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

#### Ruby

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2::MoneyManagement::FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

| Method | Change | Resource |
| --- | --- | --- |
| `credit` | Added | [V2::MoneyManagement::FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

#### Python

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.money_management.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

| Method | Change | Resource |
| --- | --- | --- |
| `credit` | Added | [v2.money_management.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

#### PHP

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

| Method | Change | Resource |
| --- | --- | --- |
| `credit` | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

#### Java

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.moneymanagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

| Method | Change | Resource |
| --- | --- | --- |
| `credit` | Added | [v2.moneymanagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

#### Node.js

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

| Method | Change | Resource |
| --- | --- | --- |
| `credit` | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

#### Go

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2MoneyManagementFinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

| Method | Change | Resource |
| --- | --- | --- |
| `Credit` | Added | [V2MoneyManagementFinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

#### .NET

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

| Method | Change | Resource |
| --- | --- | --- |
| `Credit` | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-10-28.endive#v2_financial_address_credit_simulation_object) |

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
- [Adds the Received Credits v2 API for tracking funds received in a financial account](https://docs.stripe.com/changelog/endive/2026-10-28/received-credits-v2-api.md)
- [Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2](https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-outbound-setup-intents.md)
- [Adds regulatory receipt URLs to transactions](https://docs.stripe.com/changelog/endive/2026-10-28/transaction-regulatory-receipts.md)
- [Adds support for Global Payouts capabilities in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2.md)
- [Adds money management APIs for Global Payouts](https://docs.stripe.com/changelog/endive/2026-10-28/v2-financial-accounts-transactions-adjustments.md)
