> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/us-bank-account/dotnet/) · .NET · HTML recovery preview · 2026-12-26

# Us Bank Account

##### Returned within the following response objects:

- `Customer`
- `Payment Method`

##### Attributes

#### `AccountHolderName` · string

Account holder name

#### `AccountType`

The type of the bank account. Possible values:

- `"business_checking"`
- `"business_savings"`
- `"checking"`
- `"savings"`

#### `AchMandate` · string

The authorization text passed by the customer allowing their account to be debited.

#### `BankName` · string

The name of the issuing bank.

#### `BusinessName` · string

Business name

#### `CreatedAt` · DateTime

The date/time the object was created. Returned in UTC.

#### `CustomerId` · string

A string value representing an existing customer in your Vault that owns this payment method. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `Description` · string

Merchant's description of the payment method.

#### `FirstName` · string

The account holder's first name.

#### `LastFour` · string

The last 4 digits of the bank account number.

#### `LastName` · string

The account holder's last name.

#### `OwnerId` · string

The merchant's id.

#### `OwnershipType` · string

The ownership type of the bank account. Possible values include:

- `"business"`
- `"personal"`

#### `PlaidVerifiedAt` · DateTime

The date and time the bank account was verified with Plaid (tokenized check).

#### `RoutingNumber` · string

The bank routing number associated with the bank account.

#### `Token` · string

An alphanumeric value that references a specific payment method stored in your Vault.

#### `UpdatedAt` · DateTime

The date/time the object was last updated. Returned in UTC.

#### `Verifiable` · bool

Tells if the underlying instrument can be verified.

#### `Verified` · bool

Indicates whether the bank account has been verified.
