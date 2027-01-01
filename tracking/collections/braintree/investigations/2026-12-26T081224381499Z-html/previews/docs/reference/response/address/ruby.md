> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/address/ruby/) · Ruby · HTML recovery preview · 2026-12-26

# Address

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/ruby) from the following requests:

- [`Address: Create`](https://developer.paypal.com/braintree/docs/reference/request/address/create/ruby)
- [`Address: Find`](https://developer.paypal.com/braintree/docs/reference/request/address/find/ruby)
- [`Address: Update`](https://developer.paypal.com/braintree/docs/reference/request/address/update/ruby)

##### Attributes

#### `company` · String

Company name.

#### `country_code_alpha2` · String

The [ISO 3166-1 alpha-2](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code specified in an address. The gateway only uses [specific alpha-2 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `country_code_alpha3` · String

The [ISO 3166-1 alpha-3](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) country code specified in an address. The gateway only uses [specific alpha-3 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `country_code_numeric` · String

The [ISO 3166-1 numeric](http://en.wikipedia.org/wiki/ISO_3166-1_numeric) country code specified in an address. The gateway only uses [specific numeric values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `country_name` · String

The country name specified in an address. We only accept [specific country names](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `created_at` · Time

The date/time the object was created. Returned in UTC.

#### `customer_id` · String

A string value representing an existing customer in your Vault that owns this address. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `extended_address` · String

The extended address information—such as apartment or suite number.

#### `first_name` · String

The first name.

#### `id` · String

The two-letter value for an address associated with a specific customer ID. The maximum number of addresses per customer is 50.

#### `international_phone` · map

The phone number that belongs to the address that is structured with country code and national number.

##### `country_code` · String

Country code of phone number. 1-3 digits. Required.

##### `national_number` · String

National number of phone number. 4-12 digits. Required.

#### `last_name` · String

The last name.

#### `locality` · String

The locality/city.

#### `phone_number` · String

**Deprecated.**

*We recommend using `international_phone`. This parameter will be removed in the future.*

#### `postal_code` · String

The postal code.

#### `region` · String

The state or province.

#### `street_address` · String

The street address.

#### `updated_at` · Time

The date/time the object was last updated. Returned in UTC.
