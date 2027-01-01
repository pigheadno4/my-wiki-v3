<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-lookup-shipping-address-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureLookupShippingAddressInput

Input · GraphQL API

 The shipping address of the transaction to be sent with 3D Secure Lookup requests.

## Fields

- `givenName` (`String`): The given (first) name associated with the shipping address used for verification.
- `surname` (`String`): The surname (last name) associated with the shipping address used for verification.
- `phoneNumber` (`String`): The shipping phone number used for verification.
- `line1` (`String`): Line 1 of the shipping address used for verification.
- `line2` (`String`): Line 2 of the shipping address used for verification.
- `line3` (`String`): Line 3 of the shipping address used for verification.
- `locality` (`String`): City or locality of shipping address used for verification.
- `region` (`String`): State or region of shipping address used for verification.
- `countryCode` (`String`): Country code of shipping address used for verification.
- `postalCode` (`String`): Postal code of shipping address used for verification.

## Used by

- [ThreeDSecureLookupTransactionInformationInput](/braintree/graphql/reference/types/three-d-secure-lookup-transaction-information-input) — Input; shippingAddress

## GraphQL definition

```graphql
input ThreeDSecureLookupShippingAddressInput {
  givenName: String
  surname: String
  phoneNumber: String
  line1: String
  line2: String
  line3: String
  locality: String
  region: String
  countryCode: String
  postalCode: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
