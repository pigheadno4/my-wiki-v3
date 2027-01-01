> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/amex-express-checkout-card/python/) · Python · HTML recovery preview · 2026-12-26

# Amex Express Checkout Card

##### Attributes

#### `bin` · str

The first 6 digits of the device-specific account number (DPAN), known as the Bank Identification Number. This BIN will differ from the BIN of the underlying card.

#### `card_member_number` · str

The last 4 digits of the card number.

#### `created_at` · datetime

The date/time the object was created. Returned in UTC.

#### `customer_id` · str

A string value representing an existing customer in your Vault that owns this payment method. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `default` · bool

Indicates whether this is the customer's default payment method.

#### `expiration_month` · str

The expiration month of the credit card, formatted `MM`.

#### `expiration_year` · str

The 2- or 4-digit expiration year associated with the credit card, formatted `YYYY` or `YY`.

#### `source_description` · str

Indicates what type of payment method was tokenized by the network. Also includes an identifier for the account (e.g. last 4 digits if the payment method was a credit card).

#### `token` · str

An alphanumeric value that references a specific payment method stored in your Vault.

#### `updated_at` · datetime

The date/time the object was last updated. Returned in UTC.
