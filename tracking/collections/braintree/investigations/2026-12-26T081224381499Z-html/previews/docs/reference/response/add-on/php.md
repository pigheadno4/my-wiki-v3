> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/add-on/php/) · PHP · HTML recovery preview · 2026-12-26

# Add On

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/php) from the following requests:

- [`Add On: All`](https://developer.paypal.com/braintree/docs/reference/request/add-on/all/php)

##### Attributes

#### `amount` · String

The add-on amount.

#### `createdAt` · DateTime

The date/time the add-on was created. Returned in UTC.

#### `currentBillingCycle` · int

The add-on's current billing cycle. It is incremented each time the add-on is successfully applied. Its value will always be null for add-ons that are not attached to a subscription.

#### `description` · string

A description of the add-on. Its value will always be null for add-ons that are attached to a subscription.

#### `id` · string

The add-on identifier. [Length and format of gateway-generated tokens and IDs may change at any time](https://developer.paypal.com/braintree/docs/reference/general/best-practices#token-and-id-lengths-and-formats).

#### `kind` · string

The value that defines whether the modification being applied to a plan or subscription is an add-on or a discount. Its value will always be null for add-ons that are attached to a subscription.

#### `name` · string

The name of the add-on.

#### `neverExpires` · bool

A value indicating whether an add-on's billing cycle is set to never expire instead of running for a specific number of billing cycles.

#### `numberOfBillingCycles` · int

Specifies the number of billing cycles of the add-on.

#### `quantity` · int

The number of times this particular add-on is applied to the subscription. Its value will always be null for add-ons that are not attached to a subscription.

#### `updatedAt` · DateTime

The date/time the add-on was last updated. Returned in UTC.
