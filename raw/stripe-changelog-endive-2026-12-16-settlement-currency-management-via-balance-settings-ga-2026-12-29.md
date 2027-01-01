<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/settlement-currency-management-via-balance-settings-ga -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds settlement currency management to the Balance Settings API

## What’s new

Adds the [payments.settlement_currencies](https://docs.stripe.com/api/balance-settings/object.md?api-version=2026-12-16.endive#balance_settings_object-payments-settlement_currencies) and [payments.default_settlement_currency](https://docs.stripe.com/api/balance-settings/object.md?api-version=2026-12-16.endive#balance_settings_object-payments-default_settlement_currency) properties to the [Balance Settings](https://docs.stripe.com/api/balance-settings/object.md?api-version=2026-12-16.endive) object. You can update `payments.settlement_currencies` when you [update Balance Settings](https://docs.stripe.com/api/balance-settings/update.md?api-version=2026-12-16.endive#update_balance_settings-payments-settlement_currencies).

## Impact

You can view and update the settlement currencies enabled for your account or your connected accounts. The API also returns the default settlement currency and the status of each settlement currency.

You can update a connected account’s settlement currencies to enable additional currencies without adding a bank account. You still need to [add a bank account](https://docs.stripe.com/api/external_account_bank_accounts/create.md?api-version=2026-12-16.endive) to receive payouts.

For setup instructions, see [Enable multi-currency settlement](https://docs.stripe.com/connect/multi-currency-settlement.md).

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `settlement_currencies` | Added | [BalanceSettings#update.payments](/api/balance-settings/update?api-version=2026-12-16.endive#update_balance_settings-payments) |
| `default_settlement_currency`, `settlement_currencies` | Added | [BalanceSettings.payments](/api/balance-settings/object?api-version=2026-12-16.endive#balance_settings_object-payments) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `default_settlement_currency`, `settlement_currencies` | Added | [BalanceSettings::Payment](/api/balance-settings/object?api-version=2026-12-16.endive#balance_settings_object-payments) |
| `settlement_currencies` | Added | [BalanceSettingsUpdateParams::Payment](/api/balance-settings/update?api-version=2026-12-16.endive#update_balance_settings-payments) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `default_settlement_currency`, `settlement_currencies` | Added | [BalanceSettings.Payment](/api/balance-settings/object?api-version=2026-12-16.endive#balance_settings_object-payments) |
| `settlement_currencies` | Added | [BalanceSettingsModifyParamsPayment](/api/balance-settings/update?api-version=2026-12-16.endive#update_balance_settings-payments) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `default_settlement_currency`, `settlement_currencies` | Added | [BalanceSettings.payments](/api/balance-settings/object?api-version=2026-12-16.endive#balance_settings_object-payments) |
| `settlement_currencies` | Added | [BalanceSettings.update().$params.payment](/api/balance-settings/update?api-version=2026-12-16.endive#update_balance_settings-payments) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `defaultSettlementCurrency`, `settlementCurrencies` | Added | [BalanceSettings.payments](/api/balance-settings/object?api-version=2026-12-16.endive#balance_settings_object-payments) |
| `settlementCurrencies` | Added | [BalanceSettingsUpdateParams.payments](/api/balance-settings/update?api-version=2026-12-16.endive#update_balance_settings-payments) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `settlement_currencies` | Added | [BalanceSettingUpdateParams.payments](/api/balance-settings/update?api-version=2026-12-16.endive#update_balance_settings-payments) |
| `default_settlement_currency`, `settlement_currencies` | Added | [BalanceSettings.payments](/api/balance-settings/object?api-version=2026-12-16.endive#balance_settings_object-payments) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DefaultSettlementCurrency`, `SettlementCurrencies` | Added | [BalanceSettingsPayments](/api/balance-settings/object?api-version=2026-12-16.endive#balance_settings_object-payments) |
| `SettlementCurrencies` | Added | [BalanceSettingsPaymentsParams](/api/balance-settings/update?api-version=2026-12-16.endive#update_balance_settings-payments) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DefaultSettlementCurrency`, `SettlementCurrencies` | Added | [BalanceSettings.Payments](/api/balance-settings/object?api-version=2026-12-16.endive#balance_settings_object-payments) |
| `SettlementCurrencies` | Added | [BalanceSettingsPaymentsOptions](/api/balance-settings/update?api-version=2026-12-16.endive#update_balance_settings-payments) |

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

- [Adds reject and unreject methods to Accounts v2](https://docs.stripe.com/changelog/endive/2026-12-16/v2-reject-unreject-apis.md)
- [Adds support for proof of registration when creating v1 Accounts](https://docs.stripe.com/changelog/endive/2026-12-16/enable-proof-of-registration-submission-upon-account-creation.md)
- [Adds support for non-controlled connected accounts in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/non-controlled-accounts-in-accounts-v2.md)
- [Makes the Signals API generally available](https://docs.stripe.com/changelog/endive/2026-12-16/account-signals-api.md)
