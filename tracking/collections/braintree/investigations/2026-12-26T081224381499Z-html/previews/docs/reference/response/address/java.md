> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/address/java/) · Java · HTML recovery preview · 2026-12-26

# Address

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/java) from the following requests:

- [`Address: Create`](https://developer.paypal.com/braintree/docs/reference/request/address/create/java)
- [`Address: Find`](https://developer.paypal.com/braintree/docs/reference/request/address/find/java)
- [`Address: Update`](https://developer.paypal.com/braintree/docs/reference/request/address/update/java)

##### Attributes

#### `getCompany()` · string

Company name.

#### `getCountryCodeAlpha2()` · string

The [ISO 3166-1 alpha-2](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code specified in an address. The gateway only uses [specific alpha-2 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `getCountryCodeAlpha3()` · string

The [ISO 3166-1 alpha-3](http://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) country code specified in an address. The gateway only uses [specific alpha-3 values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `getCountryCodeNumeric()` · string

The [ISO 3166-1 numeric](http://en.wikipedia.org/wiki/ISO_3166-1_numeric) country code specified in an address. The gateway only uses [specific numeric values](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `getCountryName()` · string

The country name specified in an address. We only accept [specific country names](https://developer.paypal.com/braintree/docs/reference/general/countries#list-of-countries).

#### `getCreatedAt()` · Calendar

The date/time the object was created. Returned in UTC.

#### `getCustomerId()` · string

A string value representing an existing customer in your Vault that owns this address. Use this to [look up a single customer](https://developer.paypal.com/braintree/docs/reference/request/customer/find).

#### `getExtendedAddress()` · string

The extended address information—such as apartment or suite number.

#### `getFirstName()` · string

The first name.

#### `getId()` · string

The two-letter value for an address associated with a specific customer ID. The maximum number of addresses per customer is 50.

#### `getInternationalPhone()` · map

The phone number that belongs to the address that is structured with country code and national number.

##### `getCountryCode()` · string

Country code of phone number. 1-3 digits. Required.

##### `getNationalNumber()` · string

National number of phone number. 4-12 digits. Required.

#### `getLastName()` · string

The last name.

#### `getLocality()` · string

The locality/city.

#### `getPhoneNumber()` · string

**Deprecated.**

*We recommend using `international_phone`. This parameter will be removed in the future.*

#### `getPostalCode()` · string

The postal code.

#### `getRegion()` · string

The state or province.

#### `getStreetAddress()` · string

The street address.

#### `getUpdatedAt()` · Calendar

The date/time the object was last updated. Returned in UTC.
