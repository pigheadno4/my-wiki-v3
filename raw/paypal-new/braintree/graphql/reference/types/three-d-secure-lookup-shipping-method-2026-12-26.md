<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/three-d-secure-lookup-shipping-method.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ThreeDSecureLookupShippingMethod

Enum · GraphQL API

Indicates the shipping method chosen for the transaction in the 3D Secure lookup.

## Values

- `ELECTRONIC_DELIVERY`
- `GROUND`
- `OVERNIGHT_EXPEDITED`
- `PRIORITY`
- `SAME_DAY`
- `SHIP_TO_STORE`

## Used by

- [ThreeDSecureLookupTransactionInformationInput](/braintree/graphql/reference/types/three-d-secure-lookup-transaction-information-input) — Input; shippingMethod

## GraphQL definition

```graphql
enum ThreeDSecureLookupShippingMethod {
  ELECTRONIC_DELIVERY
  GROUND
  OVERNIGHT_EXPEDITED
  PRIORITY
  SAME_DAY
  SHIP_TO_STORE
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
