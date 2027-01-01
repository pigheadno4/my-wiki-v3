> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/paypal-account/ruby/) · Ruby · HTML recovery preview · 2026-12-26

# Paypal Account

##### Returned within the following response objects:

- `Customer`
- `Payment Method`

##### Attributes

#### `billing_agreement_id` · String

The unique identifier of the vaulted payment flow agreement between the customer's PayPal account and your PayPal business account.

#### `created_at` · Time

The date/time the object was created. Returned in UTC.

#### `customer_id` · String

A string value representing an existing customer in your Vault that owns this payment method. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `default?` · bool

A value indicating whether the specified payment method is the default for the customer.

#### `email` · String

The email address belonging to the PayPal account. This field will not be populated if the PayPal transaction declines and the payment method was not previously stored in the Vault.

#### `grantee_details` · map

If the payment instrument was created using payment information from a third party via the [Grant API](https://developer.paypal.com/braintree/docs/guides/extend/grant-api/overview) or [Shared Vault](https://developer.paypal.com/braintree/docs/guides/extend/oauth/shared-vault), these fields will capture information about the merchant of record. These fields are primarily useful for the third party.

##### `merchant_id` · String

The [merchant ID](https://developer.paypal.com/braintree/articles/control-panel/important-gateway-credentials#merchant-id) of the merchant of record.

##### `merchant_name` · String

The name of the business associated with the merchant of record.

#### `grantor_details` · map

If the payment instrument was created using payment information from a third party via the [Grant API](https://developer.paypal.com/braintree/docs/guides/extend/grant-api/overview), [Shared Vault](https://developer.paypal.com/braintree/docs/guides/extend/oauth/shared-vault), these fields will capture information about the third party. These fields are primarily useful for the merchant of record.

##### `oauth_application_client_id` · String

The unique identifier for the OAuth application that owns the payment information used to create the payment instrument.

##### `oauth_application_name` · String

The display name of the OAuth application that owns the payment information used to create the payment instrument.

##### `source_payment_method_token` · String

The alphanumeric value that references a specific payment method stored in the grantor's Vault.

#### `image_url` · String

A URL that points to a payment method image resource (a PNG file) hosted by Braintree.

#### `payer_id` · String

The ID belonging to the PayPal account.

#### `revoked_at` · Time

The date/time the object was revoked. Returned in UTC.

#### `subscriptions` · array

Subscriptions associated with the payment method.

#### `token` · String

An alphanumeric value that references a specific payment method stored in your Vault.

#### `updated_at` · Time

The date/time the object was last updated. Returned in UTC.
