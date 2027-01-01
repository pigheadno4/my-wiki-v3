> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/discount/python/) · Python · HTML recovery preview · 2026-12-26

# Discount

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/python) from the following requests:

- [`Discount: All`](https://developer.paypal.com/braintree/docs/reference/request/discount/all/python)

##### Attributes

#### `amount` · Decimal

The discount amount.

#### `created_at` · datetime

The date/time the discount was created. Returned in UTC.

#### `current_billing_cycle` · int

The discount's current billing cycle. It is incremented each time the discount is successfully applied. Its value will always be None for discounts that are not attached to a subscription.

#### `description` · str

A description of the discount. Its value will always be None for discounts that are attached to a subscription.

#### `id` · str

The discount identifier. [Length and format of gateway-generated tokens and IDs may change at any time](https://developer.paypal.com/braintree/docs/reference/general/best-practices#token-and-id-lengths-and-formats).

#### `kind` · str

The value that defines whether the modification being applied to a plan or subscription is an add-on or a discount. Its value will always be None for discounts that are attached to a subscription.

#### `name` · str

The name of the discount.

#### `never_expires` · bool

A value indicating whether a discount's billing cycle is set to never expire instead of running for a specific number of billing cycles.

#### `number_of_billing_cycles` · int

Specifies the number of billing cycles of the discount.

#### `quantity` · int

The number of times this particular discount is applied to the subscription. Its value will always be None for discounts that are not attached to a subscription.

#### `updated_at` · datetime

The date/time the discount was last updated. Returned in UTC.
