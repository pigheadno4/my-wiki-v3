<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/adds-the-currency-conversions-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the Currency Conversions API

## What’s new

Adds the [Currency Conversions API](https://docs.stripe.com/api/v2/money-management/currency-conversions.md?api-version=2026-12-16.preview). Use it to [instantly convert funds](https://docs.stripe.com/treasury/convert-funds.md) between currencies in your [payments balance](https://docs.stripe.com/api/balance.md?api-version=2026-12-16.preview) or a [financial account](https://docs.stripe.com/api/v2/money-management/financial-accounts.md?api-version=2026-12-16.preview). You can [create](https://docs.stripe.com/api/v2/money-management/currency-conversions/create.md?api-version=2026-12-16.preview), [list](https://docs.stripe.com/api/v2/money-management/currency-conversions/list.md?api-version=2026-12-16.preview), and [retrieve](https://docs.stripe.com/api/v2/money-management/currency-conversions/retrieve.md?api-version=2026-12-16.preview) Currency Conversions. Stripe charges [fees](https://docs.stripe.com/treasury/convert-funds/availability.md) for each conversion.

To lock the exchange rate for a conversion for 5 minutes, use the [FX Quotes API](https://docs.stripe.com/api/fx_quotes.md?api-version=2026-12-16.preview) to create a quote with [usage.type](https://docs.stripe.com/api/fx_quotes/create.md?api-version=2026-12-16.preview#create_fx_quote-usage-type) set to `currency_conversion` and [lock_duration](https://docs.stripe.com/api/fx_quotes/create.md?api-version=2026-12-16.preview#create_fx_quote-lock_duration) set to `five_minutes`. Then, when you create the Currency Conversion, pass the ID of the FX Quote in the [fx_quote](https://docs.stripe.com/api/v2/money-management/currency-conversions/create.md?api-version=2026-12-16.preview#v2_create_currency_conversions-fx_quote) parameter. You can’t lock the rate for longer than 5 minutes.

To check how much of your payments balance you can convert and which destination currencies are available, use the [Balances API](https://docs.stripe.com/api/balance/balance_retrieve.md?api-version=2026-12-16.preview). [available.for_currency_conversion.amount](https://docs.stripe.com/api/balance/balance_object.md?api-version=2026-12-16.preview#balance_object-available-for_currency_conversion-amount) is the available amount, and [available.for_currency_conversion.to_currencies](https://docs.stripe.com/api/balance/balance_object.md?api-version=2026-12-16.preview#balance_object-available-for_currency_conversion-to_currencies) lists the available currencies.

## Why is this a breaking change?

If you integrated with the Currency Conversions API during its [private preview](https://docs.stripe.com/release-phases.md), the following changes can break your integration:

- To create a conversion in your payments balance, you must now set [balance_type](https://docs.stripe.com/api/v2/money-management/currency-conversions/create.md?api-version=2026-12-16.preview#v2_create_currency_conversions-balance_type) to `payments`.
- The response now returns the conversion’s exchange rate in [base_rate](https://docs.stripe.com/api/v2/money-management/currency-conversions/object.md?api-version=2026-12-16.preview#v2_currency_conversion_object-base_rate). This rate still excludes applicable fees.
- The returned [from.amount](https://docs.stripe.com/api/v2/money-management/currency-conversions/object.md?api-version=2026-12-16.preview#v2_currency_conversion_object-from-amount) now represents the total amount debited in the source currency, including any fees collected from the same balance. It still excludes fees collected from other balances, such as [fees billed to a Connect platform](https://docs.stripe.com/connect/direct-charges-fee-payer-behavior.md#fee-payer-behaviors).
- When you create a conversion in a financial account and pass [from.amount](https://docs.stripe.com/api/v2/money-management/currency-conversions/create.md?api-version=2026-12-16.preview#v2_create_currency_conversions-from-amount), Stripe now treats that amount as the total to debit from the balance in the source currency, matching conversions in the payments balance. Stripe still charges fees collected from a different balance, such as fees billed to a Connect platform, in addition to `from.amount`.
- Some API error codes have changed. For the current codes, see the error codes for [create](https://docs.stripe.com/api/v2/money-management/currency-conversions/create.md?api-version=2026-12-16.preview#v2_create_currency_conversions-__error_codes) and [retrieve](https://docs.stripe.com/api/v2/money-management/currency-conversions/retrieve.md?api-version=2026-12-16.preview#v2_retrieve_currency_conversions-__error_codes) requests.
- When you create an FX quote for a currency conversion, set [usage.type](https://docs.stripe.com/api/fx_quotes/create.md?api-version=2026-12-16.preview#create_fx_quote-usage-type) to `currency_conversion` and expect this value in API responses.

## Impact

[Instant currency conversion](https://docs.stripe.com/treasury/convert-funds.md) lets you convert balances that you accrue from [multi-currency settlement](https://docs.stripe.com/payouts/multi-currency-settlement.md) or from funding your financial account. When a conversion completes, the converted funds are immediately available in your balance in the destination currency.

Previously, you could only convert funds manually in the Stripe Dashboard. Now you can also convert funds programmatically. If you’re a Connect platform, you can use the API to convert funds in your connected accounts’ balances, even if they don’t have Dashboard access.

## Changes

#### REST API

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Endpoints | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [V2.MoneyManagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `for_currency_conversion` | Added | [Balance.available[]](/api/balance/balance_object?api-version=2026-12-16.preview#balance_object-available) |

| Value | Change | Enums |
| --- | --- | --- |
| `currency_conversion` | Added | [FxQuote#create.usage.type](/api/fx_quotes/create?api-version=2026-12-16.preview#create_fx_quote-usage-type), [FxQuote.usage.type](/api/fx_quotes/object?api-version=2026-12-16.preview#fx_quote_object-usage-type) |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `fx_quote_expired` |

#### Ruby

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2::MoneyManagement::CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [V2::MoneyManagement::CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `for_currency_conversion` | Added | [Balance::Available](/api/balance/balance_object?api-version=2026-12-16.preview#balance_object-available) |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FxQuoteExpiredError` |

#### Python

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.money_management.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [v2.money_management.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `for_currency_conversion` | Added | [Balance.Available](/api/balance/balance_object?api-version=2026-12-16.preview#balance_object-available) |

| Value | Change | Enums |
| --- | --- | --- |
| `currency_conversion` | Added | [FxQuoteCreateParamsUsage.type](/api/fx_quotes/create?api-version=2026-12-16.preview#create_fx_quote-usage-type), [FxQuote.Usage.type](/api/fx_quotes/object?api-version=2026-12-16.preview#fx_quote_object-usage-type) |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FxQuoteExpiredError` |

#### PHP

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `all`, `create`, `retrieve` | Added | [V2.MoneyManagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `for_currency_conversion` | Added | [Balance.available[]](/api/balance/balance_object?api-version=2026-12-16.preview#balance_object-available) |

| Value | Change | Enum |
| --- | --- | --- |
| `currency_conversion` | Added | [FxQuote.usage.type](/api/fx_quotes/object?api-version=2026-12-16.preview#fx_quote_object-usage-type) |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FxQuoteExpiredException` |

#### Java

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.moneymanagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [v2.moneymanagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `forCurrencyConversion` | Added | [Balance.available[]](/api/balance/balance_object?api-version=2026-12-16.preview#balance_object-available) |

| Value | Change | Enum |
| --- | --- | --- |
| `currency_conversion` | Added | [FxQuoteCreateParams.usage.type](/api/fx_quotes/create?api-version=2026-12-16.preview#create_fx_quote-usage-type) |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FxQuoteExpiredException` |

#### Node.js

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `create`, `list`, `retrieve` | Added | [V2.MoneyManagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `for_currency_conversion` | Added | [Balance.available[]](/api/balance/balance_object?api-version=2026-12-16.preview#balance_object-available) |

| Value | Change | Enums |
| --- | --- | --- |
| `currency_conversion` | Added | [FxQuoteCreateParams.usage.type](/api/fx_quotes/create?api-version=2026-12-16.preview#create_fx_quote-usage-type), [FxQuote.usage.type](/api/fx_quotes/object?api-version=2026-12-16.preview#fx_quote_object-usage-type) |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FxQuoteExpiredError` |

#### Go

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2MoneyManagementCurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Get`, `List`, `New` | Added | [V2MoneyManagementCurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ForCurrencyConversion` | Added | [BalanceAvailable](/api/balance/balance_object?api-version=2026-12-16.preview#balance_object-available) |

| Value | Change | Enum |
| --- | --- | --- |
| `currency_conversion` | Added | [FxQuoteUsage.Type](/api/fx_quotes/object?api-version=2026-12-16.preview#fx_quote_object-usage-Type) |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FxQuoteExpiredError` |

#### .NET

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.MoneyManagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Create`, `Get`, `List` | Added | [V2.MoneyManagement.CurrencyConversion](/api/v2/money-management/currency-conversions/object?api-version=2026-12-16.preview#v2_currency_conversion_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ForCurrencyConversion` | Added | [Balance.Available](/api/balance/balance_object?api-version=2026-12-16.preview#balance_object-available) |

| Codes | Change |  |
| --- | --- | --- |
|  | Added | `FxQuoteExpiredException` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.1.0-beta.2](https://github.com/stripe/stripe-ruby/releases/tag/v22.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.3.0b2](https://github.com/stripe/stripe-python/releases/tag/v17.3.0b2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.1.0-beta.2](https://github.com/stripe/stripe-php/releases/tag/v24.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.1.0-beta.2](https://github.com/stripe/stripe-java/releases/tag/v35.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.5.0-beta.2](https://github.com/stripe/stripe-node/releases/tag/v23.5.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.4.0-beta.2](https://github.com/stripe/stripe-go/releases/tag/v87.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.4.0-beta.2](https://github.com/stripe/stripe-dotnet/releases/tag/v53.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
