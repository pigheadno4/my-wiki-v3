<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-location-address-update-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreLocationAddressUpdateInput

Input · GraphQL API

Input fields for an in-store Location Address update.

## Fields

- `streetAddress` (`String`): The street address.
- `extendedAddress` (`String`) — omissible: Extended address information, such as an apartment or suite number.
- `locality` (`String`): Locality/city.
- `region` (`String`): State or province.
- `postalCode` (`String`): Postal code in any country's format, otherwise known as CAP, CEP, Eircode, NPA, PIN, PLZ, or ZIP code.
- `countryCode` (`CountryCode`): Country code for the address.

## Used by

- [InStoreLocationUpdateInput](/braintree/graphql/reference/types/in-store-location-update-input) — Input; address

## GraphQL definition

```graphql
input InStoreLocationAddressUpdateInput {
  streetAddress: String
  extendedAddress: String
  locality: String
  region: String
  postalCode: String
  countryCode: CountryCode
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
