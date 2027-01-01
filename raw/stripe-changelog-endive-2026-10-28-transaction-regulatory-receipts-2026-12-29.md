<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/transaction-regulatory-receipts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds regulatory receipt URLs to transactions

## What’s new

Adds the [regulatory_receipt](https://docs.stripe.com/api/v2/money-management/transactions/object.md?api-version=2026-10-28.endive#v2_transaction_object-regulatory_receipt) property on the [Transactions](https://docs.stripe.com/api/v2/money-management/transactions/object.md?api-version=2026-10-28.endive) object. This property includes a URL for the transaction’s hosted regulatory receipt.

Some transaction types are regulated under the Stripe money transmission licenses. For these transactions, Stripe provides a hosted receipt containing a transaction description, amount, timing information, and relevant disclosures. If your connected accounts can’t access the Stripe Dashboard, you must make these receipts available through your product where applicable.

Each receipt URL remains valid until the timestamp in `regulatory_receipt.url_expires_at`. To generate a new URL, call [refresh_regulatory_receipt](https://docs.stripe.com/api/v2/money-management/transactions/refresh-regulatory-receipt.md?api-version=2026-10-28.endive).

This replaces `receipt_url` on the `Adjustment`, `InboundTransfer`, `OutboundPayment`, `OutboundTransfer`, `ReceivedCredit`, and `ReceivedDebit` flow objects.

## Impact

If your integration reads `receipt_url` from an `Adjustment`, `InboundTransfer`, `OutboundPayment`, `OutboundTransfer`, `ReceivedCredit`, or `ReceivedDebit`, update it to read `regulatory_receipt` from the corresponding `Transaction`. To find transactions associated with a flow, [list Transactions](https://docs.stripe.com/api/v2/money-management/transactions/list.md?api-version=2026-10-28.endive) and filter by `flow`. If a flow has multiple transactions, each receipt contains the same information.

## Changes

#### REST API

| Endpoint | Change | Resource |
| --- | --- | --- |
| `refresh_regulatory_receipt` | Added | [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object) |

#### Ruby

| Method | Change | Resource |
| --- | --- | --- |
| `refresh_regulatory_receipt` | Added | [V2::MoneyManagement::Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object) |

#### Python

| Method | Change | Resource |
| --- | --- | --- |
| `refresh_regulatory_receipt` | Added | [v2.money_management.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object) |

#### PHP

| Method | Change | Resource |
| --- | --- | --- |
| `refresh_regulatory_receipt` | Added | [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object) |

#### Java

| Method | Change | Resource |
| --- | --- | --- |
| `refresh_regulatory_receipt` | Added | [v2.moneymanagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object) |

#### Node.js

| Method | Change | Resource |
| --- | --- | --- |
| `refresh_regulatory_receipt` | Added | [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object) |

#### Go

| Method | Change | Resource |
| --- | --- | --- |
| `RefreshRegulatoryReceipt` | Added | [V2MoneyManagementTransaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object) |

#### .NET

| Method | Change | Resource |
| --- | --- | --- |
| `RefreshRegulatoryReceipt` | Added | [V2.MoneyManagement.Transaction](/api/v2/money-management/transactions/object?api-version=2026-10-28.endive#v2_transaction_object) |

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
- [Adds support for Global Payouts capabilities in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2.md)
- [Adds money management APIs for Global Payouts](https://docs.stripe.com/changelog/endive/2026-10-28/v2-financial-accounts-transactions-adjustments.md)
