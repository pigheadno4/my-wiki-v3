> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/amex-express-checkout-card/php/) · PHP · HTML recovery preview · 2026-12-26

# Amex Express Checkout Card

##### Attributes

#### `bin` · string

The first 6 digits of the device-specific account number (DPAN), known as the Bank Identification Number. This BIN will differ from the BIN of the underlying card.

#### `cardMemberNumber` · string

The last 4 digits of the card number.

#### `createdAt` · DateTime

The date/time the object was created. Returned in UTC.

#### `customerId` · string

A string value representing an existing customer in your Vault that owns this payment method. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `default` · bool

Indicates whether this is the customer's default payment method.

#### `expirationMonth` · string

The expiration month of the credit card, formatted `MM`.

#### `expirationYear` · string

The 2- or 4-digit expiration year associated with the credit card, formatted `YYYY` or `YY`.

#### `sourceDescription` · string

Indicates what type of payment method was tokenized by the network. Also includes an identifier for the account (e.g. last 4 digits if the payment method was a credit card).

#### `token` · string

An alphanumeric value that references a specific payment method stored in your Vault.

#### `updatedAt` · DateTime

The date/time the object was last updated. Returned in UTC.
