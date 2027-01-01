<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-location-address.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreLocationAddress

Object · GraphQL API

Input fields for an in-store location address.

## Fields

- `streetAddress` (`String`): The street address.
- `extendedAddress` (`String`): Extended address information, such as an apartment or suite number.
- `locality` (`String`): Locality/city.
- `region` (`String`): State or province.
- `postalCode` (`String`): Postal code in any country's format, otherwise known as CAP, CEP, Eircode, NPA, PIN, PLZ, or ZIP code.
- `countryCode` (`CountryCode`): Country code for the address.

## Used by

- [InStoreLocation](/braintree/graphql/reference/types/in-store-location) — Object; address

## GraphQL definition

```graphql
type InStoreLocationAddress {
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
