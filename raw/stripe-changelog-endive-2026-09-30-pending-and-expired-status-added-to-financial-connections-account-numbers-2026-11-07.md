<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-09-30/pending-and-expired-status-added-to-financial-connections-account-numbers -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds pending and expired statuses to Financial Connections account numbers

## What’s new

The [account_numbers.status](https://docs.stripe.com/api/financial_connections/accounts/object.md?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-status) property on [Financial Connections Accounts](https://docs.stripe.com/api/financial_connections/accounts/object.md?api-version=2026-09-30.endive) now supports two new values: `pending` and `expired`.

The `pending` status indicates that a [tokenized account number](https://docs.stripe.com/financial-connections/tokenized-account-numbers.md) has been created but isn’t available yet for transfers. The `expired` status indicates that a tokenized account number has expired and can’t be used for transfers.

## Impact

You can now distinguish account numbers that are still being created (`pending`) from those that are no longer usable (`expired`). This helps you show users accurate account status and prevent transfers with unavailable account numbers.

If your integration uses `account_numbers.status`, update it to handle these new values in addition to `transactable` and `deactivated`. Only account numbers with a `transactable` status can be used for transfers.

To learn more, see [Manage bank accounts with Tokenized Account Numbers](https://docs.stripe.com/financial-connections/tokenized-account-numbers.md).

## Changes

#### REST API

| Values | Change | Enums |
| --- | --- | --- |
| `expired` | Added | [FinancialConnections.Account.account_numbers[].status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-status) |
| `pending` | Added | [FinancialConnections.Account.account_numbers[].status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-status) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Values | Change | Enums |
| --- | --- | --- |
| `expired` | Added | [FinancialConnections.Account.AccountNumber.status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-status) |
| `pending` | Added | [FinancialConnections.Account.AccountNumber.status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-status) |

#### PHP

| Values | Change | Enums |
| --- | --- | --- |
| `expired` | Added | [FinancialConnections.Account.account_numbers[].status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-status) |
| `pending` | Added | [FinancialConnections.Account.account_numbers[].status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-status) |

#### Java

This change doesn’t affect the Java SDK.

#### Node.js

| Values | Change | Enums |
| --- | --- | --- |
| `expired` | Added | [FinancialConnections.Account.account_numbers[].status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-status) |
| `pending` | Added | [FinancialConnections.Account.account_numbers[].status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-status) |

#### Go

| Values | Change | Enums |
| --- | --- | --- |
| `expired` | Added | [FinancialConnectionsAccountAccountNumbers.Status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-Status) |
| `pending` | Added | [FinancialConnectionsAccountAccountNumbers.Status](/api/financial_connections/accounts/object?api-version=2026-09-30.endive#financial_connections_account_object-account_numbers-Status) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-09-30.endive`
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

- [Renames the countries filter to country on Financial Connections Sessions](https://docs.stripe.com/changelog/endive/2026-09-30/rename-financial-connections-countries-filter-to-country.md)
- [Updates Financial Connections Session defaults](https://docs.stripe.com/changelog/endive/2026-09-30/financial-connections-session-defaults.md)
