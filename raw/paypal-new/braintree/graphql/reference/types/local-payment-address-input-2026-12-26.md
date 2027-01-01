<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/local-payment-address-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# LocalPaymentAddressInput

Input · GraphQL API

Input fields for local payment addresses.

## Fields

- `streetAddress` (`String`): The street address.
- `extendedAddress` (`String`): Extended address information, such as an apartment or suite number.
- `locality` (`String`): Locality/city.
- `region` (`String`): State or province.
- `postalCode` (`String`): Postal code in any country's format, otherwise known as CAP, CEP, Eircode, NPA, PIN, PLZ, or ZIP code.
- `countryCode` (`CountryCode`): Country code for the address.

## Used by

- [LocalPaymentPayerInfoInput](/braintree/graphql/reference/types/local-payment-payer-info-input) — Input; billingAddress, shippingAddress

## GraphQL definition

```graphql
input LocalPaymentAddressInput {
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
