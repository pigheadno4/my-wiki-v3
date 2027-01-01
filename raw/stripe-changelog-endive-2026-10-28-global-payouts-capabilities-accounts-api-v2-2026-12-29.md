<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/global-payouts-capabilities-accounts-api-v2 -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for Global Payouts capabilities in the Accounts v2 API

## What’s new

Adds Global Payouts support to the [Accounts v2](https://docs.stripe.com/api/v2/core/accounts.md?api-version=2026-10-28.endive) API. This includes the following changes:

- **Bank account and card capabilities**: Adds the `configuration.recipient.capabilities.bank_accounts`, `configuration.recipient.capabilities.bank_accounts.local`, and `configuration.recipient.capabilities.cards` properties. They appear on the [Account](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-10-28.endive#v2_account_object-configuration-recipient-capabilities) object and as parameters when you [create](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-10-28.endive#v2_create_accounts-configuration-recipient-capabilities) or [update](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=2026-10-28.endive#v2_update_accounts-configuration-recipient-capabilities) an Account.

- **Default payout methods**: Adds the `defaults.payout_methods` property, a per-currency map that associates each currency with a Payout Method ID.

## Impact

If your integration uses the [Accounts v2](https://docs.stripe.com/api/v2/core/accounts.md?api-version=2026-10-28.endive) API with Global Payouts, upgrade to API version `2026-10-28.endive` to use the `bank_accounts` and `cards` recipient capabilities and `defaults.payout_methods`.

If your integration uses `default_outbound_destination`, migrate to `defaults.payout_methods` on the [Account](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-10-28.endive#v2_account_object-defaults).

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `bank_accounts`, `cards` | Added | [V2.Core.Account#create.configuration.recipient.capabilities](/api/v2/core/accounts/create?api-version=2026-10-28.endive#v2_create_accounts-configuration-recipient-capabilities), [V2.Core.Account#update.configuration.recipient.capabilities](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-configuration-recipient-capabilities), [V2.Core.Account.configuration.recipient.capabilities](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-configuration-recipient-capabilities) |
| `payout_methods` | Added | [V2.Core.Account#update.defaults](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-defaults), [V2.Core.Account.defaults](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-defaults) |

| Value | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-10-28.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bank_accounts`, `cards` | Added | [V2::Core::Account::Configuration::Recipient::Capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-configuration-recipient-capabilities), [V2::Core::AccountCreateParams::Configuration::Recipient::Capability](/api/v2/core/accounts/create?api-version=2026-10-28.endive#v2_create_accounts-configuration-recipient-capabilities), [V2::Core::AccountUpdateParams::Configuration::Recipient::Capability](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-configuration-recipient-capabilities) |
| `payout_methods` | Added | [V2::Core::Account::Default](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-defaults), [V2::Core::AccountUpdateParams::Default](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-defaults) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bank_accounts`, `cards` | Added | [V2.Core.Account.Configuration.Recipient.Capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-configuration-recipient-capabilities), [v2.core.AccountCreateParamsConfigurationRecipientCapability](/api/v2/core/accounts/create?api-version=2026-10-28.endive#v2_create_accounts-configuration-recipient-capabilities), [v2.core.AccountModifyParamsConfigurationRecipientCapability](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-configuration-recipient-capabilities) |
| `payout_methods` | Added | [V2.Core.Account.Default](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-defaults), [v2.core.AccountModifyParamsDefault](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-defaults) |

| Value | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa` | Added | [V2.Core.Account.FutureRequirement.Entry.Impact.RestrictsCapability.capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.Requirement.Entry.Impact.RestrictsCapability.capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-10-28.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bank_accounts`, `cards` | Added | [V2.Core.Account.configuration.recipient.capabilities](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-configuration-recipient-capabilities), [V2\Core\Account.create().$params.configuration.recipient.capability](/api/v2/core/accounts/create?api-version=2026-10-28.endive#v2_create_accounts-configuration-recipient-capabilities), [V2\Core\Account.update().$params.configuration.recipient.capability](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-configuration-recipient-capabilities) |
| `payout_methods` | Added | [V2.Core.Account.defaults](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-defaults), [V2\Core\Account.update().$params.default](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-defaults) |

| Value | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-10-28.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bankAccounts`, `cards` | Added | [v2.core.Account.configuration.recipient.capabilities](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-configuration-recipient-capabilities), [v2.core.AccountCreateParams.configuration.recipient.capabilities](/api/v2/core/accounts/create?api-version=2026-10-28.endive#v2_create_accounts-configuration-recipient-capabilities), [v2.core.AccountUpdateParams.configuration.recipient.capabilities](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-configuration-recipient-capabilities) |
| `payoutMethods` | Added | [v2.core.Account.defaults](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-defaults), [v2.core.AccountUpdateParams.defaults](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-defaults) |

| Value | Change | Enum |
| --- | --- | --- |
| `bank_accounts.sepa` | Added | [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updatedCapability](/api/v2/core/events/event-types?api-version=2026-10-28.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bank_accounts`, `cards` | Added | [V2.Core.Account.configuration.recipient.capabilities](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-configuration-recipient-capabilities), [V2.Core.AccountCreateParams.configuration.recipient.capabilities](/api/v2/core/accounts/create?api-version=2026-10-28.endive#v2_create_accounts-configuration-recipient-capabilities), [V2.Core.AccountUpdateParams.configuration.recipient.capabilities](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-configuration-recipient-capabilities) |
| `payout_methods` | Added | [V2.Core.Account.defaults](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-defaults), [V2.Core.AccountUpdateParams.defaults](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-defaults) |

| Value | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-10-28.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `BankAccounts`, `Cards` | Added | [V2CoreAccountConfigurationRecipientCapabilities](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-configuration-recipient-capabilities), [V2CoreAccountConfigurationRecipientCapabilitiesParams](/api/v2/core/accounts/create?api-version=2026-10-28.endive#v2_create_accounts-configuration-recipient-capabilities) |
| `PayoutMethods` | Added | [V2CoreAccountDefaults](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-defaults), [V2CoreAccountDefaultsParams](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-defaults) |

| Value | Change | Enums |
| --- | --- | --- |
| `bank_accounts.sepa` | Added | [V2CoreAccountFutureRequirementsEntryImpactRestrictsCapability.Capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-Capability), [V2CoreAccountRequirementsEntryImpactRestrictsCapability.Capability](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-Capability), [EventsV2CoreAccountIncludingConfigurationRecipientCapabilityStatusUpdatedEvent.UpdatedCapability](/api/v2/core/events/event-types?api-version=2026-10-28.endive#v2_event_types-v2.core.account[configuration.recipient].capability_status_updated-data-updated_capability) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `BankAccounts`, `Cards` | Added | [V2.Core.Account.Configuration.Recipient.Capabilities](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-configuration-recipient-capabilities), [V2CoreAccountConfigurationRecipientCapabilitiesOptions](/api/v2/core/accounts/create?api-version=2026-10-28.endive#v2_create_accounts-configuration-recipient-capabilities) |
| `PayoutMethods` | Added | [V2.Core.Account.Defaults](/api/v2/core/accounts/object?api-version=2026-10-28.endive#v2_account_object-defaults), [V2CoreAccountDefaultsOptions](/api/v2/core/accounts/update?api-version=2026-10-28.endive#v2_update_accounts-defaults) |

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
- [Adds regulatory receipt URLs to transactions](https://docs.stripe.com/changelog/endive/2026-10-28/transaction-regulatory-receipts.md)
- [Adds money management APIs for Global Payouts](https://docs.stripe.com/changelog/endive/2026-10-28/v2-financial-accounts-transactions-adjustments.md)
