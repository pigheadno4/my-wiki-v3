> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/us-bank-account/ruby/) · Ruby · HTML recovery preview · 2026-12-26

# Us Bank Account

##### Returned within the following response objects:

- `Customer`
- `Payment Method`

##### Attributes

#### `account_holder_name` · String

Account holder name

#### `account_type`

The type of the bank account. Possible values:

- `"business_checking"`
- `"business_savings"`
- `"checking"`
- `"savings"`

#### `ach_mandate` · String

The authorization text passed by the customer allowing their account to be debited.

#### `bank_name` · String

The name of the issuing bank.

#### `business_name` · String

Business name

#### `created_at` · Time

The date/time the object was created. Returned in UTC.

#### `customer_id` · String

A string value representing an existing customer in your Vault that owns this payment method. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `description` · String

Merchant's description of the payment method.

#### `first_name` · String

The account holder's first name.

#### `last_4` · String

The last 4 digits of the bank account number.

#### `last_name` · String

The account holder's last name.

#### `owner_id` · String

The merchant's id.

#### `ownership_type` · String

The ownership type of the bank account. Possible values include:

- `"business"`
- `"personal"`

#### `plaid_verified_at` · Time

The date and time the bank account was verified with Plaid (tokenized check).

#### `routing_number` · String

The bank routing number associated with the bank account.

#### `token` · String

An alphanumeric value that references a specific payment method stored in your Vault.

#### `updated_at` · Time

The date/time the object was last updated. Returned in UTC.

#### `verifiable` · bool

Tells if the underlying instrument can be verified.

#### `verified` · bool

Indicates whether the bank account has been verified.
