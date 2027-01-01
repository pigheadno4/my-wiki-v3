> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/plan/python/) · Python · HTML recovery preview · 2026-12-26

# Plan

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/python) from the following requests:

- [`Plan: All`](https://developer.paypal.com/braintree/docs/reference/request/plan/all/python)
- [`Plan: Create`](https://developer.paypal.com/braintree/docs/reference/request/plan/create/python)
- [`Plan: Find`](https://developer.paypal.com/braintree/docs/reference/request/plan/find/python)
- [`Plan: Update`](https://developer.paypal.com/braintree/docs/reference/request/plan/update/python)

##### Attributes

#### `add_ons` · array

The collection of [add-ons](https://developer.paypal.com/braintree/docs/guides/recurring-billing/plans#add-ons-and-discounts) associated with a subscription.

#### `billing_day_of_month` · int

The value that specifies the day of the month that the gateway will charge the subscription on every billing cycle.

#### `billing_frequency`

Specifies the billing interval of the plan in months.

#### `created_at` · datetime

The date/time the plan was created. Returned in UTC.

#### `currency_iso_code` · str

The currency for the transaction (e.g. "USD" for US dollars). See the [ISO 4217](http://en.wikipedia.org/wiki/ISO_4217) codes.

#### `description` · str

A description of the plan.

#### `discounts` · array

A collection of [discounts](https://developer.paypal.com/braintree/docs/guides/recurring-billing/plans#add-ons-and-discounts) associated with this subscription.

#### `id` · str

The plan identifier.

#### `name` · str

The name of the plan.

#### `number_of_billing_cycles`

Specifies the number of billing cycles of the plan.

#### `price` · Decimal

The base price specified for a plan, formatted like "10" or "10.00".

#### `trial_duration`

The trial timeframe specified in a plan.

#### `trial_duration_unit` · str

The trial unit specified in a plan. Specify `day` or `month`. Specifying a trial duration unit via the API will override the subscription's plan details.

#### `trial_period`

A value indicating whether a subscription should begin with a trial period. Specifying a trial period via the API will override the subscription's plan details.

#### `updated_at` · datetime

The date/time the plan was last updated. Returned in UTC.
