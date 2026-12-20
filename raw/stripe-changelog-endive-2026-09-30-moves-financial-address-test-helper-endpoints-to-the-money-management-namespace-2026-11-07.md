<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-09-30/moves-financial-address-test-helper-endpoints-to-the-money-management-namespace -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Moves Financial Address test helper endpoints to the money management namespace

## What’s new

Moves two [Financial Address](https://docs.stripe.com/api/v2/money-management/financial-addresses.md?api-version=2026-09-30.preview) test helper endpoints from `/v2/test_helpers/financial_addresses` to `/v2/money_management/test_helpers/financial_addresses`. The affected endpoints are:

| API | New namespace | Old namespace |
| --- | --- | --- |
| [Credit a Financial Address](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit.md?api-version=2026-08-26.preview) | `/v2/money_management/test_helpers/financial_addresses/{id}/credit` | `/v2/test_helpers/financial_addresses/{id}/credit` |
| [Generate microdeposits for a Financial Address](https://docs.stripe.com/api/v2/money-management/financial-addresses/generates.md?api-version=2026-08-26.preview) | `/v2/money_management/test_helpers/financial_addresses/{id}/generate_microdeposits` | `/v2/test_helpers/financial_addresses/{id}/generate_microdeposits` |

The associated resource objects are also renamed to include the money management namespace. For example, `financial_address_credit_simulation` becomes `v2.money_management.financial_address_credit_simulation`. Request and response parameters, structure, and behavior remain unchanged.

This change aligns these two test helpers with the existing Financial Address APIs, which already use the [money management](https://docs.stripe.com/money-management.md) namespace.

## Why is this a breaking change?

This change renames the paths and resource object types for two existing test helper endpoints. Previously, `POST` requests to `/v2/test_helpers/financial_addresses/{id}/credit` and `/v2/test_helpers/financial_addresses/{id}/generate_microdeposits` returned responses with object types such as `financial_address_credit_simulation`. After this change, those paths no longer work. You must update your integration to use the new paths under `/v2/money_management/test_helpers/financial_addresses/` and handle the updated object type values prefixed with `v2.money_management`.

## Impact

If your integration calls the previous test helper paths at `/v2/test_helpers/financial_addresses/{id}/credit` or `/v2/test_helpers/financial_addresses/{id}/generate_microdeposits`, you must update those calls to use the new paths under `/v2/money_management/test_helpers/financial_addresses/`. If your integration checks the object property on the response, you must also update those checks to match the new namespaced values (for example, `v2.money_management.financial_address_credit_simulation`).

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2.MoneyManagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
|  | Removed | [V2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

| Endpoints | Change | Resources |
| --- | --- | --- |
| `credit` | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Added | [V2.MoneyManagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
| `credit` | Removed | [V2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Removed | [V2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2::MoneyManagement::FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2::MoneyManagement::FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
|  | Removed | [V2::FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2::FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `credit` | Added | [V2::MoneyManagement::FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Added | [V2::MoneyManagement::FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
| `credit` | Removed | [V2::FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Removed | [V2::FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.money_management.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [v2.money_management.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
|  | Removed | [v2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [v2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `credit` | Added | [v2.money_management.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Added | [v2.money_management.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
| `credit` | Removed | [v2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Removed | [v2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2.MoneyManagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
|  | Removed | [V2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `credit` | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Added | [V2.MoneyManagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
| `credit` | Removed | [V2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Removed | [V2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.moneymanagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [v2.moneymanagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
|  | Removed | [v2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [v2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `credit` | Added | [v2.moneymanagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Added | [v2.moneymanagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
| `credit` | Removed | [v2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Removed | [v2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2.MoneyManagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
|  | Removed | [V2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `credit` | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Added | [V2.MoneyManagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
| `credit` | Removed | [V2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `generate_microdeposits` | Removed | [V2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2MoneyManagementFinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2MoneyManagementFinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
|  | Removed | [V2FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Credit` | Added | [V2MoneyManagementFinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `GenerateMicrodeposits` | Added | [V2MoneyManagementFinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
| `Credit` | Removed | [V2FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `GenerateMicrodeposits` | Removed | [V2FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2.MoneyManagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
|  | Removed | [V2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object), [V2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Credit` | Added | [V2.MoneyManagement.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `GenerateMicrodeposits` | Added | [V2.MoneyManagement.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |
| `Credit` | Removed | [V2.FinancialAddressCreditSimulation](/api/v2/money-management/financial-addresses/credit-simulation/object?api-version=2026-09-30.preview#v2_financial_address_credit_simulation_object) |
| `GenerateMicrodeposits` | Removed | [V2.FinancialAddressGeneratedMicrodeposits](/api/v2/money-management/financial-addresses/generated-microdeposits/object?api-version=2026-09-30.preview#v2_financial_address_generated_microdeposits_object) |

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
- [Opens the adjusted flow type enum and changes the list filters for v2 Adjustments and v2 Transactions](https://docs.stripe.com/changelog/endive/2026-09-30/opens-adjusted-flow-type-enum-and-changes-date-filtering-syntax.md)
- [Updates Financial Address request and response structure](https://docs.stripe.com/changelog/endive/2026-09-30/updating-financial-address-request-and-response-structure.md)
- [Expands Reserve Plan listing access and adds filters](https://docs.stripe.com/changelog/endive/2026-09-30/expands-reserve-plan-listing-access.md)
- [Adds a Treasury Transaction property to the Money Management Transaction update events](https://docs.stripe.com/changelog/endive/2026-09-30/treasury-transaction-property-for-money-management-transaction-update-events.md)
- [Adds deposit insurance eligibility details to Financial Accounts](https://docs.stripe.com/changelog/endive/2026-09-30/includable-insurance-eligibility-field-for-v2-financial-accounts.md)
- [Adds network fee details to estimated fees on Outbound Payment Quotes](https://docs.stripe.com/changelog/endive/2026-09-30/adds-network-fee-details-to-estimated-fees.md)
