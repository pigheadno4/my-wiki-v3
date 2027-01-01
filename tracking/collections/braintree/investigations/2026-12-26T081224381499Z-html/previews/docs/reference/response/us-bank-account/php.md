> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/us-bank-account/php/) · PHP · HTML recovery preview · 2026-12-26

# Us Bank Account

##### Returned within the following response objects:

- `Customer`
- `Payment Method`

##### Attributes

#### `accountHolderName` · string

Account holder name

#### `accountType`

The type of the bank account. Possible values:

- `"business_checking"`
- `"business_savings"`
- `"checking"`
- `"savings"`

#### `achMandate` · string

The authorization text passed by the customer allowing their account to be debited.

#### `bankName` · string

The name of the issuing bank.

#### `businessName` · string

Business name

#### `createdAt` · DateTime

The date/time the object was created. Returned in UTC.

#### `customerId` · string

A string value representing an existing customer in your Vault that owns this payment method. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `description` · string

Merchant's description of the payment method.

#### `firstName` · string

The account holder's first name.

#### `last4` · string

The last 4 digits of the bank account number.

#### `lastName` · string

The account holder's last name.

#### `ownerId` · string

The merchant's id.

#### `ownershipType` · string

The ownership type of the bank account. Possible values include:

- `"business"`
- `"personal"`

#### `plaidVerifiedAt` · DateTime

The date and time the bank account was verified with Plaid (tokenized check).

#### `routingNumber` · string

The bank routing number associated with the bank account.

#### `token` · string

An alphanumeric value that references a specific payment method stored in your Vault.

#### `updatedAt` · DateTime

The date/time the object was last updated. Returned in UTC.

#### `verifiable` · bool

Tells if the underlying instrument can be verified.

#### `verified` · bool

Indicates whether the bank account has been verified.
