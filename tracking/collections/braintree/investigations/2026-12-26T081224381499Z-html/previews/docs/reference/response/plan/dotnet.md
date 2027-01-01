> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/plan/dotnet/) · .NET · HTML recovery preview · 2026-12-26

# Plan

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/dotnet) from the following requests:

- [`Plan: All`](https://developer.paypal.com/braintree/docs/reference/request/plan/all/dotnet)
- [`Plan: Create`](https://developer.paypal.com/braintree/docs/reference/request/plan/create/dotnet)
- [`Plan: Find`](https://developer.paypal.com/braintree/docs/reference/request/plan/find/dotnet)
- [`Plan: Update`](https://developer.paypal.com/braintree/docs/reference/request/plan/update/dotnet)

##### Attributes

#### `AddOns` · array

The collection of [add-ons](https://developer.paypal.com/braintree/docs/guides/recurring-billing/plans#add-ons-and-discounts) associated with a subscription.

#### `BillingDayOfMonth` · int

The value that specifies the day of the month that the gateway will charge the subscription on every billing cycle.

#### `BillingFrequency`

Specifies the billing interval of the plan in months.

#### `CreatedAt` · DateTime

The date/time the plan was created. Returned in UTC.

#### `CurrencyIsoCode` · string

The currency for the transaction (e.g. "USD" for US dollars). See the [ISO 4217](http://en.wikipedia.org/wiki/ISO_4217) codes.

#### `Description` · string

A description of the plan.

#### `Discounts` · array

A collection of [discounts](https://developer.paypal.com/braintree/docs/guides/recurring-billing/plans#add-ons-and-discounts) associated with this subscription.

#### `Id` · string

The plan identifier.

#### `Name` · string

The name of the plan.

#### `NumberOfBillingCycles`

Specifies the number of billing cycles of the plan.

#### `Price` · Decimal

The base price specified for a plan, formatted like "10" or "10.00".

#### `TrialDuration`

The trial timeframe specified in a plan.

#### `TrialDurationUnit` · string

The trial unit specified in a plan. Specify `day` or `month`. Specifying a trial duration unit via the API will override the subscription's plan details.

#### `TrialPeriod`

A value indicating whether a subscription should begin with a trial period. Specifying a trial period via the API will override the subscription's plan details.

#### `UpdatedAt` · DateTime

The date/time the plan was last updated. Returned in UTC.
