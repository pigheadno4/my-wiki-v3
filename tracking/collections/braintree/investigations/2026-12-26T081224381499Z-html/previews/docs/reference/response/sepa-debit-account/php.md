> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/sepa-debit-account/php/) · PHP · HTML recovery preview · 2026-12-26

# Sepa Debit Account

##### Attributes

#### `bankReferenceToken` · string

The tokenized payment source to fund a payment.

#### `createdAt` · DateTime

The date/time the object was created. Returned in UTC.

#### `customerId` · string

A string value representing an existing customer in your Vault that owns this payment method. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `default` · bool

A value indicating whether the specified payment method is the default for the customer.

#### `globalId` · string

The unique identifier used to identify this SEPA Debit Account in Braintree's GraphQL API.

#### `last4` · string

The last characters of the International Bank Account Number, a unique identifier for a bank account that is used by banks around Europe.

#### `mandateType` · string

Represents the type of mandate. This can be either 'ONE_OFF' or 'RECURRENT'.

#### `merchantAccountId` · string

The [merchant account ID](https://developer.paypal.com/braintree/articles/control-panel/important-gateway-credentials#merchant-account-id) used for the subscription. Currency is also determined by merchant account ID.

#### `merchantOrPartnerCustomerId` · string

The unique ID for a customer in merchant's or partner's system of records.

#### `subscriptions` · array

Subscriptions associated with the payment method.

#### `token` · string

An alphanumeric value that references a specific payment method stored in your Vault.

#### `updatedAt` · DateTime

The date/time the object was last updated. Returned in UTC.

#### `viewMandateUrl` · string

A url link to view the customer's mandate.
