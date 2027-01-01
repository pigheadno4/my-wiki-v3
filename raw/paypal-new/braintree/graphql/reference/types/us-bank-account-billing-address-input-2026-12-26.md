<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/us-bank-account-billing-address-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UsBankAccountBillingAddressInput

Input · GraphQL API

A billing address for a US bank account. This is a subset of the fields required on `AddressInput`.

## Fields

- `streetAddress` (`String!`) — required: The street address.
- `extendedAddress` (`String`): The extended address information—such as an apartment or suite number.
- `city` (`String!`) — required: The city.
- `state` (`UsStateCode!`) — required: The state.
- `zipCode` (`UsZipCode!`) — required: The ZIP code.

## Used by

- [UsBankAccountInput](/braintree/graphql/reference/types/us-bank-account-input) — Input; billingAddress
- [UsBankLoginInput](/braintree/graphql/reference/types/us-bank-login-input) — Input; billingAddress

## GraphQL definition

```graphql
input UsBankAccountBillingAddressInput {
  streetAddress: String!
  extendedAddress: String
  city: String!
  state: UsStateCode!
  zipCode: UsZipCode!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
