<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/outbound-flows-api-updates -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds APIs and capabilities for outbound payments and transfers

## What’s new

Adds the following APIs for outbound money movement:

- **Payout Intents**: Create an intent to send funds from a financial account to a payout method. Preview estimated fees and FX rates, schedule the payout, and require confirmation before moving funds.
- **Recipient Verifications**: [Verify recipient details](https://docs.stripe.com/api/v2/money-management/recipient-verifications.md?api-version=2026-10-28.preview) by setting [recipient_verification](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?api-version=2026-10-28.preview#v2_create_outbound_payments-recipient_verification) on an Outbound Payment. Recipient verification supports Confirmation of Payee (CoP) for UK domestic payouts and Verification of Payee (VoP) for intra-EU payouts.

Also adds the following capabilities:

- **Statement descriptors**: Set a statement descriptor for each payout to customize how transactions appear on bank statements.
- **Payment rail selection**: Enable specific bank account capabilities and set [payout_method_options](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?api-version=2026-10-28.preview#v2_create_outbound_payments-to-payout_method_options) to select a payment rail. Supported rails include ACH, Fedwire, FPS, SEPA, Swift, and RTP.
- **Tracking details**: Retrieve tracking information for Outbound Payments to monitor payment status and progress.
- **Outbound Payment Quotes estimated fees**: Minor adjustments in the [estimated_fees](https://docs.stripe.com/api/v2/money-management/outbound-payment-quotes/object.md?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees) including adding tax amounts where applicable and a new [next_day_payout_fee](https://docs.stripe.com/api/v2/money-management/outbound-payment-quotes/object.md?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-type) type.

## Why is this a breaking change?

This release removes the `created_gt`, `created_gte`, `created_lt`, and `created_lte` parameters from the [list Outbound Payments operation](https://docs.stripe.com/api/v2/money-management/outbound-payments/list.md?api-version=2026-10-28.preview). Use the [created](https://docs.stripe.com/api/v2/money-management/outbound-payments/list.md?api-version=2026-10-28.preview#v2_list_outbound_payments-created) parameter, which now accepts an object containing comparison operators.

Changes the default submission timing for ACH payouts from same-day to next-day. Requests that omit the submission timing now use next-day ACH.

## Impact

These changes affect how you build and manage payment flows:

**Breaking change**: If your integration uses `created_gt`, `created_gte`, `created_lt`, or `created_lte` to [list Outbound Payments](https://docs.stripe.com/api/v2/money-management/outbound-payments/list.md?api-version=2026-10-28.preview), update it to use the nested `created` parameter. For REST API requests, use bracket notation, such as `created[gte]=2026-10-01T00:00:00Z`. For SDK requests, use the corresponding nested field on the `created` parameter, as shown in the SDK changes table.

**ACH submission timing**: If your integration depends on same-day ACH by default, set [to.payout_method_options.bank_account.preferred_network_options.ach.submission](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?api-version=2026-10-28.preview#v2_create_outbound_payments-to-payout_method_options-bank_account-preferred_network_options-ach-submission) to `same_day` to preserve the existing behavior.

**New capabilities**: You can set statement descriptors, verify recipient details for supported payment flows, and retrieve tracking information for Outbound Payments. You can also use payout intents to preview fee estimates and schedule payments.

**Payment rail selection**: Enable bank account capabilities and set `payout_method_options` to select a supported payment rail, including ACH, Fedwire, FPS, SEPA, Swift, or RTP.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `payout_intent`, `recipient_verification`, `tracking_details` | Added | [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object) |
| `recipient_verification`, `statement_descriptor` | Added | [V2.MoneyManagement.OutboundPayment#create](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments) |
| `statement_descriptor` | Added | [V2.MoneyManagement.OutboundTransfer#create](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers) |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [V2.MoneyManagement.OutboundPayment#list](/api/v2/money-management/outbound-payments/list?api-version=2026-10-28.preview#v2_list_outbound_payments) |
| `sepa` | Added | [V2.Core.Account#create.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account#update.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts) |
| `wire` | Removed | [V2.Core.Account#create.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account#update.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts) |
| `ach`, `fedwire`, `fps`, `swift` | Added | [V2.Core.Account#create.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account#update.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts) |
| `tax_amount` | Added | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[]](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees) |
| `payout_method_options` | Added | [V2.MoneyManagement.OutboundPayment#create.to](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments-to), [V2.MoneyManagement.OutboundPayment.to](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object-to), [V2.MoneyManagement.OutboundPaymentQuote#create.to](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-10-28.preview#v2_create_outbound_payment_quotes-to), [V2.MoneyManagement.OutboundPaymentQuote.to](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-to), [V2.MoneyManagement.OutboundTransfer#create.to](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers-to), [V2.MoneyManagement.OutboundTransfer.to](/api/v2/money-management/outbound-transfers/object?api-version=2026-10-28.preview#v2_outbound_transfer_object-to) |
| `rtp` | Added | [V2.Core.Account#create.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account#update.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `becs`, `eft`, `npp`, `sepa_instant` | Removed | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[].network_fee_details.network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-network) |
| `next_day_payout_fee` | Added | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[].type](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-type) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2.MoneyManagement.OutboundPayment.to.payout_method` | Changed | `required → optional` |
| `V2.MoneyManagement.OutboundPayment#list.created` | Changed | `DateTime → an object` |

| Codes | Change |  |
| --- | --- | --- |
| `outbound_flow_from_closed_financial_account_unsupported` | Removed | `feature_not_enabled` |
| `payout_intent_not_cancelable` | Added | `not_cancelable` |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `payout_intent`, `recipient_verification`, `tracking_details` | Added | [V2::MoneyManagement::OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object) |
| `recipient_verification`, `statement_descriptor` | Added | [V2::MoneyManagement::OutboundPaymentCreateParams](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments) |
| `statement_descriptor` | Added | [V2::MoneyManagement::OutboundTransferCreateParams](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers) |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [V2::MoneyManagement::OutboundPaymentListParams](/api/v2/money-management/outbound-payments/list?api-version=2026-10-28.preview#v2_list_outbound_payments) |
| `sepa` | Added | [V2::Core::Account::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountCreateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountUpdateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `wire` | Removed | [V2::Core::Account::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountCreateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountUpdateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `ach`, `fedwire`, `fps`, `swift` | Added | [V2::Core::Account::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountCreateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountUpdateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `tax_amount` | Added | [V2::MoneyManagement::OutboundPaymentQuote::EstimatedFee](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees) |
| `payout_method_options` | Added | [V2::MoneyManagement::OutboundPayment::To](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object-to), [V2::MoneyManagement::OutboundPaymentCreateParams::To](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments-to), [V2::MoneyManagement::OutboundPaymentQuote::To](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-to), [V2::MoneyManagement::OutboundPaymentQuoteCreateParams::To](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-10-28.preview#v2_create_outbound_payment_quotes-to), [V2::MoneyManagement::OutboundTransfer::To](/api/v2/money-management/outbound-transfers/object?api-version=2026-10-28.preview#v2_outbound_transfer_object-to), [V2::MoneyManagement::OutboundTransferCreateParams::To](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers-to) |
| `rtp` | Added | [V2::Core::Account::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountCreateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountUpdateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2::MoneyManagement::OutboundPayment::To.payout_method` | Changed | `required → optional` |
| `V2::MoneyManagement::OutboundPaymentListParams.created` | Changed | `DateTime → an object` |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `payout_intent`, `recipient_verification`, `tracking_details` | Added | [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object) |
| `recipient_verification`, `statement_descriptor` | Added | [v2.money_management.OutboundPaymentCreateParams](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments) |
| `statement_descriptor` | Added | [v2.money_management.OutboundTransferCreateParams](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers) |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [v2.money_management.OutboundPaymentListParams](/api/v2/money-management/outbound-payments/list?api-version=2026-10-28.preview#v2_list_outbound_payments) |
| `sepa` | Added | [V2.Core.Account.Configuration.Recipient.Capability.BankAccount](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountModifyParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `wire` | Removed | [V2.Core.Account.Configuration.Recipient.Capability.BankAccount](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountModifyParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `ach`, `fedwire`, `fps`, `swift` | Added | [V2.Core.Account.Configuration.Recipient.Capability.BankAccount](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountModifyParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `tax_amount` | Added | [V2.MoneyManagement.OutboundPaymentQuote.EstimatedFee](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees) |
| `payout_method_options` | Added | [V2.MoneyManagement.OutboundPayment.To](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object-to), [V2.MoneyManagement.OutboundPaymentQuote.To](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-to), [V2.MoneyManagement.OutboundTransfer.To](/api/v2/money-management/outbound-transfers/object?api-version=2026-10-28.preview#v2_outbound_transfer_object-to), [v2.money_management.OutboundPaymentCreateParamsTo](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments-to), [v2.money_management.OutboundPaymentQuoteCreateParamsTo](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-10-28.preview#v2_create_outbound_payment_quotes-to), [v2.money_management.OutboundTransferCreateParamsTo](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers-to) |
| `rtp` | Added | [V2.Core.Account.Configuration.Recipient.Capability.BankAccount](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountModifyParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `becs`, `eft`, `npp`, `sepa_instant` | Removed | [V2.MoneyManagement.OutboundPaymentQuote.EstimatedFee.NetworkFeeDetail.network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-network) |
| `next_day_payout_fee` | Added | [V2.MoneyManagement.OutboundPaymentQuote.EstimatedFee.type](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-type) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2.MoneyManagement.OutboundPayment.To.payout_method` | Changed | `required → optional` |
| `v2.money_management.OutboundPaymentListParams.created` | Changed | `DateTime → an object` |

| Codes | Change |  |
| --- | --- | --- |
| `outbound_flow_from_closed_financial_account_unsupported` | Removed | `FeatureNotEnabledError` |
| `payout_intent_not_cancelable` | Added | `NotCancelableError` |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `payout_intent`, `recipient_verification`, `tracking_details` | Added | [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object) |
| `recipient_verification`, `statement_descriptor` | Added | [V2\MoneyManagement\OutboundPayment.create().$params](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments) |
| `statement_descriptor` | Added | [V2\MoneyManagement\OutboundTransfer.create().$params](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers) |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [V2\MoneyManagement\OutboundPayment.all().$params](/api/v2/money-management/outbound-payments/list?api-version=2026-10-28.preview#v2_list_outbound_payments) |
| `sepa` | Added | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.create().$params.configuration.recipient.capability.bank_account](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.update().$params.configuration.recipient.capability.bank_account](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `wire` | Removed | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.create().$params.configuration.recipient.capability.bank_account](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.update().$params.configuration.recipient.capability.bank_account](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `ach`, `fedwire`, `fps`, `swift` | Added | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.create().$params.configuration.recipient.capability.bank_account](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.update().$params.configuration.recipient.capability.bank_account](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `tax_amount` | Added | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[]](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees) |
| `payout_method_options` | Added | [V2.MoneyManagement.OutboundPayment.to](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object-to), [V2.MoneyManagement.OutboundPaymentQuote.to](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-to), [V2.MoneyManagement.OutboundTransfer.to](/api/v2/money-management/outbound-transfers/object?api-version=2026-10-28.preview#v2_outbound_transfer_object-to), [V2\MoneyManagement\OutboundPayment.create().$params.to](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments-to), [V2\MoneyManagement\OutboundPaymentQuote.create().$params.to](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-10-28.preview#v2_create_outbound_payment_quotes-to), [V2\MoneyManagement\OutboundTransfer.create().$params.to](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers-to) |
| `rtp` | Added | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.create().$params.configuration.recipient.capability.bank_account](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.update().$params.configuration.recipient.capability.bank_account](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `becs`, `eft`, `npp`, `sepa_instant` | Removed | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[].network_fee_details.network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-network) |
| `next_day_payout_fee` | Added | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[].type](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-type) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2.MoneyManagement.OutboundPayment.to.payout_method` | Changed | `required → optional` |
| `V2\MoneyManagement\OutboundPayment.all().$params.created` | Changed | `DateTime → an object` |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `payoutIntent`, `recipientVerification`, `trackingDetails` | Added | [v2.moneymanagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object) |
| `recipientVerification`, `statementDescriptor` | Added | [v2.moneymanagement.OutboundPaymentCreateParams](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments) |
| `statementDescriptor` | Added | [v2.moneymanagement.OutboundTransferCreateParams](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers) |
| `createdGt`, `createdGte`, `createdLt`, `createdLte` | Removed | [v2.moneymanagement.OutboundPaymentListParams](/api/v2/money-management/outbound-payments/list?api-version=2026-10-28.preview#v2_list_outbound_payments) |
| `sepa` | Added | [v2.core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `wire` | Removed | [v2.core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `ach`, `fedwire`, `fps`, `swift` | Added | [v2.core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `taxAmount` | Added | [v2.moneymanagement.OutboundPaymentQuote.estimated_fees[]](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees) |
| `payoutMethodOptions` | Added | [v2.moneymanagement.OutboundPayment.to](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object-to), [v2.moneymanagement.OutboundPaymentCreateParams.to](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments-to), [v2.moneymanagement.OutboundPaymentQuote.to](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-to), [v2.moneymanagement.OutboundPaymentQuoteCreateParams.to](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-10-28.preview#v2_create_outbound_payment_quotes-to), [v2.moneymanagement.OutboundTransfer.to](/api/v2/money-management/outbound-transfers/object?api-version=2026-10-28.preview#v2_outbound_transfer_object-to), [v2.moneymanagement.OutboundTransferCreateParams.to](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers-to) |
| `rtp` | Added | [v2.core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

| Field | Change | From → to |
| --- | --- | --- |
| `v2.moneymanagement.OutboundPaymentListParams.created` | Changed | `DateTime → an object` |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `payout_intent`, `recipient_verification`, `tracking_details` | Added | [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object) |
| `recipient_verification`, `statement_descriptor` | Added | [V2.MoneyManagement.OutboundPaymentCreateParams](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments) |
| `statement_descriptor` | Added | [V2.MoneyManagement.OutboundTransferCreateParams](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers) |
| `created_gt`, `created_gte`, `created_lt`, `created_lte` | Removed | [V2.MoneyManagement.OutboundPaymentListParams](/api/v2/money-management/outbound-payments/list?api-version=2026-10-28.preview#v2_list_outbound_payments) |
| `sepa` | Added | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `wire` | Removed | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `ach`, `fedwire`, `fps`, `swift` | Added | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |
| `tax_amount` | Added | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[]](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees) |
| `payout_method_options` | Added | [V2.MoneyManagement.OutboundPayment.to](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object-to), [V2.MoneyManagement.OutboundPaymentCreateParams.to](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments-to), [V2.MoneyManagement.OutboundPaymentQuote.to](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-to), [V2.MoneyManagement.OutboundPaymentQuoteCreateParams.to](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-10-28.preview#v2_create_outbound_payment_quotes-to), [V2.MoneyManagement.OutboundTransfer.to](/api/v2/money-management/outbound-transfers/object?api-version=2026-10-28.preview#v2_outbound_transfer_object-to), [V2.MoneyManagement.OutboundTransferCreateParams.to](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers-to) |
| `rtp` | Added | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-10-28.preview#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `becs`, `eft`, `npp`, `sepa_instant` | Removed | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[].network_fee_details.network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-network) |
| `next_day_payout_fee` | Added | [V2.MoneyManagement.OutboundPaymentQuote.estimated_fees[].type](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-type) |

| Fields | Change | From → to |
| --- | --- | --- |
| `V2.MoneyManagement.OutboundPayment.to.payout_method` | Changed | `required → optional` |
| `V2.MoneyManagement.OutboundPaymentListParams.created` | Changed | `DateTime → an object` |

| Codes | Change |  |
| --- | --- | --- |
| `outbound_flow_from_closed_financial_account_unsupported` | Removed | `FeatureNotEnabledError` |
| `payout_intent_not_cancelable` | Added | `NotCancelableError` |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `PayoutIntent`, `RecipientVerification`, `TrackingDetails` | Added | [V2MoneyManagementOutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object) |
| `RecipientVerification`, `StatementDescriptor` | Added | [V2MoneyManagementOutboundPaymentParams](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments) |
| `StatementDescriptor` | Added | [V2MoneyManagementOutboundTransferParams](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers) |
| `CreatedGTE`, `CreatedGt`, `CreatedLT`, `CreatedLte` | Removed | [V2MoneyManagementOutboundPaymentListParams](/api/v2/money-management/outbound-payments/list?api-version=2026-10-28.preview#v2_list_outbound_payments) |
| `SEPA` | Added | [V2CoreAccountConfigurationRecipientCapabilitiesBankAccounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsParams](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |
| `Wire` | Removed | [V2CoreAccountConfigurationRecipientCapabilitiesBankAccounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsParams](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |
| `ACH`, `FPS`, `Fedwire`, `Swift` | Added | [V2CoreAccountConfigurationRecipientCapabilitiesBankAccounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsParams](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |
| `TaxAmount` | Added | [V2MoneyManagementOutboundPaymentQuoteEstimatedFee](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees) |
| `PayoutMethodOptions` | Added | [V2MoneyManagementOutboundPaymentQuoteTo](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-to), [V2MoneyManagementOutboundPaymentQuoteToParams](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-10-28.preview#v2_create_outbound_payment_quotes-to), [V2MoneyManagementOutboundPaymentTo](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object-to), [V2MoneyManagementOutboundPaymentToParams](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments-to), [V2MoneyManagementOutboundTransferTo](/api/v2/money-management/outbound-transfers/object?api-version=2026-10-28.preview#v2_outbound_transfer_object-to), [V2MoneyManagementOutboundTransferToParams](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers-to) |
| `RTP` | Added | [V2CoreAccountConfigurationRecipientCapabilitiesBankAccounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsParams](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `becs`, `eft`, `npp`, `sepa_instant` | Removed | [V2MoneyManagementOutboundPaymentQuoteEstimatedFeeNetworkFeeDetails.Network](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-network_fee_details-Network) |
| `next_day_payout_fee` | Added | [V2MoneyManagementOutboundPaymentQuoteEstimatedFee.Type](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees-Type) |

| Field | Change | From → to |
| --- | --- | --- |
| `V2MoneyManagementOutboundPaymentListParams.Created` | Changed | `DateTime → an object` |

| Codes | Change |  |
| --- | --- | --- |
| `outbound_flow_from_closed_financial_account_unsupported` | Removed | `FeatureNotEnabledError` |
| `payout_intent_not_cancelable` | Added | `NotCancelableError` |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `PayoutIntent`, `RecipientVerification`, `TrackingDetails` | Added | [V2.MoneyManagement.OutboundPayment](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object) |
| `RecipientVerification`, `StatementDescriptor` | Added | [V2.MoneyManagement.OutboundPaymentCreateOptions](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments) |
| `StatementDescriptor` | Added | [V2.MoneyManagement.OutboundTransferCreateOptions](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers) |
| `CreatedGt`, `CreatedGte`, `CreatedLt`, `CreatedLte` | Removed | [V2.MoneyManagement.OutboundPaymentListOptions](/api/v2/money-management/outbound-payments/list?api-version=2026-10-28.preview#v2_list_outbound_payments) |
| `Sepa` | Added | [V2.Core.Account.Configuration.Recipient.Capabilities.BankAccounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsOptions](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |
| `Wire` | Removed | [V2.Core.Account.Configuration.Recipient.Capabilities.BankAccounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsOptions](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |
| `Ach`, `Fedwire`, `Fps`, `Swift` | Added | [V2.Core.Account.Configuration.Recipient.Capabilities.BankAccounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsOptions](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |
| `TaxAmount` | Added | [V2.MoneyManagement.OutboundPaymentQuote.EstimatedFee](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-estimated_fees) |
| `PayoutMethodOptions` | Added | [V2.MoneyManagement.OutboundPayment.To](/api/v2/money-management/outbound-payments/object?api-version=2026-10-28.preview#v2_outbound_payment_object-to), [V2.MoneyManagement.OutboundPaymentQuote.To](/api/v2/money-management/outbound-payment-quotes/object?api-version=2026-10-28.preview#v2_outbound_payment_quote_object-to), [V2.MoneyManagement.OutboundTransfer.To](/api/v2/money-management/outbound-transfers/object?api-version=2026-10-28.preview#v2_outbound_transfer_object-to), [V2MoneyManagementOutboundPaymentQuoteToOptions](/api/v2/money-management/outbound-payment-quotes/create?api-version=2026-10-28.preview#v2_create_outbound_payment_quotes-to), [V2MoneyManagementOutboundPaymentToOptions](/api/v2/money-management/outbound-payments/create?api-version=2026-10-28.preview#v2_create_outbound_payments-to), [V2MoneyManagementOutboundTransferToOptions](/api/v2/money-management/outbound-transfers/create?api-version=2026-10-28.preview#v2_create_outbound_transfers-to) |
| `Rtp` | Added | [V2.Core.Account.Configuration.Recipient.Capabilities.BankAccounts](/api/v2/core/accounts/object?api-version=2026-10-28.preview#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsOptions](/api/v2/core/accounts/create?api-version=2026-10-28.preview#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |

| Field | Change | From → to |
| --- | --- | --- |
| `V2.MoneyManagement.OutboundPaymentListOptions.Created` | Changed | `DateTime → an object` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-10-28.preview`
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

- [Removes deposit insurance eligibility from the create parameters for Financial Accounts](https://docs.stripe.com/changelog/endive/2026-10-28/deposit-insurance-eligibility-financial-accounts-create-removal.md)
- [Updates the Financial Addresses v2 API shape](https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-v2-api-shape-updates.md)
- [Adds support for EUR currency and SEPA networks to Financial Addresses](https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-eur-currency-sepa-networks-support.md)
- [Updates the Received Credits v2 API shape](https://docs.stripe.com/changelog/endive/2026-10-28/received-credits-v2-api-shape-updates.md)
- [Updates the settlement currency property on Financial Addresses](https://docs.stripe.com/changelog/endive/2026-10-28/financial-addresses-settlement-currency.md)
- [Updates the Vaulted bank account credentials and Payout Methods v2 APIs](https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-apis.md)
- [Renames the wire network value to fedwire for Financial Address credit simulations](https://docs.stripe.com/changelog/endive/2026-10-28/wire-network-value-fedwire-rename-financial-address-credit-simulations.md)
