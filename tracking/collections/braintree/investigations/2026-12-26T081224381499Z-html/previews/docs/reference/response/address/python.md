> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/address/python/) · Python · HTML recovery preview · 2026-12-26

# Address

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/python) from the following requests:

- [`Address: Create`](https://developer.paypal.com/braintree/docs/reference/request/address/create/python)
- [`Address: Find`](https://developer.paypal.com/braintree/docs/reference/request/address/find/python)
- [`Address: Update`](https://developer.paypal.com/braintree/docs/reference/request/address/update/python)

##### Attributes

#### `company` · str

Company name.

#### `country_code_alpha2` · str

The [ISO 3166-1 alpha-2](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code specified in an address. The gateway only uses [specific alpha-2 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `country_code_alpha3` · str

The [ISO 3166-1 alpha-3](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) country code specified in an address. The gateway only uses [specific alpha-3 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `country_code_numeric` · str

The [ISO 3166-1 numeric](http://en.wikipedia.org/wiki/ISO_3166-1_numeric) country code specified in an address. The gateway only uses [specific numeric values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `country_name` · str

The country name specified in an address. We only accept [specific country names](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `created_at` · datetime

The date/time the object was created. Returned in UTC.

#### `customer_id` · str

A string value representing an existing customer in your Vault that owns this address. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `extended_address` · str

The extended address information—such as apartment or suite number.

#### `first_name` · str

The first name.

#### `id` · str

The two-letter value for an address associated with a specific customer ID. The maximum number of addresses per customer is 50.

#### `international_phone` · map

The phone number that belongs to the address that is structured with country code and national number.

##### `country_code` · str

Country code of phone number. 1-3 digits. Required.

##### `national_number` · str

National number of phone number. 4-12 digits. Required.

#### `last_name` · str

The last name.

#### `locality` · str

The locality/city.

#### `phone_number` · str

**Deprecated.**

*We recommend using `international_phone`. This parameter will be removed in the future.*

#### `postal_code` · str

The postal code.

#### `region` · str

The state or province.

#### `street_address` · str

The street address.

#### `updated_at` · datetime

The date/time the object was last updated. Returned in UTC.
