> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/plan/java/) · Java · HTML recovery preview · 2026-12-26

# Plan

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/java) from the following requests:

- [`Plan: All`](https://developer.paypal.com/braintree/docs/reference/request/plan/all/java)
- [`Plan: Create`](https://developer.paypal.com/braintree/docs/reference/request/plan/create/java)
- [`Plan: Find`](https://developer.paypal.com/braintree/docs/reference/request/plan/find/java)
- [`Plan: Update`](https://developer.paypal.com/braintree/docs/reference/request/plan/update/java)

##### Attributes

#### `getAddOns()` · array

The collection of [add-ons](https://developer.paypal.com/braintree/docs/guides/recurring-billing/plans#add-ons-and-discounts) associated with a subscription.

#### `getBillingDayOfMonth()` · int

The value that specifies the day of the month that the gateway will charge the subscription on every billing cycle.

#### `getBillingFrequency()`

Specifies the billing interval of the plan in months.

#### `getCreatedAt()` · Calendar

The date/time the plan was created. Returned in UTC.

#### `getCurrencyIsoCode()` · string

The currency for the transaction (e.g. "USD" for US dollars). See the [ISO 4217](http://en.wikipedia.org/wiki/ISO_4217) codes.

#### `getDescription()` · string

A description of the plan.

#### `getDiscounts()` · array

A collection of [discounts](https://developer.paypal.com/braintree/docs/guides/recurring-billing/plans#add-ons-and-discounts) associated with this subscription.

#### `getId()` · string

The plan identifier.

#### `getName()` · string

The name of the plan.

#### `getNumberOfBillingCycles()`

Specifies the number of billing cycles of the plan.

#### `getPrice()` · BigDecimal

The base price specified for a plan, formatted like "10" or "10.00".

#### `getTrialDuration()`

The trial timeframe specified in a plan.

#### `getTrialDurationUnit()` · string

The trial unit specified in a plan. Specify `day` or `month`. Specifying a trial duration unit via the API will override the subscription's plan details.

#### `getTrialPeriod()`

A value indicating whether a subscription should begin with a trial period. Specifying a trial period via the API will override the subscription's plan details.

#### `getUpdatedAt()` · Calendar

The date/time the plan was last updated. Returned in UTC.
