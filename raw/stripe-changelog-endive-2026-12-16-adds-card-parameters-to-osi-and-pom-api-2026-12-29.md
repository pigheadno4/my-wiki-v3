<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/adds-card-parameters-to-osi-and-pom-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Makes card Payout Method creation using Outbound Setup Intents generally available

## What’s new

Makes creating and mutating card v2 Payout Methods generally available by adding `card` to the `payout_method_data` parameter when you [create an Outbound Setup Intent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create.md?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data-card) or [update an Outbound Setup Intent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/update.md?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data-card). The `card` parameter includes `number`, `exp_month`, `exp_year`, and `currency` parameters, which allow you to provide raw card details directly when setting up a card [Payout Method](https://docs.stripe.com/api/v2/money-management/payout-methods/object.md?api-version=2026-12-16.endive) for outbound [money movement](https://docs.stripe.com/money-management.md).

Previously, providing card details on Outbound Setup Intents required access to a preview feature. These parameters are now generally available, but still require additional access. If you wish to use them, contact Stripe support.

## Impact

You can provide card details directly when creating or updating an Outbound Setup Intent by requesting access to the feature. Previously, you also needed to use a preview API version. If your integration previously used a preview API version to pass card data on Outbound Setup Intents, you no longer need to do so.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `card` | Added | [V2.MoneyManagement.OutboundSetupIntent#create.payout_method_data](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data), [V2.MoneyManagement.OutboundSetupIntent#update.payout_method_data](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-12-16.endive#v2_update_outbound_setup_intents-payout_method_data) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `card` | Added | [V2::MoneyManagement::OutboundSetupIntentCreateParams::PayoutMethodDatum](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data), [V2::MoneyManagement::OutboundSetupIntentUpdateParams::PayoutMethodDatum](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-12-16.endive#v2_update_outbound_setup_intents-payout_method_data) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `card` | Added | [v2.money_management.OutboundSetupIntentCreateParamsPayoutMethodDatum](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data), [v2.money_management.OutboundSetupIntentModifyParamsPayoutMethodDatum](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-12-16.endive#v2_update_outbound_setup_intents-payout_method_data) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `card` | Added | [V2\MoneyManagement\OutboundSetupIntent.create().$params.payout_method_datum](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data), [V2\MoneyManagement\OutboundSetupIntent.update().$params.payout_method_datum](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-12-16.endive#v2_update_outbound_setup_intents-payout_method_data) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `card` | Added | [v2.moneymanagement.OutboundSetupIntentCreateParams.payout_method_data](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data), [v2.moneymanagement.OutboundSetupIntentUpdateParams.payout_method_data](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-12-16.endive#v2_update_outbound_setup_intents-payout_method_data) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `card` | Added | [V2.MoneyManagement.OutboundSetupIntentCreateParams.payout_method_data](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data), [V2.MoneyManagement.OutboundSetupIntentUpdateParams.payout_method_data](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-12-16.endive#v2_update_outbound_setup_intents-payout_method_data) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Card` | Added | [V2MoneyManagementOutboundSetupIntentPayoutMethodDataParams](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Card` | Added | [V2MoneyManagementOutboundSetupIntentPayoutMethodDataOptions](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-12-16.endive#v2_create_outbound_setup_intents-payout_method_data) |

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

- [Adds SEPA Instant network support for Global Payouts](https://docs.stripe.com/changelog/endive/2026-12-16/global-payouts-sepa-instant-network-support.md)
- [Adds a specific failure reason for transaction limit errors on Payout Intents](https://docs.stripe.com/changelog/endive/2026-12-16/adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents.md)
