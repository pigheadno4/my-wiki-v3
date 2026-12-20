<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-11-20/new-bank-transfer-beneficiary-information -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds additional beneficiary information for bank transfer payments

## What’s new

Adds additional information about the beneficiary (receiver) for customers making bank transfer payments.

## Impact

Stripe provides funding instructions for customers making [bank transfer payments](https://docs.stripe.com/payments/bank-transfers.md) to merchants using a Stripe-provided bank account, including details such as the destination account number and bank code. Some banks (and bank transfer interfaces) also ask customers to provide additional information about the receiver, such as their name, address, and the address of the bank. For convenience, Stripe now includes this information in the funding instructions presented for each bank transfer payment.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `account_holder_address`, `account_holder_name`, `account_type`, `bank_address` | Added | [FundingInstructions.bank_transfer.financial_addresses[].aba](/api/issuing/funding_instructions/object?api-version=2024-11-20.acacia#issuing_funding_instructions_object-bank_transfer-financial_addresses-aba), `FundingInstructions.bank_transfer.financial_addresses[].swift`, [PaymentIntent.next_action.display_bank_transfer_instructions.financial_addresses[].aba](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-aba), [PaymentIntent.next_action.display_bank_transfer_instructions.financial_addresses[].swift](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-swift) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_holder_address`, `account_holder_name`, `account_type`, `bank_address` | Added | [stripe.FundingInstructions.BankTransfer.FinancialAddress.Aba](/api/issuing/funding_instructions/object?api-version=2024-11-20.acacia#issuing_funding_instructions_object-bank_transfer-financial_addresses-aba), `stripe.FundingInstructions.BankTransfer.FinancialAddress.Swift`, [stripe.PaymentIntent.NextAction.DisplayBankTransferInstructions.FinancialAddress.Aba](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-aba), [stripe.PaymentIntent.NextAction.DisplayBankTransferInstructions.FinancialAddress.Swift](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-swift) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_holder_address`, `account_holder_name`, `account_type`, `bank_address` | Added | [FundingInstructions.bank_transfer.financial_addresses[].aba](/api/issuing/funding_instructions/object?api-version=2024-11-20.acacia#issuing_funding_instructions_object-bank_transfer-financial_addresses-aba), `FundingInstructions.bank_transfer.financial_addresses[].swift`, [PaymentIntent.next_action.display_bank_transfer_instructions.financial_addresses[].aba](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-aba), [PaymentIntent.next_action.display_bank_transfer_instructions.financial_addresses[].swift](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-swift) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_holder_address`, `account_holder_name`, `account_type`, `bank_address` | Added | [FundingInstructions.bank_transfer.financial_addresses[].aba](/api/issuing/funding_instructions/object?api-version=2024-11-20.acacia#issuing_funding_instructions_object-bank_transfer-financial_addresses-aba), `FundingInstructions.bank_transfer.financial_addresses[].swift`, [PaymentIntent.next_action.display_bank_transfer_instructions.financial_addresses[].aba](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-aba), [PaymentIntent.next_action.display_bank_transfer_instructions.financial_addresses[].swift](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-swift) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AccountHolderAddress`, `AccountHolderName`, `AccountType`, `BankAddress` | Added | [FundingInstructionsBankTransferFinancialAddressesAba](/api/issuing/funding_instructions/object?api-version=2024-11-20.acacia#issuing_funding_instructions_object-bank_transfer-financial_addresses-aba), `FundingInstructionsBankTransferFinancialAddressesSwift`, [PaymentIntentNextActionDisplayBankTransferInstructionsFinancialAddressesAba](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-aba), [PaymentIntentNextActionDisplayBankTransferInstructionsFinancialAddressesSwift](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-swift) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AccountHolderAddress`, `AccountHolderName`, `AccountType`, `BankAddress` | Added | [FundingInstructionsBankTransferFinancialAddressesAba](/api/issuing/funding_instructions/object?api-version=2024-11-20.acacia#issuing_funding_instructions_object-bank_transfer-financial_addresses-aba), `FundingInstructionsBankTransferFinancialAddressesSwift`, [PaymentIntentNextActionDisplayBankTransferInstructionsFinancialAddressesAba](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-aba), [PaymentIntentNextActionDisplayBankTransferInstructionsFinancialAddressesSwift](/api/payment_intents/object?api-version=2024-11-20.acacia#payment_intent_object-next_action-display_bank_transfer_instructions-financial_addresses-swift) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-11-20.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.2.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.3.0](https://github.com/stripe/stripe-python/releases/tag/v11.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.3.0](https://github.com/stripe/stripe-php/releases/tag/v16.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.1.0](https://github.com/stripe/stripe-java/releases/tag/v28.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.4.0](https://github.com/stripe/stripe-node/releases/tag/v17.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.1.0](https://github.com/stripe/stripe-go/releases/tag/v81.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.1.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds support for enabling Adaptive Pricing per Checkout Session](https://docs.stripe.com/changelog/acacia/2024-11-20/adaptive-pricing-param.md)
- [Customize the submit button recurring Payment Links and Checkout Sessions](https://docs.stripe.com/changelog/acacia/2024-11-20/submit-type-recurring-cpl.md)
- [Adds support for advanced card features on Checkout Sessions](https://docs.stripe.com/changelog/acacia/2024-11-20/advanced-card-features.md)
- [Allows Link card-only integrations to accept non-card payments under Link card brand](https://docs.stripe.com/changelog/acacia/2024-11-20/link-card-brand.md)
