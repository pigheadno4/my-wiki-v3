<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/global-payouts-sepa-instant-network-support -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds SEPA Instant network support for Global Payouts

## What’s new

Adds support for the SEPA Instant network to v2 [Accounts](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-12-16.endive), [OutboundPayments](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?api-version=2026-12-16.endive), and [PayoutIntents](https://docs.stripe.com/api/v2/money-management/payout-intents/create.md?api-version=2026-12-16.endive).

You can request the SEPA Instant capability when you create or update an `Account` with the `recipient` configuration and track its status through `recipient` capability events. You can also request the SEPA Instant network when creating an `OutboundPayment` or a `PayoutIntent`. `PayoutIntent` fee estimates can include SEPA Instant network fees.

## Impact

You can send payouts to eligible EU recipients in near real time. Configure the recipient to receive SEPA Instant payouts, then select SEPA Instant as the preferred network when you send a payout.

To create payouts, verify recipient details, and see the complete list of supported payout networks, see [Send money](https://docs.stripe.com/global-payouts/send-money.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `sepa_instant` | Added | [V2.Core.Account#create.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account#update.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa_instant` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |
| `sepa_instant` | Added | [V2.MoneyManagement.OutboundPayment.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.endive#v2_outbound_payment_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent#create.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/payout-intents/create?api-version=2026-12-16.endive#v2_create_payout_intents-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent#update.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/payout-intents/update?api-version=2026-12-16.endive#v2_update_payout_intents-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundPayment#create.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payments/create?api-version=2026-12-16.endive#v2_create_outbound_payments-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent.estimated_fees[].network_fee_details.network](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-estimated_fees-network_fee_details-network) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `sepa_instant` | Added | [V2::Core::Account::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountCreateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2::Core::AccountUpdateParams::Configuration::Recipient::Capability::BankAccount](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `sepa_instant` | Added | [V2.Core.Account.Configuration.Recipient.Capability.BankAccount](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountModifyParamsConfigurationRecipientCapabilityBankAccount](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa_instant` | Added | [V2.Core.Account.FutureRequirement.Entry.Impact.RestrictsCapability.capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.Requirement.Entry.Impact.RestrictsCapability.capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |
| `sepa_instant` | Added | [V2.MoneyManagement.OutboundPayment.To.PayoutMethodOption.BankAccount.preferred_networks](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.endive#v2_outbound_payment_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent.To.PayoutMethodOption.BankAccount.preferred_networks](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-to-payout_method_options-bank_account-preferred_networks), [v2.money_management.PayoutIntentCreateParamsToPayoutMethodOptionBankAccount.preferred_networks](/api/v2/money-management/payout-intents/create?api-version=2026-12-16.endive#v2_create_payout_intents-to-payout_method_options-bank_account-preferred_networks), [v2.money_management.PayoutIntentModifyParamsToPayoutMethodOptionBankAccount.preferred_networks](/api/v2/money-management/payout-intents/update?api-version=2026-12-16.endive#v2_update_payout_intents-to-payout_method_options-bank_account-preferred_networks), [v2.money_management.OutboundPaymentCreateParamsToPayoutMethodOptionBankAccount.preferred_networks](/api/v2/money-management/outbound-payments/create?api-version=2026-12-16.endive#v2_create_outbound_payments-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent.EstimatedFee.NetworkFeeDetail.network](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-estimated_fees-network_fee_details-network) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `sepa_instant` | Added | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.create().$params.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2\Core\Account.update().$params.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa_instant` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |
| `sepa_instant` | Added | [V2.MoneyManagement.OutboundPayment.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.endive#v2_outbound_payment_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent.estimated_fees[].network_fee_details.network](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-estimated_fees-network_fee_details-network) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `sepaInstant` | Added | [v2.core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [v2.core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `sepa_instant` | Added | [v2.moneymanagement.PayoutIntentCreateParams.to.payout_method_options.bank_account.preferredNetworks](/api/v2/money-management/payout-intents/create?api-version=2026-12-16.endive#v2_create_payout_intents-to-payout_method_options-bank_account-preferred_networks), [v2.moneymanagement.PayoutIntentUpdateParams.to.payout_method_options.bank_account.preferredNetworks](/api/v2/money-management/payout-intents/update?api-version=2026-12-16.endive#v2_update_payout_intents-to-payout_method_options-bank_account-preferred_networks), [v2.moneymanagement.OutboundPaymentCreateParams.to.payout_method_options.bank_account.preferredNetworks](/api/v2/money-management/outbound-payments/create?api-version=2026-12-16.endive#v2_create_outbound_payments-to-payout_method_options-bank_account-preferred_networks) |
| `bank_accounts.sepa_instant` | Added | [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updatedCapability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `sepa_instant` | Added | [V2.Core.Account.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountCreateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-recipient-capabilities-bank_accounts), [V2.Core.AccountUpdateParams.configuration.recipient.capabilities.bank_accounts](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa_instant` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |
| `sepa_instant` | Added | [V2.MoneyManagement.OutboundPayment.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.endive#v2_outbound_payment_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntentCreateParams.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/payout-intents/create?api-version=2026-12-16.endive#v2_create_payout_intents-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntentUpdateParams.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/payout-intents/update?api-version=2026-12-16.endive#v2_update_payout_intents-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.OutboundPaymentCreateParams.to.payout_method_options.bank_account.preferred_networks](/api/v2/money-management/outbound-payments/create?api-version=2026-12-16.endive#v2_create_outbound_payments-to-payout_method_options-bank_account-preferred_networks), [V2.MoneyManagement.PayoutIntent.estimated_fees[].network_fee_details.network](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-estimated_fees-network_fee_details-network) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `SEPAInstant` | Added | [V2CoreAccountConfigurationRecipientCapabilitiesBankAccounts](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsParams](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |

| Values | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa_instant` | Added | [V2CoreAccountFutureRequirementsEntryImpactRestrictsCapability.Capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2CoreAccountRequirementsEntryImpactRestrictsCapability.Capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.UpdatedCapability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |
| `sepa_instant` | Added | [V2MoneyManagementOutboundPaymentToPayoutMethodOptionsBankAccount.PreferredNetworks](/api/v2/money-management/outbound-payments/object?api-version=2026-12-16.endive#v2_outbound_payment_object-to-payout_method_options-bank_account-preferred_networks), [V2MoneyManagementPayoutIntentToPayoutMethodOptionsBankAccount.PreferredNetworks](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-to-payout_method_options-bank_account-preferred_networks), [V2MoneyManagementPayoutIntentEstimatedFeeNetworkFeeDetails.Network](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-estimated_fees-network_fee_details-network) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `SepaInstant` | Added | [V2.Core.Account.Configuration.Recipient.Capabilities.BankAccounts](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-recipient-capabilities-bank_accounts), [V2CoreAccountConfigurationRecipientCapabilitiesBankAccountsOptions](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-recipient-capabilities-bank_accounts) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v22.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0](https://github.com/stripe/stripe-python/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.0.0](https://github.com/stripe/stripe-php/releases/tag/v24.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.0.0](https://github.com/stripe/stripe-java/releases/tag/v35.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0](https://github.com/stripe/stripe-node/releases/tag/v23.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0](https://github.com/stripe/stripe-go/releases/tag/v87.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds a specific failure reason for transaction limit errors on Payout Intents](https://docs.stripe.com/changelog/endive/2026-12-16/adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents.md)
- [Makes card Payout Method creation using Outbound Setup Intents generally available](https://docs.stripe.com/changelog/endive/2026-12-16/adds-card-parameters-to-osi-and-pom-api.md)
