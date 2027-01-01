> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/amex-express-checkout-card/ruby/) · Ruby · HTML recovery preview · 2026-12-26

# Amex Express Checkout Card

##### Attributes

#### `bin` · String

The first 6 digits of the device-specific account number (DPAN), known as the Bank Identification Number. This BIN will differ from the BIN of the underlying card.

#### `card_member_number` · String

The last 4 digits of the card number.

#### `created_at` · Time

The date/time the object was created. Returned in UTC.

#### `customer_id` · String

A string value representing an existing customer in your Vault that owns this payment method. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `default?` · bool

Indicates whether this is the customer's default payment method.

#### `expiration_month` · String

The expiration month of the credit card, formatted `MM`.

#### `expiration_year` · String

The 2- or 4-digit expiration year associated with the credit card, formatted `YYYY` or `YY`.

#### `source_description` · String

Indicates what type of payment method was tokenized by the network. Also includes an identifier for the account (e.g. last 4 digits if the payment method was a credit card).

#### `token` · String

An alphanumeric value that references a specific payment method stored in your Vault.

#### `updated_at` · Time

The date/time the object was last updated. Returned in UTC.
