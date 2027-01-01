> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/address/node/) · Node.js · HTML recovery preview · 2026-12-26

# Address

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/node) from the following requests:

- [`Address: Create`](https://developer.paypal.com/braintree/docs/reference/request/address/create/node)
- [`Address: Find`](https://developer.paypal.com/braintree/docs/reference/request/address/find/node)
- [`Address: Update`](https://developer.paypal.com/braintree/docs/reference/request/address/update/node)

##### Attributes

#### `company` · String

Company name.

#### `countryCodeAlpha2` · String

The [ISO 3166-1 alpha-2](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code specified in an address. The gateway only uses [specific alpha-2 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `countryCodeAlpha3` · String

The [ISO 3166-1 alpha-3](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) country code specified in an address. The gateway only uses [specific alpha-3 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `countryCodeNumeric` · String

The [ISO 3166-1 numeric](http://en.wikipedia.org/wiki/ISO_3166-1_numeric) country code specified in an address. The gateway only uses [specific numeric values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `countryName` · String

The country name specified in an address. We only accept [specific country names](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `createdAt` · String

The date/time the object was created. Returned in UTC.

#### `customerId` · String

A string value representing an existing customer in your Vault that owns this address. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `extendedAddress` · String

The extended address information—such as apartment or suite number.

#### `firstName` · String

The first name.

#### `id` · String

The two-letter value for an address associated with a specific customer ID. The maximum number of addresses per customer is 50.

#### `internationalPhone` · map

The phone number that belongs to the address that is structured with country code and national number.

##### `countryCode` · String

Country code of phone number. 1-3 digits. Required.

##### `nationalNumber` · String

National number of phone number. 4-12 digits. Required.

#### `lastName` · String

The last name.

#### `locality` · String

The locality/city.

#### `phoneNumber` · String

**Deprecated.**

*We recommend using `international_phone`. This parameter will be removed in the future.*

#### `postalCode` · String

The postal code.

#### `region` · String

The state or province.

#### `streetAddress` · String

The street address.

#### `updatedAt` · String

The date/time the object was last updated. Returned in UTC.
