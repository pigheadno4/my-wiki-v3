<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API

## What’s new

Adds three local payment method capabilities to the [Accounts v2 API](https://docs.stripe.com/api/v2/core/accounts.md?api-version=2026-11-18.endive): [billie_payments](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities-billie_payments), [mb_way_payments](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities-mb_way_payments), and [nz_bank_account_becs_debit_payments](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities-nz_bank_account_becs_debit_payments). To request a capability, set its [requested](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-capabilities-billie_payments-requested) parameter to `true` when you [create](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-11-18.endive) or [update](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=2026-11-18.endive) an `Account`. Each capability on the [Account](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-11-18.endive) object includes [status](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities-billie_payments-status) and [status_details](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities-billie_payments-status_details).

Previously, these capabilities were available only in the Accounts v1 API. All three require the `card_payments` capability.

## Impact

If your integration validates `capability` values in a v2 Account’s [requirements](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-11-18.endive#v2_account_object-requirements) or [future_requirements](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-11-18.endive#v2_account_object-future_requirements), or [updated_capability](https://docs.stripe.com/api/v2/core/accounts/event-types.md?api-version=2026-11-18.endive#v2_accounts_event_types-v2.core.account%5Bconfiguration.merchant%5D.capability_status_updated-data-updated_capability) values in capability status update events, update it to accept `billie_payments`, `mb_way_payments`, and `nz_bank_account_becs_debit_payments`.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2.Core.Account#create.configuration.merchant.capabilities](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-capabilities), [V2.Core.Account#update.configuration.merchant.capabilities](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-capabilities), [V2.Core.Account.configuration.merchant.capabilities](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities) |

| Values | Change | Enums |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/accounts/event-types?api-version=2026-11-18.endive#v2_accounts_event_types-v2.core.account[configuration.merchant].capability_status_updated) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2::Core::Account::Configuration::Merchant::Capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities), [V2::Core::AccountCreateParams::Configuration::Merchant::Capability](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-capabilities), [V2::Core::AccountUpdateParams::Configuration::Merchant::Capability](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-capabilities) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2.Core.Account.Configuration.Merchant.Capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities), [v2.core.AccountCreateParamsConfigurationMerchantCapability](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-capabilities), [v2.core.AccountModifyParamsConfigurationMerchantCapability](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-capabilities) |

| Values | Change | Enums |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2.Core.Account.FutureRequirement.Entry.Impact.RestrictsCapability.capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.Requirement.Entry.Impact.RestrictsCapability.capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/accounts/event-types?api-version=2026-11-18.endive#v2_accounts_event_types-v2.core.account[configuration.merchant].capability_status_updated) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2.Core.Account.configuration.merchant.capabilities](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities), [V2\Core\Account.create().$params.configuration.merchant.capability](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-capabilities), [V2\Core\Account.update().$params.configuration.merchant.capability](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-capabilities) |

| Values | Change | Enums |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/accounts/event-types?api-version=2026-11-18.endive#v2_accounts_event_types-v2.core.account[configuration.merchant].capability_status_updated) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `billiePayments`, `mbWayPayments`, `nzBankAccountBecsDebitPayments` | Added | [v2.core.Account.configuration.merchant.capabilities](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities), [v2.core.AccountCreateParams.configuration.merchant.capabilities](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-capabilities), [v2.core.AccountUpdateParams.configuration.merchant.capabilities](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-capabilities) |

| Values | Change | Enum |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updatedCapability](/api/v2/core/accounts/event-types?api-version=2026-11-18.endive#v2_accounts_event_types-v2.core.account[configuration.merchant].capability_status_updated) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2.Core.Account.configuration.merchant.capabilities](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities), [V2.Core.AccountCreateParams.configuration.merchant.capabilities](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-capabilities), [V2.Core.AccountUpdateParams.configuration.merchant.capabilities](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-capabilities) |

| Values | Change | Enums |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/accounts/event-types?api-version=2026-11-18.endive#v2_accounts_event_types-v2.core.account[configuration.merchant].capability_status_updated) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `BilliePayments`, `MbWayPayments`, `NzBankAccountBECSDebitPayments` | Added | [V2CoreAccountConfigurationMerchantCapabilities](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities), [V2CoreAccountConfigurationMerchantCapabilitiesParams](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-capabilities) |

| Values | Change | Enums |
| --- | --- | --- |
| `billie_payments`, `mb_way_payments`, `nz_bank_account_becs_debit_payments` | Added | [V2CoreAccountFutureRequirementsEntryImpactRestrictsCapability.Capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-Capability), [V2CoreAccountRequirementsEntryImpactRestrictsCapability.Capability](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-Capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.UpdatedCapability](/api/v2/core/accounts/event-types?api-version=2026-11-18.endive#v2_accounts_event_types-v2.core.account[configuration.merchant].capability_status_updated) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `BilliePayments`, `MbWayPayments`, `NzBankAccountBecsDebitPayments` | Added | [V2.Core.Account.Configuration.Merchant.Capabilities](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-capabilities), [V2CoreAccountConfigurationMerchantCapabilitiesOptions](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-capabilities) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-11-18.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v21.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v21.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.1.0](https://github.com/stripe/stripe-python/releases/tag/v17.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v23.1.0](https://github.com/stripe/stripe-php/releases/tag/v23.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v34.2.0](https://github.com/stripe/stripe-java/releases/tag/v34.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.2.0](https://github.com/stripe/stripe-node/releases/tag/v23.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.2.0](https://github.com/stripe/stripe-go/releases/tag/v87.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Create Express accounts with Stripe pricing and negative balance liability in Accounts v1](https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v1-stripe-owned-pricing-negative-balance-liability.md)
- [Create Express accounts with Stripe pricing and negative balance liability in Accounts v2](https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v2-stripe-owned-pricing-negative-balance-liability.md)
- [Adds PayPay payment method support to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/paypay-payment-method-support-accounts-v2-api.md)
- [Adds the application property to the Refund object for Connect](https://docs.stripe.com/changelog/endive/2026-11-18/adds-application-property-to-refund-object-for-connect.md)
- [Adds additional material parameter for Konbini payments to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/additional-material-parameter-for-konbini-payments-accounts-v2-api.md)
- [Adds Pix payments to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/adds-pix-payments-capability-to-the-accounts-api.md)
- [Adds dashboard access to the Account Links v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/dashboard-access-use-case-account-links-v2.md)
