<!-- Source URL: https://docs.stripe.com/changelog/basil/2025-07-30/balance-settings-delay-days-rename -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Renames the parameter for custom settlement timing on the Balance Settings API

## What’s new

This change renames the top-level `delay_days`  parameter of the [Balance Settings API](https://docs.stripe.com/api/balance-settings/update.md?api-version=2025-07-30.preview) to [delay_days_override](https://docs.stripe.com/api/balance-settings/update.md?api-version=2025-07-30.preview#update_balance_settings-settlement_timing-delay_days_override) to clearly distinguish between Stripe’s default settlement timing and whether your platform requests to override that computed delay.

Platforms can request a specific `delay_days_override` by creating or updating Balance Settings. Stripe uses the request to determine the final number of days to hold charge funds before they become available. If your platform doesn’t explicitly request a `delay_days_override`, we apply default settlement timing.

## Why is this a breaking change?

We renamed the `delay_days` parameter to `delay_days_override`.

## Impact

If you participate in the [Accounts v2 API](https://docs.stripe.com/connect/accounts-v2.md) public preview and want to use API version `2025-07-30.preview` or later, you need to update your integration to use the new parameter name.

If your integration relies on the ability to specify your own settlement timing with `delay_days`, update your Balance Settings integration to use the `delay_days_override` parameter.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `delay_days_override` | Added | [BalanceSettings#update.settlement_timing](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |
| `delay_days` | Removed | [BalanceSettings#update.settlement_timing](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `delay_days_override` | Added | [BalanceSettings::UpdateParams::SettlementTiming](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |
| `delay_days` | Removed | [BalanceSettings::UpdateParams::SettlementTiming](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `delay_days_override` | Added | [BalanceSettings.ModifyParamsSettlementTiming](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |
| `delay_days` | Removed | [BalanceSettings.ModifyParamsSettlementTiming](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `delayDaysOverride` | Added | [BalanceSettingsUpdateParams.settlement_timing](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |
| `delayDays` | Removed | [BalanceSettingsUpdateParams.settlement_timing](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `delay_days_override` | Added | [BalanceSettingUpdateParams.settlement_timing](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |
| `delay_days` | Removed | [BalanceSettingUpdateParams.settlement_timing](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DelayDaysOverride` | Added | [BalanceSettingsSettlementTimingParams](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |
| `DelayDays` | Removed | [BalanceSettingsSettlementTimingParams](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DelayDaysOverride` | Added | [BalanceSettingsSettlementTimingOptions](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |
| `DelayDays` | Removed | [BalanceSettingsSettlementTimingOptions](/api/balance-settings/update?api-version=2025-07-30.preview#update_balance_settings-settlement_timing) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-07-30.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v15.5.0-beta.1](https://github.com/stripe/stripe-ruby/releases/tag/v15.5.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v12.5.0b1](https://github.com/stripe/stripe-python/releases/tag/v12.5.0b1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v17.6.0-beta.1](https://github.com/stripe/stripe-php/releases/tag/v17.6.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v29.5.0-beta.1](https://github.com/stripe/stripe-java/releases/tag/v29.5.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v18.5.0-beta.1](https://github.com/stripe/stripe-node/releases/tag/v18.5.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v82.5.0-beta.1](https://github.com/stripe/stripe-go/releases/tag/v82.5.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v48.5.0-beta.1](https://github.com/stripe/stripe-dotnet/releases/tag/v48.5.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds Account Links v2 API support for connected accounts created using the Accounts v2 API](https://docs.stripe.com/changelog/basil/2025-07-30/enable-v2-account-links-api-for-connect.md)
- [Updates schedule customization for weekly and monthly payouts](https://docs.stripe.com/changelog/basil/2025-07-30/payout_schedule_customization_on_balance_settings.md)
- [Adds Connect embedded component for Instant Payouts promotion](https://docs.stripe.com/changelog/basil/2025-07-30/instant-payouts-promotion-embedded-component.md)
