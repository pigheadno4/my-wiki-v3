> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/plan/node/) · Node.js · HTML recovery preview · 2026-12-26

# Plan

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/node) from the following requests:

- [`Plan: All`](https://developer.paypal.com/braintree/docs/reference/request/plan/all/node)
- [`Plan: Create`](https://developer.paypal.com/braintree/docs/reference/request/plan/create/node)
- [`Plan: Find`](https://developer.paypal.com/braintree/docs/reference/request/plan/find/node)
- [`Plan: Update`](https://developer.paypal.com/braintree/docs/reference/request/plan/update/node)

##### Attributes

#### `addOns` · array

The collection of [add-ons](https://developer.paypal.com/braintree/docs/guides/recurring-billing/plans#add-ons-and-discounts) associated with a subscription.

#### `billingDayOfMonth` · Number

The value that specifies the day of the month that the gateway will charge the subscription on every billing cycle.

#### `billingFrequency`

Specifies the billing interval of the plan in months.

#### `createdAt` · String

The date/time the plan was created. Returned in UTC.

#### `currencyIsoCode` · String

The currency for the transaction (e.g. "USD" for US dollars). See the [ISO 4217](http://en.wikipedia.org/wiki/ISO_4217) codes.

#### `description` · String

A description of the plan.

#### `discounts` · array

A collection of [discounts](https://developer.paypal.com/braintree/docs/guides/recurring-billing/plans#add-ons-and-discounts) associated with this subscription.

#### `id` · String

The plan identifier.

#### `name` · String

The name of the plan.

#### `numberOfBillingCycles`

Specifies the number of billing cycles of the plan.

#### `price` · String

The base price specified for a plan, formatted like "10" or "10.00".

#### `trialDuration`

The trial timeframe specified in a plan.

#### `trialDurationUnit` · String

The trial unit specified in a plan. Specify `day` or `month`. Specifying a trial duration unit via the API will override the subscription's plan details.

#### `trialPeriod`

A value indicating whether a subscription should begin with a trial period. Specifying a trial period via the API will override the subscription's plan details.

#### `updatedAt` · String

The date/time the plan was last updated. Returned in UTC.
