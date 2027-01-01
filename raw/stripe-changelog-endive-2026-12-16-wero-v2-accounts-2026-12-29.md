<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/wero-v2-accounts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Wero payment capability to the Accounts v2 API

## What’s new

Adds the [wero_payments](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities-wero_payments) merchant capability to the [Accounts v2 API](https://docs.stripe.com/api/v2/core/accounts.md?api-version=2026-12-16.endive). You can request the Wero capability when you [create](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-12-16.endive) or [update](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=2026-12-16.endive) a v2 Account by setting [configuration.merchant.capabilities.wero_payments.requested](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-12-16.endive#v2_create_accounts-configuration-merchant-capabilities-wero_payments-requested) to true. The [v2 Account object](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-12-16.endive) includes the Wero capability `status` and `status_details` under [configuration.merchant.capabilities.wero_payments](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities-wero_payments).

## Impact

If your integration uses the [Accounts v2 API](https://docs.stripe.com/connect/accounts-v2.md) and you want to accept Wero payments for your connected accounts, you can now request the `wero_payments` capability using the Accounts v2 API. Previously, you had to use the Accounts v1 API.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `wero_payments` | Added | [V2.Core.Account#create.configuration.merchant.capabilities](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-merchant-capabilities), [V2.Core.Account#update.configuration.merchant.capabilities](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-merchant-capabilities), [V2.Core.Account.configuration.merchant.capabilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities) |

| Value | Change | Enums |
| --- | --- | --- |
| `wero_payments` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.merchant].capability_status_updated-data-updated_capability) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `wero_payments` | Added | [V2::Core::Account::Configuration::Merchant::Capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities), [V2::Core::AccountCreateParams::Configuration::Merchant::Capability](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-merchant-capabilities), [V2::Core::AccountUpdateParams::Configuration::Merchant::Capability](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-merchant-capabilities) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `wero_payments` | Added | [V2.Core.Account.Configuration.Merchant.Capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities), [v2.core.AccountCreateParamsConfigurationMerchantCapability](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-merchant-capabilities), [v2.core.AccountModifyParamsConfigurationMerchantCapability](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-merchant-capabilities) |

| Value | Change | Enums |
| --- | --- | --- |
| `wero_payments` | Added | [V2.Core.Account.FutureRequirement.Entry.Impact.RestrictsCapability.capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.Requirement.Entry.Impact.RestrictsCapability.capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.merchant].capability_status_updated-data-updated_capability) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `wero_payments` | Added | [V2.Core.Account.configuration.merchant.capabilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities), [V2\Core\Account.create().$params.configuration.merchant.capability](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-merchant-capabilities), [V2\Core\Account.update().$params.configuration.merchant.capability](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-merchant-capabilities) |

| Value | Change | Enums |
| --- | --- | --- |
| `wero_payments` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.merchant].capability_status_updated-data-updated_capability) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `weroPayments` | Added | [v2.core.Account.configuration.merchant.capabilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities), [v2.core.AccountCreateParams.configuration.merchant.capabilities](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-merchant-capabilities), [v2.core.AccountUpdateParams.configuration.merchant.capabilities](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-merchant-capabilities) |

| Value | Change | Enum |
| --- | --- | --- |
| `wero_payments` | Added | [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updatedCapability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.merchant].capability_status_updated-data-updated_capability) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `wero_payments` | Added | [V2.Core.Account.configuration.merchant.capabilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities), [V2.Core.AccountCreateParams.configuration.merchant.capabilities](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-merchant-capabilities), [V2.Core.AccountUpdateParams.configuration.merchant.capabilities](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-configuration-merchant-capabilities) |

| Value | Change | Enums |
| --- | --- | --- |
| `wero_payments` | Added | [V2.Core.Account.future_requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2.Core.Account.requirements.entries[].impact.restricts_capabilities[].capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.updated_capability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.merchant].capability_status_updated-data-updated_capability) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `WeroPayments` | Added | [V2CoreAccountConfigurationMerchantCapabilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities), [V2CoreAccountConfigurationMerchantCapabilitiesParams](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-merchant-capabilities) |

| Value | Change | Enums |
| --- | --- | --- |
| `wero_payments` | Added | [V2CoreAccountFutureRequirementsEntryImpactRestrictsCapability.Capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-future_requirements-entries-impact-restricts_capabilities-capability), [V2CoreAccountRequirementsEntryImpactRestrictsCapability.Capability](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-requirements-entries-impact-restricts_capabilities-capability), [EventsV2CoreAccountIncludingConfigurationMerchantCapabilityStatusUpdatedEvent.UpdatedCapability](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account[configuration.merchant].capability_status_updated-data-updated_capability) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `WeroPayments` | Added | [V2.Core.Account.Configuration.Merchant.Capabilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-configuration-merchant-capabilities), [V2CoreAccountConfigurationMerchantCapabilitiesOptions](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-configuration-merchant-capabilities) |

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

- [Adds Arabic and Hebrew locales to hosted Checkout](https://docs.stripe.com/changelog/endive/2026-12-16/arabic-and-hebrew.md)
- [Makes us_bank_account.token parameter generally available](https://docs.stripe.com/changelog/endive/2026-12-16/bank-account-token-to-payment-method.md)
- [Adds appeal method to the Dispute object](https://docs.stripe.com/changelog/endive/2026-12-16/adds-appeal-method-to-the-dispute-object.md)
- [Adds the Klarna dispute ID to the Dispute object](https://docs.stripe.com/changelog/endive/2026-12-16/klarna-dispute-id.md)
- [Adds documented bank transfer types](https://docs.stripe.com/changelog/endive/2026-12-16/additional-ga-bank-transfer-types.md)
- [Adds the Link card funding source group to the Charge, PaymentAttemptRecord, and PaymentRecord objects](https://docs.stripe.com/changelog/endive/2026-12-16/link-card-funding-source-group.md)
- [Adds support for Wero, a pan-European payment method](https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-wero-a-pan-european-payment-method.md)
