<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/adds-sepa-instant-network-support-for-outbound-flows -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds SEPA instant network support for Global Payouts

## What’s new

Adds support for the SEPA Instant network to [Outbound Transfers](https://docs.stripe.com/api/v2/money-management/outbound-transfers/create.md?api-version=2026-12-16.preview) and [Outbound Payment Quotes](https://docs.stripe.com/api/v2/money-management/outbound-payment-quotes/create.md?api-version=2026-12-16.preview).

You can request SEPA Instant as the preferred network when creating an `OutboundTransfer` or an `OutboundPaymentQuote`. Outbound Payment Quote fee estimates can include SEPA Instant network fees.

## Impact

If your integration already sends EUR transfers to eligible bank accounts, you can request SEPA Instant as the preferred network to send those transfers in near real time. For the transfer workflow, see [Transfer funds](https://docs.stripe.com/treasury/transfer.md).

To estimate the fees for a SEPA Instant payout before sending it, create an `OutboundPaymentQuote` with SEPA Instant as the preferred network.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `sepa_instant` | Added | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[].network_fee_details.network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-network), [V2.MoneyManagement.OutboundPaymentQuote.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundPaymentQuote#create.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-12-16.preview#v2_create_outbound_payment_quotes-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundTransfer.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundTransfer#create.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-transfers/create?api-version=2026-12-16.preview#v2_create_outbound_transfers-to-payout_method_options-bank_account-preferred_networks) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `sepa_instant` | Added | [V2.MoneyManagement.OutboundPaymentQuote.EstimatedFee.NetworkFeeDetail.network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-network), [V2.MoneyManagement.OutboundPaymentQuote.To.PayoutMethodOption.BankAccount.preferred_networks](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-to-payout_method_options-bank_account-preferred_networks), [v2.money_management.OutboundPaymentQuoteCreateParamsToPayoutMethodOptionBankAccount.preferred_networks](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-12-16.preview#v2_create_outbound_payment_quotes-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundTransfer.To.PayoutMethodOption.BankAccount.preferred_networks](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object-to-payout_method_options-bank_account-preferred_networks), [v2.money_management.OutboundTransferCreateParamsToPayoutMethodOptionBankAccount.preferred_networks](/api/v2/money-management/outbound-transfers/create?api-version=2026-12-16.preview#v2_create_outbound_transfers-to-payout_method_options-bank_account-preferred_networks) |

#### PHP

| Value | Change | Enums |
| --- | --- | --- |
| `sepa_instant` | Added | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[].network_fee_details.network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-network), [V2.MoneyManagement.OutboundPaymentQuote.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundTransfer.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object-to-payout_method_options-bank_account-preferred_networks) |

#### Java

| Value | Change | Enums |
| --- | --- | --- |
| `sepa_instant` | Added | [v2.moneymanagement.OutboundPaymentQuoteCreateParams.to.payout_method_options.bank_account.preferredNetworks](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-12-16.preview#v2_create_outbound_payment_quotes-to-payout_method_options-bank_account-preferred_networks), [v2.moneymanagement.OutboundTransferCreateParams.to.payout_method_options.bank_account.preferredNetworks](/api/v2/money-management/outbound-transfers/create?api-version=2026-12-16.preview#v2_create_outbound_transfers-to-payout_method_options-bank_account-preferred_networks) |

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `sepa_instant` | Added | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[].network_fee_details.network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-network), [V2.MoneyManagement.OutboundPaymentQuote.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundPaymentQuoteCreateParams.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-12-16.preview#v2_create_outbound_payment_quotes-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundTransfer.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundTransferCreateParams.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-transfers/create?api-version=2026-12-16.preview#v2_create_outbound_transfers-to-payout_method_options-bank_account-preferred_networks) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `sepa_instant` | Added | [V2MoneyManagementOutboundPaymentQuoteEstimatedFeeNetworkFeeDetails.Network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-network), [V2MoneyManagementOutboundPaymentQuoteToPayoutMethodOptionsBankAccount.PreferredNetworks](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-12-16.preview#v2_outbound_payment_quote_object-to-payout_method_options-bank_account-preferred_networks), [V2MoneyManagementOutboundTransferToPayoutMethodOptionsBankAccount.PreferredNetworks](/api/v2/money-management/outbound-transfers/object?api-version=2026-12-16.preview#v2_outbound_transfer_object-to-payout_method_options-bank_account-preferred_networks) |

#### .NET

This change doesn’t affect the .NET SDK.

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
- [Adds ACH debit controls through Spending Mandates and Financial Account flow settings](https://docs.stripe.com/changelog/endive/2026-12-16/ach-debit-controls-spending-mandates-financial-account-flow-settings.md)
