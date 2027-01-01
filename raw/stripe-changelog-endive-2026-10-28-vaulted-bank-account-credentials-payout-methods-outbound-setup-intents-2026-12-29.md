<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-outbound-setup-intents -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2

## What’s new

Adds three sets of API v2 resources for managing Global Payouts bank account credentials, payout methods, and outbound setup intents.

**Vaulted bank account credentials**: Store and manage bank account credentials. You can create, retrieve, list, and archive [GB bank accounts](https://docs.stripe.com/api/v2/core/vault/gb-bank-accounts.md?api-version=2026-10-28.endive) and [US bank accounts](https://docs.stripe.com/api/v2/core/vault/us-bank-accounts.md?api-version=2026-10-28.endive). For US bank accounts, you can also send and confirm microdeposits and add a Fedwire routing number.

**Payout methods**: Use the [Payout Methods](https://docs.stripe.com/api/v2/money-management/payout-methods.md?api-version=2026-10-28.endive) object to retrieve, list, archive, and unarchive payout methods. Retrieve country-specific bank account requirements using the [Payout Methods Bank Account Specs](https://docs.stripe.com/api/v2/money-management/payout-methods-bank-account-specs.md?api-version=2026-10-28.endive) object. The `v2.money_management.payout_method.created` and `v2.money_management.payout_method.updated` events notify you when payout methods are created or updated.

**Outbound Setup Intents**: Use [Outbound Setup Intents](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents.md?api-version=2026-10-28.endive) to set up payout methods for outbound payments and transfers. You can create, retrieve, update, list, and cancel Outbound Setup Intents. You can retrieve the resulting Payout Method using the Payout Methods endpoints.

## Impact

To use these API v2 resources in production, set the `Stripe-Version` header to `2026-10-28.endive`. If your integration already uses these resources, update the header to this version.

Learn how to use Vaulted bank account credential, Payout Method, and Outbound Setup Intent APIs to [create recipients](https://docs.stripe.com/global-payouts/recipient-creation.md?dashboard-or-api=api) for Global Payouts.

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Core.Vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object), [V2.Core.Vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object), [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object), [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object), [V2.MoneyManagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |

| Endpoints | Change | Resources |
| --- | --- | --- |
| `retrieve` | Added | [V2.MoneyManagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |
| `archive`, `list`, `retrieve`, `unarchive` | Added | [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object) |
| `cancel`, `create`, `list`, `retrieve`, `update` | Added | [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object) |
| `archive`, `confirm_microdeposits`, `create`, `list`, `retrieve`, `send_microdeposits`, `unarchive`, `update` | Added | [V2.Core.Vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [V2.Core.Vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementPayoutMethodCreatedEvent`, `V2MoneyManagementPayoutMethodUpdatedEvent` | Added | `V2.MoneyManagement.PayoutMethod` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `blocked_by_stripe`, `cannot_proceed`, `controlled_by_alternate_resource`, `invalid_payment_method`, `invalid_payout_method`, `quota_exceeded` |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2::Core::Vault::GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object), [V2::Core::Vault::UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object), [V2::MoneyManagement::OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object), [V2::MoneyManagement::PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object), [V2::MoneyManagement::PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `retrieve` | Added | [V2::MoneyManagement::PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |
| `archive`, `list`, `retrieve`, `unarchive` | Added | [V2::MoneyManagement::PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object) |
| `cancel`, `create`, `list`, `retrieve`, `update` | Added | [V2::MoneyManagement::OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object) |
| `archive`, `confirm_microdeposits`, `create`, `list`, `retrieve`, `send_microdeposits`, `unarchive`, `update` | Added | [V2::Core::Vault::UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [V2::Core::Vault::GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementPayoutMethodCreatedEvent`, `V2MoneyManagementPayoutMethodUpdatedEvent` | Added | `V2::MoneyManagement::PayoutMethod` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `BlockedByStripeError`, `CannotProceedError`, `ControlledByAlternateResourceError`, `InvalidPaymentMethodError`, `InvalidPayoutMethodError`, `QuotaExceededError` |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.core.vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object), [v2.core.vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object), [v2.money_management.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object), [v2.money_management.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object), [v2.money_management.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `retrieve` | Added | [v2.money_management.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |
| `archive`, `list`, `retrieve`, `unarchive` | Added | [v2.money_management.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object) |
| `cancel`, `create`, `list`, `modify`, `retrieve` | Added | [v2.money_management.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object) |
| `archive`, `confirm_microdeposits`, `create`, `list`, `modify`, `retrieve`, `send_microdeposits`, `unarchive` | Added | [v2.core.vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [v2.core.vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementPayoutMethodCreatedEvent`, `V2MoneyManagementPayoutMethodUpdatedEvent` | Added | `v2.money_management.PayoutMethod` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `BlockedByStripeError`, `CannotProceedError`, `ControlledByAlternateResourceError`, `InvalidPaymentMethodError`, `InvalidPayoutMethodError`, `QuotaExceededError` |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Core.Vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object), [V2.Core.Vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object), [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object), [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object), [V2.MoneyManagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `retrieve` | Added | [V2.MoneyManagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |
| `all`, `archive`, `retrieve`, `unarchive` | Added | [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object) |
| `all`, `cancel`, `create`, `retrieve`, `update` | Added | [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object) |
| `all`, `archive`, `confirm_microdeposits`, `create`, `retrieve`, `send_microdeposits`, `unarchive`, `update` | Added | [V2.Core.Vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object) |
| `all`, `archive`, `create`, `retrieve`, `unarchive` | Added | [V2.Core.Vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementPayoutMethodCreatedEvent`, `V2MoneyManagementPayoutMethodUpdatedEvent` | Added | `V2.MoneyManagement.PayoutMethod` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `BlockedByStripeException`, `CannotProceedException`, `ControlledByAlternateResourceException`, `InvalidPaymentMethodException`, `InvalidPayoutMethodException`, `QuotaExceededException` |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.core.vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object), [v2.core.vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object), [v2.moneymanagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object), [v2.moneymanagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object), [v2.moneymanagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `retrieve` | Added | [v2.moneymanagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |
| `archive`, `list`, `retrieve`, `unarchive` | Added | [v2.moneymanagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object) |
| `cancel`, `create`, `list`, `retrieve`, `update` | Added | [v2.moneymanagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object) |
| `archive`, `confirm_microdeposits`, `create`, `list`, `retrieve`, `send_microdeposits`, `unarchive`, `update` | Added | [v2.core.vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [v2.core.vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementPayoutMethodCreatedEvent`, `V2MoneyManagementPayoutMethodUpdatedEvent` | Added | `v2.moneymanagement.PayoutMethod` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `BlockedByStripeException`, `CannotProceedException`, `ControlledByAlternateResourceException`, `InvalidPaymentMethodException`, `InvalidPayoutMethodException`, `QuotaExceededException` |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Core.Vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object), [V2.Core.Vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object), [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object), [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object), [V2.MoneyManagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `retrieve` | Added | [V2.MoneyManagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |
| `archive`, `list`, `retrieve`, `unarchive` | Added | [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object) |
| `cancel`, `create`, `list`, `retrieve`, `update` | Added | [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object) |
| `archive`, `confirm_microdeposits`, `create`, `list`, `retrieve`, `send_microdeposits`, `unarchive`, `update` | Added | [V2.Core.Vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [V2.Core.Vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementPayoutMethodCreatedEvent`, `V2MoneyManagementPayoutMethodUpdatedEvent` | Added | `V2.MoneyManagement.PayoutMethod` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `BlockedByStripeError`, `CannotProceedError`, `ControlledByAlternateResourceError`, `InvalidPaymentMethodError`, `InvalidPayoutMethodError`, `QuotaExceededError` |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2CoreVaultGBBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object), [V2CoreVaultUSBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object), [V2MoneyManagementOutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object), [V2MoneyManagementPayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object), [V2MoneyManagementPayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Get` | Added | [V2MoneyManagementPayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |
| `Archive`, `Get`, `List`, `Unarchive` | Added | [V2MoneyManagementPayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object) |
| `Cancel`, `Get`, `List`, `New`, `Update` | Added | [V2MoneyManagementOutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object) |
| `Archive`, `ConfirmMicrodeposits`, `Get`, `List`, `New`, `SendMicrodeposits`, `Unarchive`, `Update` | Added | [V2CoreVaultUSBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object) |
| `Archive`, `Get`, `List`, `New`, `Unarchive` | Added | [V2CoreVaultGBBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementPayoutMethodCreatedEvent`, `V2MoneyManagementPayoutMethodUpdatedEvent` | Added | `V2MoneyManagementPayoutMethod` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `BlockedByStripeError`, `CannotProceedError`, `ControlledByAlternateResourceError`, `InvalidPaymentMethodError`, `InvalidPayoutMethodError`, `QuotaExceededError` |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Core.Vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object), [V2.Core.Vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object), [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object), [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object), [V2.MoneyManagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Get` | Added | [V2.MoneyManagement.PayoutMethodsBankAccountSpec](/api/v2/money-management/payout-methods-bank-account-specs/object?api-version=2026-10-28.endive#v2_payout_methods_bank_account_spec_object) |
| `Archive`, `Get`, `List`, `Unarchive` | Added | [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-10-28.endive#v2_payout_method_object) |
| `Cancel`, `Create`, `Get`, `List`, `Update` | Added | [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-10-28.endive#v2_outbound_setup_intent_object) |
| `Archive`, `ConfirmMicrodeposits`, `Create`, `Get`, `List`, `SendMicrodeposits`, `Unarchive`, `Update` | Added | [V2.Core.Vault.UsBankAccount](/api/v2/core/vault/us-bank-accounts/object?api-version=2026-10-28.endive#v2_us_bank_account_object) |
| `Archive`, `Create`, `Get`, `List`, `Unarchive` | Added | [V2.Core.Vault.GbBankAccount](/api/v2/core/vault/gb-bank-accounts/object?api-version=2026-10-28.endive#v2_gb_bank_account_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2MoneyManagementPayoutMethodCreatedEvent`, `V2MoneyManagementPayoutMethodUpdatedEvent` | Added | `V2.MoneyManagement.PayoutMethod` |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `BlockedByStripeException`, `CannotProceedException`, `ControlledByAlternateResourceException`, `InvalidPaymentMethodException`, `InvalidPayoutMethodException`, `QuotaExceededException` |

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
- [Adds regulatory receipt URLs to transactions](https://docs.stripe.com/changelog/endive/2026-10-28/transaction-regulatory-receipts.md)
- [Adds support for Global Payouts capabilities in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2.md)
- [Adds money management APIs for Global Payouts](https://docs.stripe.com/changelog/endive/2026-10-28/v2-financial-accounts-transactions-adjustments.md)
