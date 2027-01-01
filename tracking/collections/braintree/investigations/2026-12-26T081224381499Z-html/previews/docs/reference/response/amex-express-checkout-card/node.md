> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/amex-express-checkout-card/node/) · Node.js · HTML recovery preview · 2026-12-26

# Amex Express Checkout Card

##### Attributes

#### `bin` · String

The first 6 digits of the device-specific account number (DPAN), known as the Bank Identification Number. This BIN will differ from the BIN of the underlying card.

#### `cardMemberNumber` · String

The last 4 digits of the card number.

#### `createdAt` · String

The date/time the object was created. Returned in UTC.

#### `customerId` · String

A string value representing an existing customer in your Vault that owns this payment method. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `default` · bool

Indicates whether this is the customer's default payment method.

#### `expirationMonth` · String

The expiration month of the credit card, formatted `MM`.

#### `expirationYear` · String

The 2- or 4-digit expiration year associated with the credit card, formatted `YYYY` or `YY`.

#### `sourceDescription` · String

Indicates what type of payment method was tokenized by the network. Also includes an identifier for the account (e.g. last 4 digits if the payment method was a credit card).

#### `token` · String

An alphanumeric value that references a specific payment method stored in your Vault.

#### `updatedAt` · String

The date/time the object was last updated. Returned in UTC.
