<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-authentication-shipping-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureAuthenticationShippingType

Enum · GraphQL API

Indicates the shipping type for the transaction.

## Values

- `DIGITAL_GOODS`
- `OTHER`
- `SHIP_TO_ADDRESS_ON_FILE`
- `SHIP_TO_BILLING_ADDRESS`
- `SHIP_TO_OTHER_ADDRESS`
- `SHIP_TO_STORE`
- `TICKETS_NOT_SHIPPED`

## Used by

- [ThreeDSecureLookupTransactionInformationInput](/braintree/graphql/reference/types/three-d-secure-lookup-transaction-information-input) — Input; shippingType

## GraphQL definition

```graphql
enum ThreeDSecureAuthenticationShippingType {
  DIGITAL_GOODS
  OTHER
  SHIP_TO_ADDRESS_ON_FILE
  SHIP_TO_BILLING_ADDRESS
  SHIP_TO_OTHER_ADDRESS
  SHIP_TO_STORE
  TICKETS_NOT_SHIPPED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
