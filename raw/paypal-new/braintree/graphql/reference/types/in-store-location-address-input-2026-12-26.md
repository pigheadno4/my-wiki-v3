<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-location-address-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreLocationAddressInput

Input · GraphQL API

Input fields for an in-store Location Address.

## Fields

- `streetAddress` (`String!`) — required: The street address.
- `extendedAddress` (`String`): Extended address information, such as an apartment or suite number.
- `locality` (`String!`) — required: Locality/city.
- `region` (`String!`) — required: State or province.
- `postalCode` (`String!`) — required: Postal code in any country's format, otherwise known as CAP, CEP, Eircode, NPA, PIN, PLZ, or ZIP code.
- `countryCode` (`CountryCode!`) — required: Country code for the address.

## Used by

- [InStoreLocationInput](/braintree/graphql/reference/types/in-store-location-input) — Input; address

## GraphQL definition

```graphql
input InStoreLocationAddressInput {
  streetAddress: String!
  extendedAddress: String
  locality: String!
  region: String!
  postalCode: String!
  countryCode: CountryCode!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
