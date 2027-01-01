> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/address/php/) · PHP · HTML recovery preview · 2026-12-26

# Address

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/php) from the following requests:

- [`Address: Create`](https://developer.paypal.com/braintree/docs/reference/request/address/create/php)
- [`Address: Find`](https://developer.paypal.com/braintree/docs/reference/request/address/find/php)
- [`Address: Update`](https://developer.paypal.com/braintree/docs/reference/request/address/update/php)

##### Attributes

#### `company` · string

Company name.

#### `countryCodeAlpha2` · string

The [ISO 3166-1 alpha-2](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code specified in an address. The gateway only uses [specific alpha-2 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `countryCodeAlpha3` · string

The [ISO 3166-1 alpha-3](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) country code specified in an address. The gateway only uses [specific alpha-3 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `countryCodeNumeric` · string

The [ISO 3166-1 numeric](http://en.wikipedia.org/wiki/ISO_3166-1_numeric) country code specified in an address. The gateway only uses [specific numeric values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `countryName` · string

The country name specified in an address. We only accept [specific country names](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `createdAt` · DateTime

The date/time the object was created. Returned in UTC.

#### `customerId` · string

A string value representing an existing customer in your Vault that owns this address. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `extendedAddress` · string

The extended address information—such as apartment or suite number.

#### `firstName` · string

The first name.

#### `id` · string

The two-letter value for an address associated with a specific customer ID. The maximum number of addresses per customer is 50.

#### `internationalPhone` · map

The phone number that belongs to the address that is structured with country code and national number.

##### `countryCode` · string

Country code of phone number. 1-3 digits. Required.

##### `nationalNumber` · string

National number of phone number. 4-12 digits. Required.

#### `lastName` · string

The last name.

#### `locality` · string

The locality/city.

#### `phoneNumber` · string

**Deprecated.**

*We recommend using `international_phone`. This parameter will be removed in the future.*

#### `postalCode` · string

The postal code.

#### `region` · string

The state or province.

#### `streetAddress` · string

The street address.

#### `updatedAt` · DateTime

The date/time the object was last updated. Returned in UTC.
