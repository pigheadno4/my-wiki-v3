<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/moves-hosted-regulatory-receipt-url-to-transactions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Moves hosted regulatory receipt URL to Transactions

## What’s new

Removes the `receipt_url` property from six money management resources: [OutboundPayment](https://docs.stripe.com/api/v2/money-management/outbound-payments.md?api-version=2026-12-16.preview), [OutboundTransfer](https://docs.stripe.com/api/v2/money-management/outbound-transfers.md?api-version=2026-12-16.preview), [InboundTransfer](https://docs.stripe.com/api/v2/money-management/inbound-transfers.md?api-version=2026-12-16.preview), [ReceivedCredit](https://docs.stripe.com/api/v2/money-management/received-credits.md?api-version=2026-12-16.preview), [ReceivedDebit](https://docs.stripe.com/api/v2/money-management/received-debits.md?api-version=2026-12-16.preview), and [Adjustment](https://docs.stripe.com/api/v2/money-management/adjustments.md?api-version=2026-12-16.preview). Hosted regulatory receipts are now available only through the [regulatory_receipt](https://docs.stripe.com/api/v2/money-management/transactions/object.md?api-version=2026-12-16.preview#v2_transaction_object-regulatory_receipt) property on the [Transaction](https://docs.stripe.com/api/v2/money-management/transactions/object.md?api-version=2026-12-16.preview) resource, which provides a single location for receipts across all money movements.

To retrieve the receipt for a given flow, [list Transactions](https://docs.stripe.com/api/v2/money-management/transactions/list.md?api-version=2026-12-16.preview) using the [flow](https://docs.stripe.com/api/v2/money-management/transactions/list.md?api-version=2026-12-16.preview#v2_list_transactions-flow) filter, then read [regulatory_receipt.url](https://docs.stripe.com/api/v2/money-management/transactions/object.md?api-version=2026-12-16.preview#v2_transaction_object-regulatory_receipt-url) from the result. If a flow has multiple Transactions, each has its own receipt URL, but every receipt contains the same information.

## Why is this a breaking change?

Starting with the `2026-12-16` API version, the `receipt_url` property is removed from the OutboundPayment, OutboundTransfer, InboundTransfer, ReceivedCredit, ReceivedDebit, and Adjustment resources. Integrations that read `receipt_url` from any of these resources no longer receive a value and must read `regulatory_receipt.url` from the corresponding Transaction instead.

## Impact

If your integration reads `receipt_url` from an OutboundPayment, OutboundTransfer, InboundTransfer, ReceivedCredit, ReceivedDebit, or Adjustment, update it to:

1. [List Transactions](https://docs.stripe.com/api/v2/money-management/transactions/list.md?api-version=2026-12-16.preview) with `flow` set to the flow object’s ID (for example, `obp_123`).
2. Read `regulatory_receipt.url` from the returned Transaction. Unlike `receipt_url`, `regulatory_receipt` is an object. Check `regulatory_receipt.status` first: a URL is present only when the status is `available`. When the status is `pending`, `not_applicable`, or `url_expired`, `url` is null.
3. Treat the URL as temporary. It’s valid until `regulatory_receipt.url_expires_at`. To get a new URL, call [refresh_regulatory_receipt](https://docs.stripe.com/api/v2/money-management/transactions/refresh-regulatory-receipt.md?api-version=2026-12-16.preview) instead of storing the URL long term.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `receipt_url` | Removed | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-12-16.preview#v2_adjustment_object), [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-12-16.preview#v2_inbound_transfer_object), [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.preview#v2_outbound_payment_object), [V2.MoneyManagement.OutboundTransfer](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object), [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-12-16.preview#v2_received_credit_object), [V2.MoneyManagement.ReceivedDebit](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `receipt_url` | Removed | [V2::MoneyManagement::Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-12-16.preview#v2_adjustment_object), [V2::MoneyManagement::InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-12-16.preview#v2_inbound_transfer_object), [V2::MoneyManagement::OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.preview#v2_outbound_payment_object), [V2::MoneyManagement::OutboundTransfer](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object), [V2::MoneyManagement::ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-12-16.preview#v2_received_credit_object), [V2::MoneyManagement::ReceivedDebit](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `receipt_url` | Removed | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-12-16.preview#v2_adjustment_object), [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-12-16.preview#v2_inbound_transfer_object), [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.preview#v2_outbound_payment_object), [V2.MoneyManagement.OutboundTransfer](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object), [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-12-16.preview#v2_received_credit_object), [V2.MoneyManagement.ReceivedDebit](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `receipt_url` | Removed | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-12-16.preview#v2_adjustment_object), [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-12-16.preview#v2_inbound_transfer_object), [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.preview#v2_outbound_payment_object), [V2.MoneyManagement.OutboundTransfer](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object), [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-12-16.preview#v2_received_credit_object), [V2.MoneyManagement.ReceivedDebit](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `receiptUrl` | Removed | [v2.moneymanagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-12-16.preview#v2_adjustment_object), [v2.moneymanagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-12-16.preview#v2_inbound_transfer_object), [v2.moneymanagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.preview#v2_outbound_payment_object), [v2.moneymanagement.OutboundTransfer](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object), [v2.moneymanagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-12-16.preview#v2_received_credit_object), [v2.moneymanagement.ReceivedDebit](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `receipt_url` | Removed | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-12-16.preview#v2_adjustment_object), [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-12-16.preview#v2_inbound_transfer_object), [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.preview#v2_outbound_payment_object), [V2.MoneyManagement.OutboundTransfer](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object), [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-12-16.preview#v2_received_credit_object), [V2.MoneyManagement.ReceivedDebit](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ReceiptURL` | Removed | [V2MoneyManagementAdjustment](/api/v2/money-management/adjustments/object?api-version=2026-12-16.preview#v2_adjustment_object), [V2MoneyManagementInboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-12-16.preview#v2_inbound_transfer_object), [V2MoneyManagementOutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.preview#v2_outbound_payment_object), [V2MoneyManagementOutboundTransfer](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object), [V2MoneyManagementReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-12-16.preview#v2_received_credit_object), [V2MoneyManagementReceivedDebit](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ReceiptUrl` | Removed | [V2.MoneyManagement.Adjustment](/api/v2/money-management/adjustments/object?api-version=2026-12-16.preview#v2_adjustment_object), [V2.MoneyManagement.InboundTransfer](/api/v2/money-management/inbound-transfers/object?api-version=2026-12-16.preview#v2_inbound_transfer_object), [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.preview#v2_outbound_payment_object), [V2.MoneyManagement.OutboundTransfer](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object), [V2.MoneyManagement.ReceivedCredit](/api/v2/money-management/received-credits/object?api-version=2026-12-16.preview#v2_received_credit_object), [V2.MoneyManagement.ReceivedDebit](/api/v2/money-management/received-debits/object?api-version=2026-12-16.preview#v2_received_debit_object) |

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

- [Adds SEPA instant network support for Global Payouts](https://docs.stripe.com/changelog/endive/2026-12-16/adds-sepa-instant-network-support-for-outbound-flows.md)
- [Adds ACH debit controls through Spending Mandates and Financial Account flow settings](https://docs.stripe.com/changelog/endive/2026-12-16/ach-debit-controls-spending-mandates-financial-account-flow-settings.md)
